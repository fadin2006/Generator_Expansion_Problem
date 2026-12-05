# Note on scaling and normalization steps in the GEP data pipeline

Date: 2026-10-29. Verified against the project notebooks (01 data preparation, 02 Gaussian copula,
03 sample vectors, 04 scenario reduction, 05 bus evaluation and zone ranking, 08 optimization model).

## Purpose

Several steps of the pipeline rescale quantities, and they are easy to confuse. This note states, for
each step, what is rescaled, how, and why, so that the scenario-generation chain (copula and
reduction) is not mixed up with the network-side steps (bus assignment, load-bus mapping and the
DC power flow).

## 1. Scenario-generation chain (notebooks 02, 03, 04)

**Only one normalization is used: group-wise min-max scaling of the path vectors before scenario
reduction (notebook 04).**

- Each path is a 24-component vector: the solar, wind and demand values of its eight selected
  representative states (8 splits x 3 variables).
- One minimum and one maximum per variable are taken over all 6,561 paths and all eight splits.
  Every solar component is rescaled with the solar pair, every wind component with the wind pair and
  every demand component with the demand pair. The normalization is therefore *variable-wise*
  (group-wise), not split-wise: the seasonal and day/night profile of each variable inside the path
  vector is preserved and only the overall scale is mapped to [0, 1].
- The purpose is to bring the three variables to a common scale so that demand, whose values are an
  order of magnitude larger than the renewable outputs, does not dominate the Euclidean distance used
  by the Kantorovich (Wasserstein-1) reduction.
- Since every component lies in [0, 1], the Euclidean distance between two paths is formally bounded
  by sqrt(24) = 4.90. The attainable bound is tighter because the representatives of one split cover
  only part of [0, 1]. For the current data (original season/day-night split) the attainable bound is
  3.31 (110 MW case) and 3.29 (150 MW case), and the largest pairwise distance in the distance
  matrices is 3.18 and 3.17 (mean 2.12). These values must be recomputed if the split rule or the
  representatives change.
- No megawatt-based equivalence is applied in this chain. After scaling, 100 MW corresponds to about
  0.94 units for solar (110 MW case), 0.56 units for wind and 0.06 units for demand, so the distance
  does not weigh megawatts equally across variables. This is intended: the scaling weights each
  variable by its own range.

The copula step itself (notebook 02) fits marginal distributions per split and a Gaussian correlation
matrix in physical units; the sampled values are mapped back through the fitted quantile functions.
No normalization of the physical series takes place there.

## 2. Network-side steps (notebooks 05 and 08)

The power-balance view, in which one megawatt of generation offsets one megawatt of demand, belongs
to these steps and to the optimization model, not to the scenario distance.

### 2.1 Bus evaluation and zone ranking (notebook 05)

- Bus metrics (base voltage, export score = sum of incident line ratings, degree, congestion risk =
  1 / export score; in the later variant also local demand, export efficiency and minimum incident
  rating) are min-max normalized *within the candidate bus subset of a zone* and combined with fixed
  weights into a ranking score. This normalization ranks buses; it has no link to the scenario data.
- Unit sizes used in the assignment: existing conventional CT 300 MW, candidate conventional CT
  100 MW, candidate wind 200 MW. The 100 MW figure is the size of the candidate conventional unit;
  eligibility requires a minimum voltage level and a ratio of minimum incident line rating to unit
  size of at least 0.05.
- Feasibility checks compare capacity with demand directly in megawatts:
  reserve = sum of assigned unit capacities minus zone demand. Here a 100 MW shortfall in local
  generation and a 100 MW increase in zone demand have the same effect on the reserve.

### 2.2 Load-bus mapping (notebooks 05 and 08)

- The IEEE 300-bus loads are scaled by a single factor so that their total equals the maximum
  scenario demand (41,762.778 MW; factor about 1.775). Negative bus loads in the case file are
  clipped to zero, giving `Pd_model = max(Pd, 0)`.
- In the model each bus receives a fixed share of the stage and scenario demand,
  `demand_share(i) = Pd_model(i) / sum of Pd_model`, so bus demand = share x scenario demand.

### 2.3 DC power flow base (notebook 08)

- Line flows use the IEEE-300 system base `baseMVA = 100`. The factor 100 here is the per-unit base
  of the network data, not a weighting of any variable.

## 3. Summary

| Step | Quantity rescaled | Method | Why |
|---|---|---|---|
| Scenario reduction (nb 04) | 24-component path vector | one min/max per variable over all paths and splits, mapped to [0, 1] | comparable contribution of solar, wind and demand to the distance |
| Bus ranking (nb 05) | bus metrics within a zone | min-max to [0, 1], weighted sum | rank candidate buses |
| Load-bus mapping (nb 05, 08) | IEEE-300 bus loads | one factor to the maximum scenario demand; negatives clipped; fixed shares | distribute scenario demand to buses |
| DC power flow (nb 08) | line flows | per-unit on 100 MVA | network convention |

The megawatt-for-megawatt statement ("a 100 MW shortfall in renewable output and a 100 MW increase
in demand impose the same requirement on the remaining capacity") is a property of the power-balance
constraint and of the bus assignment checks (Section 2). It should not be used to explain the
min-max scaling of Section 1.
