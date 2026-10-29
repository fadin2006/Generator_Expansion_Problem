# Season-Time Split, method "12h" (fixed 12-hour day window)

Added 2026-10-29. Same master dataset and the same 8 season x day/night groups as
`../Season_Time_split/`, but with a different day/night rule. File names carry the suffix `_12h`
so that this set is never mixed with the original split.

## Day/night rule

For each season, the 12 consecutive clock hours that carry the most plane-of-array solar energy
form the day window. The window is the same on every calendar day of the season and is applied to
solar, wind and load alike. With the 2018 Ankara data (timestamps in UTC) the window is
**04:00-15:59 UTC in all four seasons** (about 07:00-18:59 local time); it holds 99.1-100% of the
season's POA energy.

Every day therefore has exactly 12 day hours and 12 night hours, so each group holds half of the
season's hours. These are the stage hours h_t used in the optimization notebooks.

| File | Season | Hours | Clock hours (UTC) |
|---|---|---|---|
| `Data_Wind_Solar_Load_Capacity_Adjusted_MW_winter_day_12h.csv` | Dec-Feb | 1,080 | 04-15 |
| `Data_Wind_Solar_Load_Capacity_Adjusted_MW_winter_night_12h.csv` | Dec-Feb | 1,080 | 16-03 |
| `Data_Wind_Solar_Load_Capacity_Adjusted_MW_fall_day_12h.csv` | Sep-Nov | 1,092 | 04-15 |
| `Data_Wind_Solar_Load_Capacity_Adjusted_MW_fall_night_12h.csv` | Sep-Nov | 1,092 | 16-03 |
| `Data_Wind_Solar_Load_Capacity_Adjusted_MW_summer_day_12h.csv` | Jun-Aug | 1,104 | 04-15 |
| `Data_Wind_Solar_Load_Capacity_Adjusted_MW_summer_night_12h.csv` | Jun-Aug | 1,104 | 16-03 |
| `Data_Wind_Solar_Load_Capacity_Adjusted_MW_spring_day_12h.csv` | Mar-May | 1,104 | 04-15 |
| `Data_Wind_Solar_Load_Capacity_Adjusted_MW_spring_night_12h.csv` | Mar-May | 1,104 | 16-03 |
| `split_numeric_season_time_stats_12h.csv` | all | | min / mean / max per split and column |
| `day_window_limits_12h.csv` | all | | window per season and POA share inside it |

Columns are identical to the master dataset: `DateTime, load_PJME_MW, solar_G_i__POA, solar_T2m,
wind_Energy_scaled_MW, eta_eff, P_150MW_adj_MW, P_110MW_adj_MW`.

## Differences from the original split

Because the window is fixed, some day hours have zero solar output (dawn and dusk in winter:
21.8% of winter-day hours, 9.5% of fall-day hours) and some night hours have positive solar
output (summer night 14.3%, spring night 7.2%). Wind and load means move by at most about 1%.
See `../Season_Time_split_comparison/`.

Script: `01b_SeasonTimeSplit_12h.py` (`python 01b_SeasonTimeSplit_12h.py <Season_split dir> <out dir>`;
`--window H` forces another start hour).
