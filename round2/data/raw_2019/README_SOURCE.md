# Inputs of the 2019 out-of-sample check (D7, decision R2-14, 18 Dec 2026)
Script: Review_Round2/code_R2/d7_2019/fetch_2019_v01.py (result: fetch_2019_result.json). Built inputs: build_2019_inputs_v01.py
-> data_R2/Y2019_oos and data_R2/Y2018_natwind (result: Y2019_oos/build_2019_result.json).

| File | Source | Check |
|---|---|---|
| Turkey_Hourly_Load_2019_actual_IEA.csv (+ raw json) | IEA Real-Time Electricity Tracker, TUR, hourly (EPIAS real-time consumption), https://api.iea.org/rte/demand/timeseries?from=2018-12-31&to=2020-1-1&ISO3=TUR&precision=hour | same request for 2018 reproduces Turkey_Hourly_Load_2018_actual_IEA.csv (max diff 0.05 MW); 2019: 8,760 h, 0 gaps; mean 33,156 MW, peak 45,346 MW (1 Aug 16:00) |
| pvgis_v53_sarah3_39.63_32.62_a35_z0_2019.json (+2018) | PVGIS v5.3 seriescalc, PVGIS-SARAH3 + ERA5, 39.63 N 32.62 E, slope 35, azimuth 0, components | the 2018 request reproduces the model's Solar_Irradiation_1_year.csv: T2m and WS10m identical, irradiance annual 1,901.39 vs 1,901.34 kWh/m2 (0.003%), corr 0.999998, 9 of 4,276 day hours differ by > 1 W/m2. So the model's solar site is 39.63 N 32.62 E (NOT 39.93 N 32.86 E, which the D1 PVGIS comparison used). |
| Turkey_Hourly_Wind_National_2018/2019_EPIAS.csv | Kurucu (2024) Mendeley Data 10.17632/7z3fndwnjv.1, data_final.csv, wind_market + wind_resm (EPIAS) | 8,760 h each, 0 gaps; mean 4,379 (2018) / 4,697 MW (2019) |

Wind: the turbine SCADA record T1.csv (model wind) runs 01 01 2018 00:00 to 31 12 2018 23:50, so 2019 wind uses the national profile with the
step-01 rule (largest hour = 179 MW). The national profile is smoother: 0 zero-output hours (turbine: many), corr with the turbine 0.59 (2018),
mean 70.1 vs 65.1 MW in 2018. Y2018_natwind (2018 with national wind) separates this source effect from the year effect.
