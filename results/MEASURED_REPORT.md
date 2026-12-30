# Measured result report

Generated only from the recorded synthetic output files. No biological or financial prediction claim.

## Neuron study

Baseline feasibility gate: **3/6 paired seeds passed** (requires at least 4). **Baseline gate failed; no robustness conclusion.**

| Condition | Distributed mean accuracy | Concentrated mean accuracy |
|---|---:|---:|
| intact | 99.0% | 88.0% |
| target2 | 98.4% | 88.5% |
| random2 | 98.4% | 86.5% |
| target4 | 96.9% | 61.5% |
| random4 | 96.9% | 77.1% |
| edge6 | 95.8% | 84.4% |
| no_relay | 50.0% | 50.0% |
| shuffled_labels | 64.6% | 64.1% |

All seed-paired results (percentage-point differences; positive means larger concentrated loss):

| Seed | Intact distributed | Intact concentrated | Gate | Target-2 loss difference | Target-vs-random interaction | Equal-six-edge loss difference |
|---|---:|---:|---|---:|---:|---:|
| 1729 | 100.0% | 68.8% | FAIL | -15.6 pp | +0.0 pp | -18.8 pp |
| 2718 | 93.8% | 96.9% | PASS | +9.4 pp | -3.1 pp | +3.1 pp |
| 31415 | 100.0% | 100.0% | PASS | +3.1 pp | +0.0 pp | +21.9 pp |
| 57721 | 100.0% | 100.0% | PASS | +0.0 pp | -9.4 pp | +6.2 pp |
| 65537 | 100.0% | 75.0% | FAIL | -6.2 pp | +6.2 pp | -9.4 pp |
| 90125 | 100.0% | 87.5% | FAIL | +3.1 pp | -6.2 pp | +0.0 pp |

All-seed mean target-loss difference: -1.0 pp; target-random interaction: -2.1 pp. Only eligible-gate descriptive means: +4.2 pp, -4.2 pp. Reported without inferential p-values or intervals.

The shuffled-label mean remained above binary chance in this run (one finite shuffle per seed); this sanity check does not establish chance performance and is an additional limitation. In the distributed topology, target and random masks select exactly the same neurons for each seed and matched cell count, because all relay bridge degrees are equal; those condition bars are therefore equal by construction.

The six-edge-only control removes the same number of C→D edges in either architecture without silencing cells. It is not identical to cell silencing because local recurrent dynamics remain. The distributed base graph is fixed; the seed changes the concentrated endpoint assignment, trial noise and masks rather than furnishing six independent biological networks. Shared noise, repeated episodes, differing after-silencing dynamics and limited toy graph constrain the interpretation.

## Separate artificial FX-style sensor outage

| Condition | Correct | Balanced accuracy |
|---|---:|---:|
| intact | 96/96 | 100.0% |
| signal_out | 32/96 | 33.3% |
| background_out | 96/96 | 100.0% |
| random_out | 62/96 | 64.6% |

Balanced chance is 1/3. The label is the already scripted latent regime, not a future price trend. Inputs are generated in code, not market records. No financial decision or trade result is measured.

[Measured SVG](measured_results.svg). Full episode features, predictions, activity, graph endpoint counts and condition summaries are in the companion CSV/JSON files.
