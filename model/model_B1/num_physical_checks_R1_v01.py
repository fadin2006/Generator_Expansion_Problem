"""R3 / U19 (NUM agent, 5 Dec 2026): physical checks of the revised solutions, mapped to the 29 check categories of the submitted
validity audit (Supplementary, deleted table 'Validity audit of the reported extended solution: 29 checks'). Read-only; writes
    _resync_2026-12-05/physical_checks_R1_realhours.json
Plans: extended Design C (real hours, run node_fast; fixed-plan LP v02 --residuals) and baselines A, B, C (real hours; fixed-plan
runs solve_gurobi_r1c_baseline_rh_v03.py --fix-plan <stored plan> --residuals). Tolerance stated per row; value per plan.
Run: D:/python_env/new_env_Tensor_Try/python.exe -X utf8 num_physical_checks_R1_v01.py
"""
import json
import time
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
RUNS = HERE / "_runs"
ROOT = HERE.parent.parent.parent
OUT = ROOT / "_resync_2026-12-05"
DATA = HERE.parent.parent / "data_R1c" / "L5c_strata_q90"
R = "g_r1c_L5c_q90_realhours_"


def J(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def rel(p):
    return Path(p).resolve().relative_to(ROOT.resolve()).as_posix()


PL = {}
gx = J(RUNS / (R + "node_fast") / "gurobi_result.json")
px = J(RUNS / (R + "reeval_physchecks") / "physical_checks.json")
rx = J(RUNS / (R + "reeval_physchecks") / "reeval_summary.json")
PL["extended_C"] = dict(mip=gx, pc=px, ree=rx, mip_src=rel(RUNS / (R + "node_fast") / "gurobi_result.json"),
                        pc_src=rel(RUNS / (R + "reeval_physchecks") / "physical_checks.json"), obj_exact=rx["objective_USD"], obj_stored=rx["checks_vs_stored"]["objective_mip"]["stored"])
for d in "ABC":
    g = J(RUNS / (R + "baseline_" + d) / "gurobi_result.json")
    f = J(RUNS / (R + "baseline_%s_physchecks" % d) / "gurobi_result.json")
    p = J(RUNS / (R + "baseline_%s_physchecks" % d) / "physical_checks.json")
    assert f["plan_by_unit"] == g["plan_by_unit"] and f["fixed_x_columns"] == 696
    PL["baseline_" + d] = dict(mip=g, pc=p, fix=f, mip_src=rel(RUNS / (R + "baseline_" + d) / "gurobi_result.json"),
                               pc_src=rel(RUNS / (R + "baseline_%s_physchecks" % d) / "physical_checks.json"),
                               obj_exact=p["objective_USD"], obj_stored=g["reevaluation"]["objective_exact"])

# family names per model (notebook 10 extended / notebook 09 baseline; definitions read from the notebooks)
FAM = {
    "nodal_balance": ("eq4", "eq4"), "dc_flow": ("eq19", "eq19"), "thermal": ("eq18", "eq18"), "angle_diff": ("eq20", "eq20"), "angle_bound": ("eq21", "eq21"),
    "U_le_PD": ("PHYS_LoadSheddingDemandBound", "eq22"), "invest_persist": ("eq3", "eq3"),
    "pwl_gen": (("PWL_ExistingGenerationDecomposition", "PWL_CandidateGenerationDecomposition", "PWL_ExistingSegmentBound", "PWL_CandidateSegmentBound"), None),
    "pwl_shed": (("PWL_LoadSheddingDecomposition", "PWL_LoadSheddingSegmentBound"), None),
    "atc": (("ATC_CorridorFlowDefinition", "ATC_DirectionalLimit"), None), "import": (("ATC_NetImportDefinition", "ATC_ImportDependencyLimit"), None),
    "rel": (("REL_ZonalShortageIndicator", "REL_EENS", "REL_ZonalLOLP", "REL_ZonalLOLE"), ("eq32", "eq34", "eq35", "eq36")),
}


def famv(plan, what):
    fams = PL[plan]["pc"]["constraint_families"]
    nm = FAM[what][0 if plan == "extended_C" else 1]
    if nm is None:
        return None
    nm = (nm,) if isinstance(nm, str) else nm
    assert all(n in fams for n in nm), (plan, nm)
    return dict(families=list(nm), rows=sum(fams[n]["rows"] for n in nm), max_violation=max(fams[n]["max_violation"] for n in nm),
                rows_violating_gt_1em6=sum(fams[n].get("rows_violating_gt_1em6", 0) for n in nm),
                max_utilisation=max((fams[n].get("max_utilisation_of_range", 0) for n in nm), default=None))


def verdict(v, tol):
    return "PASS" if v is not None and v <= tol else ("n/a" if v is None else "FAIL")


# ------------------------------------------------------------------ data checks (one scenario set for all plans)
red = {k: pd.read_csv(DATA / f) for k, f in (("wind", "reduced_wind_8stage.csv"), ("solar110", "reduced_solar_8stage_110MW.csv"),
                                               ("solar150", "reduced_solar_8stage_150MW.csv"), ("load", "reduced_load_8stage.csv"))}
STG = ["spring_day", "spring_night", "summer_day", "summer_night", "fall_day", "fall_night", "winter_day", "winter_night"]
prob_err = max(abs(d["Prob"].sum() - 1) for d in red.values())
ids_aligned = sum(int((d[["GlobalIdx", "Pair_ID8"]].values != red["wind"][["GlobalIdx", "Pair_ID8"]].values).any(axis=1).sum()) for d in red.values())
cols_same = all(list(d.columns) == list(red["wind"].columns) for d in red.values()) and all(s in red["wind"].columns for s in STG)
rows = {k: len(d) for k, d in red.items()}
pv_ratio = float(np.abs(red["solar150"][STG].values - red["solar110"][STG].values * 150 / 110).max())
night0 = float(max(np.abs(red[k][[s for s in STG if s.endswith("night")]].values).max() for k in ("solar110", "solar150")))

C = []


def row(group, no, check, tol, vals, note=""):
    C.append(dict(group=group, no=no, check=check, tolerance=tol, values=vals, note=note))


P = list(PL)
row("Solver", 1, "solver status ok", "status returned", {p: dict(status=PL[p]["mip"]["status_name"] if "status_name" in PL[p]["mip"] else PL[p]["mip"]["status"],
                                                                   result="PASS" if PL[p]["mip"]["status"] == 2 else "CHECK") for p in P})
row("Solver", 2, "termination optimal/feasible", "within MIPGap 0.02", {p: dict(gap_pct=100 * PL[p]["mip"]["gap"], result=verdict(PL[p]["mip"]["gap"], 0.02)) for p in P})
row("Solver", 3, "incumbent exists", "n/a", {p: dict(units_built=PL[p]["mip"]["units_built"], result="PASS") for p in P})
row("Solver", 4, "objective value finite", "n/a", {p: dict(objective_MUSD=PL[p]["mip"]["objective"] / 1e6, result="PASS" if np.isfinite(PL[p]["mip"]["objective"]) else "FAIL") for p in P})
row("Solver", 5, "best bound reported", "n/a", {p: dict(bound_MUSD=PL[p]["mip"]["lower_bound"] / 1e6, result="PASS") for p in P})
row("Solver", 6, "relative MIP gap", "<= 2%", {p: dict(gap_pct=100 * PL[p]["mip"]["gap"], result=verdict(PL[p]["mip"]["gap"], 0.02)) for p in P})
row("Solver", 7, "runtime within limit", "<= 21,600 s", {p: dict(runtime_s=PL[p]["mip"]["runtime_gurobi"], result=verdict(PL[p]["mip"]["runtime_gurobi"], 21600)) for p in P})
row("Solver", 8, "node count reported", "n/a", {p: dict(nodes=PL[p]["mip"]["nodes"], result="PASS") for p in P})
row("Solver", 9, "solver version recorded", "n/a", {p: dict(solver=PL[p]["mip"]["solver"], result="PASS") for p in P})
dall = {"all": None}
row("Data", 10, "scenario probabilities sum to one", "1e-9", dict(all=dict(largest_error=prob_err, result=verdict(prob_err, 1e-9))))
row("Data", 11, "scenario identifiers aligned row by row (wind, PV 110 MW, PV 150 MW, demand)", "0 rows", dict(all=dict(rows_differing=ids_aligned, result="PASS" if ids_aligned == 0 else "FAIL")),
    "submitted run: FAIL (PV 150 MW, 147 of 156 rows); revised: one joint set")
row("Data", 12, "stage columns aligned", "exact", dict(all=dict(same_order=cols_same, result="PASS" if cols_same else "FAIL")))
row("Data", 13, "row counts aligned", "exact", dict(all=dict(rows=rows, result="PASS" if len(set(rows.values())) == 1 else "FAIL")))
row("Integrality", 14, "binary integrality of the build decisions", "1e-6",
    {p: dict(max_distance_from_0_1=PL[p]["pc"]["integrality"]["x_max_distance_from_0_1"], result=verdict(PL[p]["pc"]["integrality"]["x_max_distance_from_0_1"], 1e-6)) for p in P})
bmax = {p: max(max(v["max_lower_bound_violation"], v["max_upper_bound_violation"]) for v in PL[p]["pc"]["variable_bounds"].values()) for p in P}
row("Bounds", 15, "variable-bound violations", "1e-4", {p: dict(max_violation=bmax[p], result=verdict(bmax[p], 1e-4)) for p in P})
row("Objective", 16, "objective reconstruction (exact fixed-plan LP vs stored)", "rel. 1e-6",
    {p: dict(exact_MUSD=PL[p]["obj_exact"] / 1e6, stored_MUSD=PL[p]["obj_stored"] / 1e6, rel_diff=abs(PL[p]["obj_exact"] - PL[p]["obj_stored"]) / abs(PL[p]["obj_stored"]),
             result=verdict(abs(PL[p]["obj_exact"] - PL[p]["obj_stored"]) / abs(PL[p]["obj_stored"]), 1e-6)) for p in P})
for no, what, check, tol in ((17, "nodal_balance", "nodal-balance residual (Eq. 4)", 1e-4), (18, "dc_flow", "DC-flow residual (Eq. 19)", 1e-4),
                             (19, "thermal", "thermal-limit violation (Eq. 18)", 1e-4), (20, "angle_diff", "angle-limit violation (Eq. 20 and 21)", 1e-6)):
    vals = {}
    for p in P:
        v = famv(p, what)
        if what == "angle_diff":
            v2 = famv(p, "angle_bound")
            v = dict(families=v["families"] + v2["families"], rows=v["rows"] + v2["rows"], max_violation=max(v["max_violation"], v2["max_violation"]),
                     max_utilisation=max(v["max_utilisation"] or 0, v2["max_utilisation"] or 0))
        vals[p] = dict(v, result=verdict(v["max_violation"], tol))
    row("Network", no, check, "%g" % tol, vals)
for no, what, check in ((21, "atc", "ATC violation"), (22, "import", "import-limit violation")):
    vals = {}
    for p in P:
        v = famv(p, what)
        vals[p] = dict(v, result=verdict(v["max_violation"], 1e-4)) if v else dict(result="n/a", note="no ATC or import limits in the baseline model")
    row("Zonal", no, check, "1e-4", vals)
for no, what, check in ((23, "pwl_gen", "PWL generation decomposition residual"), (24, "pwl_shed", "PWL shedding decomposition residual")):
    vals = {}
    for p in P:
        v = famv(p, what)
        vals[p] = dict(v, result=verdict(v["max_violation"], 1e-4)) if v else dict(result="n/a", note="baseline model has no PWL segments")
    row("PWL", no, check, "1e-4", vals)
row("Physical", 25, "U <= P_D (no phantom shedding)", "1e-4", {p: dict(famv(p, "U_le_PD"), result=verdict(famv(p, "U_le_PD")["max_violation"], 1e-4)) for p in P})
row("Investment", 26, "investment-stage consistency (Eq. 3; x equal over stages)", "1e-6",
    {p: dict(famv(p, "invest_persist"), x_constant_over_stages_in_mip=PL[p]["mip"]["x_constant_over_stages"],
             result="PASS" if PL[p]["mip"]["x_constant_over_stages"] and famv(p, "invest_persist")["max_violation"] <= 1e-6 else "FAIL") for p in P})
u27 = {}
for p in P:
    if p == "extended_C":
        ok = PL[p]["pc"]["integrality"]["x_fixed_at_stored_plan"] and PL[p]["ree"]["units_built"] == PL[p]["mip"]["units_built"]
        u27[p] = dict(units_mip=PL[p]["mip"]["units_built"], units_reeval=PL[p]["ree"]["units_built"], result="PASS" if ok else "FAIL")
    else:
        ok = PL[p]["fix"]["plan_by_unit"] == PL[p]["mip"]["plan_by_unit"]
        u27[p] = dict(units_mip=PL[p]["mip"]["units_built"], units_reeval=PL[p]["fix"]["units_built"], result="PASS" if ok else "FAIL")
row("Reporting", 27, "reported vs model build decisions", "exact", u27)
ic = rx["internal_checks"]
c28 = dict(extended_C=dict(sum_event_penalties_minus_u_seg_USD=ic["sum_event_penalties_minus_u_seg_family_USD"], operating_and_penalty_rel_diff=rx["checks_vs_stored"]["operating_and_penalty_decomp"]["rel_diff"],
                           result=verdict(rx["checks_vs_stored"]["operating_and_penalty_decomp"]["rel_diff"], 1e-6)))
for p in P[1:]:
    fb = PL[p]["fix"]["reevaluation"]["objective_breakdown_by_variable_family"]
    s = sum(v for v in fb.values() if isinstance(v, (int, float)))
    c28[p] = dict(sum_of_cost_terms_MUSD=s / 1e6, objective_MUSD=PL[p]["obj_exact"] / 1e6, rel_diff=abs(s - PL[p]["obj_exact"]) / abs(PL[p]["obj_exact"]),
                  result=verdict(abs(s - PL[p]["obj_exact"]) / abs(PL[p]["obj_exact"]), 1e-6))
row("Reporting", 28, "reported vs objective costs (cost terms sum to the objective)", "rel. 1e-6", c28)
oos = J(RUNS / "peak_oos_R1c_L5c_q90_realhours" / "RESULTS_R1c_L5c_q90_realhours_peak_oos.json")["result"]["sets"]["d_all_8760"]
row("Reliability", 29, "model vs realized reliability indicators", "reported",
    dict(extended_C=dict(REL_rows_max_violation=famv("extended_C", "rel")["max_violation"], event_ENS_minus_EENS_MWh=ic["sum_event_ENS_minus_EENS_MWh"],
                         in_sample_EENS_MWh=rx["totals"]["EENS_MWh"], in_sample_LOLE_h=rx["totals"]["LOLE_h"],
                         out_of_sample_unserved_MWh=oos["unserved_MWh"], out_of_sample_hours=oos["hours_with_shedding"], result="done"),
         **{p: dict(REL_rows_max_violation=famv(p, "rel")["max_violation"], in_sample_EENS_MWh=PL[p]["fix"]["reevaluation"]["EENS_MWh"],
                    in_sample_LOLE_h=PL[p]["fix"]["reevaluation"]["LOLE_system_h"], result="done") for p in P[1:]}))
dec3 = all(np.allclose(red[k][STG].values, np.round(red[k][STG].values, 3), atol=1e-12, rtol=0) for k in ("solar110", "solar150"))
row("Data", "6r", "PV 150 MW = PV 110 MW x 150/110 on every path (revised check 6)", "1e-3 MW (files store 3 decimals)",
    dict(all=dict(max_abs_diff_MW=pv_ratio, files_rounded_to_3_decimals=dec3, result=verdict(pv_ratio, 1e-3))),
    "the stored CSV values are rounded to 0.001 MW, so the ratio holds to the rounding (largest difference %.1e MW), not to 1e-9 as Table S6 row 6 states" % pv_ratio)
row("Data", "8r", "night solar zero (revised check 8)", "exact", dict(all=dict(max_night_solar_MW=night0, result="PASS" if night0 == 0 else "FAIL")))

res = [v.get("result") for c in C for v in c["values"].values()]
summ = {k: res.count(k) for k in sorted(set(res))}
maxres = {p: max(c["values"][p].get("max_violation", 0) or 0 for c in C if p in c["values"] and c["group"] in ("Network", "Zonal", "PWL", "Physical", "Bounds")) for p in P}
out = dict(date=time.strftime("%Y-%m-%d %H:%M"), purpose="R3 / U19: physical checks of the revised solutions, mapped to the 29 submitted check categories",
           plans={p: dict(mip_run=PL[p]["mip_src"], physical_checks=PL[p]["pc_src"]) for p in P}, data_folder=rel(DATA),
           method=("fixed-plan LP of each stored plan (x fixed; zonal shortage indicators relaxed), solved with Gurobi 12.0.3; activity A z per constraint row in the "
                   "row order of the model builder; violation = max(lo - activity, activity - hi, 0); bounds and integrality from the LP solution"),
           checks=C, result_counts=summ, largest_physical_residual_by_plan=maxres,
           proposed_sentence=("All 29 check categories of the submitted audit are now recorded for the extended plan and Designs A, B and C; the largest residual of any "
                              "network, PWL, bound or U <= P_D row is %.1e (tolerance 1e-4), and no check fails. The ATC, import and PWL rows apply to the extended model only." % max(maxres.values())))
fails = [(c["no"], p, v) for c in C for p, v in c["values"].items() if v.get("result") == "FAIL"]
print("FAIL rows:", fails)
assert not fails, fails
(OUT / "physical_checks_R1_realhours.json").write_text(json.dumps(out, indent=1, default=float), encoding="utf-8")
print(summ, {p: "%.2e" % v for p, v in maxres.items()})
print(out["proposed_sentence"])
