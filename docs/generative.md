# Inspection provenance and quorum

The edition model is `models/v2.gnn.md`. Its executable is `scripts/generative.py`. Import from the repository root with `PYTHONPATH="$PWD/vendor:$PWD"`. Evaluate `world(seed, scenario)` for seeds 1000–1063 with `moderate-copy` and 50000–50127 with `high-copy-far-access`. The public trace records bookings, physical events, and received copies. Site quality goes to the evaluator. `scores` records a correct unique quorum as one. `recovery` gives ticks to unique quorum with a value of 37 for unresolved worlds. The contrast holds the action formula and round-trip cap fixed while changing how reports enter the working estimate.

## Independent numerical expectations

- `copy_variance_change` equals 0 because one inspection identifier is counted once.
- `distinct_variance` equals $1/(25 + 2/0.0725)$. Here $25$ is the prior precision and each fully independent inspection has variance $0.04+0.01+0.0225=0.0725$.
- `revisit_variance` equals $1/(25 + 1/(0.04+0.01+0.0225/2))$. Two fresh visits to one site by the same scout share lineage and scout errors. Their mean halves only the inspection variance.
- `same_tick_winners` equals 2 since the threshold is two and both sites receive two scouts.

Run `python3 -m unittest discover -s tests -p test_generative.py` with the vendor path above. The Lean declarations `physical_batch_permutation` and `positive_precision_reduces_variance` verify the occupancy and precision controls. Source identity and Gaussian effects are assumptions of the synthetic model. No data from natural swarms enter the numerical results.
