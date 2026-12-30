# Relay Lattice: Matched Relay Pilot — prospective secondary redesign

This is a standalone secondary feasibility study, motivated by the earlier Relay Lattice's failed baseline gate (3/6 qualified; no resilience conclusion). The original experiment and results are left untouched. This document freezes the new selection rule before the new pilot and test are run; it is not an external preregistration or an independent biological replication.

## Prospective calibration, no outcome-based dropout tuning

Keep the same 96-cell discrete LIF reference (not a conductance Hodgkin–Huxley model), fixed E/I sign-specific edge weights, directed per-cell signed in/out-degrees, total edge count and module-pair signed edge budgets. A/B source, C relay, D readout; the distributed graph has nine inter-module relay endpoints per nine-neuron C subgroup, one link each. Compare concentration widths of 3, 4, 5 and 6 recipient endpoints per subgroup, using deterministic degree-preserving two-edge swaps from the distributed graph. Eighteen C→D links total in every graph. Stronger concentration has fewer recipients, with donors redistributed round-robin; endpoint allocations rotate with graph seed. No topology is selected based on dropout results.

Pilot seeds (intact-only): 1259, 2027, 4211, 7919. Held-out paired graph/noise seeds (never pilot or original): 10037, 12011, 14009, 16001, 18013, 20011, 22003, 24001. Common random input noise across graph conditions and both labels; separate intact training and held-out test episode banks within every seed. Keep original 12 training episodes and 16 test episodes per label per topology. The centroid classifier uses D excitatory spike counts, fitted only on intact training episodes, then frozen.

### Calibration tier

For each pilot seed and candidate concentration width, define a matched intact pair as both held-out intact balanced accuracies at least 0.80 and absolute gap at most 0.10. This is an accuracy-level feasibility tier, not a statistical equivalence test. Select the strongest concentration (fewest endpoints) qualifying in at least three of four pilot seeds. If no candidate qualifies, freeze width six as the predeclared closest-to-distributed fallback solely for exploratory held-out feasibility; label pilot gate failure and draw no confirmatory robustness conclusion. Save the full pilot table, candidate selection and freeze record before running fresh held-out seeds. No dropout outcomes are evaluated during calibration. No seed replacement, additional candidate, parameter retuning, or threshold adjustment after pilot or held-out outcomes.

### Held-out paired cohort

Run all eight fresh seeds with the selected concentration width and distributed comparator. Report every seed, all conditions and baseline gates; at least six of eight matched intact pairs is the new feasibility gate. If pilot selection fails or held-out gate fails, report insufficient matched cohort, not a resilience conclusion. No gate-based exclusion from raw results; display descriptive all-seed effects and matched-tier subset only with its actual denominator, not as a replacement.

Keep the original conditions: intact; targeted/random silencing two or four C excitatory relay cells, same subgroup counts and equal total signed degree; equal-six-bridge-edge removal without silencing (three links per subgroup, no internal network change); no relay. Target ranking by number of C→D edges with seeded ties, random mask uses same count and subgroup. Report actual bridge edge loss. The same frozen decoder is used throughout. Primary descriptive estimand is concentrated minus distributed intact-to-target2 loss, with targeted-minus-random loss interaction as a secondary comparison. The equal-edge-only control is a mechanistic comparison, not identical to cell silencing. If the calibrated concentration changes lost bridge count (e.g., four rather than six), the control remains fixed six for cross-topology comparison and this mismatch is reported.

### Expanded label-shuffle sanity

For each held-out seed and topology, shuffle the balanced intact training labels 32 times using predeclared independent seeded shuffles; refit only the centroid on those shuffled labels and evaluate the identical held-out intact features. Inspect per-shuffle accuracies and report the mean, range and count above chance, not a selected permutation. This is not an inferential p-value; permutations share episodes, and a high mean or broad range is an additional control limitation. No-relay remains a separate deterministic negative control.

## Separate synthetic FX-style sensor example

Repeat the independent reference's synthetic current-regime classification demo: scripted negative/neutral/positive labels from generated six-channel event summaries, 3 informative channels and 3 noise-only channels, fixed train/test episode split and frozen intact centroid. Report intact, signal channels absent, background absent and random-three-out, all 96 held-out episodes. This is a standalone toy sensor dropout demonstration, no prices, financial predictions, market data, trades or accounts. Reusing this unchanged example does not provide new independent financial evidence.

## Scientific context and limits

Sumi et al. (2025): modular architecture, damage and STDP recovery, https://doi.org/10.3389/fnins.2025.1570783 ; Yamamoto et al. (2023): modular architecture and synchrony, https://doi.org/10.1126/sciadv.ade1755 ; coordinated redundancy and perturbation robustness, https://pmc.ncbi.nlm.nih.gov/articles/PMC9307274/ . The narrow question concerns bridge concentration under matched degree budgets and prospective intact accuracy calibration. The fixed distributed graph is not eight independent biological networks; graph seed controls concentrated allocation and generated episode noise. These are normalized discrete synthetic computations and descriptive effects, not biological findings or scientific precedence.

## Pre-outcome implementation note

A graph-invariant unit test found that a greedy fixed recipient assignment could fail to find a legal edge swap for a prespecified seed. Before any pilot or held-out simulation, the implementation was corrected to use bounded deterministic backtracking over graph-legal swaps while preserving the same seeded recipient set, balanced target quotas, candidate widths and all signed-degree, edge-count and module budgets. No outcome data were available or used; calibration rules and cohorts are unchanged.
