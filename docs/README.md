# Developer guide

[Project entry](../README.md) · [Handoff](HANDOFF.md) · [Simulation methods](methods.md) · [Working agreement](../AGENTS.md)

Run both the offline v1 control and the domain tests with `PYTHON=python3.13 sh run.sh` or `PYTHON=python3.12 sh run.sh`. The same suite runs in a locked environment with `uv run --frozen --offline python -m unittest discover -s tests`. It needs no network or sibling checkout.

- `src/gnn_swarm_choice/sites.py` validates config-v1 and generates the evaluator-only rating process.
- `src/gnn_swarm_choice/scouts.py` receives immutable local observations and implements both scout policies.
- `src/gnn_swarm_choice/quorum.py` handles synchronous physical occupancy and evaluator scoring.
- `src/gnn_swarm_choice/simulation.py` runs the clock and exports linked public and evaluator records.
- `python3 experiment.py --check-model` verifies the domain GNN factor bindings, dimensions, action axis, parameters and clock against code and the small fixture.
- `python3 scripts/paper_data.py` regenerates the committed pilot evidence, including the four plot inputs, with no execution metadata.

The CLI checks matching trace digests and computes physical outcomes and scores independently. Its separate seeded simulator replay checks public views and decision reasons, plus evaluator-only rating links. The domain tests also cover the hand-checked wrong-site case, five dances without arrivals, the forbidden-input boundary and label permutation. The v1 tests use their original model and parser record.

## Reproduction and publication

[Study methods](methods.md) · [Paper and build instructions](manuscript/README.md) · [Release checklist](release.md) · [Pilot data](../evidence/pilot.json) · [Change log](../CHANGELOG.md)
