# Season x day/night split: the three rules compared

Made 2026-10-29 with `01d_SeasonTimeSplit_compare.py` from the outputs of `01a` (original rule), `01b` (12h) and `01c` (solarwindow).
Input of all three: the four seasonal files `Data_Wind_Solar_Load_Capacity_Adjusted_MW_<season>.csv` (8,760 h, 2018, UTC).
Seasons, group names and columns are identical; only the day/night rule differs. Nothing downstream (copula fits, 25 samples,
3 representatives, 6,561 paths, reduction, optimization) has been rerun with the new splits.

| Method | File suffix | Rule | Window (UTC) |
|---|---|---|---|
| irradiance (ORIGINAL) | none | hour is day when its own `solar_G_i__POA` > 1 W/m2 | moves day by day |
| 12h | `_12h` | 12 consecutive clock hours with the most POA energy, same on every day | 04-15 in all seasons |
| solarwindow | `_solarwindow` | clock hours in which solar is active on >= 50% of the season's days | spring 04-16, summer 03-16, fall 05-14, winter 06-14 |

## Hours per group (`split_methods_hours.csv`, `split_methods_hours_moved.csv`)

| Season | irradiance day/night | 12h day/night | solarwindow day/night | hours changing side, 12h | hours changing side, solarwindow |
|---|---|---|---|---|---|
| spring | 1162 / 1046 | 1104 / 1104 | 1196 / 1012 | 102 (4.6%) | 98 (4.4%) |
| summer | 1253 / 955 | 1104 / 1104 | 1288 / 920 | 167 (7.6%) | 35 (1.6%) |
| fall | 989 / 1195 | 1092 / 1092 | 910 / 1274 | 105 (4.8%) | 83 (3.8%) |
| winter | 845 / 1315 | 1080 / 1080 | 810 / 1350 | 235 (10.9%) | 53 (2.5%) |

Only the 12h rule reproduces the stage hours h_t = 1104/1104/1092/1080 used in the optimization notebooks.

## Group statistics (`split_methods_stats.csv`, solar = 150 MW design)

| Group | solar mean MW (irr / 12h / sw) | zero-solar hours in group (irr / 12h / sw) | wind mean MW (irr / 12h / sw) | load mean MW (irr / 12h / sw) |
|---|---|---|---|---|
| spring_day | 101.4 / 104.4 / 97.8 | 0% / 2.0% / 5.5% | 52.7 / 53.9 / 54.7 | 22116 / 22207 / 22296 |
| spring_night | 0 / 2.3 / 0.8 | 100% / 92.8% / 96.8% | 68.1 / 66.1 / 66.3 | 22519 / 22406 / 22319 |
| summer_day | 95.8 / 104.0 / 93.2 | 0% / 0.8% / 2.7% | 50.4 / 49.6 / 51.4 | 26528 / 26298 / 26385 |
| summer_night | 0 / 4.8 / 0 | 100% / 85.7% / 100% | 65.7 / 64.4 / 64.9 | 28612 / 28561 / 28891 |
| fall_day | 117.2 / 106.1 / 122.6 | 0% / 9.5% / 0.2% | 68.9 / 70.4 / 68.7 | 22637 / 22468 / 22658 |
| fall_night | 0 / 0.1 / 3.4 | 100% / 99.9% / 93.6% | 81.7 / 81.4 / 81.0 | 23099 / 23312 / 23056 |
| winter_day | 125.6 / 98.3 / 127.4 | 0% / 21.8% / 1.1% | 63.3 / 64.3 / 63.1 | 25759 / 25287 / 26003 |
| winter_night | 0 / 0 / 2.2 | 100% / 100% / 96.7% | 71.1 / 71.8 / 71.0 | 25273 / 25639 / 25140 |

- Wind and load barely react to the rule (means move by at most about 1%).
- Solar loses its clean separation under any fixed window. The 12h rule puts many zero-solar dawn/dusk hours into winter and fall day groups (21.8% and 9.5%), and positive solar into summer and spring night groups. The solarwindow rule keeps these leaks small (0.2-5.5% in day groups, 0-6.4% in night groups).
- Under a fixed window the day-solar marginal needs a zero-inflated fit (now used only at night) and the night-solar marginal is no longer a point mass at zero.

## Distance bound of the normalized path vector (`split_methods_distance_bound.csv`, `split_methods_norm_ranges.csv`)

Notebook 04 min-max normalizes each variable with one min and max over all paths and all 8 splits, then uses the Euclidean distance between 24-vectors. Each component lies in [0,1], so sqrt(24) = 4.899 is the formal bound, but no path pair can reach it: the components of one split only cover part of [0,1]. From the hourly data (within-split range of each variable after the global min-max), the attainable bound is

| Method | bound from hourly ranges | columns with zero range |
|---|---|---|
| irradiance (original) | 4.01 | 4 (the night-solar columns) |
| 12h | 4.27 | 1 (winter-night solar) |
| solarwindow | 4.22 | 1 (summer-night solar) |

For the original split the bound computed from the actual 3 representatives per split (Desktop `sample_vectors_split_grouped_wide_*_norm.csv`) is 3.31 (110 MW) and 3.29 (150 MW), and the largest distance in the stored distance matrices is 3.18 / 3.17 (mean 2.12). The representative-based values for the 12h and solarwindow splits exist only after notebooks 02-04 are rerun on the new files.
