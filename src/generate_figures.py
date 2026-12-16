"""Rebuild the plotted values from the inventory, station records and hourly MRMS."""

from pathlib import Path

import numpy as np
import pandas as pd

from distribution import plot_distributions
from series import plot_series

DATA = Path(__file__).resolve().parents[1] / "data"
RAIN = "Rain_mm_Tot"
DAY = pd.Timedelta(days=1)
# Inclusive local dates. Keep the station CSVs unchanged.
OUTAGES = {
    "Adjuntas": ("soil", "2022-08-14", "2022-09-30"),
    "Barranquitas": ("rain", "2023-07-18", "2023-08-19"),
    "Ciales": ("both", "2022-05-10", "2022-06-02"),
    "Lares": ("rain", "2022-07-28", "2022-09-03"),
    "Maunabo": ("rain", "2022-09-17", "2022-09-23"),
    "Naguabo": ("rain", "2022-09-18", "2022-09-23"),
    "Naranjito": ("rain", "2023-02-14", "2023-05-01"),
}


def read_radar(filename):
    hourly = pd.read_csv(
        DATA / "mrms" / filename, dtype={"report_id": str}, float_precision="round_trip"
    )
    times = pd.to_datetime(hourly.pop("valid_time_utc"), utc=True)
    hourly.index = times.dt.tz_convert("America/Puerto_Rico").dt.tz_localize(None)
    if "report_id" in hourly:
        hourly = hourly.pivot(columns="report_id", values="rain_mm")
    assert hourly.index.is_unique and hourly.index.is_monotonic_increasing
    return hourly


def read_station(site):
    probes = site.series_probes.split(",")
    df = pd.read_csv(
        DATA / "stations" / site.file,
        usecols=["TIMESTAMP", RAIN, *probes],
        parse_dates=["TIMESTAMP"],
        index_col="TIMESTAMP",
    )
    assert df.index.is_unique and df.index.is_monotonic_increasing
    df.loc[df[RAIN] < 0, RAIN] = np.nan
    for probe in probes:
        df[probe] = df[probe].where(df[probe].between(0, 0.6))
    if site.station in OUTAGES:
        field, first, last = OUTAGES[site.station]
        columns = {"both": [RAIN, *probes], "soil": probes, "rain": [RAIN]}[field]
        df.loc[first:last, columns] = np.nan
    return df[RAIN], df[probes]


def midnight_totals(readings, samples):
    days = readings.resample("D", closed="right", label="left")
    return days.sum(min_count=samples).where(days.count().eq(samples))


def end_at_23(values, minimum, mean=False):
    days = values.resample("D", offset="23h", closed="right", label="right")
    daily = (
        days.mean().where(days.count() >= minimum)
        if mean
        else days.sum(min_count=minimum)
    )
    daily.index = daily.index.normalize()
    return daily


def station_data(site, radar, links):
    rain, soil = read_station(site)
    # Each probe has its own reference maximum. Replacement probes do not overlap.
    maxima = soil.max()
    assert maxima.gt(0).all() and soil.notna().sum(axis=1).le(1).all()
    channels = site.distribution_probes.split(",")
    relative = (soil[channels] / maxima[channels]).sum(axis=1, min_count=1) * 100
    antecedent = end_at_23(relative, 260, mean=True).shift(freq="D")
    pairs = pd.concat(
        {"sat": antecedent, "p": end_at_23(rain, 288), "m": end_at_23(radar, 24)},
        axis=1,
    )
    blocked = links.station_status.str.startswith(("not installed", "no data"))
    pairs = pairs.drop(index=links.loc[blocked, "date"], errors="ignore")
    points = []
    for source in ("p", "m"):
        valid = pairs[["sat", source]].dropna().rename(columns={source: "rain"})
        points.append(
            valid.assign(hit=valid.index.isin(links.date), st=site.station, src=source)
            .rename_axis("date")
            .reset_index()
        )

    midnight = soil.loc[soil.index == soil.index.normalize()]
    saturation = (midnight * 100 / maxima).sum(axis=1, min_count=1)
    # Preserve the original station MRMS precision for the calendar-day sums.
    daily = pd.concat(
        {
            "s": saturation,
            "p": midnight_totals(rain, 288),
            "m": midnight_totals(radar.astype("float32"), 24),
        },
        axis=1,
    )
    return pd.concat(points, ignore_index=True), daily


def prepare():
    inventory = pd.read_csv(
        DATA / "landslide_inventory.csv", dtype={"report_id": str}, parse_dates=["date"]
    )
    sites = pd.read_csv(DATA / "station_metadata.csv")
    links = pd.read_csv(
        DATA / "inventory_station_links.csv", dtype={"report_id": str}
    ).merge(
        inventory[["report_id", "date"]],
        on="report_id",
        validate="many_to_one",
        how="left",
    )
    station_radar = read_radar("stations_hourly.csv")
    report_radar = midnight_totals(read_radar("landslides_hourly.csv"), 24)
    assert len(inventory) == inventory.report_id.nunique() == 200
    assert len(sites) == 18 and set(sites.station) == set(station_radar)
    assert links.date.notna().all() and set(links.station) <= set(sites.station)
    selected = links[links.use_for_series].set_index("report_id", verify_integrity=True)
    assert set(selected.index) == set(links.report_id)
    assert set(inventory.report_id) - set(selected.index) == set(report_radar)
    plots, local = [], {}
    for site in sites.itertuples():
        points, local[site.station] = station_data(
            site, station_radar[site.station], links[links.station == site.station]
        )
        plots.append(points)
    series = []
    for event in inventory.itertuples():
        dates = pd.date_range(event.date - 14 * DAY, event.date, name="t")
        if event.report_id in selected.index:
            match = selected.loc[event.report_id]
            station, km = match.station, match.distance_km
            values = local[station].reindex(dates)
            if match.station_status.startswith("not installed"):
                values[["p", "s"]] = np.nan
            elif match.station_status.startswith("no data"):
                values.loc[event.date, ["p", "s"]] = np.nan
        else:
            station, km = "", np.nan
            values = pd.DataFrame(
                {
                    "m": report_radar[event.report_id].reindex(dates),
                    "p": np.nan,
                    "s": np.nan,
                },
                index=dates,
            )
        series.append(
            values.rename_axis("t")
            .reset_index()
            .assign(
                id=event.report_id,
                date=event.date,
                day=np.arange(-14, 1),
                st=station,
                km=km,
            )
        )
    return pd.concat(plots, ignore_index=True), pd.concat(series, ignore_index=True)


if __name__ == "__main__":
    points, series = prepare()
    plot_distributions(points, series.date.min(), series.date.max())
    plot_series(series)
