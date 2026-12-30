# Relay Lattice

A topology and lesion case study in a synthetic 96-cell spiking network. The question is whether concentrating relay bridges onto fewer neurons changes stimulus classification when relay cells are silenced.

**First-run finding:** the prespecified intact-accuracy gate passed in **3 of 6** paired seeds; it required 4. This run does not establish that distributed relay endpoints preserve stimulus identity better. The [calibrated followup](supplements/relay-followup/README.md) is a separate study with its own protocol and results.

## Follow the signal

```mermaid
flowchart LR
  A["A · source<br/>18 excitatory, 6 inhibitory"] -->|"18 edges"| C["C · relay<br/>18 excitatory, 6 inhibitory"]
  B["B · source<br/>18 excitatory, 6 inhibitory"] -->|"18 edges"| C
  C -->|"18 bridge edges"| D["D · readout<br/>18 excitatory, 6 inhibitory"]
```

A and B receive alternative synthetic stimuli. A centroid decoder reads the 18 excitatory spike counts in D. The diagram shows module routes; [the generator](relay_lattice.py) specifies every cell-level recurrent and bridge connection.

The distributed graph assigns one C→D bridge to each of C's 18 excitatory cells. Constrained swaps concentrate those same 18 bridges on six C cells, three apiece. They preserve each neuron's **total signed in-degree and out-degree**, module-to-module edge counts, and edge weights. They deliberately change individual C→D bridge degrees. The distributed base graph stays fixed across seeds; concentrated allocations, trial noise and masks vary.

## Six paired lesions

The decoder is trained on intact synthetic episodes and frozen for every held-out condition. The gate requires both intact accuracies to reach 70% and their gap to be at most 10 percentage points. The plotted contrast is concentrated minus distributed **intact-to-targeted-two-cell accuracy loss**, in percentage points; positive favors the distributed graph. Each point is one fixed paired seed, not an independent biological network.

| Seed | Intact distributed | Intact concentrated | Gate | Paired loss contrast |
|---:|---:|---:|:---:|---:|
| 1729 | 100.0% | 68.8% | **Fail** | −15.6 pp |
| 2718 | 93.8% | 96.9% | Pass | +9.4 pp |
| 31415 | 100.0% | 100.0% | Pass | +3.1 pp |
| 57721 | 100.0% | 100.0% | Pass | 0.0 pp |
| 65537 | 100.0% | 75.0% | **Fail** | −6.2 pp |
| 90125 | 100.0% | 87.5% | **Fail** | +3.1 pp |

Across all six seeds, the mean targeted-two-cell loss contrast is **−1.04 pp** and the targeted-minus-random loss interaction is **−2.08 pp**. These are descriptive effects, without inferential intervals or p-values. No seed, baseline threshold or parameter was changed after the outcomes.

## What each control can tell us

Targeted and random silencing use matched cell counts within the two C subgroups. In the distributed graph their masks are **identical by construction** at each seed and cell count, so equal accuracy is not independent corroboration. The six-edge-only control removes six C→D links while leaving cells active; it does not reproduce cell silencing or its recurrent dynamics. Removing all relay bridges gave 50% accuracy in both graphs. One shuffled-label centroid per seed averaged 64.6% distributed and 64.1% concentrated, above binary chance; that sanity check is inconclusive.

<details>
<summary>Exact relay perturbations</summary>

- **Two silenced cells:** one C cell from each subgroup (IDs 48–56 and 57–65), selected by bridge degree for targeted lesions or by the fixed random draw for random lesions.
- **Four silenced cells:** two C cells from each subgroup, selected by the same rules.
- **Six bridge edges removed:** three C→D edges from each subgroup; no cells are silenced.
- **No relay:** all 18 C→D edges removed.
- **Shuffled labels:** one training-label shuffle per seed for the control decoder.

The [condition table](results/neuron_conditions.csv) records the exact cell masks and removed-bridge counts for every seed and topology.

</details>

The [measured report](results/MEASURED_REPORT.md) retains all seeds, four-cell lesions, edge-only results and activity measures.

![Measured synthetic results: the intact baseline gate passed 3 of 6 paired seeds, below the required 4; shuffled-label accuracy remained above chance; a separate panel shows artificial sensor-outage accuracy](results/measured_results.png)

[View the measured SVG](results/measured_results.svg) and [raw output tables](results/).

## Reproduce

Python 3 and its standard library suffice:

```sh
python -B -m unittest -v
python -B relay_lattice.py --out results
python -B report.py results
```

Five unit tests passed in the recorded first run. The output audit reconciled condition counts with predictions: 96 neuron conditions, 3,072 held-out neuron episodes, 216 bridge-endpoint rows and 384 synthetic sensor episodes. The [pre-outcome protocol](PROTOCOL.md) fixes seeds, gate and comparisons. [Provenance and research sources](PROVENANCE.md) record how the project was made; the code and generated data carry the [MIT License](LICENSE).

## Separate sensor-outage illustration

A frozen classifier labels a **current scripted regime** from six synthetic event channels. Three channels contain signal by construction. Across 96 held-out episodes, it classified 96 correctly with all channels, 32 when the three signal channels were absent, 96 when background-only channels were absent, and 62 when three random channels were absent. Balanced chance is 32/96. This example measures neither forecasting nor market or trade performance.
