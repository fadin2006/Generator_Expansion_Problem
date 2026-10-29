# Season-Time Split, method "solarwindow" (one solar-derived window per season)

Added 2026-10-29. Same master dataset and the same 8 season x day/night groups as
`../Season_Time_split/`, but with a different day/night rule. File names carry the suffix
`_solarwindow` so that this set is never mixed with the original split.

## Day/night rule

1. For each season and each clock hour, count the share of the season's days on which solar is
   active at that hour (`solar_G_i__POA > 1.0 W/m2`).
2. The clock hours with a share of at least 50% (majority of days) define the day window
   [first such hour, last such hour].
3. The window is applied to every calendar day of the season and to solar, wind and load alike.

The window length follows the solar pattern of the season: long in summer, short in winter.

| File | Season | Hours | Clock hours (UTC) |
|---|---|---|---|
| `Data_Wind_Solar_Load_Capacity_Adjusted_MW_winter_day_solarwindow.csv` | Dec-Feb | 810 | 06-14 (9 h) |
| `Data_Wind_Solar_Load_Capacity_Adjusted_MW_winter_night_solarwindow.csv` | Dec-Feb | 1,350 | 15-05 |
| `Data_Wind_Solar_Load_Capacity_Adjusted_MW_fall_day_solarwindow.csv` | Sep-Nov | 910 | 05-14 (10 h) |
| `Data_Wind_Solar_Load_Capacity_Adjusted_MW_fall_night_solarwindow.csv` | Sep-Nov | 1,274 | 15-04 |
| `Data_Wind_Solar_Load_Capacity_Adjusted_MW_summer_day_solarwindow.csv` | Jun-Aug | 1,288 | 03-16 (14 h) |
| `Data_Wind_Solar_Load_Capacity_Adjusted_MW_summer_night_solarwindow.csv` | Jun-Aug | 920 | 17-02 |
| `Data_Wind_Solar_Load_Capacity_Adjusted_MW_spring_day_solarwindow.csv` | Mar-May | 1,196 | 04-16 (13 h) |
| `Data_Wind_Solar_Load_Capacity_Adjusted_MW_spring_night_solarwindow.csv` | Mar-May | 1,012 | 17-03 |
| `split_numeric_season_time_stats_solarwindow.csv` | all | | min / mean / max per split and column |
| `day_window_limits_solarwindow.csv` | all | | window per season and the active share of every clock hour |

Columns are identical to the master dataset: `DateTime, load_PJME_MW, solar_G_i__POA, solar_T2m,
wind_Energy_scaled_MW, eta_eff, P_150MW_adj_MW, P_110MW_adj_MW`.

## Differences from the original split

Between 1.6% (summer) and 4.4% (spring) of a season's hours change side compared with the
hour-by-hour rule. Day groups contain 0.2-5.5% zero-solar hours and night groups 3-6% positive
solar hours; wind and load means move by at most about 1%. See `../Season_Time_split_comparison/`.

Script: `01c_SeasonTimeSplit_solar_window.py`
(`python 01c_SeasonTimeSplit_solar_window.py <Season_split dir> <out dir> [day_share]`).
