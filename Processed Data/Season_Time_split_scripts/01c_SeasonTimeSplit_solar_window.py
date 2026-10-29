"""NEW method "solarwindow": season x day/night split with one solar-derived clock-hour window per season.

Rule: 1. for each season, a clock hour counts as "solar active" on a given day when
         solar_G_i__POA > 1.0 W/m2; the share of the season's days on which the hour is active
         is computed for all 24 clock hours;
      2. the clock hours whose share is at least DAY_SHARE (default 0.5, majority of days)
         give the day window [first such hour, last such hour];
      3. the window is applied to every calendar day of the season and to solar, wind and load
         alike. The window length follows the solar pattern of the season (longer in summer,
         shorter in winter), so the group sizes differ from half the season hours.

      With the 2018 Ankara data (UTC): spring 04-16 (13 h), summer 03-16 (14 h),
      fall 05-14 (10 h), winter 06-14 (9 h).

Input : the four seasonal files Data_Wind_Solar_Load_Capacity_Adjusted_MW_<season>.csv
Output: Data_Wind_Solar_Load_Capacity_Adjusted_MW_<season>_<day|night>_solarwindow.csv   (8 files)
        split_numeric_season_time_stats_solarwindow.csv
        day_window_limits_solarwindow.csv   (window per season + active share of every clock hour)

Usage : python Code/01c_SeasonTimeSplit_solar_window.py <season files dir> <out dir> [day_share=0.5]
"""
import os
import sys

import numpy as np
import pandas as pd

METHOD = "solarwindow"
SUFFIX = "_solarwindow"
DAY_SHARE = 0.5
IRRAD_THRESHOLD = 1.0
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


def solar_window(df, g_col="solar_G_i__POA", irrad_threshold=IRRAD_THRESHOLD, day_share=DAY_SHARE):
    """Per season: window of clock hours in which solar is active on >= day_share of the days."""
    season = df.index.month.map(month_to_season)
    active = pd.to_numeric(df[g_col], errors="coerce") > irrad_threshold
    rows = []
    for seas in SEASONS:
        m = season == seas
        share = active[m].groupby(df.index[m].hour).mean().reindex(range(24), fill_value=0.0)
        day_hours = [h for h in range(24) if share[h] >= day_share]
        if not day_hours:
            raise ValueError(f"{seas}: no clock hour reaches day_share={day_share}")
        start, end = min(day_hours), max(day_hours)
        if end - start + 1 != len(day_hours):
            print(f"  warning: {seas}: active hours not contiguous {day_hours}; window {start}-{end} used")
        rows.append({"season": seas, "method": METHOD, "day_start": start, "day_end": end,
                     "fixed_window": True, "window_hours": end - start + 1, "day_share_rule": day_share,
                     **{f"active_share_h{h:02d}": round(float(share[h]), 3) for h in range(24)}})
    return pd.DataFrame(rows)


def split_solar_window(df, limits):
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


def main(data_dir, out_dir, day_share=DAY_SHARE):
    os.makedirs(out_dir, exist_ok=True)
    full = load_year(data_dir)
    limits = solar_window(full, day_share=day_share)
    splits = split_solar_window(full, limits)
    for key, df in splits.items():
        seas, dn = key.rsplit("_", 1)
        df.to_csv(os.path.join(out_dir, OUT_PATTERN.format(season=seas, dn=dn)), index=True)
        limits.loc[limits.season == seas, f"{dn}_hours"] = len(df)
    numeric_stats(splits).to_csv(os.path.join(out_dir, "split_numeric_season_time_stats" + SUFFIX + ".csv"), index=False)
    limits.to_csv(os.path.join(out_dir, f"day_window_limits_{METHOD}.csv"), index=False)
    print(f"method = {METHOD}: day window = clock hours with solar active on >= {day_share:.0%} of days")
    print(limits[["season", "day_start", "day_end", "window_hours", "day_hours", "night_hours"]].to_string(index=False))
    print(f"files written to {out_dir}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    main(sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else DAY_SHARE)
