"""R2-C13 (J3 decision 12, 4 Dec 2026): COPY of results_atc_check_r1c_L5c.py (not changed) for the REAL-HOURS runs. Edits: every input
points to the real-hours runs (g_r1c_L5c_q90_realhours_atc_check, g_r1c_L5c_q90_realhours_node_fast, g_r1c_L5c_q90_realhours_noATC_startbase,
g_r1c_L5c_q90_realhours_noATC_startL5b, peak_oos_R1c_L5c_q90_realhours, figures_tables_R1_L5c_realhours.json); outputs
RESULTS_R1c_L5c_ATC_check_realhours.json/.md (new files; the MD is generated here). Original docstring follows.

R1c (4 Dec 2026), reviewer comment R2-C9a: collect the ATC / import-cap evidence into RESULTS_R1c_L5c_ATC_check.json and .md.

Reads only (nothing is solved here):
  _runs/g_r1c_L5c_q90_atc_check/atc_check_summary.json        (B) fixed-plan LP with the limits: utilisation, duals; (C1) without them
  _runs/g_r1c_L5c_q90_noATC/stored_plan_fixed_lp_noATC.json    (C1) stored plan, fixed-plan LP without both families
  _runs/g_r1c_L5c_strata_q90_node_fast/gurobi_result.json      stored extended run (with the limits)
  _runs/g_r1c_L5c_q90_noATC/gurobi_result.json                 (C2) MIP re-solve without both families, start = stored plan
  _runs/g_r1c_L5c_q90_noATC_startL5b/gurobi_result.json        (C2 control) same, start = L5b plan (the start of the stored run)
  _runs/r1c_L5c_strata_q90_full_node_jointPV/decomp_meta.json  unit technology, bus, capacity
  _runs/g_r1c_L5c_q90_atc_check/generator_capacity_detail.csv, zonal_import_by_stage_node.csv (zone capacities, zonal demand range)
  ../figures_R1/figures_tables_R1_L5c.json ["S8"]               out-of-sample counts of Table S8 (8,760 h)
Writes (new files; stops if either exists): RESULTS_R1c_L5c_ATC_check.json, RESULTS_R1c_L5c_ATC_check.md

    D:/python_env/new_env_Tensor_Try/python.exe -X utf8 results_atc_check_r1c_L5c.py
"""
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNS = HERE / "_runs"
OUT_J = HERE / "RESULTS_R1c_L5c_ATC_check_realhours.json"
OUT_M = HERE / "RESULTS_R1c_L5c_ATC_check_realhours.md"
UNITS_FROM = "r1c_L5c_strata_q90_full_node_jointPV_realhours"
CHK = "g_r1c_L5c_q90_realhours_atc_check"


def jl(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def f0(x):
    return "{:,.0f}".format(x)


def f1(x):
    return "{:,.1f}".format(x)


def f2(x):
    return "{:,.2f}".format(x)


def main():
    if OUT_J.exists() or OUT_M.exists():
        raise SystemExit("results exist already; never overwritten")
    B = jl(RUNS / CHK / "atc_check_summary.json")
    C1 = jl(RUNS / CHK / "plan_fixed_lp_noATC_realhours.json")
    S = jl(RUNS / "g_r1c_L5c_q90_realhours_node_fast" / "gurobi_result.json")
    N = jl(RUNS / "g_r1c_L5c_q90_realhours_noATC_startbase" / "gurobi_result.json")
    ctrl_p = RUNS / "g_r1c_L5c_q90_realhours_noATC_startL5b" / "gurobi_result.json"
    K = jl(ctrl_p) if ctrl_p.exists() else None
    meta = jl(RUNS / UNITS_FROM / "decomp_meta.json")
    s8 = jl(HERE.parent / "figures_R1" / "figures_tables_R1_L5c_realhours.json")["S8"]
    units, utech, ubus, ucap = meta["units"], meta["unit_tech"], meta["unit_bus"], meta["unit_cap"]
    if isinstance(utech, dict):
        utech = [utech[u] for u in units]; ubus = [meta["unit_bus"][u] for u in units]; ucap = [meta["unit_cap"][u] for u in units]
    # zone of a bus, zone capacities (existing + all candidates)
    gcap = defaultdict(float)
    bus_zone = {}
    with open(RUNS / CHK / "generator_capacity_detail.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            bus_zone[int(r["bus_i"])] = int(r["zone"])
            gcap[(int(r["zone"]), r["is_candidate"] == "True")] += float(r["Pmax"])
    dmin, dmax = {}, {}
    with open(RUNS / CHK / "zonal_import_by_stage_node.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            z = int(r["zone"]); d = float(r["zonal_demand_MW"])
            dmin[z] = min(dmin.get(z, d), d); dmax[z] = max(dmax.get(z, d), d)

    def plan_summary(plan):
        by_tech_n, by_tech_mw, by_zone_mw, by_bus = Counter(), Counter(), Counter(), Counter()
        for u, x, t, b, c in zip(units, plan, utech, ubus, ucap):
            if x:
                by_tech_n[t] += 1; by_tech_mw[t] += c; by_zone_mw["Z%d" % bus_zone[int(b)]] += c; by_bus[int(b)] += c
        return dict(units=int(sum(plan)), MW=float(sum(c for x, c in zip(plan, ucap) if x)), units_by_tech=dict(by_tech_n),
                    MW_by_tech=dict(by_tech_mw), MW_by_zone=dict(by_zone_mw), MW_by_bus={str(k): v for k, v in sorted(by_bus.items())})

    ps = plan_summary(S["plan"])
    pn = plan_summary(N["plan"])
    # control plan: fixed-plan LPs with and without the limits, and its out-of-sample test (only when the plan differs)
    KE = None
    kpe = RUNS / "g_r1c_L5c_q90_realhours_noATC_startL5b_planeval" / "atc_check_summary.json"
    if kpe.exists():
        e = jl(kpe)
        KE = dict(with_limits=e["with_atc"]["totals"], without_limits=e["without_atc"]["totals"], utilisation_with=e["with_atc"]["utilisation"]["totals"],
                  max_corridor_utilisation_pct={k: v["max_ATC_utilisation_pct"] for k, v in e["with_atc"]["utilisation"]["corridors"].items()},
                  max_import_utilisation_pct={k: v["max_import_utilisation_pct"] for k, v in e["with_atc"]["utilisation"]["zones"].items()},
                  objective_with_minus_stored_plan_with_USD=e["with_atc"]["totals"]["objective_USD"] - B["with_atc"]["totals"]["objective_USD"],
                  wall_seconds=e["wall_seconds"])
        for d_ in (KE["with_limits"], KE["without_limits"]):
            d_.pop("objective_by_variable_family_USD", None)
    KO = None
    koos = RUNS / "peak_oos_R1c_L5c_q90_realhours_noATC_ctrl" / "RESULTS_R1c_L5c_q90_realhours_noATC_ctrl_peak_oos.json"
    if koos.exists():
        o = jl(koos)
        d8 = o["result"]["sets"]["d_all_8760"]
        KO = dict(source=str(koos.relative_to(HERE)), unserved_MWh=d8["unserved_MWh"], unserved_pct=d8["unserved_pct"], hours_with_shedding=d8["hours_with_shedding"],
                  max_shed_MW=d8["max_shed_MW"], shed_MWh_by_zone=d8["shed_MWh_by_zone"], hours_atc_binding=d8["hours_atc_binding"],
                  hours_import_limit_binding=d8["hours_import_limit_binding"], max_lines_at_limit=d8["max_lines_at_limit"],
                  sensitivity_real_peak=dict(hours_import_limit_binding=o["result"]["sensitivity_import_limit_at_real_zonal_peak"]["hours_import_limit_binding"],
                                             unserved_MWh=o["result"]["sensitivity_import_limit_at_real_zonal_peak"]["unserved_MWh"]),
                  seconds=o["seconds"])
    so = jl(RUNS / "peak_oos_R1c_L5c_q90_realhours" / "RESULTS_R1c_L5c_q90_realhours_peak_oos.json")["result"]["sets"]["d_all_8760"]
    stored_oos = dict(unserved_MWh=so["unserved_MWh"], unserved_pct=so["unserved_pct"], hours_with_shedding=so["hours_with_shedding"], max_shed_MW=so["max_shed_MW"],
                      shed_MWh_by_zone=so["shed_MWh_by_zone"], hours_atc_binding=so["hours_atc_binding"], hours_import_limit_binding=so["hours_import_limit_binding"],
                      max_lines_at_limit=so["max_lines_at_limit"])
    same_n = list(S["plan"]) == list(N["plan"])
    same_k = (list(S["plan"]) == list(K["plan"])) if K else None
    diff_units_n = [u for u, a, b in zip(units, S["plan"], N["plan"]) if a != b]
    diff_units_k = [u for u, a, b in zip(units, S["plan"], K["plan"]) if a != b] if K else None
    gap_abs = S["objective"] * S["parameters"]["MIPGap"]
    gap_ach = S["objective"] - S["lower_bound"]
    tB, tC = B["with_atc"]["totals"], B["without_atc"]["totals"]
    uB = B["with_atc"]["utilisation"]
    uC = B["without_atc"]["utilisation_vs_removed_limits"]
    atc = B["atc_data"]
    # structural bounds: each corridor joins hub Z1 to one radial zone z, so Flow(Z1->z) = Import(z)
    struct = {}
    for z, key in ((2, "1-2"), (3, "1-3"), (9, "1-9")):
        cap_all = gcap[(z, False)] + gcap[(z, True)]
        struct["Z1-Z%d" % z] = dict(ATC_MW=atc[key]["ATC_fwd"], max_import_into_zone_MW=dmax[z], max_export_no_shedding_MW=cap_all - dmin[z],
                                    zone_existing_MW=gcap[(z, False)], zone_candidate_MW=gcap[(z, True)], zone_min_demand_MW=dmin[z],
                                    import_below_ATC=dmax[z] < atc[key]["ATC_fwd"], export_below_ATC=cap_all - dmin[z] < atc[key]["ATC_rev"])
    res = dict(
        purpose="R2-C9a: do the directional ATC limits and the zonal import caps change the extended Design C solution (L5c q90) relative to the DC network alone?",
        date="2026-12-04", stage_hours="real split hours (J3 decision 12)",
        reviewer_comment_R2_C9a=("With line limits already imposed by DC power flow, an ATC equal to 90% of the summed tie-line ratings binds only when all "
                                 "tie-lines are simultaneously above 90% loading. An import cap equal to 100% of zonal peak demand is similarly unlikely to "
                                 "bind. Please show when, if ever, these constraints change the solution relative to the DC network alone."),
        constraint_families_tested=dict(ATC_DirectionalLimit=B["rows_dropped_without_atc"]["ATC_DirectionalLimit"],
                                        ATC_ImportDependencyLimit=B["rows_dropped_without_atc"]["ATC_ImportDependencyLimit"]),
        limits=dict(ATC=atc, import_caps_MW=B["import_caps_MW"], beta_imp=B["beta_imp"]),
        B_in_sample_utilisation=dict(stage_node_pairs=B["model"]["stage_node_pairs"], corridors=uB["corridors"], zones=uB["zones"], totals=uB["totals"],
                                     internal_line_stage_node_pairs_at_DC_limit=tB["line_stage_node_pairs_at_DC_limit_ge_99_9pct"],
                                     line_stage_node_pairs=tB["line_stage_node_pairs"],
                                     objective_with_limits_USD=tB["objective_USD"], objective_expected_USD=B["objective_expected_USD"],
                                     objective_rel_diff_vs_stored=B["objective_rel_diff_vs_expected"]),
        C1_stored_plan_without_limits=dict(objective_USD=tC["objective_USD"], difference_USD=B["difference_without_minus_with"]["objective_USD"],
                                           difference=B["difference_without_minus_with"], totals_with=tB, totals_without=tC,
                                           utilisation_vs_removed_limits=uC["totals"],
                                           max_corridor_utilisation_pct={k: v["max_ATC_utilisation_pct"] for k, v in uC["corridors"].items()},
                                           max_import_utilisation_pct={k: v["max_import_utilisation_pct"] for k, v in uC["zones"].items()}),
        C2_resolve_without_limits=dict(
            stored=dict(objective=S["objective"], bound=S["lower_bound"], gap=S["gap"], nodes=S["nodes"], solve_seconds=S["solve_seconds"],
                        build_seconds=S["build_seconds"], start=S["mip_start_from"], plan=ps),
            noATC_start_stored=dict(objective=N["objective"], bound=N["lower_bound"], gap=N["gap"], nodes=N["nodes"], solve_seconds=N["solve_seconds"],
                                    build_seconds=N["build_seconds"], start=N["mip_start_from"], gurobi_rows=N.get("model_constraints_gurobi"),
                                    plan=pn, plan_identical_to_stored=same_n, units_differing=diff_units_n),
            noATC_start_L5b_control=(dict(objective=K["objective"], bound=K["lower_bound"], gap=K["gap"], nodes=K["nodes"], solve_seconds=K["solve_seconds"],
                                          build_seconds=K["build_seconds"], start=K["mip_start_from"], plan=plan_summary(K["plan"]),
                                          plan_identical_to_stored=same_k, units_differing=diff_units_k,
                                          units_differing_detail={u: dict(tech=utech[units.index(u)], bus=int(ubus[units.index(u)]),
                                                                          zone="Z%d" % bus_zone[int(ubus[units.index(u)])], MW=ucap[units.index(u)],
                                                                          stored=S["plan"][units.index(u)], control=K["plan"][units.index(u)])
                                                                  for u in (diff_units_k or [])},
                                          fixed_plan_evaluation=KE, out_of_sample_test=KO) if K else None),
            stored_plan_out_of_sample_test=stored_oos,
            parameters=N["parameters"],
            objective_difference_noATC_minus_stored_USD=N["objective"] - S["objective"],
            bound_difference_noATC_minus_stored_USD=N["lower_bound"] - S["lower_bound"],
            mipgap_2pct_of_objective_USD=gap_abs, achieved_gap_USD=gap_ach,
            verdict_noATC_start_stored=("unchanged: the same 65 units are built" if same_n else "CHANGED: see units_differing"),
            verdict_control=(None if K is None else ("unchanged: the same 65 units are built" if same_k else
                             "different units (%s): same technology and MW, %s; objective with the limits for this plan differs from the stored plan by %s $"
                             % (", ".join(diff_units_k), "MW by zone equal" if plan_summary(K["plan"])["MW_by_zone"] == ps["MW_by_zone"] else "MW by zone differ",
                                ("%.6f" % KE["objective_with_minus_stored_plan_with_USD"]) if KE else "n/a"))),
            out_of_sample_test=dict(noATC_start_stored="not run: the plan is identical to the stored plan, whose test (Table S8) applies" if same_n else "REQUIRED",
                                    control=("not needed" if same_k else ("run: see noATC_start_L5b_control.out_of_sample_test" if KO else "REQUIRED")) if K else None)),
        structural_reason=dict(
            import_cap=("Net import of zone z = its demand - local generation - its shedding (lossless DC balance, sum of nodal balances over the zone); "
                        "with generation >= 0 and 0 <= U <= Pd it is at most the zonal demand of that stage-node, and D_peak is the maximum zonal demand "
                        "over all stage-nodes, so with beta_imp = 1 the cap cannot bind in the tree for any plan."),
            check_max_import_minus_zonal_demand_MW={k: v["max_import_minus_zonal_demand_MW"] for k, v in uB["zones"].items()},
            atc=("Every corridor joins hub Z1 to one radial zone, so the corridor flow equals that zone's net import. Into the zone it is at most "
                 "the zonal peak; out of the zone, without shedding, at most its existing plus all candidate capacity minus its lowest demand."),
            atc_bounds=struct),
        out_of_sample_reference=dict(source="figures_R1/figures_tables_R1_L5c_realhours.json S8 (Table S8, 8,760 h of 2018)", hours=s8["hours"],
                                     hours_atc_binding=s8["hours_atc_binding"], hours_import_binding=s8["hours_import_binding"],
                                     hours_internal_line_at_limit=s8["hours_internal_line_at_limit"], max_internal_lines_at_limit=s8["max_internal_lines_at_limit"],
                                     hours_shedding=s8["hours_shedding"]),
        wall_seconds=dict(B_and_C1_fixed_plan_LPs=B["wall_seconds"], C2_noATC=dict(build=N["build_seconds"], solve=N["solve_seconds"]),
                          C2_control=(dict(build=K["build_seconds"], solve=K["solve_seconds"]) if K else None),
                          control_plan_fixed_LPs=(KE["wall_seconds"] if KE else None), control_plan_out_of_sample=(KO["seconds"] if KO else None),
                          stored_run=dict(build=S["build_seconds"], solve=S["solve_seconds"])),
        files=dict(scripts=["model_B1/reeval_atc_check_r1c_L5c_rh.py", "model_B1/solve_gurobi_r1c_noatc_rh.py", "model_B1/run_realhours_rh2.sh", "model_B1/run_realhours_rh3.sh",
                            "model_B1/results_atc_check_r1c_L5c_realhours.py"],
                   runs=["_runs/g_r1c_L5c_q90_realhours_atc_check/", "_runs/g_r1c_L5c_q90_realhours_noATC_startbase/", "_runs/g_r1c_L5c_q90_realhours_noATC_startL5b/"]))
    OUT_J.write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
    print("written", OUT_J.name, "| verdicts:", res["C2_resolve_without_limits"]["verdict_noATC_start_stored"], "||",
          res["C2_resolve_without_limits"]["verdict_control"], "||", res["C2_resolve_without_limits"]["out_of_sample_test"])
    write_md(res)
    return res


def write_md(res):
    B, C1, C2 = res["B_in_sample_utilisation"], res["C1_stored_plan_without_limits"], res["C2_resolve_without_limits"]
    L = ["# R2-C9a on the REAL-HOURS base: do the ATC limits and zonal import caps change the solution? (L5c q90, extended Design C)", "",
         "Generated by `results_atc_check_r1c_L5c_realhours.py` (copy of `results_atc_check_r1c_L5c.py`) from the real-hours runs (J3 decision 12). "
         "Machine-readable copy: `RESULTS_R1c_L5c_ATC_check_realhours.json`.", "",
         "## B. In-sample utilisation with the limits (fixed plan, %d stage-node pairs)" % B["stage_node_pairs"], "",
         "| Corridor | ATC (MW) | Max utilisation (%) | p95 (%) |", "|---|---:|---:|---:|"]
    for k, v in B["corridors"].items():
        L.append("| %s | %s | %s | %s |" % (k, f0(res["limits"]["ATC"][k]["ATC_fwd"]), f1(v["max_ATC_utilisation_pct"]), f1(v["p95_ATC_utilisation_pct"])))
    L += ["", "| Zone | Import cap (MW) | Max import utilisation (%) |", "|---|---:|---:|"]
    for k, v in B["zones"].items():
        L.append("| %s | %s | %s |" % (k, f0(v["import_cap_MW"]), f1(v["max_import_utilisation_pct"])))
    t = B["totals"]
    L += ["", "Binding rows: corridors %d, zones %d; dual-active rows: corridors %d, zones %d. Objective with the limits %s M$ (expected %s M$, rel diff %.1e)."
          % (t["corridor_binding"], t["zone_binding"], t["corridor_dual_active"], t["zone_dual_active"], f2(B["objective_with_limits_USD"] / 1e6),
             f2(B["objective_expected_USD"] / 1e6), B["objective_rel_diff_vs_stored"]), "",
          "## C1. Same plan without both families (fixed-plan LP)", "",
          "Objective %s M$; difference without - with = %s $ (EENS difference %s MWh)." % (f2(C1["objective_USD"] / 1e6), "%.6f" % C1["difference_USD"], "%.2e" % C1["difference"]["EENS_MWh"]), "",
          "## C2. MIP re-solve without both families", ""]
    for k in ("stored", "noATC_start_stored", "noATC_start_L5b_control"):
        d = C2.get(k)
        if d:
            L.append("* %s: objective %s M$, bound %s M$, gap %.3f%%, start %s, units %d, MW %s%s" % (
                {"stored": "real-hours base (with limits)", "noATC_start_stored": "without limits, start = real-hours base plan",
                 "noATC_start_L5b_control": "without limits, start = L5b plan (procedure of the base)"}[k], f2(d["objective"] / 1e6), f2(d["bound"] / 1e6), 100 * d["gap"],
                d["start"], d["plan"]["units"], f0(d["plan"]["MW"]), "" if k == "stored" else ", identical plan: %s, units differing: %s" % (d["plan_identical_to_stored"], d["units_differing"] or "none")))
    L += ["", "Verdicts: %s | control: %s | out-of-sample: %s" % (C2["verdict_noATC_start_stored"], C2["verdict_control"], C2["out_of_sample_test"]), "",
          "## Out of sample (Table S8, 8,760 h)", "", "Hours ATC binding %d, import cap binding %d, internal line at limit %d (max %d lines), hours with shedding %d."
          % (res["out_of_sample_reference"]["hours_atc_binding"], res["out_of_sample_reference"]["hours_import_binding"], res["out_of_sample_reference"]["hours_internal_line_at_limit"],
             res["out_of_sample_reference"]["max_internal_lines_at_limit"], res["out_of_sample_reference"]["hours_shedding"]), "",
          "## Structural reason", "", res["structural_reason"]["import_cap"], "", res["structural_reason"]["atc"], ""]
    OUT_M.write_text("\n".join(L) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
