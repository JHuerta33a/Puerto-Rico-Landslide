# Rainfall, soil saturation and reported landslides in Puerto Rico

This study examines how rainfall and relative soil saturation changed before **200 landslide reports** across Puerto Rico. It combines a historical inventory, measurements from 18 monitoring stations and hourly MRMS rainfall estimates. The figures and technical report are in Spanish.

## Imagery inquiry for Planet

We would like to assess whether archived satellite observations can help identify visible changes in slope surfaces around the documented locations. We are interested in the availability of pre-event and post-event scenes, acquisition dates, cloud and shadow coverage, spatial resolution, available bands, research access and licensing terms for publication of derived results.

The inventory covers **8 August 2020 through 27 November 2023** on 84 distinct dates. The 14-day lookback starts on 25 July 2020 for the earliest report. A priority period for assessing archive coverage is September 2022, which accounts for 94 reports. A separate GeoJSON contains the 200 reported points and their dates. These locations are distinct from station coordinates. The reporting dates have day-level precision.

## Explore the study

- [Illustrated report with a profile of each station](results/Lluvia_saturacion_y_deslaves.pdf)
- [Analysis workbook](results/Datos_del_analisis.xlsx) and [coverage gaps](results/Dias_omitidos_y_motivos.xlsx)
- [Gauge distributions](figures/distribution/Pluviometro/) and [MRMS distributions](figures/distribution/MRMS/) for 18 stations
- [Seven-day series](figures/series/7_dias/) and [fourteen-day series](figures/series/14_dias/) for all 200 reports, including the report date

### Maricao, Puerto Rico

Blue dots mark inventory days without an associated report. Red diamonds mark station dates with a nearby report. Gold crosses show observations after the inventory closed. A station can represent multiple landslides on a single day.

![Maricao gauge rainfall versus antecedent soil saturation](figures/distribution/Pluviometro/Maricao.png)

The two rainfall series are shown in millimetres. The orange line is the relative saturation of the deepest probe at local midnight. Missing observations appear as gaps.

![Report 67 in Maricao, 14 preceding days and the report date](figures/series/14_dias/Caso_67_14d.png)

## Data and methods

[Processed data and column definitions](data/README.md) include the report dates, observation windows and exact daily values plotted. Station observations are proxies for nearby soil conditions. Of 200 reports, 147 have a documented station within 10 km. For the other 53, MRMS is sampled at the report location and local soil moisture is unavailable.

The scatter plots use precipitation over 24 hours ending at 23:00 local time and the preceding 24-hour mean relative saturation. The time series use calendar-day rainfall and a midnight soil reading. Day 0 rainfall can include precipitation after the landslide. Pre-event totals exclude day 0. All dates use Puerto Rico local time.

Of the 200 reports, 105 have complete soil and at least one consistent rainfall source for 14 previous days plus day 0. Grouping repeated station dates yields 81 distinct trajectories. These observations are descriptive. Spatial proximity, shared storms and incomplete monitoring limit causal interpretation.

## Reproduce the results

Tested with Python 3.13 on Linux. Run from the repository root. The included CSV files are the processed inputs. The scripts write to `reproduced/` so that archived results remain available for comparison.

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/model.py
python src/distribution.py
python src/series.py
python src/workbook.py
python src/report.py
```

The scripts reconstruct the 436 figures, calculate the descriptive statistics, export the analysis workbook and render the 28-page report. The report includes written interpretations specific to this inventory. The coverage audit is an archived input to the study. Upstream processing from raw station exports and radar grids is outside this release.

## Attribution

Tania Figueroa Colón (2024). *Landslide Forecasting for Puerto Rico: Establishing Hydro-Meteorological Thresholds for Rainfall-Induced Mass Wasting*. M.S. thesis in Geology, University of Puerto Rico at Mayagüez. The report inventory is derived from Appendix B (pp. 242–249). The relative saturation method follows equation 3 and figure 38.

Rainfall sources include the project’s processed Puerto Rico station records and NOAA Multi-Radar Multi-Sensor (MRMS) Caribbean Radar-Only hourly precipitation estimates. These plots are a separate analysis of the processed records. No Planet imagery is included.
