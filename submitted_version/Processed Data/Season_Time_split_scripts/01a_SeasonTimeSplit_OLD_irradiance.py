"""OLD method (notebook 01, Step 12): season x day/night split with the per-hour irradiance rule.

Rule: an hour is "day" when its own plane-of-array irradiance is above the threshold,
      day   = solar_G_i__POA > 1.0 W/m2
      night = otherwise
The day/night boundary therefore moves from day to day. This script only re-creates the files
that already exist on GitHub (Processed Data/Season_Time_split/); it is kept so the three
methods have one script each and are never mixed.

Input : the four seasonal files Data_Wind_Solar_Load_Capacity_Adjusted_MW_<season>.csv
Output: Data_Wind_Solar_Load_Capacity_Adjusted_MW_<season>_<day|night>.csv   (8 files, no suffix)
        split_numeric_season_time_stats.csv                                   (min/mean/max per split and column)
        day_window_limits_irradiance.csv                                       (first/last day clock hour per season)

Usage : python Code/01a_SeasonTimeSplit_OLD_irradiance.py <season files dir> <out dir> [threshold=1.0]
"""
import os
import sys

import numpy as np
import pandas as pd

METHOD = "irradiance"          # name of this split method
SUFFIX = ""                    # the original GitHub files carry no suffix
SEASONS = ["winter", "fall", "summer", "spring"]
FILE_ORDER = ["spring", "summer", "fall", "winter"]
IN_PATTERN = "Data_Wind_Solar_Load_Capacity_Adjusted_MW_{season}.csv"
OUT_PATTERN = "Data_Wind_Solar_Load_Capacity_Adjusted_MW_{season}_{dn}" + SUFFIX + ".csv"


def month_to_season(month):
    """Northern-hemisphere meteorological seasons (as in notebook 01)."""
    return {12: "winter", 1: "winter", 2: "winter", 3: "spring", 4: "spring", 5: "spring",
            6: "summer", 7: "summer", 8: "summer", 9: "fall", 10: "fall", 11: "fall"}[int(month)]


def load_year(data_dir):
    parts = [pd.read_csv(os.path.join(data_dir, IN_PATTERN.format(season=s)),
                         parse_dates=["DateTime"], index_col="DateTime") for s in FILE_ORDER]
    full = pd.concat(parts).sort_index()
    assert len(full) == 8760 and full.index.is_unique, f"expected 8760 unique hours, got {len(full)}"
    return full


def split_irradiance(df, g_col="solar_G_i__POA", irrad_threshold=1.0):
    """Return dict {'<season>_<day|night>': DataFrame} under the per-hour irradiance rule."""
    x = df.copy()
    season = x.index.month.map(month_to_season)
    is_day = pd.to_numeric(x[g_col], errors="coerce") > irrad_threshold
    splits = {}
    for seas in SEASONS:
        for dn, mask in (("day", is_day), ("night", ~is_day)):
            splits[f"{seas}_{dn}"] = x.loc[(season == seas) & mask.values]
    return splits


def numeric_stats(splits):
    rows = []
    for key, df in splits.items():
        for col in df.select_dtypes("number").columns:
            v = df[col]
            rows.append({"split": key, "column": col, "min": v.min(), "mean": v.mean(), "max": v.max()})
    return pd.DataFrame(rows)


def window_limits(splits):
    rows = []
    for seas in SEASONS:
        h = splits[f"{seas}_day"].index.hour
        rows.append({"season": seas, "method": METHOD, "day_start": int(h.min()), "day_end": int(h.max()),
                     "fixed_window": False, "day_hours": len(splits[f"{seas}_day"]),
                     "night_hours": len(splits[f"{seas}_night"])})
    return pd.DataFrame(rows)


def main(data_dir, out_dir, irrad_threshold=1.0):
    os.makedirs(out_dir, exist_ok=True)
    full = load_year(data_dir)
    splits = split_irradiance(full, irrad_threshold=irrad_threshold)
    for key, df in splits.items():
        seas, dn = key.rsplit("_", 1)
        df.to_csv(os.path.join(out_dir, OUT_PATTERN.format(season=seas, dn=dn)), index=True)
    numeric_stats(splits).to_csv(os.path.join(out_dir, "split_numeric_season_time_stats" + SUFFIX + ".csv"), index=False)
    lim = window_limits(splits)
    lim.to_csv(os.path.join(out_dir, f"day_window_limits_{METHOD}.csv"), index=False)
    print(f"method = {METHOD}: day = solar_G_i__POA > {irrad_threshold} W/m2 (hour by hour)")
    print(lim.to_string(index=False))
    print(f"files written to {out_dir}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    main(sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 1.0)
