# Commands and builds

[API guide](README.md) · [Trace fields](simulator.md) · [Evidence samples](studies.md)

Run commands at the repository root with Python 3.14 or 3.15, a POSIX shell and Git. [run.sh](../../run.sh) changes to that root, defaults `PYTHON` to `python3` and puts `vendor` and the root on `PYTHONPATH`. It prepends `public_core` for `round` and `inference`. Use trusted code. [sitecustomize.py](../../sitecustomize.py) checks the interpreter and the methods lock when the required inputs are available. Run the [explicit verifier](../../scripts/verify_methods.py) before relying on the lock.

## Quick read-only calls

```sh
export PYTHON=python3.15
"$PYTHON" scripts/verify_methods.py
"$PYTHON" experiment.py --check-model
"$PYTHON" reference.py --check
"$PYTHON" examples/trace.py primary
"$PYTHON" examples/trace.py second
```

[reference.py](../../reference.py) prints the numerical control without arguments. [trace.py](../../examples/trace.py) defaults to `primary`. Its single positional study key selects a stress replay with seed 60000. Use the [Python function](studies.md) for other phases or seeds.

## Write an episode and verify both files

The [experiment](../../experiment.py) entry point `experiment.main()` parses the CLI arguments and checks its model binding before either operation. `--check-model` prints the digest and exits without generating an episode. Generation requires `--config`, integer `--seed` and `--output`. The optional `--policy` accepts `local` (default) or `count`. A Git checkout is required to record the revision and tracked changes.

```sh
out=$(mktemp -d)
PYTHON=python3.15 sh run.sh experiment --config fixtures/small.json \
  --seed 17 --policy local --output "$out/run-17.json"
python3.15 tests/independent_scorer.py fixtures/small.json \
  "$out/run-17.json" "$out/run-17.evaluator.json"
```

The writer creates parent directories and replaces each destination separately, evaluator first. The companion name is the output stem plus `.evaluator.json`. Use a fresh destination so a failed write cannot mix runs. The [scorer](../../tests/independent_scorer.py) expects config, public and evaluator paths in that order. A successful check prints JSON with `outcome` and `score`.

## Choose a runner

Pass the command name after `sh run.sh`. Follow the links for the shared engine entry points.

| Verb | What runs |
| --- | --- |
| `check` or no verb | Discover `tests/` with unittest, then run the reference check. |
| `experiment` | Forward remaining arguments to the episode writer above. |
| `quick` or `full` | Check the closed-loop control and both historical studies using sample replays or complete verification respectively. |
| `simulate` or `research` | Verify the complete [generative control](../../vendor/gnn_research/simulation.py). `recover` runs its quick check. `profile` calls the [CPU and memory profiler](../../vendor/gnn_research/profiling.py). |
| `study` | With an operation first, use [historical study execution](../../vendor/gnn_execute/study.py). With `primary` or `second` first, route to validation. |
| `validate` | Forward to the [validation runner](../../vendor/gnn_research/validation.py). |
| `round` | Use the [public protocol runner](../../public_core/gnn_round/__main__.py). Ancestry checks need full Git history. |
| `inference` | Use [sample-specific inference](../../public_core/gnn_round/native.py). Choose `--sample` independently of `--backend`. |

For example, `sh run.sh study verify second` checks the historical ledger. `sh run.sh study second --quick` checks validation rows. `sh run.sh inference second --sample registered --backend reference` reads the public sample. See the [project guide](../../README.md) for optional JAX and RxInfer prerequisites and [shared methods](../../vendor/gnn_research/METHODS.md) for the vendored controls.

The local [binding](../../bind.py), [model reader](../../scripts/verify_model.py), [acquisition](../../scripts/acquisition.py), [integration](../../scripts/integration.py), [report market](../../scripts/report_market.py) and [equation numbering](../../scripts/number_equations.py) scripts forward to the shared `gnn_research` modules.

For exploratory comparisons, run [sensitivity.py](../../exploratory/sensitivity.py) in a fresh process for each study. For example, `python3.15 -I -B exploratory/sensitivity.py . second --smoke` prints JSON for four existing labels. To compare the full result with retained bytes, replace `--smoke` with `--check exploratory/second.json`.

## Commands that write files

- `robustness` rewrites the shared-error analysis. `model` regenerates the travel and acquisition analyses. `evidence` checks the closed-loop run and regenerates several [local analyses](controls.md) and shared records. Both `model` and `evidence` then run the default checks.
- Historical `study run`, validation `--write` and `round generate` can write ledgers. Keep frozen inputs and records intact. Follow the [handoff](../HANDOFF.md) and [provenance notes](../release.md).
- `paper` calls [render.sh](../../scripts/render.sh). Use a clean committed checkout named `gnn-domain-bees` and a separate Template checkout with the locked rendering environment. Follow the [manuscript build guide](../manuscript/README.md) for the exact tree pin, Python 3.14 renderer, Pandoc, TeX and other prerequisites.

## Qualification and manuscript output

Run the two supported versions separately. The [CI workflow](../../.github/workflows/ci.yml) also checks the lock, ancestry, round replay and round-protocol tests. Use the full history for the public checks.

```sh
PYTHON=python3.15 sh run.sh check
PYTHON=python3.14 sh run.sh check
```

After preparing the pinned Template checkout, set `TEMPLATE_ROOT` to its absolute path and run `PYTHON=python3.15 sh run.sh paper`. The wrapper regenerates evidence, [figures and chapter references](../../scripts/illustrate.py) and [measurement data](../../scripts/register.py) and checks for changes. The registration script writes at import time. Keep it out of interactive examples.

Inspect `output/pdf/gnn-domain-bees_combined.pdf`, `output/web/index.html`, the [portable edition](../../scripts/offline.py) at `output/offline.html` and `output/reports/`. Building a paper is separate from checking the [Markdown API pages](README.md).
