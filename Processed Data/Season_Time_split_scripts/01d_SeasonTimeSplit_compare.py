"""Compare the three season x day/night split methods (read-only; it does not create splits).

  irradiance  : OLD, per-hour rule  solar_G_i__POA > 1 W/m2           files ..._<season>_<dn>.csv
  12h         : fixed 12-hour window placed on the solar energy peak   files ..._<season>_<dn>_12h.csv
  solarwindow : one solar-derived window per season (majority rule)   files ..._<season>_<dn>_solarwindow.csv

Reads the three output folders written by 01a/01b/01c and writes:
  split_methods_hours.csv        hours per group and window per method
  split_methods_stats.csv        mean/std/min/max/zero share of solar, wind, load and the pairwise
                                 correlations per group and method
  split_methods_hours_moved.csv  hours that change side relative to the OLD method
  split_methods_distance_bound.csv  per-method range of the group-wise min-max normalized 24-vector
                                 built from the hourly data, and the resulting Euclidean bound
Usage: python Code/01d_SeasonTimeSplit_compare.py <dir irradiance> <dir 12h> <dir solarwindow> <out dir>
"""
import os
import sys

import numpy as np
import pandas as pd

METHODS = [("irradiance", ""), ("12h", "_12h"), ("solarwindow", "_solarwindow")]
SEASONS = ["spring", "summer", "fall", "winter"]
VARS = {"solar": "P_150MW_adj_MW", "wind": "wind_Energy_scaled_MW", "demand": "load_PJME_MW"}
PATTERN = "Data_Wind_Solar_Load_Capacity_Adjusted_MW_{season}_{dn}{suffix}.csv"


def read_method(folder, suffix):
    out = {}
    for seas in SEASONS:
        for dn in ("day", "night"):
            out[f"{seas}_{dn}"] = pd.read_csv(os.path.join(folder, PATTERN.format(season=seas, dn=dn, suffix=suffix)),
                                              parse_dates=["DateTime"], index_col="DateTime")
    return out


def group_stats(df):
    r = {"hours": len(df)}
    h = df.index.hour
    r["clock_hours"] = f"{h.min():02d}-{h.max():02d}"
    for name, col in VARS.items():
        v = pd.to_numeric(df[col], errors="coerce")
        r.update({f"{name}_mean": v.mean(), f"{name}_std": v.std(), f"{name}_min": v.min(),
                  f"{name}_max": v.max(), f"{name}_zero_pct": 100.0 * (v <= 1e-9).mean()})
    c = df[list(VARS.values())].corr()
    r.update({"rho_solar_wind": c.iloc[0, 1], "rho_solar_demand": c.iloc[0, 2], "rho_wind_demand": c.iloc[1, 2]})
    return r


def distance_bound(splits):
    """
    Group-wise min-max normalization as in notebook 04: one min and max per variable over the
    whole year, applied to the 8 split columns of that variable. The 24-vector of a path takes
    one value per (split, variable); its attainable range per column is the within-split range of
    the hourly data. The Euclidean bound is sqrt(sum of squared column ranges); sqrt(24) is the
    bound when every column spans [0, 1].
    """
    full = pd.concat(splits.values())
    rows, sq = [], 0.0
    for name, col in VARS.items():
        gmin, gmax = full[col].min(), full[col].max()
        for key, df in splits.items():
            lo = (df[col].min() - gmin) / (gmax - gmin)
            hi = (df[col].max() - gmin) / (gmax - gmin)
            rows.append({"split": key, "variable": name, "norm_min": lo, "norm_max": hi, "norm_range": hi - lo})
            sq += (hi - lo) ** 2
    tab = pd.DataFrame(rows)
    return tab, float(np.sqrt(sq))


def main(dir_irr, dir_12h, dir_sw, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    data = {m: read_method(d, s) for (m, s), d in zip(METHODS, (dir_irr, dir_12h, dir_sw))}

    hours, stats, moved, bounds, ranges = [], [], [], [], []
    for m, _ in METHODS:
        for seas in SEASONS:
            d, n = data[m][f"{seas}_day"], data[m][f"{seas}_night"]
            hd = d.index.hour
            hours.append({"method": m, "season": seas, "day_hours": len(d), "night_hours": len(n),
                          "day_clock_hours": f"{hd.min():02d}-{hd.max():02d}",
                          "fixed_window": m != "irradiance"})
            for dn in ("day", "night"):
                stats.append({"method": m, "group": f"{seas}_{dn}", **group_stats(data[m][f"{seas}_{dn}"])})
            if m != "irradiance":
                p, q = set(data["irradiance"][f"{seas}_day"].index), set(d.index)
                moved.append({"method": m, "season": seas, "day_hours_old": len(p), "day_hours_new": len(q),
                              "night_to_day": len(q - p), "day_to_night": len(p - q),
                              "changed_pct": round(100 * len(p ^ q) / (len(d) + len(n)), 2)})
        tab, b = distance_bound(data[m])
        tab.insert(0, "method", m)
        ranges.append(tab)
        bounds.append({"method": m, "euclidean_bound_from_hourly_ranges": round(b, 3), "sqrt_24": round(np.sqrt(24), 3),
                       "columns_with_zero_range": int((tab["norm_range"] == 0).sum())})

    pd.DataFrame(hours).to_csv(os.path.join(out_dir, "split_methods_hours.csv"), index=False)
    pd.DataFrame(stats).round(4).to_csv(os.path.join(out_dir, "split_methods_stats.csv"), index=False)
    pd.DataFrame(moved).to_csv(os.path.join(out_dir, "split_methods_hours_moved.csv"), index=False)
    pd.concat(ranges).round(4).to_csv(os.path.join(out_dir, "split_methods_norm_ranges.csv"), index=False)
    pd.DataFrame(bounds).to_csv(os.path.join(out_dir, "split_methods_distance_bound.csv"), index=False)

    pd.set_option("display.width", 250)
    print("Hours per group:")
    print(pd.DataFrame(hours).to_string(index=False))
    print("\nHours moved relative to the OLD irradiance method:")
    print(pd.DataFrame(moved).to_string(index=False))
    print("\nGroup statistics:")
    show = ["method", "group", "hours", "solar_mean", "solar_zero_pct", "wind_mean", "demand_mean",
            "rho_solar_wind", "rho_solar_demand", "rho_wind_demand"]
    print(pd.DataFrame(stats)[show].round(3).to_string(index=False))
    print("\nEuclidean distance bound from the hourly within-split ranges (group-wise min-max):")
    print(pd.DataFrame(bounds).to_string(index=False))
    print(f"\nfiles written to {out_dir}")


if __name__ == "__main__":
    if len(sys.argv) < 5:
        print(__doc__)
        sys.exit(1)
    main(*sys.argv[1:5])
