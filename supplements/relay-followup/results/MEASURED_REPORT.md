# Secondary Relay Lattice feasibility — measured report

Pilot selected width **4** recipient cells per nine-cell subgroup; pilot gate: **PASS**.
Held-out matched-intact cohort: **6/8** (requires 6).
Status: **Feasibility gate met; report only descriptive synthetic effects.**

## Intact-only calibration

| Width | Pilot matched seeds |
|---:|---:|
| 3 | 2/4 |
| 4 | 3/4 |
| 5 | 3/4 |
| 6 | 4/4 |

## All held-out conditions

| Condition | Distributed mean | Concentrated mean | Bridge links lost (distributed/concentrated mean) |
|---|---:|---:|---:|
| intact | 99.6% | 93.4% | 0.0 / 0.0 |
| target2 | 98.4% | 81.6% | 2.0 / 6.0 |
| random2 | 98.4% | 87.5% | 2.0 / 2.0 |
| target4 | 96.9% | 60.9% | 4.0 / 10.0 |
| random4 | 96.9% | 79.3% | 4.0 / 4.8 |
| edge6 | 95.3% | 84.8% | 6.0 / 6.0 |
| no_relay | 50.0% | 50.0% | 18.0 / 18.0 |

| Seed | Intact distributed | Intact concentrated | Gate | Target-2 loss contrast | Target/random interaction | Six-edge loss contrast |
|---|---:|---:|---|---:|---:|---:|
| 10037 | 100.0% | 87.5% | FAIL | -3.1 pp | +6.2 pp | +21.9 pp |
| 12011 | 100.0% | 96.9% | PASS | +21.9 pp | +0.0 pp | +6.2 pp |
| 14009 | 100.0% | 87.5% | FAIL | +15.6 pp | +18.8 pp | -6.2 pp |
| 16001 | 96.9% | 100.0% | PASS | +15.6 pp | +9.4 pp | +3.1 pp |
| 18013 | 100.0% | 90.6% | PASS | +9.4 pp | +9.4 pp | +0.0 pp |
| 20011 | 100.0% | 93.8% | PASS | +21.9 pp | -3.1 pp | +9.4 pp |
| 22003 | 100.0% | 100.0% | PASS | +12.5 pp | +9.4 pp | +0.0 pp |
| 24001 | 100.0% | 90.6% | PASS | -9.4 pp | -3.1 pp | +0.0 pp |

All-seed target-2 loss contrast: +10.5 pp; targeted-minus-random interaction: +5.9 pp. Matched-tier descriptive subset (6/8): +12.0 pp and +3.6 pp. Positive values favor distributed for the loss contrast. No biological replicates, p-value, interval or real-world robustness claim.

**Mask audit:** For all eight held-out seeds, distributed target2 equals distributed random2 and distributed target4 equals distributed random4 in the recorded `silenced` cell IDs. The distributed graph has one bridge per relay endpoint, so its target ranking has a degree tie and the seeded tie order coincides with its random order. Concentrated masks differ in all eight seeds at both sizes. The interaction is consequently driven by differences between the two concentrated masks, and does not compare distinct targeted and random masks in both topologies. Target2 also loses 2 distributed versus 6 concentrated bridge edges; this bridge-count difference confounds an endpoint-concentration interpretation. The equal-six-edge control is informative but removes edges without silencing cells.

## Label shuffle sanity (32 per seed per topology)

| Topology | Number | Mean | Min–max | Above 50% |
|---|---:|---:|---:|---:|
| concentrated | 256 | 49.1% | 0.0%–100.0% | 120 |
| distributed | 256 | 52.4% | 0.0%–100.0% | 135 |

Finite shuffled-label runs can be above chance and are correlated because they reuse balanced synthetic episodes. This control's complete spread is retained; high values do not imply an independent inferential effect.

## Artificial FX-style sensor outage (unchanged reference example)

| Condition | Accuracy | Correct / 96 |
|---|---:|---:|
| intact | 100.0% | 96 / 96 |
| signal_out | 33.3% | 32 / 96 |
| background_out | 100.0% | 96 / 96 |
| random_out | 64.6% | 62 / 96 |

This is current scripted regime classification on generated event summaries, not market data or prediction. The same sensor fixture as the reference is reproduced, not new financial evidence.

[Actual measured chart](measured_results.svg). See all pilot rows, freeze record, paired test episodes, condition metrics, shuffle results and bridge endpoint counts in companion files.
