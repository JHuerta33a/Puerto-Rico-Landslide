"""Compute local ranks and complete event windows from processed observations."""

from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
data = ROOT / "data"
out = ROOT / "reproduced"
out.mkdir(exist_ok=True)
i = pd.read_csv(data / "inventory.csv", dtype={"id": str}, parse_dates=["date"])
e = pd.read_csv(data / "station_reports.csv", dtype={"ids": str}, parse_dates=["date"])
d = pd.read_csv(
    data / "distribution.csv", parse_dates=["date"], float_precision="round_trip"
)
b = pd.read_csv(data / "stations.csv", parse_dates=["start", "end"]).set_index("st")
stns = b.index.tolist()
a = pd.read_csv(
    data / "daily_series.csv",
    dtype={"id": str},
    parse_dates=["date", "t"],
    float_precision="round_trip",
)
assert i.id.nunique() == 200 and set(i.id) == set(a.id)
assert not a.duplicated(["id", "day"]).any()
assert (a.t == a.date + pd.to_timedelta(a.day, unit="D")).all()
assert len(b) == 18 and not d.duplicated(["st", "src", "date"]).any()
for source in ("p", "m"):
    expected = e.loc[e[source] == "Sí", ["st", "date"]]
    actual = d.loc[d.hit & (d.src == source), ["st", "date"]]
    assert set(map(tuple, expected.values)) == set(map(tuple, actual.values))
a.st = a.st.fillna("")
assert a.shape[0] == 3000 and a.id.nunique() == 200
src = {"p": "Pluviómetro", "m": "MRMS"}
key = ["st", "date"]


def ranks(x, ref):
    r = np.sort(ref)
    return (np.searchsorted(r, x) + np.searchsorted(r, x, side="right")) * 50 / len(r)


d["rs"] = np.nan
d["rp"] = np.nan
for (station, k), g in d.groupby(["st", "src"]):
    base = g[(g.period == "durante") & ~g.hit]
    if len(base):
        for col, rc in [("rain", "rp"), ("sat", "rs")]:
            d.loc[g.index, rc] = ranks(g[col], base[col])
d["quarter"] = (d.rs >= 75) & (d.rp >= 75)
d["top"] = (d.rs >= 90) & (d.rp >= 90)
w = d[d.period.eq("durante")]
h = d[d.hit]
z = w[~w.hit]
u = (
    d.pivot(index=key + ["hit", "period"], columns="src", values="rain")
    .dropna()
    .reset_index()
)
u["dif"] = u.m - u.p
u["abs"] = u.dif.abs()
u["sat"] = (
    d[d.src == "p"]
    .set_index(key)
    .sat.reindex(pd.MultiIndex.from_frame(u[key]))
    .to_numpy()
)


def series():
    res = []
    for ID, g in a.groupby("id", sort=False):
        v = g.sort_values("day").set_index("day")
        x = v.loc[0]
        row = dict(id=ID, st=x.st, date=x.date, km=x.km, radar=x.radar)
        for k in "pms":
            f = v[k]
            row[k + "0"] = f.loc[0]
            for n in [7, 14]:
                t = str(n)
                row[k + "ok" + t] = f.loc[-n:0].notna().all()
                row[k + "n" + t] = int(f.loc[-n:-1].count())
                if k != "s":
                    row[k + t] = f.loc[-n:-1].sum(min_count=n)
                else:
                    row["s_ini" + t] = f.loc[-n]
                    row["ds" + t] = f.loc[0] - f.loc[-n]
            if k != "s":
                row[k + "old"] = f.loc[-14:-8].sum(min_count=7)
                row[k + "3"] = f.loc[-3:-1].sum(min_count=3)
                row[k + "1"] = f.loc[-1]
                row[k + "max7"] = f.loc[-7:-1].max() if row[k + "n7"] == 7 else np.nan
                row[k + "maxday"] = (
                    f.loc[-7:-1].idxmax()
                    if row[k + "max7"] > 0
                    and f.loc[-7:-1].eq(row[k + "max7"]).sum() == 1
                    else np.nan
                )
        res.append(row)
    return pd.DataFrame(res)


cases = series()
for n in ["7", "14"]:
    cases["any" + n] = cases["sok" + n] & (cases["pok" + n] | cases["mok" + n])
    cases["both" + n] = cases["sok" + n] & cases["pok" + n] & cases["mok" + n]
c = cases[cases.st != ""].drop_duplicates(key).copy()
assert (
    not (a[a.st.ne("")].groupby(key + ["day"])[["p", "m", "s"]].nunique() > 1)
    .any()
    .any()
)


def cohort(k="p", n=14, t=c):
    j = str(n)
    if k in ["any", "both"]:
        return t[t[k + j]]
    return t[t[k + "ok" + j] & t["sok" + j]]


if __name__ == "__main__":
    for source, label in src.items():
        reported = h[h.src == source]
        print(
            label,
            "days with report:",
            len(reported),
            "both ranks at least 75:",
            reported.quarter.sum(),
        )
        complete = cohort(source, 14)
        for days in ("7", "14"):
            rho = complete[source + days].corr(complete["ds" + days], method="spearman")
            print(f"{days} days, same {len(complete)} series, Spearman = {rho:.3f}")
    for days in [7, 14]:
        print(
            days,
            "days with soil and at least one complete rainfall series:",
            len(cohort("any", days, cases)),
            "reports,",
            len(cohort("any", days)),
            "station-dates",
        )
