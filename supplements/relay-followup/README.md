# Relay Lattice: Followup Supplement

This standalone supplement tests a prospectively calibrated relay concentration in a synthetic 96-cell spiking network. The original experiment met its intact-baseline gate in only 3 of 6 pairs, so its negative result remains unchanged. The followup pilot selected a concentration width using intact accuracy alone, then tested eight fresh paired seeds.

The [protocol](PROTOCOL.md) specifies the calibration rule, separate pilot and held-out seeds, graph constraints, and frozen decoder. The followup adds topology calibration and an expanded label-shuffle analysis.

## Actual results

- Pilot: widths 3/4/5/6 matched 2/4, 3/4, 3/4, 4/4 intact pairs. By the predefined strongest-concentration criterion, width **4** was frozen before held-out probes.
- Held-out: **6/8** fresh pairs matched (minimum 6). All eight appear in the data. Intact mean accuracy: 99.6% distributed, 93.4% concentrated. Under two targeted relay-cell silencing: 98.4% vs 81.6%.
- Mean concentrated-minus-distributed target-2 accuracy-loss contrast: +10.5 percentage points across all eight seeds. The matched-tier six-pair subset gave +12.0 points.
- No-relay control: 50.0% in both architectures. The separate synthetic sensor example scored 96/96 intact and 32/96 with signal channels absent.

The [measured report](results/MEASURED_REPORT.md) gives every seed, control, and the bridge-count and mask confounds behind the accuracy contrast.

![Actual measured secondary experiment chart](results/measured_results.svg)

[Measured report](results/MEASURED_REPORT.md) · [Pilot](results/pilot_intact.csv) · [Frozen selection](results/calibration.json) · [All held-out conditions](results/neuron_conditions.csv) · [Paired summary](results/summary.json)

## Reproduce

Python 3.12.16, standard library only:

```sh
python -B -m unittest -v
python -B followup.py pilot --out reproduced
python -B followup.py heldout --out reproduced
python -B report.py reproduced
```

The five tests cover seed separation, graph invariants, deterministic swaps, selection rules, and the frozen-decoder no-relay control. [Methods and provenance](PROVENANCE.md) records implementation and source details.
