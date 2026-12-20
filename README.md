# Reliable Low-Carbon Power Supply for Cities: data and results (revised version, Round 2)

This repository holds the data and results of the manuscript

> M Fahrudin Muna, Asif Iqbal Malik and Mujahid N. Syed, "Reliable Low-Carbon Power Supply for Cities: A Deliverability-Aware
> Stochastic Generation Expansion Approach", submitted to *Smart Cities* (MDPI), manuscript smartcities-4709386.

This is the **Round 2 data release**, tag `smartcities-R2-data`. It adds the Round 2 input data, the Round 2 solver
results as CSV and JSON, every numbered table of the revised manuscript and of the Supplementary Materials as a CSV file,
and the Round 2 figures, all in `round2/`. **The code is not included in this release** (Section R2.6). The Round 1 data
release (tag `smartcities-R1-data`) stays in the folders `data/`, `model/`, `results/`, `scenarios/` and `tables_figures/`,
and the submitted version in `submitted_version/`; its notes follow below this section.

## R2.1 What changed compared with Round 1

| Item | Round 1 (`smartcities-R1-data`) | Round 2 (this release) |
|---|---|---|
| Demand (D3) | EPIAS day-ahead load forecast plan of 2018 (`est_demand`), scaled to a mean of 24,522 MW | **realized consumption** of Turkey in 2018 (EPIAS real-time consumption, IEA Real-Time Electricity Tracker), scaled by one factor to the same mean; range 13,600 to 33,817 MW |
| Solar (D1) | PVGIS 5.2, annual scaling constant (capacity factor 20.3%) | **corrected PV model**: PVGIS 5.3 (SARAH3) at 39.63 N, 32.62 E, plane tilted 35 deg facing south; NOCT 45 C, system efficiency 0.86, T_ref 25 C, no scaling constant (capacity factor 17.4%) |
| Scenario tree | 220 scenarios | **223 scenarios** (590 stage-node pairs; nodes per stage 3, 9, 21, 41, 61, 85, 147, 223); independent sampling: 213 scenarios |
| Independent-year test | none | **2019 test**: the base plan on the 8,760 hours of 2019 (realized load 2019, PVGIS 2019, national EPIAS wind 2019), and on 2018 with the national wind profile |
| Batch runs | robustness runs at relative gaps of 0.65 to 1.84% (base case 1.72%) | all robustness, binding-case and siting x network runs re-solved at a **0.1% relative gap** (6 threads), started from the base plan or the design plan |
| Design A and siting-A cells | warm start from the Design C plan at 0.1% (these runs kept the Design C units; kept here, marked superseded) | **cold re-solves at a 0.01% gap**: Design A 3,131,478.0 M$, 49 units, 8,600.0 MW (all renewable); siting A with network B 3,098,269.3 M$ and network C 2,749,997.6 M$, 54 units, 12,110.0 MW |
| Base case (extended formulation, Design C network) | 21,343.7 M$, 65 units | 22,344.0 M$, 67 units, 18,715.0 MW, gap 0.018%, cold start, 10,273.1 s |

Unserved energy of the base plan over the 8,760 hours (plan fixed): 32,004.6 MWh on 2018 with the turbine wind
profile, 25,910.1 MWh on 2018 with the national wind profile and 11,263.3 MWh on 2019.

## R2.2 Folder map of `round2/`

| Folder | Content | Files | Size (MB) |
|---|---|---:|---:|
| `round2/data/D1D3_solar_load/` | final Round 2 case: hourly merged inputs, split files, marginal fits, copula correlations and samples, states, the reduced 223-scenario tree (`reduced_load_8stage.csv`, `reduced_solar_8stage_110MW.csv`, `reduced_solar_8stage_150MW.csv`, `reduced_wind_8stage.csv`) | 61 | 7.9 |
| `round2/data/D1D3_independent/` | the same inputs with independent sampling (213 scenarios) | 65 | 8.2 |
| `round2/data/D1S2_pvgis1474/` | solar calibrated to the PVGIS yield of 1,474 kWh/kW (Table S11) | 62 | 7.9 |
| `round2/data/S11_prev1777/` | solar of the previous version, 1,777 kWh/kW (Table S11, plan fixed) | 67 | - |
| `round2/data/S11_kappa1_1360/` | solar with the original parameters and no constant, 1,360 kWh/kW (Table S11, plan fixed) | 67 | - |
| `round2/data/raw_2019/` | raw inputs of the 2019 test: IEA load 2019 (csv + raw API json), PVGIS 5.3 series 2018 and 2019, EPIAS national wind 2018 and 2019; `README_SOURCE.md` | 9 | 4.1 |
| `round2/data/Y2019_oos/` | hourly inputs of 2019 (realized load, PVGIS 2019, national wind 2019) | 14 | 2.8 |
| `round2/data/Y2018_natwind/` | hourly inputs of 2018 with the national wind profile | 13 | 2.8 |
| `round2/results/runs/` | one folder per run (71 folders): `gurobi_result.json` (plan, objective, bound, gap, runtime, model size), `reeval_summary.json` and the csv files of the exact re-evaluations (`*_post_v01`), cross-evaluations (`R2_reeval_*`), deliverability (`*_deliv2_*`), physical checks, hourly re-evaluations (`hourly_*`) | 989 | 43.3 |
| `round2/results/RESULTS_INDEX_R2.csv` | one row per run: tag, kind, case, start (cold/warm), gap target, achieved gap, objective (M$), units built, MW, runtime, EENS, unserved energy on 8,760 h | 1 | 0.0 |
| `round2/results/key_numbers/` | the key-number files from which the manuscript, the Supplementary Materials and the reply letters take their values | 12 | 0.3 |
| `round2/tables/` | every numbered table of the manuscript (Tables 1 to 30) and of the Supplementary Materials (Tables S1 to S11, incl. S2c and S6a to S6c) as CSV, plus `TABLES_INDEX.csv` | 45 | 0.0 |
| `round2/figures/` | the Round 2 figures (PDF and PNG, named as in the LaTeX source), `FIGURES_INDEX_R2.csv` and the plotted values (`figure_values/`) | 34 | 2.7 |

`FILE_MANIFEST_R2.csv` (top level) lists every file added or changed by this release with size, MD5, source and role.

## R2.3 Tables

Values are taken from the LaTeX source of the revised manuscript and Supplementary Materials (Round 2), with deleted text
removed and added text kept. Multi-panel tables have a first column `panel` (a, b, ...). Checks: the number of cells of
every row equals the column count of the LaTeX column specification (44 tables, 0 mismatches), and
2,839 of the 2,841 numbers in the LaTeX table bodies appear in the CSV files (the other 2 are layout
lengths of the LaTeX source, `-0.6ex`). Table notes below the tables are not included. Captions are in
`round2/tables/TABLES_INDEX.csv`.

| Table | Caption | CSV | Main source files (`round2/results/runs/<run>/` unless stated) |
|---|---|---|---|
| Table 1 | Nomenclature. | `round2/tables/Table_01_Nomenclature.csv` | notation of the model (no data file) |
| Table 2 | Annual statistics of the hourly uncertainty data (8760 observations). | `round2/tables/Table_02_Annual-statistics-hourly-uncertainty-data.csv` | `round2/data/D1D3_solar_load/Solar_Wind_Load_Scaled_Combined_R1.csv` |
| Table 3 | Statistics of the solar, wind and load series by seasonal-diurnal split (MW). Solar output is the PV output pr... | `round2/tables/Table_03_Statistics-solar-wind-load-series.csv` | `round2/data/D1D3_solar_load/split_numeric_season_time_stats.csv` |
| Table 4 | Daytime POA irradiance by season (W/m^2), hours with G_POA>1 W/m^2. | `round2/tables/Table_04_Daytime-POA-irradiance-season-W.csv` | `round2/data/D1D3_solar_load/Solar_Wind_Load_Scaled_Combined_R1.csv`; PVGIS file in `round2/data/raw_2019/` |
| Table 5 | Selected daytime marginal distributions of solar output for the 110 MW and 150 MW plants, fitted on the day ho... | `round2/tables/Table_05_Selected-daytime-marginal-distributions-solar.csv` | `round2/data/D1D3_solar_load/marginal_fits/` |
| Table 6 | Selected marginal distributions of wind output and demand by seasonal-diurnal split under the irradiance parti... | `round2/tables/Table_06_Selected-marginal-distributions-wind-output.csv` | `round2/data/D1D3_solar_load/marginal_fits/` |
| Table 7 | Representative states of each split: demand threshold of the high-demand stratum (90% quantile of the 1,000 sa... | `round2/tables/Table_07_Representative-states-each-split-demand.csv` | `round2/data/D1D3_solar_load/final_scenarios/`; `round2/results/key_numbers/states_table_R2_v01.json` |
| Table 8 | Selection of the number of retained scenarios. | `round2/tables/Table_08_Selection-number-retained-scenarios.csv` | `round2/data/D1D3_solar_load/` and `round2/data/D1D3_independent/` (`reduction_summary_R1.json`, `forward_selection_cost_history_*.csv`) |
| Table 9 | Existing generation fleet and candidate expansion units. | `round2/tables/Table_09_Existing-generation-fleet-candidate-expansion.csv` | model inputs, unchanged from Round 1 (`model/design_inputs/`) |
| Table 10 | Technology parameters, including PWL segment costs. | `round2/tables/Table_10_Technology-parameters-including-PWL-segment.csv` | model inputs, unchanged from Round 1 |
| Table 11 | Network and generation-siting characteristics of Designs A, B and C. | `round2/tables/Table_11_Network-generation-siting-characteristics-Designs.csv` | network inputs, unchanged from Round 1 (`model/design_inputs/`) |
| Table 12 | Zonal generator siting, bus density and nameplate-to-peak ratio. | `round2/tables/Table_12_Zonal-generator-siting-bus-density.csv` | network and siting inputs, unchanged from Round 1 (`model/design_inputs/`) |
| Table 13 | Policy targets and penalty parameters. | `round2/tables/Table_13_Policy-targets-penalty-parameters.csv` | model inputs (penalty and policy parameters) |
| Table 14 | Expansion decisions and costs of Designs A, B and C under the baseline formulation. | `round2/tables/Table_14_Expansion-decisions-costs-Designs-B.csv` | runs `R2_baseline_A_realhours_cold_gap1em4`, `R2_baseline_B_realhours_warm_gap0p1`, `R2_baseline_C_realhours_warm_gap1em4`; `key_numbers/numbers_R2batch_v02.json` |
| Table 15 | Installed capacity after expansion and zonal demand under the baseline formulation (MW). | `round2/tables/Table_15_Installed-capacity-after-expansion-zonal.csv` | the three baseline runs above (`generator_capacity_*.csv`, `gurobi_result.json`) |
| Table 16 | Zonal reliability of Designs A, B and C under the baseline formulation. | `round2/tables/Table_16_Zonal-reliability-Designs-B-C.csv` | the three baseline runs above (`gurobi_result.json` -> `reevaluation`) |
| Table 17 | Expected load shedding by stage under the baseline formulation (MW). | `round2/tables/Table_17_Expected-load-shedding-stage-baseline.csv` | the three baseline runs above |
| Table 18 | Siting (rows) by network (columns), baseline formulation, plan re-optimized in each cell: unserved energy (% o... | `round2/tables/Table_18_Siting-rows-network-columns-baseline.csv` | runs `R2_fact_F1_*` and `R2_fact_F2_Cplan_*`; `key_numbers/numbers_R2batch_v02.json` (`factorial`) |
| Table 19 | New capacity by technology and zone in the extended formulation (MW). | `round2/tables/Table_19_New-capacity-technology-zone-extended.csv` | run `R2_base_D1D3_realhours_cold_gap0p1` and its `_post_v01` folder; `key_numbers/numbers_R2base_v01.json` |
| Table 20 | Installed capacity after expansion by zone and technology in the extended formulation (MW). | `round2/tables/Table_20_Installed-capacity-after-expansion-zone.csv` | run `R2_base_D1D3_realhours_cold_gap0p1` (+ `_post_v01`) |
| Table 21 | Expected generation by technology and stage in the extended formulation (TWh). | `round2/tables/Table_21_Expected-generation-technology-stage-extended.csv` | `R2_base_D1D3_realhours_cold_gap0p1_post_v01/dispatch_by_tech_stage_MWh.csv` |
| Table 22 | Decomposition of the objective of the extended formulation. | `round2/tables/Table_22_Decomposition-objective-extended-formulation.csv` | `R2_base_D1D3_realhours_cold_gap0p1_post_v01/reeval_summary.json` |
| Table 23 | Reliability by stage in the extended formulation. | `round2/tables/Table_23_Reliability-stage-extended-formulation.csv` | `R2_base_D1D3_realhours_cold_gap0p1_post_v01/` (`shed_by_*`, `reeval_summary.json`) |
| Table 24 | Reliability by zone in the extended formulation. | `round2/tables/Table_24_Reliability-zone-extended-formulation.csv` | `R2_base_D1D3_realhours_cold_gap0p1_post_v01/shed_by_zone_stage_MWh.csv` |
| Table 25 | The five load-shedding events with the largest expected penalty in the extended formulation (three in Z2 in su... | `round2/tables/Table_25_five-load-shedding-events-largest.csv` | `R2_base_D1D3_realhours_cold_gap0p1_post_v01/shed_events_bus_stage_node.csv` |
| Table 26 | Full-year hourly re-evaluation of the extended plan on the hours of the data (unserved energy, MWh). | `round2/tables/Table_26_Full-year-hourly-re-evaluation.csv` | run `hourly_R2base_2018_turbine`; `key_numbers/sec63_numbers_v01.json` |
| Table 27 | Robustness of the extended plan (Design C). Each variant is re-optimized; objective: MIP incumbent in M$ under... | `round2/tables/Table_27_Robustness-extended-plan-Design-C.csv` | robustness runs (`R2_equalweights_*`, `R2_indep_*`, `R2_flatVOLL_*`, `R2_voll_x0p5_*`, `R2_voll_x2_*`, `R2_noATC_*`, `R2_noVpen_*`, with `_post_v01`), `R2_reeval_*`, `hourly_R2_*`; `key_numbers/numbers_R2batch_v02.json` |
| Table 28 | Cases in which the reserve requirement and the zonal import caps bind (Design C). Objective: expected annual c... | `round2/tables/Table_28_Cases-which-reserve-requirement-zonal.csv` | runs `R2_D5a_reserve1000_*`, `R2_D6a_phi015_*` (+ `_post_v01`, `hourly_`) |
| Table 29 | Objective components of the baseline and extended formulations for Design C (M$; EPNS in MW). | `round2/tables/Table_29_Objective-components-baseline-extended-formulations.csv` | `R2_baseline_C_realhours_warm_gap1em4/gurobi_result.json` and `R2_base_D1D3_realhours_cold_gap0p1_post_v01/reeval_summary.json` |
| Table 30 | Model size and solver performance of the baseline and extended formulations. | `round2/tables/Table_30_Model-size-solver-performance-baseline.csv` | `gurobi_result.json` of `R2_base_D1D3_realhours_cold_gap0p1` and `R2_baseline_C_realhours_warm_gap1em4` |
| Table S1 | Correlations among solar, wind and demand by seasonal-diurnal split: hourly data, Gaussian copula and the 223... | `round2/tables/Table_S01_Correlations-among-solar-wind-demand.csv` | `round2/data/D1D3_solar_load/sigma_matrices/` |
| Table S2 | Wind output, zero-wind share, solar output and demand: hourly data versus the probability-weighted 223 scenari... | `round2/tables/Table_S02_Wind-output-zero-wind-share.csv` | `round2/data/D1D3_solar_load/final_scenarios/`, `reduced_*_8stage.csv`; `key_numbers/scenarios_R2_vs_R1_v01.json` |
| Table S2c | Dependence in the samples and in the states: the Gaussian copula against independent sampling (copula correlat... | `round2/tables/Table_S02c_Dependence-samples-states-Gaussian-copula.csv` | `key_numbers/d2c_copula_vs_independent_R2_v01.json` |
| Table S3 | Transmission lines added in Design B (relative to A) and Design C (relative to B), with their parameters, and... | `round2/tables/Table_S03_Transmission-lines-added-Design-B.csv` | network inputs (Round 1, `model/design_inputs/`); `key_numbers/network_C_lines_vs_siting_C.json` |
| Table S4 | Renewable and conventional generator-bus distribution by zone for Designs A, B and C after expansion (existing... | `round2/tables/Table_S04_Renewable-conventional-generator-bus-distribution.csv` | the three baseline runs (`generator_capacity_detail.csv`); `key_numbers/supp_numbers_R2_v01.json` |
| Table S5 | Checks of the reported solutions (case of 223 scenarios, stages weighted by their observed hours): rows 1 to 2... | `round2/tables/Table_S05_Checks-reported-solutions-case-223.csv` | `R2_base_physchecks_v01/physchecks_R2base.json`, `physical_checks.json` of the baseline runs; `key_numbers/supp_tables_R2_v01.json` |
| Table S6a | Installed generation capacity by technology and zone for Design A. | `round2/tables/Table_S06a_Installed-generation-capacity-technology-zone.csv` | `R2_baseline_A_realhours_cold_gap1em4` (`generator_capacity_*.csv`, `gurobi_result.json`) |
| Table S6b | Installed generation capacity by technology and zone for Design B. | `round2/tables/Table_S06b_Installed-generation-capacity-technology-zone.csv` | `R2_baseline_B_realhours_warm_gap0p1` |
| Table S6c | Installed generation capacity by technology and zone for Design C. | `round2/tables/Table_S06c_Installed-generation-capacity-technology-zone.csv` | `R2_baseline_C_realhours_warm_gap1em4` |
| Table S7 | Inter-zonal corridor limits (a) and zonal import limits (b) of the extended plan in the scenario tree and in t... | `round2/tables/Table_S07_Inter-zonal-corridor-limits-zonal.csv` | `R2_base_physchecks_v01/`; `key_numbers/supp_tables_R2_v01.json` |
| Table S8 | Unserved energy of the extended plan by stage: full-year hourly re-evaluation on the 8,760 hours of 2018 (zona... | `round2/tables/Table_S08_Unserved-energy-extended-plan-stage.csv` | `hourly_R2base_2018_turbine/hours_R2base_2018_turbine.csv`; `key_numbers/supp_tables_R2_v01.json` |
| Table S9 | Siting × network experiment for the baseline designs, detail: the F1 grid (plan re-optimized in each cell) and... | `round2/tables/Table_S09_Siting-network-experiment-baseline-designs.csv` | runs `R2_fact_F1_*`, `R2_fact_F2_Cplan_*`, baseline runs; `key_numbers/numbers_R2batch_v02.json` |
| Table S10 | Siting × network experiment: decomposition of the change in expected unserved energy between designs into siti... | `round2/tables/Table_S10_Siting-network-experiment-decomposition-change.csv` | as Table S9 |
| Table S11 | Solar calibration and the renewable share: four output profiles of the 110 MW PV plant for 2018 (annual yield,... | `round2/tables/Table_S11_Solar-calibration-renewable-share-four.csv` | runs `R2_D1S2_pvgis1474_warm_gap0p1` (+ `_post_v01`), `R2_S11_baseplan_prev1777`, `R2_S11_baseplan_kappa1_1360`, gate `R2_S11_gate_baseplan_pvgis1474`; `key_numbers/solar_cal_table_R2_v02.json` |

## R2.4 Figures

| Figure | Content | Files |
|---|---|---|
| Figure 5(a) (manuscript) | Installed capacity by technology after expansion, baseline formulation, Design A | `round2/figures/fig4_design_A_R2.pdf`, `.png` |
| Figure 5(b) (manuscript) | Installed capacity by technology after expansion, baseline formulation, Design B | `round2/figures/fig4_design_B_R2.pdf`, `.png` |
| Figure 5(c) (manuscript) | Installed capacity by technology after expansion, baseline formulation, Design C | `round2/figures/fig4_design_C_R2.pdf`, `.png` |
| Figure 6(a) (manuscript) | Zonal capacity and EPNS, baseline formulation, Design A | `round2/figures/fig5_design_A_R2.pdf`, `.png` |
| Figure 6(b) (manuscript) | Zonal capacity and EPNS, baseline formulation, Design B | `round2/figures/fig5_design_B_R2.pdf`, `.png` |
| Figure 6(c) (manuscript) | Zonal capacity and EPNS, baseline formulation, Design C | `round2/figures/fig5_design_C_R2.pdf`, `.png` |
| Figure 7 (manuscript) | New capacity by zone and technology, extended formulation | `round2/figures/Optimal_Gen_Builts_R2.pdf`, `.png` |
| Figure 8 (manuscript) | New capacity by technology (a), expected annual energy balance (b) and principal outcomes (c), extended formulation | `round2/figures/Opt_Cap_Mix_Ext_R2.pdf`, `.png` |
| Figure 9 (manuscript) | Expected CO2 emissions by technology, extended formulation | `round2/figures/Expected_CO2_R2.pdf`, `.png` |
| Figure 10 (manuscript) | In-sample expected unserved energy of the extended plan in the four shedding-price cases, by zone and by depth | `round2/figures/ShedPrice_shedding_insample_R2.pdf`, `.png` |
| Figure 11 (manuscript) | Unserved energy of the four shedding-price plans on the 8,760 hours of 2018, by bus | `round2/figures/ShedPrice_shedding_oos_buses_R2.pdf`, `.png` |
| Figure S4 (supplement) | Expected unserved energy of the extended plan by zone and stage | `round2/figures/F07_eens_heatmap_R2.pdf`, `.png` |
| Figure S5 (supplement) | Load-shedding severity by zone and penalty tier, full-year hourly re-evaluation on the 8,760 hours of 2018 | `round2/figures/F06_ls_severity_zone_R2.pdf`, `.png` |
| Figure S6 (supplement) | Candidate capacity built by technology and zone in the four shedding-price cases | `round2/figures/ShedPrice_plan_4cases_R2.pdf`, `.png` |
| Figure S7 (supplement) | Siting x network experiment: expected unserved energy and candidate capacity of each cell (F1 re-optimized, F2 Design C units fixed) | `round2/figures/Factorial_siting_network_R2.pdf`, `.png` |

Figures 1 to 4 of the manuscript and Figures S1 to S3 of the Supplementary Materials are unchanged from Round 1
(`tables_figures/manuscript_figures/`).

## R2.5 Runs and solver settings

24 MIP runs are listed as kind `MIP` in `round2/results/RESULTS_INDEX_R2.csv`. Gurobi 12.0.3, 6 threads, Presolve 2,
MIPFocus 1, barrier at the root (Method 2), seed 0. The base case was solved from a cold start to a 0.1% relative gap
(achieved 0.018%). The robustness, binding-case and solar-calibration runs were solved to 0.1% from the base plan
(warm start); Design C (baseline formulation) to 0.01%; Design A and the siting-A cells of the siting x network experiment
were re-solved from a cold start to 0.01% (the warm 0.1% runs are kept and marked as superseded). Every plan was
re-evaluated exactly with the investment fixed (`*_post_v01`, `reeval_summary.json`); the re-evaluation reproduces each
objective within 1 USD. `R2_noNA_scen_jointPV_D1D3_realhours` holds the check of Reviewer 2, Minor Comment 4 (the
scenario model without Eq. 16); its per-scenario model components (`*.npz`, 892 files) are not included.

## R2.6 Code: not included in this release

This release contains data, results, tables and figures only. No code file (`.py`, `.ipynb`, `.sh`, `.ps1`, `.jl`, `.m`,
`.R`) is in the tree. The following files were removed from the tree by this release:

- `model/model_B1/num_physical_checks_R1_v01.py`
- `model/model_B1/results_atc_check_r1c_L5c_realhours.py`
- `submitted_version/Processed Data/Season_Time_split_scripts/01a_SeasonTimeSplit_OLD_irradiance.py`
- `submitted_version/Processed Data/Season_Time_split_scripts/01b_SeasonTimeSplit_12h.py`
- `submitted_version/Processed Data/Season_Time_split_scripts/01c_SeasonTimeSplit_solar_window.py`
- `submitted_version/Processed Data/Season_Time_split_scripts/01d_SeasonTimeSplit_compare.py`

They remain in the git history and in the tags `smartcities-submitted` (the four split scripts) and `smartcities-R1-data`
(all six). The Round 1 notes below still describe them as part of that release. Scripts and notebooks named in the
Round 1 notes or in the run files describe how the stored files were made.

## R2.7 Not included

Gurobi and console logs (`*.log`; they carry licence data), pickles (`*.pkl`), model matrices (`*.npz`), cached model files,
run images other than the figures of the article, and the raw 10-minute wind record `T1.csv` of the Kaggle Wind Turbine
SCADA Dataset (linked, not redistributed; https://www.kaggle.com/datasets/berkerisen/wind-turbine-scada-dataset).
Some JSON files record the local folder in which they were made (absolute paths on the authors' computer); they are kept as
written by the runs. No file is larger than 20 MB.

## R2.8 Sources, licence and citation

- Realized load 2018 and 2019: IEA (2026), Real-Time Electricity Tracker, CC BY 4.0 (EPIAS real-time consumption).
- Solar: "Data and calculations based on PVGIS, (c) European Union, Joint Research Centre" (PVGIS 5.3, PVGIS-SARAH3).
- National wind 2018 and 2019 (2019 test only): Kurucu, G. (2024), *Turkish electricity data*, Mendeley Data, V1,
  doi:10.17632/7z3fndwnjv.1, CC BY 4.0 (original data: EPIAS Transparency Platform).
- Turbine wind: Wind Turbine SCADA Dataset, B. Erisen, Kaggle; derived hourly series only.
- Network: PGLib-OPF `pglib_opf_case300_ieee`, CC BY 4.0, modified into Designs A, B and C.

Derived data by M Fahrudin Muna, Asif Iqbal Malik and Mujahid N. Syed, CC BY 4.0 (`LICENSE-DATA`); please cite the article
and this release: data for "Reliable Low-Carbon Power Supply for Cities: A Deliverability-Aware Stochastic Generation
Expansion Approach", GitHub repository fadin2006/Generator_Expansion_Problem, release `smartcities-R2-data`.

Contact: g202203380@kfupm.edu.sa and fahrudin.muna@gmail.com

---

# Round 1 release notes (text of tag `smartcities-R1-data`)

> The text below is the README of the Round 1 data release. Since Round 2 the tree holds no code: the two
> scripts of Supplementary Tables S5 and S7 named below (`model/model_B1/`) and the four split scripts in
> `submitted_version/Processed Data/Season_Time_split_scripts/` are only in the tags `smartcities-R1-data` and
> `smartcities-submitted`. Get them with `git checkout smartcities-R1-data -- model/model_B1`.

## Reliable Low-Carbon Power Supply for Cities: data and solved results (revised version, Round 1)

This repository holds the data and solved results of the manuscript

> M Fahrudin Muna, Asif Iqbal Malik and Mujahid N. Syed, "Reliable Low-Carbon Power Supply for Cities: A Deliverability-Aware
> Stochastic Generation Expansion Approach", submitted to *Smart Cities* (MDPI), manuscript smartcities-4709386.

This is the **data release of the revised version (Round 1)**, tag `smartcities-R1-data`. It adds the revised input data, the scenario
sets, the network and design input files and the solved results with the key file of every reported number, and the two scripts that assemble Supplementary Tables S5 and S7 from the stored outputs.
The code (scenario chain, model notebooks, solve and re-evaluation scripts, run drivers and the scripts of the tables and
figures) follows in the code release, tag `smartcities-R1` (Section 6). Scripts and notebooks named in Sections 3 to 5
describe how the stored files were made; they are part of the code release.
The files of the submitted version are kept unchanged in `submitted_version/` (Section 12).

### 1. What changed in the data compared with the submitted version

| Input | Submitted version | Revised version (this README) |
|---|---|---|
| Demand | PJM East hourly load of 2018 (`PJME_MW_1_year.csv`), scaled by 0.8 | Turkish system load of 2018, EPIAS load forecast plan (`est_demand`), scaled by one factor to the same annual mean |
| Solar | PVGIS irradiance, output scaled day by day (capacity factor 35.0%) | Same PVGIS file, output scaled by one annual factor (capacity factor 20.3%) |
| Wind | Hourly file of the same SCADA record, with zero lifting | Hourly mean of the 10-minute records of the public Kaggle Wind Turbine SCADA Dataset (`T1.csv`), zero hours kept as observed |
| Clock | Series merged on their stored labels | All series on Turkish local time (UTC+3) |

The PJM East load is not used by any revised result.

### 2. What this release adds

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

### 3. Data

All series cover the 8,760 hours of 2018 (1 January 00:00 to 31 December 23:00) on **Turkish local time, UTC+3**
(no daylight saving time in Turkey since 2016).

#### 3.1 Demand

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

#### 3.2 Solar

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

#### 3.3 Wind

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

#### 3.4 Network and siting designs

The test system is the IEEE 300-bus case of the Power Grid Library (PGLib-OPF, `pglib_opf_case300_ieee`), modified into
three siting and network designs (`model/design_inputs/design_config.py`): Design A (300 buses, 411 branches),
Design B (302 buses, 419 branches) and Design C (302 buses, 431 branches). The network, bus-mapping and ATC input files
are unchanged from the submitted version.

#### 3.5 Seasons, stages and stage weights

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

### 4. Scenarios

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

### 5. Model and solvers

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

#### Software versions of the revision runs

Python 3.10.14, gurobipy 12.0.3, Pyomo 6.9.5, NumPy 1.26.4, pandas 2.2.3, SciPy 1.13.1, Matplotlib 3.9.2,
openpyxl 3.1.5, xlrd 2.0.2, scikit-learn 1.7.2 (one import in a model notebook). A Gurobi licence is needed for the MIP
solves; free academic licences are available from Gurobi.

### 6. What follows with the code release (tag `smartcities-R1`)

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

### 7. Where the reported numbers are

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

### 8. Placing the wind record

Only step 00 of the scenario chain (code release) reads the raw record. Download `T1.csv` from Kaggle (Section 3.3) and keep
it outside the repository folder. The README of the code release gives the full layout in which the scripts find it
(path name `scada_t1` of the path resolver). The hourly series derived from it are in this release (Section 3.3).

### 9. Not included in this repository

| Left out | Reason |
|---|---|
| Raw 10-minute wind record `T1.csv` (Kaggle Wind Turbine SCADA Dataset) | licence not stated by the publisher; linked, not redistributed; download and placement in Sections 3.3 and 8. The hourly series derived from it are included |
| Gurobi and console logs that carry the licence number or the registered e-mail | licence data; the solver results are in `gurobi_result.json` and the summary files |
| Cached model files (`*.mps.gz`, 43 to 57 MB each), model matrices and Benders cuts (`*.npz`), pickles (`*.pkl`) | work files, rewritten by the scripts |
| Test runs of the formulation and runs of superseded scenario cases | summarised in the code release |
| Backups and temporary previews | not part of the pipeline |
| The full Mendeley archive of the load data | cite doi:10.17632/7z3fndwnjv.1 instead |
| Code, notebooks, run drivers, console logs and run figures | follow with the code release (Section 6) |

### 10. Primary data sources and credits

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

### 11. How to cite

Please cite the article (citation to be added on publication) and this repository version:
M Fahrudin Muna, Asif Iqbal Malik and Mujahid N. Syed, data for "Reliable Low-Carbon Power Supply for Cities: A
Deliverability-Aware Stochastic Generation Expansion Approach", GitHub repository fadin2006/Generator_Expansion_Problem,
release `smartcities-R1-data`.

### 12. Submitted version

`submitted_version/` holds the folders of the submitted version (`Raw Data`, `Processed Data`, `Gaussian Copula`,
`Optimization Result`, `NOTE_Scaling_and_Normalization.md` and the former README, now `README_submitted_version.md`),
as they were at commit `7ff7158` of 29 October 2026 (git tag `smartcities-submitted`).
Its demand series is the PJM East load, which the revised version does not use.
The files are unchanged, including the 31 files that hold the hourly wind series of the submitted version
(`Raw Data/Wind_Speed_1_year.csv`, the two `.xls` files of `Raw Data` and 28 split files of `Processed Data`; Section 3.3).

Contact: g202203380@kfupm.edu.sa and fahrudin.muna@gmail.com
