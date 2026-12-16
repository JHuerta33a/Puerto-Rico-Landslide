# Processed study data

Read all IDs as strings, including decimal identifiers such as `4.1`. CSV files are UTF-8 and use ISO local dates. A blank measurement represents unavailable data. Zero precipitation represents a complete measurement.

| File | Unit of observation | Contents |
| --- | --- | --- |
| [inventory.csv](inventory.csv) | 200 reports | Report ID, date, selected station, distance in km, MRMS location type and lookback start dates. |
| [stations.csv](stations.csv) | 18 stations | Start and end of the processed archive and deep probe channel names. |
| [station_reports.csv](station_reports.csv) | 151 station dates | Associations within 10 km, report counts and IDs, operating status, inclusion flags and notes. A report may be associated with more than one station. |
| [distribution.csv](distribution.csv) | 35,491 station-date-source observations | Plotted pairs of antecedent saturation and rainfall, inventory period and report flag. |
| [daily_series.csv](daily_series.csv) | 3,000 report days | Fifteen calendar dates per report. The last eight dates form the seven-day lookback plus day 0. |
| [probes.csv](probes.csv) | Deep sensor channels | Station, channel, depth and maximum valid volumetric water content. |

## Column definitions

- `st` identifies the station. `id` is the report identifier. `date` is the report date in the inventory and the daily station date in distribution tables. `t` is the observed date in the time series, and `day` is its signed offset from the report date. `km` gives the distance from the report to the selected station. `radar` indicates whether the MRMS estimate is taken at the station or the reported landslide.
- In the distribution file, `src` is p for gauge or m for MRMS. `rain` is the 24-hour precipitation total in mm, `sat` is the preceding 24-hour mean relative saturation in percent and `hit` marks a report. `period` uses durante for the inventory and después for later observations.
- In station_reports, `n` counts reports and `ids` lists them. `p`, `m` and `both` flag plotted dates by source. `sat`, `pg` and `mg` flag valid saturation, gauge and MRMS coverage. `status` and `obs` preserve operating notes in Spanish.
- In daily_series, `p` and `m` are gauge and MRMS precipitation totals in mm, `s` is midnight relative saturation in percent, `ch` is the channel and `depth` is its depth in cm. For each active deep channel, relative saturation equals 100 times volumetric water content divided by the maximum valid observation for the same channel.
- Daily rainfall requires 288 five-minute gauge readings or 24 hourly radar estimates. The 24-hour saturation mean requires at least 260 five-minute readings. Sensor gaps are retained. The case plots preserve the reference station assigned by the original analysis.
