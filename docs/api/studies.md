# Study operators and traces

[API guide](README.md) · [Interval iterator](second.md) · [Command selection](cli.md)

Use [`trace(key, phase='stress', seed=60000)`](../../examples/trace.py) for one historical world. Choose `primary` or `second` and one of `development`, `mechanism` or `stress`. The seed is explicit in the returned row. Changing the phase alone leaves the default seed at 60000. The historical development roster starts at 10000.

```pycon
>>> from examples.trace import trace
>>> sorted(trace("primary"))
['arms', 'inputs', 'seed']
>>> row = trace("second")
>>> row["seed"], len(row["intervals"]), row["intervals"][-1]["inputs"] == row["inputs"]
(60000, 30, True)
>>> row["arms"]["cumulative_returns"]["score"], row["arms"]["discounted_returns"]["score"]
(1.6, 1.04)

```

For both studies, `inputs` identifies the complete observation and `arms` maps each policy name to `score`, `recovery` and an `action` digest. The primary row has just `seed`, `inputs` and `arms`. The second row adds `intervals`. Omit that field when comparing with the corresponding historical row under `phases[phase]["rows"]`. The trace uses the historical generator and scorer even when a different engine is on the import path.

## The operator contract

Both [primary](../../studies/primary/operators.py) and [second](../../studies/second/operators.py) expose `SPEC`. Merge `SPEC["parameters"]` with the selected setting, giving the setting precedence. Use the declared `baseline` and `proposal` names. The reference rules can treat an unknown arm as the baseline.

| Call | Contract |
| --- | --- |
| `generate(seed, p)` | An integer seed and merged parameters produce a synthetic world shared by both arms. |
| `observe(world, p)` | Select the observation fields described below. Treat nested values as shared with the world. |
| `decide(obs, p, arm)` | Return one action dictionary. Only the observation, parameters and arm reach this call. |
| `score(world, decision, p)` | Evaluate the action against hidden state. Both operators return `score` and `recovery`. Action and world lengths must agree. |

### Primary study

The [primary settings](../../settings/primary.json) govern eight conditions per world. Each observation contains `conditions` with two lists of `recruitment_packets`, two `routes` and a `quorum`. True `site_quality` and individual `hesitation` stay with the evaluator. The `packet_mean` rule counts every packet. The `origin_mean` rule counts each origin once per site. Rating ties favor the shorter route, then site index zero.

```pycon
>>> from studies.primary import operators as op
>>> p = op.SPEC["parameters"] | op.SPEC["settings"]["stress"]
>>> world = op.generate(60000, p)
>>> action = op.decide(op.observe(world, p), p, "origin_mean")
>>> action["dispatch_site"]
[1, 1, 1, 1, 1, 1, 1, 1]
>>> op.score(world, action, p)
{'score': 1, 'recovery': 0.0}

```

Each `dispatch_site` entry is a zero-based choice for one condition. Higher scores mean a larger fraction of conditions with timely quorum at the superior site. Recovery measures the mean fraction of that quorum missing. A dispatch to the other site contributes a full shortfall.

### Second study and the decision deadline

The [second settings](../../settings/second.json) govern a sequence of returns from two patches. The frozen `observe` exposes **all** `sentinel_returns` at once. The rules process them in order. Both keep a running total and count for each patch. Only `discounted_returns` discounts past values by `retention`. The `cumulative_returns` arm keeps all past observations at full weight. Each `forager_share` value allocates a fraction to patch zero. Patch one receives the remainder.

Use [`decisions(returns, parameters, operator)`](../../studies/second/intervals.py) when a policy must see only the released prefix. Supply exactly `ticks` pairs, already delayed by the generator. Each value is `0`, `1` or `None`. The iterator checks pair length and requires two missing values at tick zero. Exhaust it to detect a short or long stream. These shape and horizon errors raise `ValueError`.

```pycon
>>> from studies.second import operators as second
>>> from studies.second.intervals import decisions
>>> settings = second.SPEC["parameters"] | {"ticks": 3}
>>> prefix = [[None, None], [1, 0]]
>>> frozen = second.observe({"sentinel_returns": prefix + [[1, 1]]}, settings)
>>> len(frozen["sentinel_returns"])
3
>>> left = list(decisions(prefix + [[1, 1]], settings, second))
>>> right = list(decisions(prefix + [[0, 1]], settings, second))
>>> left[:2] == right[:2], left[2]["inputs"] == right[2]["inputs"]
(True, False)
>>> right[2]["forager_share"]
{'cumulative_returns': 0.5, 'discounted_returns': 0.15}

```

At tick `t`, each arm receives a tuple of pairs through `t` and just `retention` and `exploration` as settings. The iterator commits the last share from each prefix. Its row contains `tick`, the newly released `sentinel_returns` tuple, the prefix `inputs` digest and `forager_share` keyed by arm. The trace converts tuples to lists. See the [digest recipe](second.md) and [regression tests](../../tests/test_second_intervals.py).

The scorer uses hidden `patch_reward` and `turnover` after allocation. Lower scores mean fewer nectar units foregone per interval. Recovery averages regret over up to six intervals starting at turnover, falling back to the whole run for an empty slice. In each setting the historical, validation and registered records contain one observation digest per world. None can establish the earlier release times. Preserve those records and use a [new dated protocol](../HANDOFF.md) for changes to frozen inputs.

## Which records can I compare?

| Sample | Rows and meaning |
| --- | --- |
| `historical` | `evidence/<key>.json` uses the study operators. The summary delta is proposal minus baseline in raw score units. |
| `validation` | `evidence/validation-<key>.json` uses newly drawn labels and an independent generator and scorer. The row stores `observation`, `actions` and `score`. |
| `registered` | `evidence/public-<key>.json` uses the public draw and includes a restored setting. Look for `inputs`, `actions`, `scores` and `recoveries`. |

The [primary](../../studies/primary/validation.py) and [second](../../studies/second/validation.py) validation modules implement the same generator and scorer signatures. Their scores add `access_failures` and `first_interval` respectively. `diagnostics(op)` checks study-specific controls against the operator module. In validation and registered comparisons, positive gain favors the proposal. Pair by label **within** a sample and study. Keep the two studies' units separate.

The optional [primary](../../studies/primary/jax_policy.py) and [second](../../studies/second/jax_policy.py) JAX modules expose `KERNELS["bees"]`. `bees(rows, p, proposed)` maps a batch of observations to action dictionaries, with `True` selecting the proposal. The second module uses `as_float(x)` and `batched(fn, *inputs)` for 64-bit conversion and vectorized execution. These batch paths retain the frozen observation contract.
