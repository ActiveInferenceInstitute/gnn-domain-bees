# Second-study allocation at each deadline

Use [`decisions(returns, parameters, operator)`](../../studies/second/intervals.py) to inspect the synthetic allocation rules. From the repository root, run the following with Python 3.14 or 3.15.

```sh
PYTHONPATH=vendor:. python3.15 - <<'PY'
from pathlib import Path
from gnn_execute import study
from studies.second.intervals import decisions

plan, op = study.admit(Path.cwd(), "second")
p = plan["parameters"] | plan["settings"]["stress"]
world = op.generate(60000, p)
for row in decisions(world["sentinel_returns"], p, op):
    print(row["tick"], row["inputs"], row["forager_share"])
PY
```

Both study generators already delay each sample by one interval. Supply one pair per tick, starting with `[None, None]`. A zero means a recorded empty return. `None` means no report. A sample taken at tick `t` can first affect the allocation at `t + 1`.

The iterator accepts one pair before each decision and gives each arm a separate view of the same immutable history. The rule receives only that history, its arm name and the retention and exploration settings. The existing rule computes shares for the prefix. Only its last share is committed. The [example](../../examples/trace.py) scores the completed allocations afterwards.

## Verify a trace

In `intervals[t]`, `sentinel_returns` holds the newly released pair and `forager_share` maps each arm to its allocation to the first patch. To reproduce `inputs`, append the pair to a list named `history` and compute `study.sha(study.encode({"sentinel_returns": history}))`. The encoding uses compact, sorted UTF-8 JSON with a trailing newline. A change to a later pair must leave this digest and both shares unchanged.

The top-level `inputs` is the final digest for comparison with the historical row. The frozen replay operators expose a complete episode. The existing ledgers contain no per-tick commitments. This trace is a separate audit of the decision rule. Changing a frozen input requires a [new dated protocol](../HANDOFF.md).
