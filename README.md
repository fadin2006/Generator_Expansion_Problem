# Reliable Low-Carbon Power Supply for Cities: data and solved results (revised version, Round 1)

This repository holds the data and solved results of the manuscript

> M Fahrudin Muna, Asif Iqbal Malik and Mujahid N. Syed, "Reliable Low-Carbon Power Supply for Cities: A Deliverability-Aware
> Stochastic Generation Expansion Approach", submitted to *Smart Cities* (MDPI), manuscript smartcities-4709386.

This is the **data release of the revised version (Round 1)**, tag `smartcities-R1-data`. It adds the revised input data, the scenario
sets, the network and design input files and the solved results with the key file of every reported number, and the two scripts that assemble Supplementary Tables S5 and S7 from the stored outputs.
The code (scenario chain, model notebooks, solve and re-evaluation scripts, run drivers and the scripts of the tables and
figures) follows in the code release, tag `smartcities-R1` (Section 6). Scripts and notebooks named in Sections 3 to 5
describe how the stored files were made; they are part of the code release.
The files of the submitted version are kept unchanged in `submitted_version/` (Section 12).

## 1. What changed in the data compared with the submitted version

| Input | Submitted version | Revised version (this README) |
|---|---|---|
| Demand | PJM East hourly load of 2018 (`PJME_MW_1_year.csv`), scaled by 0.8 | Turkish system load of 2018, EPIAS load forecast plan (`est_demand`), scaled by one factor to the same annual mean |
| Solar | PVGIS irradiance, output scaled day by day (capacity factor 35.0%) | Same PVGIS file, output scaled by one annual factor (capacity factor 20.3%) |
| Wind | Hourly file of the same SCADA record, with zero lifting | Hourly mean of the 10-minute records of the public Kaggle Wind Turbine SCADA Dataset (`T1.csv`), zero hours kept as observed |
| Clock | Series merged on their stored labels | All series on Turkish local time (UTC+3) |

The PJM East load is not used by any revised result.

## 2. What this release adds

Before this release the repository held only the data of the submitted version (commit `7ff7158`, now in `submitted_version/`):
`Raw Data` (7 files: PJM East load, PVGIS solar, hourly wind and the merged files), `Processed Data` (55 season and split files)
and `Gaussian Copula` (26 files); its folder `Optimization Result` held no files. It held no solved results, no network
files and no code. This release adds:

- **revised inputs**: the Turkish 2018 load (`data/load/`), the revised derived hourly wind series (`scenarios/data_R1c/`,
  Section 3.3) and the same PVGIS solar file (`data/solar/`);
- **scenario sets** of the final case and of the independent-sampling case (`scenarios/data_R1c/`);
- **network and design inputs** of Designs A, B and C (`model/design_inputs/`);
- **solved results**: the solver outputs of every reported run (`results/_runs/`), the value files of the tables and the key
  file of every reported number (`results/_resync_2026-12-05/`), and the images of the manuscript (`tables_figures/manuscript_figures/`);
- **the two assembly scripts of Supplementary Tables S5 and S7** (`model/model_B1/`, Section 7).

| Folder | Content | Files | Size (MB) |
|---|---|---:|---:|
| `LICENSE-DATA` | licence of the authors' data and results (Section 10) | 1 | 0.0 |
| `README.md` | this file | 1 | 0.0 |
| `data/load/` | Turkish hourly load 2018 (model input) and realized consumption 2018 (check only) (Section 3.1) | 3 | 1.3 |
| `data/solar/` | PVGIS hourly irradiance and temperature 2018, the same file as in the submitted version (Section 3.2) | 1 | 0.4 |
| `model/design_inputs/` | network and siting input files of Designs A, B and C: IEEE 300-bus network files (PGLib-OPF case300 and the 302-bus variants), generator and load bus mappings, zone ranking and the ATC (tie-line) input files | 28 | 0.7 |
| `model/model_B1/` | the two scripts that assemble Supplementary Tables S5 and S7 from the stored outputs (Section 7) | 14 | 0.6 |
| `results/_resync_2026-12-05/` | value files of Supplementary Tables S1, S2, S5 and S8 to S10, Tables 18 and 27 of the article, and the key file `numbers_R1_realhours.json` of every reported number | 8 | 0.4 |
| `results/_runs/` | solver outputs (json and csv) of every reported run: plans, costs, reliability, re-evaluations, physical checks, ATC checks, out-of-sample tests with their hour-by-hour tables | 1167 | 72.8 |
| `scenarios/data_R1c/` | derived hourly wind series (step 00), merged hourly files and split statistics (step 01), marginal fits, copula correlations and samples, scenario states and the reduced scenario sets of the final case `L5c_strata_q90` and of the independent-sampling case (Sections 3.3 and 4) | 139 | 17.8 |
| `scenarios/scenarios_C2/` |  | 1 | 0.0 |
| `tables_figures/figures_R1/` | `figures_tables_R1_L5c_realhours.json`, the value file the Table S7 script reads | 7 | 0.1 |
| `tables_figures/manuscript_figures/` | the image files of the revised manuscript and Supplementary Material | 22 | 2.1 |
| | total (with this README) | 1392 | 96.3 |

`model/design_inputs/design_config.py` follows with the code release. It is the shared path and file-name map of the
design steps: for Design A, B or C it names the network file (`Design<X>_network_ieee300.xls`), the generator and load bus
mappings and the ATC input folder, and it checks the designs against the expected bus and branch counts (Table 11). The
files it names are in `model/design_inputs/Design Electricity Transmission/` of this release.

## 3. Data

All series cover the 8,760 hours of 2018 (1 January 00:00 to 31 December 23:00) on **Turkish local time, UTC+3**
(no daylight saving time in Turkey since 2016).

### 3.1 Demand

- **Source.** EPIAS Transparency Platform, load forecast plan (`est_demand`), Turkey, hourly, 2018, taken from
  Kurucu, G. (2024), *Turkish electricity data*, Mendeley Data, V1, doi:[10.17632/7z3fndwnjv.1](https://doi.org/10.17632/7z3fndwnjv.1)
  (file `data_final.csv`, column `est_demand`). The series is a day-ahead demand plan, not metered consumption.
- **File.** `data/load/Turkey_Hourly_Load_2018_est_demand.csv`: columns `datetime_local_TRT_UTC+3`, `datetime_UTC`,
  `load_MW_est_demand` (MW) and `load_normalised_to_2018_peak` (value divided by 45,900 MW). The 2018 rows and these
  columns were extracted from the Mendeley file; the values are unchanged.
- **Raw values.** Mean 33,298 MW, peak 45,900 MW, minimum 18,700 MW.
- **Scaling.** One factor, 0.73642, scales the series so that its mean equals 24,521.6 MW, the mean of the load series of
  the submitted version, which is the mean demand of the modified test system. Only the shape of the load changes. The
  scaled series ranges from 13,771 to 33,802 MW (load factor 72.5%). In the model the demand of each scenario is spread
  over the load buses in proportion to their active load in the IEEE 300-bus data.
- **Column name.** In the processed hourly files of the chain the load column keeps the name `load_PJME_MW`, for
  compatibility with the submitted notebooks. In the revised files it holds the scaled Turkish load.
- **Check against realized consumption.** `data/load/Turkey_Hourly_Load_2018_actual_IEA.csv` (IEA Real-Time
  Electricity Tracker, data from EPIAS real-time consumption; raw API answer in
  `data/load/IEA_RTE_Turkey_hourly_demand_2017-12-31_2019-01-01_raw.json`). Against the forecast plan: hourly correlation
  0.969, mean absolute percentage difference 2.6%; after the same scaling the peaks are 33,802 and 33,818 MW. This file is
  used for this check only.

### 3.2 Solar

- **Source.** Photovoltaic Geographical Information System (PVGIS) of the European Commission Joint Research Centre:
  hourly plane-of-array irradiance `G(i)` with its components, sun height and 2 m air temperature for Ankara, Turkey, 2018.
- **File.** `data/solar/Solar_Irradiation_1_year.csv` (8,760 rows, time stamps in UTC at HH:10). It is the same file as
  `Raw Data/Solar_Irradiation_1_year.csv` of the submitted version
  (SHA-256 `c3cb24d74f19c0a9a216d0577ab8bf407c3d1bf202b379c83badd0308eaea142`).
- **Time base.** Shifted by +3 h to local time. The first three local hours of 2018 are night hours; they take the values
  of 21:00 to 23:00 UTC on 31 December 2018 (irradiance zero, temperature borrowed).
- **Scaling.** The output of each plant follows the temperature-dependent efficiency equation (Eq. 10 of the manuscript).
  One annual factor, kappa = 1.306, the same for both plants, scales it so that only the hour of highest output reaches the
  derated capacity: 106.82 MW for the 110 MW plant and 145.66 MW for the 150 MW plant. Hours with irradiance at or below
  1 W/m2 give zero output. Annual capacity factor: 20.3%.

### 3.3 Wind

- **Source.** Wind Turbine SCADA Dataset, B. Erisen, Kaggle,
  https://www.kaggle.com/datasets/berkerisen/wind-turbine-scada-dataset: Supervisory Control and Data
  Acquisition (SCADA) records of one wind turbine in Turkey, 10-minute records of 2018 (file `T1.csv`, 50,530 of 52,560
  intervals; columns `Date/Time`, `LV ActivePower (kW)`, `Wind Speed (m/s)`, `Theoretical_Power_Curve (KWh)`,
  `Wind Direction (°)`).
- **Raw record: linked, not redistributed.** The publisher does not state a licence for the dataset (Kaggle shows
  "Unknown"), so `T1.csv` is not part of this repository. To rebuild the hourly series, download the dataset from the
  Kaggle page above (Kaggle account needed; button "Download", or `kaggle datasets download
  berkerisen/wind-turbine-scada-dataset --unzip` with the Kaggle API), keep `T1.csv` outside the repository folder and
  place it as described in Section 8. The authors' copy has 50,530 records and SHA-256
  `f92c33c1cc199756b759fec251eeddc506f35d6a9e47ede034fc3e339a7c46d5`; its first record is
  `01 01 2018 00:00,380.047790527343,5.31133604049682,416.328907824861,259.994903564453`.
- **Processing (step 00, `00_HourlyWind_from_SCADA_R1.py`).** Hourly value = mean of the records of the hour. Hours
  without any record (321 hours, 3.7%) take the value of the same clock hour one day later (94 hours) or, when that is
  also missing, one week later (227 hours). Six hours with small negative readings (turbine auxiliary consumption) are
  set to zero. One constant scales the largest hourly value (3,604.4 kW) to 179 MW for the 200 MW wind farm. Result:
  mean 65.1 MW, capacity factor 32.5%, 1,456 zero hours (16.6%), kept as observed. The file has no time zone; it is
  taken as Turkish local time.
- **Derived hourly series: hosted.** The hourly series derived from the record are part of this repository:
  `scenarios/data_R1c/L5c_strata_q90/Wind_Speed_1_year_R1.csv` (8,760 hourly means of the `T1.csv` columns), the
  record count and fill rule of each hour (`Wind_Speed_1_year_R1_audit.csv`) and the summary of the series
  (`Wind_Speed_1_year_R1_summary.json`); the merged hourly files of step 01 (`Solar_Wind_Load_Scaled_Combined_R1.csv`
  and the season and split files `Data_Wind_Solar_Load_Capacity_Adjusted_MW_*.csv`); and the hour-by-hour tables of
  the out-of-sample test (`results/_runs/peak_oos_*/hours_*.csv`, column `wind_avail_MW`). The independent-sampling
  case folder `L5c_strata_q90_independent/` holds the same hourly files. Everything derived from them is included as
  well: the marginal fits, the copula correlations, the synthetic copula samples, the scenario states and the reduced
  scenario files.
- **Submitted version.** The 31 files of the submitted version that hold its hourly wind series
  (`Raw Data/Wind_Speed_1_year.csv`, the two `.xls` files of `Raw Data` and 28 split files of `Processed Data`) stay
  unchanged in `submitted_version/` (Section 12).

### 3.4 Network and siting designs

The test system is the IEEE 300-bus case of the Power Grid Library (PGLib-OPF, `pglib_opf_case300_ieee`), modified into
three siting and network designs (`model/design_inputs/design_config.py`): Design A (300 buses, 411 branches),
Design B (302 buses, 419 branches) and Design C (302 buses, 431 branches). The network, bus-mapping and ATC input files
are unchanged from the submitted version.

### 3.5 Seasons, stages and stage weights

Seasons follow calendar months (spring March to May, summer June to August, fall September to November, winter December
to February). An hour is a day hour when the plane-of-array irradiance exceeds 1 W/m2. The eight seasonal day and night
splits are the operating stages t2 to t9. Each stage is weighted by its observed hours:

| Stage | Split | Hours |
|---|---|---|
| t2 | spring day | 1,162 |
| t3 | spring night | 1,046 |
| t4 | summer day | 1,253 |
| t5 | summer night | 955 |
| t6 | fall day | 989 |
| t7 | fall night | 1,195 |
| t8 | winter day | 845 |
| t9 | winter night | 1,315 |
| | total | 8,760 |

## 4. Scenarios

Case preset `R1c_L5c_q90` in `scenarios/scenarios_C2/config_R1.py` (output folder `scenarios/data_R1c/L5c_strata_q90`):

- marginals per split: solar and demand by parametric fits selected by AIC; wind by a mixed marginal (probability mass at
  zero plus the empirical distribution of the positive hours);
- Gaussian copula estimated from rank normal scores; J = 1,000 joint samples per split, base seed 20261124;
- three demand-stratified states per split: zero wind; wind above zero and demand at or above the 90% quantile of the
  split; all other samples (stratum means);
- 3^8 = 6,561 stage paths with the product of the state probabilities;
- forward selection with the elbow rule (alpha = 0.03) keeps K* = 220 scenarios; every state is kept and the
  probabilities are re-weighted by iterative proportional fitting;
- the 220 scenarios form a tree of 582 stage-node pairs.

Main outputs: `reduced_load_8stage.csv`, `reduced_wind_8stage.csv`, `reduced_solar_8stage_110MW.csv`,
`reduced_solar_8stage_150MW.csv` and `reduction_summary_R1.json`.
The independent-sampling case (`L5c_strata_q90_independent`, copula correlation set to zero) is used in Section 6.4.

## 5. Model and solvers

- **Formulation.** Multi-stage stochastic mixed-integer linear program with explicit non-anticipativity, held once per
  tree node (notebooks `09_Model_BaselineReliability_DesignABC_R1_nodebased.ipynb`, baseline formulation, and
  `10_Model_Extended_DesignC_R1_nodebased.ipynb`, extended formulation), built with Pyomo and solved through `gurobipy`
  (`solve_gurobi_r1c*.py`, `stream_build.py`).
- **Solver of the revised results: Gurobi 12.0.3** (build v12.0.3rc0, win64), Intel Core i5-11400H, 6 physical cores,
  Windows 11.
  - Extended model: MIPGap 2%, Threads 6, Presolve 2, MIPFocus 1, Method 2, Cuts 1, Seed 0, NodefileStart 2,
    TimeLimit 21,600 s, MIP start from the plan of the earlier case L5b (`results/_runs/g_r1c_L5b_zero_state_fixed_node_fast`).
    Shedding-price and sampling variants are solved from two starts and the better incumbent is kept
    (`dual_start_rh.py`).
  - Baseline Designs A, B and C: MIPGap 1e-4, Threads 6, TimeLimit 5,400 s.
  - Fixed-plan re-evaluations (`reeval_breakdown_r1c_L5c*.py`): one Gurobi LP with the investment fixed.
- **Solver of the submitted version: Gurobi 13.0.1** (build v13.0.1rc0, win64), Intel Core Ultra 9 285K, Threads 24,
  MIPGap 2%, Presolve 2, MIPFocus 1. Solve times of the two versions are not comparable (different solver version and
  machine).
- **HiGHS**, as bundled with SciPy 1.13.1 (`scipy.optimize.linprog` and `milp`, method `highs`), is used by
  `decomp_full.py`: (a) the Benders decomposition check of the non-anticipativity formulation on the 156 submitted
  scenarios (runs `d_full_scen_jointPV` and `d_full_node_jointPV`, the 0.13% check of Section 4.4.1), and (b) the
  per-component LP evaluation of a fixed plan (`decomp_full*.py reliability`). The HiGHS build number is not recorded in
  the run files.

### Software versions of the revision runs

Python 3.10.14, gurobipy 12.0.3, Pyomo 6.9.5, NumPy 1.26.4, pandas 2.2.3, SciPy 1.13.1, Matplotlib 3.9.2,
openpyxl 3.1.5, xlrd 2.0.2, scikit-learn 1.7.2 (one import in a model notebook). A Gurobi licence is needed for the MIP
solves; free academic licences are available from Gurobi.

## 6. What follows with the code release (tag `smartcities-R1`)

| Folder | Files | What |
|---|---:|---|
| `model/design_inputs` | 4 | `design_config.py` and the design-input steps 05 to 07 of the submitted code |
| `model/model_B1` | 129 | model notebooks (node-based), solve and re-evaluation scripts, run drivers, result summaries (`RESULTS_*.json`) |
| `results/_runs` | 282 | console logs and run figures (png, pdf) next to the solver outputs |
| `scenarios/data_R1c` | 17 | change logs (md) and console logs of the scenario chain |
| `scenarios/scenarios_C2` | 65 | scenario chain, steps 00 to 04, checks, out-of-sample test scripts and their result summaries |
| `tables_figures/README.md` | 1 | index of the scripts of Supplementary Tables S5 and S7 |
| `tables_figures/checks` | 2 | recomputation of the data statistics quoted in the manuscript |
| `tables_figures/figures_R1` | 18 | scripts that draw the figures and write the table values, with their value files |

The scripts that compute the inputs of Supplementary Tables S5 and S7 by solving or re-evaluating the model follow with the code
release: `reeval_breakdown_r1c_L5c_rh_v02.py`, `solve_gurobi_r1c_baseline_rh_v03.py`, `reeval_atc_check_r1c_L5c_rh.py`, `solve_gurobi_r1c_noatc_rh.py`, `11_PeakOOS_R1c_L5c_rh.py`. The two scripts that assemble Supplementary Tables S5 and S7 from their stored outputs are in this release (Section 7).
The run order with commands and the script of every table and figure are given in the README of the code release.
Two files are subject to the authors' decision for the code release: the path resolver `ws_paths.py` and the LaTeX table
writers.

## 7. Where the reported numbers are

`results/_resync_2026-12-05/numbers_R1_realhours.json` lists 806 reported numbers with their value, source file and json
path. The source paths are those of the authors' workspace; they map to this repository as follows:

| Path in the key file | Folder in this repository |
|---|---|
| `Revision_R1/code/model_B1/_runs/` | `results/_runs/` |
| `_resync_2026-12-05/` | `results/_resync_2026-12-05/` |
| `Revision_R1/data_R1c/` | `scenarios/data_R1c/` |
| `Revision_R1/code/model_B1/` | `model/model_B1/` |
| `Revision_R1/code/scenarios_C2/` | `scenarios/scenarios_C2/` |
| `Revision_R1/code/figures_R1/` | `tables_figures/figures_R1/` |

In this release the source file of 806 of the 806 numbers is present; the others cite result summaries (`RESULTS_*.json` of
`model/model_B1/` and `scenarios/scenarios_C2/`, and value files of `tables_figures/figures_R1/`) that follow with the code release.

- **Table S5** (checks of the reported solutions): `results/_resync_2026-12-05/physical_checks_R1_realhours.json`, assembled
  from `results/_runs/g_r1c_L5c_q90_realhours_{reeval,baseline_A,baseline_B,baseline_C}_physchecks/physical_checks.json`
  and the stored runs named in its field `plans`.
- **Table S7** (corridor (ATC) and zonal import limits): the runs `results/_runs/g_r1c_L5c_q90_realhours_atc_check/`,
  `..._noATC_startbase/`, `..._noATC_startL5b/`, `..._noATC_startL5b_planeval/` and the out-of-sample folders
  `results/_runs/peak_oos_R1c_L5c_q90_realhours/` and `..._noATC_ctrl/`.

Table numbers follow the revised Supplementary Material. The file names `S1_state_correlations.json` and
`S3_sd_stats_realhours.json`, the key `S8` of `figures_tables_R1_L5c_realhours.json` and the comments and printed
headings of the two scripts keep the internal names of an earlier numbering: `S3` is now Table S2, `S6` is now Table S5
and `S8` is now Table S7. The files themselves are unchanged.

**Assembling Supplementary Tables S5 and S7 from the stored outputs (no solver needed).** The two scripts read the stored
outputs through paths relative to their own folder, as in the authors' workspace, so restore that layout first
(Python 3.10 with NumPy and pandas; bash):

```bash
R="<work folder>/Review_Round1"
mkdir -p "$R/Revision_R1/code"
cp -r results/_resync_2026-12-05 "$R/"
cp -r scenarios/data_R1c "$R/Revision_R1/"
cp -r model/model_B1 "$R/Revision_R1/code/"
cp -r results/_runs "$R/Revision_R1/code/model_B1/"
cp -r tables_figures/figures_R1 "$R/Revision_R1/code/"
cd "$R/Revision_R1/code/model_B1"
python -X utf8 num_physical_checks_R1_v01.py           # rewrites ../../../_resync_2026-12-05/physical_checks_R1_realhours.json
python -X utf8 results_atc_check_r1c_L5c_realhours.py  # writes RESULTS_R1c_L5c_ATC_check_realhours.json and .md
```

The first script stops if any check fails; the second refuses to overwrite an existing result file. Compare the
rewritten `physical_checks_R1_realhours.json` with the copy in `results/_resync_2026-12-05/` (only the field `date`
differs). Neither script imports the path resolver `ws_paths.py` or any model code. On Windows the restored paths reach
195 characters below the work folder, so keep the work folder path at 60 characters or fewer (or enable long paths).

## 8. Placing the wind record

Only step 00 of the scenario chain (code release) reads the raw record. Download `T1.csv` from Kaggle (Section 3.3) and keep
it outside the repository folder. The README of the code release gives the full layout in which the scripts find it
(path name `scada_t1` of the path resolver). The hourly series derived from it are in this release (Section 3.3).

## 9. Not included in this repository

| Left out | Reason |
|---|---|
| Raw 10-minute wind record `T1.csv` (Kaggle Wind Turbine SCADA Dataset) | licence not stated by the publisher; linked, not redistributed; download and placement in Sections 3.3 and 8. The hourly series derived from it are included |
| Gurobi and console logs that carry the licence number or the registered e-mail | licence data; the solver results are in `gurobi_result.json` and the summary files |
| Cached model files (`*.mps.gz`, 43 to 57 MB each), model matrices and Benders cuts (`*.npz`), pickles (`*.pkl`) | work files, rewritten by the scripts |
| Test runs of the formulation and runs of superseded scenario cases | summarised in the code release |
| Backups and temporary previews | not part of the pipeline |
| The full Mendeley archive of the load data | cite doi:10.17632/7z3fndwnjv.1 instead |
| Code, notebooks, run drivers, console logs and run figures | follow with the code release (Section 6) |

## 10. Primary data sources and credits

- **Turkish load:** Kurucu, G. (2024), *Turkish electricity data*, Mendeley Data, V1,
  doi:[10.17632/7z3fndwnjv.1](https://doi.org/10.17632/7z3fndwnjv.1), licence CC BY 4.0. Original data: EPIAS Transparency
  Platform. Our changes: the 2018 rows and the `est_demand` column extracted, UTC and normalized columns added, one scaling
  factor (Section 3.1).
- **Realized consumption (check only):** IEA (2026), Real-Time Electricity Tracker, IEA, Paris, licence CC BY 4.0; data from
  EPIAS real-time consumption.
- **Solar:** "Data and calculations based on PVGIS, (c) European Union, Joint Research Centre" (acknowledgement as PVGIS
  requires).
- **Wind:** Wind Turbine SCADA Dataset, B. Erisen, Kaggle (2018 data of a turbine in Turkey),
  https://www.kaggle.com/datasets/berkerisen/wind-turbine-scada-dataset; licence not stated by the publisher; the raw
  record is linked, not redistributed (Section 3.3). The derived hourly series are hosted; CC BY 4.0 below applies only to
  our processing output, with the source credited here.
- **Network:** Power Grid Library for benchmarking AC optimal power flow (PGLib-OPF), case `pglib_opf_case300_ieee`, licence
  CC BY 4.0; modified into Designs A, B and C.
- Gurobi is a commercial solver and is not distributed here.

**Licence of the authors' files.**

- Derived data, scenario sets and results: derived data by M Fahrudin Muna, Asif Iqbal Malik and Mujahid N. Syed,
  CC BY 4.0 (Creative Commons Attribution 4.0 International, https://creativecommons.org/licenses/by/4.0/; pointer and
  legal code in `LICENSE-DATA`); please cite the article and this release (Section 11). The licence covers our own files
  and changes; the primary sources above keep their own terms.
- The two scripts that assemble Supplementary Tables S5 and S7 (`num_physical_checks_R1_v01.py`, `results_atc_check_r1c_L5c_realhours.py`),
  published first with the data release: CC BY 4.0 as well (`LICENSE-DATA`).
- Other code of the authors follows with the code release under its own licence (Section 6).

## 11. How to cite

Please cite the article (citation to be added on publication) and this repository version:
M Fahrudin Muna, Asif Iqbal Malik and Mujahid N. Syed, data for "Reliable Low-Carbon Power Supply for Cities: A
Deliverability-Aware Stochastic Generation Expansion Approach", GitHub repository fadin2006/Generator_Expansion_Problem,
release `smartcities-R1-data`.

## 12. Submitted version

`submitted_version/` holds the folders of the submitted version (`Raw Data`, `Processed Data`, `Gaussian Copula`,
`Optimization Result`, `NOTE_Scaling_and_Normalization.md` and the former README, now `README_submitted_version.md`),
as they were at commit `7ff7158` of 29 October 2026 (git tag `smartcities-submitted`).
Its demand series is the PJM East load, which the revised version does not use.
The files are unchanged, including the 31 files that hold the hourly wind series of the submitted version
(`Raw Data/Wind_Speed_1_year.csv`, the two `.xls` files of `Raw Data` and 28 split files of `Processed Data`; Section 3.3).

Contact: g202203380@kfupm.edu.sa and fahrudin.muna@gmail.com
