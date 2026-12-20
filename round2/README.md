# round2/: Round 2 data release (tag `smartcities-R2-data`)

This folder holds the Round 2 data, results, tables and figures. The top-level `README.md` gives the same text and the notes of the Round 1 release.

This repository holds the data and results of the manuscript

> M Fahrudin Muna, Asif Iqbal Malik and Mujahid N. Syed, "Reliable Low-Carbon Power Supply for Cities: A Deliverability-Aware
> Stochastic Generation Expansion Approach", submitted to *Smart Cities* (MDPI), manuscript smartcities-4709386.

This is the **Round 2 data release**, tag `smartcities-R2-data`. It adds the Round 2 input data, the Round 2 solver
results as CSV and JSON, every numbered table of the revised manuscript and of the Supplementary Materials as a CSV file,
and the Round 2 figures, all in ``. **The code is not included in this release** (Section R2.6). The Round 1 data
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

## R2.2 Folder map of ``

| Folder | Content | Files | Size (MB) |
|---|---|---:|---:|
| `data/D1D3_solar_load/` | final Round 2 case: hourly merged inputs, split files, marginal fits, copula correlations and samples, states, the reduced 223-scenario tree (`reduced_load_8stage.csv`, `reduced_solar_8stage_110MW.csv`, `reduced_solar_8stage_150MW.csv`, `reduced_wind_8stage.csv`) | 61 | 7.9 |
| `data/D1D3_independent/` | the same inputs with independent sampling (213 scenarios) | 65 | 8.2 |
| `data/D1S2_pvgis1474/` | solar calibrated to the PVGIS yield of 1,474 kWh/kW (Table S11) | 62 | 7.9 |
| `data/S11_prev1777/` | solar of the previous version, 1,777 kWh/kW (Table S11, plan fixed) | 67 | - |
| `data/S11_kappa1_1360/` | solar with the original parameters and no constant, 1,360 kWh/kW (Table S11, plan fixed) | 67 | - |
| `data/raw_2019/` | raw inputs of the 2019 test: IEA load 2019 (csv + raw API json), PVGIS 5.3 series 2018 and 2019, EPIAS national wind 2018 and 2019; `README_SOURCE.md` | 9 | 4.1 |
| `data/Y2019_oos/` | hourly inputs of 2019 (realized load, PVGIS 2019, national wind 2019) | 14 | 2.8 |
| `data/Y2018_natwind/` | hourly inputs of 2018 with the national wind profile | 13 | 2.8 |
| `results/runs/` | one folder per run (71 folders): `gurobi_result.json` (plan, objective, bound, gap, runtime, model size), `reeval_summary.json` and the csv files of the exact re-evaluations (`*_post_v01`), cross-evaluations (`R2_reeval_*`), deliverability (`*_deliv2_*`), physical checks, hourly re-evaluations (`hourly_*`) | 989 | 43.3 |
| `results/RESULTS_INDEX_R2.csv` | one row per run: tag, kind, case, start (cold/warm), gap target, achieved gap, objective (M$), units built, MW, runtime, EENS, unserved energy on 8,760 h | 1 | 0.0 |
| `results/key_numbers/` | the key-number files from which the manuscript, the Supplementary Materials and the reply letters take their values | 12 | 0.3 |
| `tables/` | every numbered table of the manuscript (Tables 1 to 30) and of the Supplementary Materials (Tables S1 to S11, incl. S2c and S6a to S6c) as CSV, plus `TABLES_INDEX.csv` | 45 | 0.0 |
| `figures/` | the Round 2 figures (PDF and PNG, named as in the LaTeX source), `FIGURES_INDEX_R2.csv` and the plotted values (`figure_values/`) | 34 | 2.7 |

`FILE_MANIFEST_R2.csv` (top level) lists every file added or changed by this release with size, MD5, source and role.

## R2.3 Tables

Values are taken from the LaTeX source of the revised manuscript and Supplementary Materials (Round 2), with deleted text
removed and added text kept. Multi-panel tables have a first column `panel` (a, b, ...). Checks: the number of cells of
every row equals the column count of the LaTeX column specification (44 tables, 0 mismatches), and
2,839 of the 2,841 numbers in the LaTeX table bodies appear in the CSV files (the other 2 are layout
lengths of the LaTeX source, `-0.6ex`). Table notes below the tables are not included. Captions are in
`tables/TABLES_INDEX.csv`.

| Table | Caption | CSV | Main source files (`results/runs/<run>/` unless stated) |
|---|---|---|---|
| Table 1 | Nomenclature. | `tables/Table_01_Nomenclature.csv` | notation of the model (no data file) |
| Table 2 | Annual statistics of the hourly uncertainty data (8760 observations). | `tables/Table_02_Annual-statistics-hourly-uncertainty-data.csv` | `data/D1D3_solar_load/Solar_Wind_Load_Scaled_Combined_R1.csv` |
| Table 3 | Statistics of the solar, wind and load series by seasonal-diurnal split (MW). Solar output is the PV output pr... | `tables/Table_03_Statistics-solar-wind-load-series.csv` | `data/D1D3_solar_load/split_numeric_season_time_stats.csv` |
| Table 4 | Daytime POA irradiance by season (W/m^2), hours with G_POA>1 W/m^2. | `tables/Table_04_Daytime-POA-irradiance-season-W.csv` | `data/D1D3_solar_load/Solar_Wind_Load_Scaled_Combined_R1.csv`; PVGIS file in `data/raw_2019/` |
| Table 5 | Selected daytime marginal distributions of solar output for the 110 MW and 150 MW plants, fitted on the day ho... | `tables/Table_05_Selected-daytime-marginal-distributions-solar.csv` | `data/D1D3_solar_load/marginal_fits/` |
| Table 6 | Selected marginal distributions of wind output and demand by seasonal-diurnal split under the irradiance parti... | `tables/Table_06_Selected-marginal-distributions-wind-output.csv` | `data/D1D3_solar_load/marginal_fits/` |
| Table 7 | Representative states of each split: demand threshold of the high-demand stratum (90% quantile of the 1,000 sa... | `tables/Table_07_Representative-states-each-split-demand.csv` | `data/D1D3_solar_load/final_scenarios/`; `results/key_numbers/states_table_R2_v01.json` |
| Table 8 | Selection of the number of retained scenarios. | `tables/Table_08_Selection-number-retained-scenarios.csv` | `data/D1D3_solar_load/` and `data/D1D3_independent/` (`reduction_summary_R1.json`, `forward_selection_cost_history_*.csv`) |
| Table 9 | Existing generation fleet and candidate expansion units. | `tables/Table_09_Existing-generation-fleet-candidate-expansion.csv` | model inputs, unchanged from Round 1 (`model/design_inputs/`) |
| Table 10 | Technology parameters, including PWL segment costs. | `tables/Table_10_Technology-parameters-including-PWL-segment.csv` | model inputs, unchanged from Round 1 |
| Table 11 | Network and generation-siting characteristics of Designs A, B and C. | `tables/Table_11_Network-generation-siting-characteristics-Designs.csv` | network inputs, unchanged from Round 1 (`model/design_inputs/`) |
| Table 12 | Zonal generator siting, bus density and nameplate-to-peak ratio. | `tables/Table_12_Zonal-generator-siting-bus-density.csv` | network and siting inputs, unchanged from Round 1 (`model/design_inputs/`) |
| Table 13 | Policy targets and penalty parameters. | `tables/Table_13_Policy-targets-penalty-parameters.csv` | model inputs (penalty and policy parameters) |
| Table 14 | Expansion decisions and costs of Designs A, B and C under the baseline formulation. | `tables/Table_14_Expansion-decisions-costs-Designs-B.csv` | runs `R2_baseline_A_realhours_cold_gap1em4`, `R2_baseline_B_realhours_warm_gap0p1`, `R2_baseline_C_realhours_warm_gap1em4`; `key_numbers/numbers_R2batch_v02.json` |
| Table 15 | Installed capacity after expansion and zonal demand under the baseline formulation (MW). | `tables/Table_15_Installed-capacity-after-expansion-zonal.csv` | the three baseline runs above (`generator_capacity_*.csv`, `gurobi_result.json`) |
| Table 16 | Zonal reliability of Designs A, B and C under the baseline formulation. | `tables/Table_16_Zonal-reliability-Designs-B-C.csv` | the three baseline runs above (`gurobi_result.json` -> `reevaluation`) |
| Table 17 | Expected load shedding by stage under the baseline formulation (MW). | `tables/Table_17_Expected-load-shedding-stage-baseline.csv` | the three baseline runs above |
| Table 18 | Siting (rows) by network (columns), baseline formulation, plan re-optimized in each cell: unserved energy (% o... | `tables/Table_18_Siting-rows-network-columns-baseline.csv` | runs `R2_fact_F1_*` and `R2_fact_F2_Cplan_*`; `key_numbers/numbers_R2batch_v02.json` (`factorial`) |
| Table 19 | New capacity by technology and zone in the extended formulation (MW). | `tables/Table_19_New-capacity-technology-zone-extended.csv` | run `R2_base_D1D3_realhours_cold_gap0p1` and its `_post_v01` folder; `key_numbers/numbers_R2base_v01.json` |
| Table 20 | Installed capacity after expansion by zone and technology in the extended formulation (MW). | `tables/Table_20_Installed-capacity-after-expansion-zone.csv` | run `R2_base_D1D3_realhours_cold_gap0p1` (+ `_post_v01`) |
| Table 21 | Expected generation by technology and stage in the extended formulation (TWh). | `tables/Table_21_Expected-generation-technology-stage-extended.csv` | `R2_base_D1D3_realhours_cold_gap0p1_post_v01/dispatch_by_tech_stage_MWh.csv` |
| Table 22 | Decomposition of the objective of the extended formulation. | `tables/Table_22_Decomposition-objective-extended-formulation.csv` | `R2_base_D1D3_realhours_cold_gap0p1_post_v01/reeval_summary.json` |
| Table 23 | Reliability by stage in the extended formulation. | `tables/Table_23_Reliability-stage-extended-formulation.csv` | `R2_base_D1D3_realhours_cold_gap0p1_post_v01/` (`shed_by_*`, `reeval_summary.json`) |
| Table 24 | Reliability by zone in the extended formulation. | `tables/Table_24_Reliability-zone-extended-formulation.csv` | `R2_base_D1D3_realhours_cold_gap0p1_post_v01/shed_by_zone_stage_MWh.csv` |
| Table 25 | The five load-shedding events with the largest expected penalty in the extended formulation (three in Z2 in su... | `tables/Table_25_five-load-shedding-events-largest.csv` | `R2_base_D1D3_realhours_cold_gap0p1_post_v01/shed_events_bus_stage_node.csv` |
| Table 26 | Full-year hourly re-evaluation of the extended plan on the hours of the data (unserved energy, MWh). | `tables/Table_26_Full-year-hourly-re-evaluation.csv` | run `hourly_R2base_2018_turbine`; `key_numbers/sec63_numbers_v01.json` |
| Table 27 | Robustness of the extended plan (Design C). Each variant is re-optimized; objective: MIP incumbent in M$ under... | `tables/Table_27_Robustness-extended-plan-Design-C.csv` | robustness runs (`R2_equalweights_*`, `R2_indep_*`, `R2_flatVOLL_*`, `R2_voll_x0p5_*`, `R2_voll_x2_*`, `R2_noATC_*`, `R2_noVpen_*`, with `_post_v01`), `R2_reeval_*`, `hourly_R2_*`; `key_numbers/numbers_R2batch_v02.json` |
| Table 28 | Cases in which the reserve requirement and the zonal import caps bind (Design C). Objective: expected annual c... | `tables/Table_28_Cases-which-reserve-requirement-zonal.csv` | runs `R2_D5a_reserve1000_*`, `R2_D6a_phi015_*` (+ `_post_v01`, `hourly_`) |
| Table 29 | Objective components of the baseline and extended formulations for Design C (M$; EPNS in MW). | `tables/Table_29_Objective-components-baseline-extended-formulations.csv` | `R2_baseline_C_realhours_warm_gap1em4/gurobi_result.json` and `R2_base_D1D3_realhours_cold_gap0p1_post_v01/reeval_summary.json` |
| Table 30 | Model size and solver performance of the baseline and extended formulations. | `tables/Table_30_Model-size-solver-performance-baseline.csv` | `gurobi_result.json` of `R2_base_D1D3_realhours_cold_gap0p1` and `R2_baseline_C_realhours_warm_gap1em4` |
| Table S1 | Correlations among solar, wind and demand by seasonal-diurnal split: hourly data, Gaussian copula and the 223... | `tables/Table_S01_Correlations-among-solar-wind-demand.csv` | `data/D1D3_solar_load/sigma_matrices/` |
| Table S2 | Wind output, zero-wind share, solar output and demand: hourly data versus the probability-weighted 223 scenari... | `tables/Table_S02_Wind-output-zero-wind-share.csv` | `data/D1D3_solar_load/final_scenarios/`, `reduced_*_8stage.csv`; `key_numbers/scenarios_R2_vs_R1_v01.json` |
| Table S2c | Dependence in the samples and in the states: the Gaussian copula against independent sampling (copula correlat... | `tables/Table_S02c_Dependence-samples-states-Gaussian-copula.csv` | `key_numbers/d2c_copula_vs_independent_R2_v01.json` |
| Table S3 | Transmission lines added in Design B (relative to A) and Design C (relative to B), with their parameters, and... | `tables/Table_S03_Transmission-lines-added-Design-B.csv` | network inputs (Round 1, `model/design_inputs/`); `key_numbers/network_C_lines_vs_siting_C.json` |
| Table S4 | Renewable and conventional generator-bus distribution by zone for Designs A, B and C after expansion (existing... | `tables/Table_S04_Renewable-conventional-generator-bus-distribution.csv` | the three baseline runs (`generator_capacity_detail.csv`); `key_numbers/supp_numbers_R2_v01.json` |
| Table S5 | Checks of the reported solutions (case of 223 scenarios, stages weighted by their observed hours): rows 1 to 2... | `tables/Table_S05_Checks-reported-solutions-case-223.csv` | `R2_base_physchecks_v01/physchecks_R2base.json`, `physical_checks.json` of the baseline runs; `key_numbers/supp_tables_R2_v01.json` |
| Table S6a | Installed generation capacity by technology and zone for Design A. | `tables/Table_S06a_Installed-generation-capacity-technology-zone.csv` | `R2_baseline_A_realhours_cold_gap1em4` (`generator_capacity_*.csv`, `gurobi_result.json`) |
| Table S6b | Installed generation capacity by technology and zone for Design B. | `tables/Table_S06b_Installed-generation-capacity-technology-zone.csv` | `R2_baseline_B_realhours_warm_gap0p1` |
| Table S6c | Installed generation capacity by technology and zone for Design C. | `tables/Table_S06c_Installed-generation-capacity-technology-zone.csv` | `R2_baseline_C_realhours_warm_gap1em4` |
| Table S7 | Inter-zonal corridor limits (a) and zonal import limits (b) of the extended plan in the scenario tree and in t... | `tables/Table_S07_Inter-zonal-corridor-limits-zonal.csv` | `R2_base_physchecks_v01/`; `key_numbers/supp_tables_R2_v01.json` |
| Table S8 | Unserved energy of the extended plan by stage: full-year hourly re-evaluation on the 8,760 hours of 2018 (zona... | `tables/Table_S08_Unserved-energy-extended-plan-stage.csv` | `hourly_R2base_2018_turbine/hours_R2base_2018_turbine.csv`; `key_numbers/supp_tables_R2_v01.json` |
| Table S9 | Siting × network experiment for the baseline designs, detail: the F1 grid (plan re-optimized in each cell) and... | `tables/Table_S09_Siting-network-experiment-baseline-designs.csv` | runs `R2_fact_F1_*`, `R2_fact_F2_Cplan_*`, baseline runs; `key_numbers/numbers_R2batch_v02.json` |
| Table S10 | Siting × network experiment: decomposition of the change in expected unserved energy between designs into siti... | `tables/Table_S10_Siting-network-experiment-decomposition-change.csv` | as Table S9 |
| Table S11 | Solar calibration and the renewable share: four output profiles of the 110 MW PV plant for 2018 (annual yield,... | `tables/Table_S11_Solar-calibration-renewable-share-four.csv` | runs `R2_D1S2_pvgis1474_warm_gap0p1` (+ `_post_v01`), `R2_S11_baseplan_prev1777`, `R2_S11_baseplan_kappa1_1360`, gate `R2_S11_gate_baseplan_pvgis1474`; `key_numbers/solar_cal_table_R2_v02.json` |

## R2.4 Figures

| Figure | Content | Files |
|---|---|---|
| Figure 5(a) (manuscript) | Installed capacity by technology after expansion, baseline formulation, Design A | `figures/fig4_design_A_R2.pdf`, `.png` |
| Figure 5(b) (manuscript) | Installed capacity by technology after expansion, baseline formulation, Design B | `figures/fig4_design_B_R2.pdf`, `.png` |
| Figure 5(c) (manuscript) | Installed capacity by technology after expansion, baseline formulation, Design C | `figures/fig4_design_C_R2.pdf`, `.png` |
| Figure 6(a) (manuscript) | Zonal capacity and EPNS, baseline formulation, Design A | `figures/fig5_design_A_R2.pdf`, `.png` |
| Figure 6(b) (manuscript) | Zonal capacity and EPNS, baseline formulation, Design B | `figures/fig5_design_B_R2.pdf`, `.png` |
| Figure 6(c) (manuscript) | Zonal capacity and EPNS, baseline formulation, Design C | `figures/fig5_design_C_R2.pdf`, `.png` |
| Figure 7 (manuscript) | New capacity by zone and technology, extended formulation | `figures/Optimal_Gen_Builts_R2.pdf`, `.png` |
| Figure 8 (manuscript) | New capacity by technology (a), expected annual energy balance (b) and principal outcomes (c), extended formulation | `figures/Opt_Cap_Mix_Ext_R2.pdf`, `.png` |
| Figure 9 (manuscript) | Expected CO2 emissions by technology, extended formulation | `figures/Expected_CO2_R2.pdf`, `.png` |
| Figure 10 (manuscript) | In-sample expected unserved energy of the extended plan in the four shedding-price cases, by zone and by depth | `figures/ShedPrice_shedding_insample_R2.pdf`, `.png` |
| Figure 11 (manuscript) | Unserved energy of the four shedding-price plans on the 8,760 hours of 2018, by bus | `figures/ShedPrice_shedding_oos_buses_R2.pdf`, `.png` |
| Figure S4 (supplement) | Expected unserved energy of the extended plan by zone and stage | `figures/F07_eens_heatmap_R2.pdf`, `.png` |
| Figure S5 (supplement) | Load-shedding severity by zone and penalty tier, full-year hourly re-evaluation on the 8,760 hours of 2018 | `figures/F06_ls_severity_zone_R2.pdf`, `.png` |
| Figure S6 (supplement) | Candidate capacity built by technology and zone in the four shedding-price cases | `figures/ShedPrice_plan_4cases_R2.pdf`, `.png` |
| Figure S7 (supplement) | Siting x network experiment: expected unserved energy and candidate capacity of each cell (F1 re-optimized, F2 Design C units fixed) | `figures/Factorial_siting_network_R2.pdf`, `.png` |

Figures 1 to 4 of the manuscript and Figures S1 to S3 of the Supplementary Materials are unchanged from Round 1
(`tables_figures/manuscript_figures/`).

## R2.5 Runs and solver settings

24 MIP runs are listed as kind `MIP` in `results/RESULTS_INDEX_R2.csv`. Gurobi 12.0.3, 6 threads, Presolve 2,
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
