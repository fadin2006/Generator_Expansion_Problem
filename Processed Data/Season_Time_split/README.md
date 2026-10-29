# Season-Time Split Dataset

This folder contains the processed annual wind, solar, load, and solar-capacity-adjusted time-series dataset split into **8 season-time groups**:

- `winter_day`
- `winter_night`
- `fall_day`
- `fall_night`
- `summer_day`
- `summer_night`
- `spring_day`
- `spring_night`

The dataset is prepared for data mining, forecasting, AI modelling, mathematical optimization, and intelligent decision-support analysis.

---

## Folder Contents

| File | Description |
|---|---|
| `Data_Wind_Solar_Load_Capacity_Adjusted_MW_winter_day.csv` | Winter daytime subset |
| `Data_Wind_Solar_Load_Capacity_Adjusted_MW_winter_night.csv` | Winter nighttime subset |
| `Data_Wind_Solar_Load_Capacity_Adjusted_MW_fall_day.csv` | Fall daytime subset |
| `Data_Wind_Solar_Load_Capacity_Adjusted_MW_fall_night.csv` | Fall nighttime subset |
| `Data_Wind_Solar_Load_Capacity_Adjusted_MW_summer_day.csv` | Summer daytime subset |
| `Data_Wind_Solar_Load_Capacity_Adjusted_MW_summer_night.csv` | Summer nighttime subset |
| `Data_Wind_Solar_Load_Capacity_Adjusted_MW_spring_day.csv` | Spring daytime subset |
| `Data_Wind_Solar_Load_Capacity_Adjusted_MW_spring_night.csv` | Spring nighttime subset |
| `split_numeric_season_time_stats.csv` | Min, mean, and max statistics for each variable in each split |

---

## Split Definition

The dataset uses Northern Hemisphere meteorological seasons.

| Season | Months |
|---|---|
| Winter | December, January, February |
| Spring | March, April, May |
| Summer | June, July, August |
| Fall | September, October, November |

The day/night split is based on solar irradiance:

```text
day   = solar_G_i__POA > 1.0
night = solar_G_i__POA <= 1.0

---

## Note (2026-10-29): this is the ORIGINAL day/night rule

The files in this folder use the hour-by-hour irradiance rule above (`day = solar_G_i__POA > 1.0`),
so the day/night boundary moves from day to day. Two alternative rules with a fixed clock-hour
window per season are provided in sibling folders and carry a suffix in the file names, so the
three sets are never mixed:

| Folder | File suffix | Day/night rule | Day hours (spring/summer/fall/winter) |
|---|---|---|---|
| `Season_Time_split/` (this folder) | none | hour-by-hour `solar_G_i__POA > 1` | 1162 / 1253 / 989 / 845 |
| `Season_Time_split_12h/` | `_12h` | fixed 12-hour window 04:00-15:59 UTC, placed on the solar energy peak | 1104 / 1104 / 1092 / 1080 |
| `Season_Time_split_solarwindow/` | `_solarwindow` | one window per season: clock hours with solar active on >= 50% of days | 1196 / 1288 / 910 / 810 |

Scripts: `01a_SeasonTimeSplit_OLD_irradiance.py`, `01b_SeasonTimeSplit_12h.py`, `01c_SeasonTimeSplit_solar_window.py`
(one per rule) and `01d_SeasonTimeSplit_compare.py`; comparison tables in `Season_Time_split_comparison/`.
