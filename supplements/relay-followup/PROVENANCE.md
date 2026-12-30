# Methods and provenance

This secondary computational experiment was implemented with AI assistance (OpenAI Codex) under human direction. The copied `baseline_reference.py` is byte-identical to the original `relay_lattice.py` in the source workspace (SHA-256 `c820ec73721ea9a81d219f12015ca6ba4af9dfb88f3b5d733aa5dfbfea0a2609`). No third-party source or datasets are included. Related primary research is linked in [the protocol](PROTOCOL.md).

The protocol was frozen before pilot outcomes. A graph-invariant test led to an outcome-blind deterministic swap-solver correction before the pilot. The pilot writes a hash-checked selection; the held-out command rejects changed source, protocol or pilot table and repeated runs.

The 6/8 intact gate was met without removing unmatched pairs. The targeted two-cell comparison removes 2 distributed versus 6 concentrated bridge edges. Distributed targeted and random masks coincide in all eight held-out seeds at both tested sizes. Those facts constrain interpretation of the target/random interaction; see the [measured report](results/MEASURED_REPORT.md) for the full results.

The stored output contains 112 neuron condition rows, 3,584 held-out episode rows, 288 bridge endpoints, 512 label shuffles, 16 pilot rows, and 384 sensor episodes. The SVG is generated from the stored measured tables. This is a synthetic discrete model and a scripted sensor fixture, with no biological or market observations.
