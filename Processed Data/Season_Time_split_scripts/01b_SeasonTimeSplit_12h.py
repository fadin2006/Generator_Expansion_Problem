"""NEW method "12h": season x day/night split with a fixed 12-hour day window, placed by solar.

Rule: for each season the 12 consecutive clock hours that carry the most plane-of-array solar
      energy form the day window; the other 12 hours are night. The window is the same on every
      calendar day of the season and is applied to solar, wind and load alike.
      Each day therefore has exactly 12 day hours and 12 night hours, so the group sizes equal
      half of the season hours (spring/summer 1104, fall 1092, winter 1080), which are the stage
      hours h_t used by the optimization notebooks.

      With the 2018 Ankara data (UTC timestamps) the window is 04:00-15:59 UTC in all four seasons
      (about 07:00-18:59 local time). Use --window to force another start hour.

Input : the four seasonal files Data_Wind_Solar_Load_Capacity_Adjusted_MW_<season>.csv
Output: Data_Wind_Solar_Load_Capacity_Adjusted_MW_<season>_<day|night>_12h.csv   (8 files)
        split_numeric_season_time_stats_12h.csv
        day_window_limits_12h.csv

Usage : python Code/01b_SeasonTimeSplit_12h.py <season files dir> <out dir> [--window START]
        (START = first day hour, 0-12, applied to all seasons; default = derived from solar)
"""
import os
import sys

import numpy as np
import pandas as pd

METHOD = "12h"
SUFFIX = "_12h"
WINDOW_HOURS = 12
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


def best_12h_window(df, g_col="solar_G_i__POA"):
    """Per season: start hour of the 12 consecutive clock hours with the largest POA energy."""
    season = df.index.month.map(month_to_season)
    g = pd.to_numeric(df[g_col], errors="coerce").fillna(0.0)
    rows = []
    for seas in SEASONS:
        e = g[season == seas].groupby(df.index[season == seas].hour).sum().reindex(range(24), fill_value=0.0)
        total = e.sum()
        start = max(range(24 - WINDOW_HOURS + 1), key=lambda h: e.iloc[h:h + WINDOW_HOURS].sum())
        rows.append({"season": seas, "method": METHOD, "day_start": start, "day_end": start + WINDOW_HOURS - 1,
                     "fixed_window": True,
                     "poa_share_in_window": round(float(e.iloc[start:start + WINDOW_HOURS].sum() / total), 4)})
    return pd.DataFrame(rows)


def split_12h(df, limits):
    """Return dict {'<season>_<day|night>': DataFrame}; day = clock hour inside the season window."""
    x = df.copy()
    season = pd.Series(x.index.month.map(month_to_season), index=x.index)
    start = season.map(limits.set_index("season")["day_start"])
    end = season.map(limits.set_index("season")["day_end"])
    is_day = (x.index.hour >= start.values) & (x.index.hour <= end.values)
    splits = {}
    for seas in SEASONS:
        for dn, mask in (("day", is_day), ("night", ~is_day)):
            splits[f"{seas}_{dn}"] = x.loc[(season.values == seas) & mask]
    return splits


def numeric_stats(splits):
    rows = []
    for key, df in splits.items():
        for col in df.select_dtypes("number").columns:
            v = df[col]
            rows.append({"split": key, "column": col, "min": v.min(), "mean": v.mean(), "max": v.max()})
    return pd.DataFrame(rows)


def main(data_dir, out_dir, forced_start=None):
    os.makedirs(out_dir, exist_ok=True)
    full = load_year(data_dir)
    limits = best_12h_window(full)
    if forced_start is not None:
        limits["day_start"] = int(forced_start)
        limits["day_end"] = int(forced_start) + WINDOW_HOURS - 1
    splits = split_12h(full, limits)
    for key, df in splits.items():
        seas, dn = key.rsplit("_", 1)
        df.to_csv(os.path.join(out_dir, OUT_PATTERN.format(season=seas, dn=dn)), index=True)
        limits.loc[limits.season == seas, f"{dn}_hours"] = len(df)
    for seas in SEASONS:   # every day has 12 day hours -> half the season hours
        assert len(splits[f"{seas}_day"]) == len(splits[f"{seas}_night"]), seas
    numeric_stats(splits).to_csv(os.path.join(out_dir, "split_numeric_season_time_stats" + SUFFIX + ".csv"), index=False)
    limits.to_csv(os.path.join(out_dir, f"day_window_limits_{METHOD}.csv"), index=False)
    print(f"method = {METHOD}: fixed {WINDOW_HOURS}-hour day window per season, placed on the solar energy peak")
    print(limits.to_string(index=False))
    print(f"files written to {out_dir}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    forced = None
    if "--window" in sys.argv:
        forced = int(sys.argv[sys.argv.index("--window") + 1])
    main(sys.argv[1], sys.argv[2], forced)
