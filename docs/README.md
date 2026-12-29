# Developer guide

[Project entry](../README.md) · [API guide](api/README.md) · [Contribute](HANDOFF.md) · [Simulation methods](methods.md) · [Working agreement](../AGENTS.md)

Run the offline checks from the root with `PYTHON=python3.15 sh run.sh check` and `PYTHON=python3.14 sh run.sh check`. Git and a POSIX shell are required. The reference path works from this checkout alone. See [the paper](../paper/gnn-domain-bees.pdf) and [the build guide](manuscript/README.md) for the separate rendering prerequisites. The [study descriptions](../studies/synthesis.md) explain the paired comparisons. Use `--sample` to select the dataset independently of the backend. The original control and its fixtures are documented below.

- `src/gnn_swarm_choice/sites.py` validates config-v1 and generates the evaluator-only rating process.
- `src/gnn_swarm_choice/scouts.py` receives immutable local observations and implements both scout policies.
- `src/gnn_swarm_choice/quorum.py` handles synchronous physical occupancy and evaluator scoring.
- `src/gnn_swarm_choice/simulation.py` runs the clock and exports linked public and evaluator records.
- `python3 experiment.py --check-model` verifies the domain GNN factor bindings, dimensions, action axis, parameters and clock against code and the small fixture.
- `python3 scripts/paper_data.py` regenerates the committed pilot evidence, including the four plot inputs, with no execution metadata.

The CLI checks matching trace digests and computes physical outcomes and scores independently. Its separate seeded simulator replay checks public views and decision reasons, plus evaluator-only rating links. The domain tests also cover the hand-checked wrong-site case, five dances without arrivals, the forbidden-input boundary and label permutation. The v1 tests use their original model and parser record.

## Reproduction and publication

[Study methods](methods.md) · [Paper and build instructions](manuscript/README.md) · [Release checklist](release.md) · [Pilot data](../evidence/pilot.json) · [Change log](../CHANGELOG.md)
