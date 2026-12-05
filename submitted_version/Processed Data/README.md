# Generation Expansion Optimization — Data Preparation

Renewable energy scenario data for stochastic generation expansion planning.  
**Location:** Ankara, Turkey (39.93°N, 32.86°E)  
**Period:** 1 year (8,760 hourly observations)  
**Framework:** Gaussian Copula → Scenario Reduction → Optimization

---

## Quick Start

```python
import pandas as pd

# Load a seasonal group
df = pd.read_csv("Data_Wind_Solar_Load_Capacity_Adjusted_MW.csv", parse_dates=["DateTime"], index_col="DateTime")

# See what's inside
print(df.columns.tolist())
print(df.shape)
print(df.head())
```

---

## Repository Structure

```
Processed Data/
├── Season_split/
│   ├── Data_Wind_Solar_Load_Capacity_Adjusted_MW_winter.csv
│   ├── Data_Wind_Solar_Load_Capacity_Adjusted_MW_spring.csv
│   ├── Data_Wind_Solar_Load_Capacity_Adjusted_MW_summer.csv
│   ├── Data_Wind_Solar_Load_Capacity_Adjusted_MW_fall.csv
│   ├── season_summary.csv
│   ├── season_numeric_stats.csv
│   └── full_data_with_season_labels.csv
│
├── Season_Time_split/
│   ├── Data_Wind_Solar_Load_Capacity_Adjusted_MW_winter_day.csv
│   ├── Data_Wind_Solar_Load_Capacity_Adjusted_MW_winter_night.csv
│   ├── Data_Wind_Solar_Load_Capacity_Adjusted_MW_spring_day.csv
│   ├── Data_Wind_Solar_Load_Capacity_Adjusted_MW_spring_night.csv
│   ├── Data_Wind_Solar_Load_Capacity_Adjusted_MW_summer_day.csv
│   ├── Data_Wind_Solar_Load_Capacity_Adjusted_MW_summer_night.csv
│   ├── Data_Wind_Solar_Load_Capacity_Adjusted_MW_fall_day.csv
│   ├── Data_Wind_Solar_Load_Capacity_Adjusted_MW_fall_night.csv
│   └── split_numeric_season_time_stats.csv
│       (day/night rule: hour-by-hour irradiance > 1 W/m2; the ORIGINAL split)
│
├── Season_Time_split_12h/                (NEW 2026-10-29: fixed 12-hour day window 04:00-15:59 UTC)
│   ├── Data_Wind_Solar_Load_Capacity_Adjusted_MW_<season>_<day|night>_12h.csv   (8 files)
│   ├── split_numeric_season_time_stats_12h.csv
│   └── day_window_limits_12h.csv
│
├── Season_Time_split_solarwindow/        (NEW 2026-10-29: one solar-derived window per season)
│   ├── Data_Wind_Solar_Load_Capacity_Adjusted_MW_<season>_<day|night>_solarwindow.csv   (8 files)
│   ├── split_numeric_season_time_stats_solarwindow.csv
│   └── day_window_limits_solarwindow.csv
│
├── Season_Time_split_comparison/         (hours, statistics and distance bound of the three rules)
│
├── Seasonal_Energy_Profile_by_Group.csv
├── Seasonal_Temperature_Statistics.csv
├── renewable_energy_design_statistics.csv
└── README.md
```

---

## File Descriptions

### 1. Seasonal Group Files (4 files)

The master dataset is split into **4 groups** by meteorological season.  
Each row represents **one hourly observation**, so the number of rows is equal to the number of hours.

| File | Season | Months | Time coverage | Rows / Hours |
|------|--------|--------|---------------|-------------:|
| `Data_Wind_Solar_Load_Capacity_Adjusted_MW_winter.csv` | Winter | Dec–Feb | 00:00–23:00 | 2,160 |
| `Data_Wind_Solar_Load_Capacity_Adjusted_MW_fall.csv` | Fall | Sep–Nov | 00:00–23:00 | 2,184 |
| `Data_Wind_Solar_Load_Capacity_Adjusted_MW_summer.csv` | Summer | Jun–Aug | 00:00–23:00 | 2,208 |
| `Data_Wind_Solar_Load_Capacity_Adjusted_MW_spring.csv` | Spring | Mar–May | 00:00–23:00 | 2,208 |
| **Total** | Full year | Jan–Dec | Hourly | **8,760** |

The total seasonal row count is:

text
2,160 + 2,184 + 2,208 + 2,208 = 8,760 hours


### 2. 'Seasonal and Time Based Group Files (8 files)'

The master dataset split into **8 groups** by season × day/night:
| Index | File | Season | Number of Data | Datetime Min | Datetime Max |
|-------|------|--------|----------------|--------------|-------------:|
| 0 | `Data_Wind_Solar_Load_Capacity_Adjusted_MW_winter_day` | Dec–Feb | 845 | 2018-01-01 06:00:00 | 2018-12-31 14:00:00 |
| 1 | `Data_Wind_Solar_Load_Capacity_Adjusted_MW_winter_night` | Dec–Feb | 1,315 | 2018-01-01 00:00:00 | 2018-12-31 23:00:00 |
| 2 | `Data_Wind_Solar_Load_Capacity_Adjusted_MW_fall_day` | Mar–May | 989 | 2018-09-01 04:00:00 | 2018-11-30 14:00:00 |
| 3 | `Data_Wind_Solar_Load_Capacity_Adjusted_MW_fall_night` | Mar–May | 1,195 | 2018-09-01 00:00:00 | 2018-11-30 23:00:00 |
| 4 | `Data_Wind_Solar_Load_Capacity_Adjusted_MW_summer_day` | Jun–Aug | 1,253 | 2018-06-01 03:00:00 | 2018-08-31 16:00:00 |
| 5 | `Data_Wind_Solar_Load_Capacity_Adjusted_MW_summer_night` | Jun–Aug | Dec–Feb || 955 | 2018-06-01 00:00:00 | 2018-08-31 23:00:00 |
| 6 | `Data_Wind_Solar_Load_Capacity_Adjusted_MW_spring_day` | Sep–Nov | 1,162 | 2018-03-01 05:00:00 | 2018-05-31 16:00:00 |
| 7 | `Data_Wind_Solar_Load_Capacity_Adjusted_MW_spring_night` | Sep–Nov | 1,046 | 2018-03-01 00:00:00 | 2018-05-31 23:00:00 |


**All 8 files have the same columns** as the master dataset. These are the inputs for Part 2 (Gaussian Copula fitting).

**Why split?** Solar, wind, and demand behave very differently across seasons. Fitting one copula to the whole year would blur these differences. Separate fits per group capture the real seasonal patterns.

---

### 3. `Seasonal_Energy_Profile_by_Group.csv`

This file provides one row per seasonal or season-time group, summarizing temperature, solar irradiance, solar PV efficiency, adjusted solar generation, wind generation, and load demand.

| Column | Description |
|--------|-------------|
| `Ta_avg_C` | Average ambient temperature in degrees Celsius (°C) for the group |
| `G_avg_Wm2` | Average plane-of-array solar irradiance in watts per square meter (W/m²) |
| `G_max_Wm2` | Maximum plane-of-array solar irradiance in watts per square meter (W/m²) |
| `solar_eta_pct` | Average effective solar PV efficiency in percent (%) |
| `P_adj_avg_150MW` | Average adjusted solar power output for the 150 MW solar plant case (MW) |
| `P_adj_max_150MW` | Maximum adjusted solar power output for the 150 MW solar plant case (MW) |
| `CF_adj_150MW` | Capacity factor of the adjusted 150 MW solar plant output |
| `P_adj_avg_110MW` | Average adjusted solar power output for the 110 MW solar plant case (MW) |
| `P_adj_max_110MW` | Maximum adjusted solar power output for the 110 MW solar plant case (MW) |
| `CF_adj_110MW` | Capacity factor of the adjusted 110 MW solar plant output |
| `wind_mean_MW` | Average scaled wind power output in MW |
| `wind_max_MW` | Maximum scaled wind power output in MW |
| `wind_CF` | Wind capacity factor based on the scaled wind output |
| `load_mean_MW` | Average electrical load demand in MW |
| `load_max_MW` | Maximum electrical load demand in MW |

---
The solar capacity factors are calculated from the adjusted solar output relative to the corresponding plant size. The wind capacity factor is calculated from the scaled wind output relative to the wind design capacity. The load columns summarize demand behavior within each seasonal or season-time group.

### 4. `Seasonal_Temperature_Statistics.csv`

Temperature summary per group:

| Column | Description |
|--------|-------------|
| `Avg_T2m` | Mean temperature (°C) |
| `Max_T2m` | Maximum temperature (°C) |
| `Min_T2m` | Minimum temperature (°C) |
| `Std_T2m` | Standard deviation (°C) |

---

### 5. `renewable_energy_design_statistics.csv`

Design-level statistics for the three renewable output columns:

| Column | Description |
|--------|-------------|
| `count` | Number of hours (8,760) |
| `min` | Minimum value (MW) |
| `min_nonzero` | Smallest positive value (MW) |
| `mean` | Average output (MW) |
| `median` | Median output (MW) |
| `max` | Maximum value (MW) |
| `std` | Standard deviation (MW) |
---

## Plant Design Parameters

### Wind Farm (200 MW nameplate)

| Parameter | Value |
|-----------|-------|
| Design | 48 × Vestas V150-4.2 MW |
| Nameplate capacity | 200 MW |
| Loss factor | 10.5% |
| Effective maximum | 179 MW |
| Scaling method | Max-based (max output → 179 MW) |

### Solar PV (two designs)

| Parameter | 150 MW (candidate) | 110 MW (existing) |
|-----------|--------------------|--------------------|
| Nameplate | 150 MW | 110 MW |
| Module efficiency (η₀) | 22% | 22% |
| Inverter efficiency | 85% | 85% |
| PV area | 1,393,500 m² | 1,021,900 m² |
| Area rule | 9.29 m²/kW | 9.29 m²/kW |

### Solar Efficiency Model

From the paper (Eq. 4–5):

```
η_eff = η₀ × [1 − 0.0042 × (G/18 + Tₐ − 20)] × η_inv
P_solar = A × η_eff × G × 10⁻⁶   [MW]
```

Where:
- `G` = POA irradiance (W/m²)
- `Tₐ` = ambient temperature (°C)
- `A` = PV area (m²)

---

## How the Data Was Prepared

### Step-by-step pipeline (Part 1)

```
Raw CSVs (Wind, Solar, Load)
  │
  ├─ Step 1–4:  Load, parse timestamps, merge into one DataFrame
  ├─ Step 5:    Clean negatives and NaNs
  ├─ Step 6:    Scale wind → max = 179 MW (loss-adjusted)
  ├─ Step 7:    Solar PV model → P_150MW_adj_MW, P_110MW_adj_MW
  ├─ Step 8:    Scale load → × 0.08
  ├─ Step 9:    Validate: no value exceeds nameplate
  ├─ Step 10:   Calculate general efficiency + statistics
  ├─ Step 11:   Add season (0–3) and day_night (0/1) labels
  ├─ Step 12:   Split into 8 seasonal groups
  ├─ Step 13:   Per-group efficiency calculations
  └─ Step 14:   Save all files
```

### What happens next (Part 2)

```
8 seasonal group CSVs
  │
  ├─ Step 15–16: Wind zero smoothing for copula fitting
  ├─ Step 17–18: Fit marginal distributions (Johnson, Gamma, Weibull, etc.)
  ├─ Step 19:    Estimate Gaussian copula correlation Σ per group
  ├─ Step 20:    Generate 25 correlated scenarios per group
  ├─ Step 21:    Validate (nameplate + correlation preservation)
  └─ Step 24:    Reduce to 3 representative scenarios per group
```

---

## Key Constraints

These constraints are enforced throughout the pipeline:

| Constraint | Rule |
|------------|------|
| Wind cannot exceed 179 MW | Loss-adjusted nameplate (10.5% losses) |
| Solar 150 MW cannot exceed its seasonal max | Per-group clipping from data |
| Solar 110 MW cannot exceed its seasonal max | Per-group clipping from data |
| Nighttime solar = 0 | When POA irradiance ≤ 1.0 W/m² |
| No negative values | All power columns clipped to ≥ 0 |

---

## How to Use These Files

### For optimization / unit commitment

```python
# Load one seasonal group
df = pd.read_csv("solar_Wind_Load_summer_day_1_year.csv",
                 parse_dates=["DateTime"], index_col="DateTime")

# Extract the three variables for your model
solar_150 = df["P_150MW_adj_MW"]   # MW
wind      = df["wind_Energy_scaled_MW"]  # MW
demand    = df["load_PJME_MW"]     # MW
```

### For Gaussian copula (Part 2)

```python
# These files are the direct input to Part 2
# Part 2 fits marginals + copula + generates scenarios
# See: DataPreparation_Part2_Copula.ipynb
```

### For custom analysis

```python
# Load the full year
df_full = pd.read_csv("Solar_Wind_Load_Scaled_Combined.csv",
                      parse_dates=["DateTime"], index_col="DateTime")

# Filter by season
summer = df_full[df_full["season"] == 2]

# Plot duration curve
solar_sorted = df_full["P_150MW_adj_MW"].sort_values(ascending=False).values
plt.plot(range(len(solar_sorted)), solar_sorted)
plt.xlabel("Hours"); plt.ylabel("Solar output (MW)")
```

---

## Data Sources

| Variable | Source | Resolution |
|----------|--------|-----------|
| Solar irradiance (POA) | PVGIS 5.2 (SARAH database) | Hourly |
| Ambient temperature | PVGIS 5.2 | Hourly |
| Wind energy | SCADA turbine dataset | Hourly |
| Electrical load | PJM Interconnection (PJME) | Hourly |

---

## References

1. Sklar, A. (1959). *Fonctions de répartition à n dimensions et leurs marges.*
2. Dupačová, J. et al. (2003). *Scenario reduction in stochastic programming.* Mathematical Programming.
3. Papaefthymiou, G. & Kurowicka, D. (2009). *Using copulas for modeling stochastic dependence in power system uncertainty analysis.* IEEE Trans. Power Systems.
4. Heitsch, H. & Römisch, W. (2003). *Scenario reduction algorithms in stochastic programming.*

---

## License

This dataset is for academic research purposes.
