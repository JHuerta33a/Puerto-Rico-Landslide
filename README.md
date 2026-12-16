# Rainfall, soil saturation and landslides in Puerto Rico

This repository contains the input data and Python code for **436 figures** covering 200 landslide reports and 18 hydrological monitoring stations.

## Data and references

- **[Landslide inventory](data/landslide_inventory.csv)** — Figueroa Colón, T. (2024). *[Landslide Forecasting for Puerto Rico: Establishing Hydro-Meteorological Thresholds for Rainfall-Induced Mass Wasting](https://www.researchgate.net/publication/389273488_LANDSLIDE_FORECASTING_FOR_PUERTO_RICO_ESTABLISHING_HYDRO-METEOROLOGICAL_THRESHOLDS_FOR_RAINFALL-INDUCED_MASS_WASTING)*. M.S. thesis in Geology, University of Puerto Rico at Mayagüez, Appendix B, pp. 242–249. The CSV is a transcription with English location descriptions, standardized station names and page and row references. Read `report_id` as text. Confidence codes are 1 (certain), 2 (moderately certain) and 3 (uncertain).
- **[Inventory–station links](data/inventory_station_links.csv)** — Project assignments based on Appendix B station fields and notes, reported or calculated distances within 10 km, and installation dates in Table 5. The inventory retains the original `near_station` flag. The links identify the stations used for each distribution and the one selected for each time series (`use_for_series`). An installation or outage note can rule out local readings even when a station is nearby.
- **[Processed station records](data/stations/)** — The project’s 18 cleaned five-minute logger files, with original channel names. [Station metadata](data/station_metadata.csv) lists coordinates, filenames and the deep probes used for each figure type. See the [Puerto Rico Landslide Hazard Mitigation Office](https://derrumbe.net/en/) and its [station instrumentation description](https://derrumbe.net/en/ponce). The code treats logger timestamps as Puerto Rico local time (UTC−04:00). The logger time zone was not independently verified.
- **[Hourly rainfall](data/mrms/)** — NOAA National Severe Storms Laboratory, [Multi-Radar Multi-Sensor (MRMS)](https://inside.nssl.noaa.gov/mrms/), [NOAA archive](https://registry.opendata.aws/noaa-mrms-pds/), `CARIB/RadarOnly_QPE_01H_00.00`. Values are millimeters over the hour ending at `valid_time_utc`. The files contain grid-cell extracts at the [18 stations](data/mrms/stations_hourly.csv) and at the [53 report locations without an associated station](data/mrms/landslides_hourly.csv). Missing measurements are left blank.

## Figures

[Rain gauge](figures/distribution/rain_gauge/) and [MRMS](figures/distribution/MRMS/) distributions pair 24-hour rainfall ending at 23:00 local time with mean relative soil saturation over the preceding 24 hours. One red diamond represents one station date with at least one report and a valid pair.

The [7-day](figures/series/7_days/) and [14-day](figures/series/14_days/) plots include the report date (day 0). Each shows calendar-day rainfall and soil saturation at the start of the day. Day 0 may include rainfall after the landslide. Rainfall totals require 288 gauge readings or 24 MRMS estimates. Relative saturation is the deepest probe’s volumetric water content divided by that channel’s maximum valid value, multiplied by 100 (adapted from Figueroa Colón, 2024, Eq. 3 and Fig. 38). The distributions require at least 260 valid soil readings per preceding day.

## Regenerate the figures

From the repository root, run these commands with Python 3.13. They overwrite the PNG files in [figures](figures/) using only the included CSVs and [code](src/).

```bash
python -m pip install -r requirements.txt
python -B src/generate_figures.py
```