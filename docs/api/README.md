# Python API and command guide

Use this guide to replay a synthetic decision, inspect the inputs each policy receives or check a saved result. Run examples from the root of a trusted checkout. Use Python 3.14 or 3.15. The [project](../../pyproject.toml) runs directly from source. The reference examples use the standard library and the shared code in this checkout.

| Task | Start here |
| --- | --- |
| Inspect a second-study decision before later reports arrive | [Interval iterator and digest recipe](second.md) |
| Compare both studies and distinguish historical, validation and registered records | [Study operators and traces](studies.md) |
| Generate a two-site episode and independently replay its events | [Simulator and trace contract](simulator.md) |
| Evaluate the one-step control, inspect a closed-loop world or recompute a diagnostic | [Controls and analyses](controls.md) |
| Choose a command, identify file writes or build the manuscript | [CLI and build instructions](cli.md) |

## Inspect one decision

```sh
python3.15 examples/trace.py second
```

Read `intervals[0]` first. Both returns are `null` and both shares are `0.5`. Each subsequent `inputs` digest covers the reports released through that tick. The top-level digest covers the complete episode. Only the new interval trace records the earlier digests. The [frozen replay](../../studies/second/operators.py) still supplies the entire return sequence to its rules.

## Run the examples and check this guide

For the `>>>` examples, start `PYTHONPATH=vendor:. python3.15` and enter the lines after the prompts. The [documentation test](../../tests/test_api_docs.py) runs these examples, checks local links, compares function signatures, schema identifiers and policy names with source, and checks command names. Run it on either supported interpreter.

```sh
PYTHONPATH=vendor:. python3.15 -m unittest discover -s tests -p test_api_docs.py -v
PYTHONPATH=vendor:. python3.14 -m unittest discover -s tests -p test_api_docs.py -v
```

The API pages are ordinary Markdown. Read them directly or build a single text reference with Pandoc 3 in a temporary directory.

```sh
out=$(mktemp -d)
pandoc --from=gfm --to=plain --columns=100 \
  docs/api/README.md docs/api/studies.md docs/api/second.md \
  docs/api/simulator.md docs/api/controls.md docs/api/cli.md \
  -o "$out/gnn-domain-bees-api.txt"
```

[Developer guide](../README.md) · [Contribution rules](../HANDOFF.md) · [Reproduction limits](../release.md) · [Manuscript build](../manuscript/README.md)
