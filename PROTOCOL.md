# Relay Lattice — frozen synthetic experiment plan

This is an AI-assisted computational research exercise, not a physiological or trading model. No existing experiment is copied. The hypotheses below are fixed before first execution.

## Primary neuron study

Use a 96-cell, four-module feed-forward-between-modules, recurrent-within-modules discrete LIF network. Each module has 18 excitatory and six inhibitory neurons. A/B are alternative directly stimulated sources, C is relay, D is readout. All excitatory edges have one weight; all inhibitory edges have one weight. Degree-preserving two-edge swaps within each nine-cell C subgroup concentrate its nine C→D links into three relay cells with three links each; the distributed comparator has one link per relay cell. Preserve directed signed in/out-degree, total link count, module-pair signed edge counts, and edge-weight distribution. Duplicate/self edges forbidden. Verify graph invariants before simulation.

Fixed seeds: 1729, 2718, 31415, 57721, 65537, 90125. No seed replacements or outcome-dependent parameter change. Shared trial input jitter/noise across topology/perturbation and classes, disjoint training and test trial seeds; 12 training and 16 test episodes per class per topology. Train two D-excitatory spike-count centroids on intact training runs only; freeze for every held-out perturbation. For every seed, report intact accuracy for both graphs. Primary baseline gate: both ≥0.70 and absolute gap ≤0.10; all seeds remain in results even when the gate fails, and an overall robustness conclusion requires at least four of six paired seeds to pass. This is a feasibility threshold, not a significance test.

Predeclared conditions: intact; silence two C excitatory cells (one per nine-cell subgroup) chosen by highest C→D out-degree or seeded random choice; silence four cells (two per subgroup) selected the same way; equal bridge-loss control removes exactly six C→D edges (three per subgroup) with no cell silencing or changes to internal dynamics; no-relay deletes all C→D edges; shuffled-label centroid control on intact features. Equal bridge-loss control uses seed-fixed edge ordering, the same loss count in both topologies; it tests removal of links without losing neurons, not the same mechanism as silencing.

Primary descriptive estimand: at two-cell targeted silencing, compare loss of held-out balanced accuracy (intact minus perturbed) in concentrated versus distributed graphs, and contrast the corresponding targeted-minus-random loss interactions across paired seeds. Report six-edge-only control losses, actual lost bridge links, firing activity, and centroid margin. A positive interaction alone does not establish biological robustness. Report every seed including failed baseline gate and null or reversed effects; no posthoc tuning. Do not treat repeated trials or conditions as independent biological observations. Report all conditions, actual counts and limitations.

## Separate FX-style sensor outage toy

This example classifies a current scripted latent regime (negative, neutral, positive) from artificial signed sensor events, not prices or real market observations. Three signal-bearing and three background-only channels, 24 events per episode; fixed seeded episode-level training/test disjoint sets, balanced classes. Train intact six-channel centroids, freeze predictions, compare all channels intact, three signal channels absent, three background channels absent, and three seeded random channels absent. An absent channel contributes a zero-valued summary; masks are supplied by the synthetic generator, not predicted. Compare to 1/3 balanced chance, no profit, forecast, strategy or trade outcome. No external data, account, network or broker connection. Report all fixed conditions.

## Prior work and limitations

- Sumi et al. (2025), modular architecture, neural injury and STDP recovery: https://doi.org/10.3389/fnins.2025.1570783
- Yamamoto et al. (2023), modular architecture and synchrony: https://doi.org/10.1126/sciadv.ade1755 ; accompanying implementation https://github.com/Priesemann-Group/stimulating_modular_cultures
- Coordinated redundancy and neuronal perturbations: https://pmc.ncbi.nlm.nih.gov/articles/PMC9307274/

The narrow contrast is bridge endpoint concentration at matched signed degree/module link count, with a fixed decoder and acute synthetic silencing. Prior studies already investigate network modularity and perturbation resilience. No novelty, precedence, clinical relevance or biological validity is claimed; nothing is learned in the recurrent network. A fixed centroid readout is not a deployed classifier. The separate sensor example is a scripted classification task, not Forex analysis.
