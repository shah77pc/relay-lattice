# Relay Lattice

I developed an exploratory computational experiment to ask whether spreading inter-module relay connections across more neurons preserves stimulus identity during acute synthetic silencing. A separate synthetic sensor-outage example illustrates a frozen classifier under missing channels in an FX-style event feed (not actual market data or a trading system).

## What is measured

The 96-cell discrete LIF network has two source modules, a relay, and a readout. Each module contains 18 excitatory and six inhibitory cells. The distributed comparator gives each relay excitatory cell one bridge edge; the concentrated alternative uses constrained target swaps to give six relay cells three bridges each. The signed in/out-degree of every neuron, module-to-module edge counts and edge weights are preserved. No neuronal plasticity, retraining after a lesion, or externally sourced data is used.

A centroid decoder reads D's 18 excitatory spike counts. It is trained only on intact synthetic training episodes and frozen for each test condition. Targeted and random silencing select matched cell counts and one/two cells per C subgroup. In the distributed topology every relay cell has the same bridge degree, so the fixed seed gives targeted and random conditions identical masks at each cell count; their equal accuracies are not independent evidence. An equal-six-bridge-edge control removes six C→D edges without silencing any cell, so recurrent activity differs from cell silencing. No-relay and shuffled-label conditions are deliberate controls. All six fixed seeds and conditions are retained, including unsuccessful feasibility gates.

## Run (Python 3, standard library only)

```sh
python -B -m unittest -v
python -B relay_lattice.py --out results
python -B report.py results
```

No install, API key, GPU, market feed or network connection is needed. All event feeds and fixtures are produced from fixed local random seeds. Do not run the demonstrator against real customer, medical or market data.

[Protocol](PROTOCOL.md) was written before the first synthetic experiment. [Measured report](results/MEASURED_REPORT.md) and [measured SVG](results/measured_results.svg) derive from the recorded output rather than a mock-up.

![Measured synthetic results: baseline gate failed at 3 of 6 paired seeds; shuffled-label accuracy remained above chance; distributed targeted and random masks coincide](results/measured_results.png)

[View the measured SVG](results/measured_results.svg).

## Actual first run

Five standard-library unit tests passed in the private cloud environment. The tests check graph invariants at every seed, deterministic swaps, matched mask/edge counts, a no-relay example, centroid and metric arithmetic, and sensor determinism. The output audit reconciled the predictions with every condition's stated correct count, verified 96 neuron conditions, 3,072 neuron held-out episode rows, 216 bridge endpoint rows, 384 synthetic sensor episode rows, and parsed the chart SVG.

The preregistered intact feasibility gate required four of six paired seeds to meet both baseline thresholds. Only **three of six passed**. Thus the pilot does **not** establish that distributed relay endpoints preserve stimulus identity better. Across all seeds the two-cell targeted-loss contrast was -1.04 percentage points and the targeted-minus-random interaction was -2.08 points (positive would favor distributed). The no-relay control was 50% in both topologies. The finite shuffled-label mean remained above chance (64.6% distributed, 64.1% concentrated), a further limitation of this one-shuffle-per-seed sanity check, not a control success. No seed, parameter or baseline threshold was changed after seeing the results. Results and all gate failures remain in the report.

For the unrelated sensor-outage example, 96 held-out episodes were generated from the fixed artificial regime generator. Intact 96/96; signal-bearing channels absent 32/96 (balanced chance); background-only absent 96/96; random three channels absent 62/96. These numbers measure classification of a known synthetic contemporaneous regime, not forecasting, real FX behavior, trade returns, or real-world resilience. The three signal channels are deliberately informative by construction.

## What is included

- `relay_lattice.py`: graph construction, invariant-preserving swaps, discrete LIF trial simulation, fixed centroid readout, all perturbations, separately scripted artificial sensor example and output writer.
- `test_relay_lattice.py`: five synthetic checks.
- `report.py`: actual CSV/JSON to SVG and Markdown report.
- `PROTOCOL.md`: pre-outcome plan and related research.
- `results/`: raw per-episode predictions/features/spike counts, condition counts and metrics, bridge endpoint counts, complete paired summary, actual measured chart/report.

## Limits

The distributed base graph is fixed across seeds; only concentrated endpoint allocation and trial/mask randomness vary. Simulations use abstract normalized LIF quantities, not measured time, voltage or biological recordings. This is not a clinical model, benchmark of biological robustness, independent replication or proof of novelty. No financial research, live quotes, broker interface, trade execution, or investment claim is present.

The code and generated data are released under the [MIT License](LICENSE). [Source and research notes](PROVENANCE.md) document how the project was made and the role of cited work.
