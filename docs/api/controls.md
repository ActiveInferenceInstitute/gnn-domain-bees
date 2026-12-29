# Reference controls and local analyses

[API guide](README.md) · [Simulator](simulator.md) · [Study operators](studies.md)

## One-step numerical control

[reference.py](../../reference.py) keeps the historical name `gnn-swarm-choice` for digest checks. It values a single choice among `repeat`, `fresh` and `stop` in nats.

```pycon
>>> import reference
>>> parameters = reference.read_model()["parameters"]
>>> result = reference.evaluate(parameters, parameters["copy_probability"])
>>> result["choice"], reference.run()["metrics"]["fresh_net"]
('fresh', 0.063266388121)

```

| Call | Contract |
| --- | --- |
| `read_model(root=ROOT)` | Return the [record](../../models/record.json) after checking its [source](../../models/reference.gnn.md) digest, historical project tag and finite parameters. |
| `evaluate(p, rho)` | Take parameters and a copy probability in [0, 1]. Return `choice` and per-action gain, cost, net value, report probabilities, posterior probabilities and choice probability under `actions`. |
| `compute(p)` | Use `copy_probability` from `p` and return the three net values. |
| `run()` | Return the `gnn-research/reference-v1` record with metrics rounded to 12 decimal places. The CLI compares it to [expected.json](../../tests/expected.json) with `--check`. |

`entropy(ps)` uses natural logarithms and positive masses. The guard `require(ok, message='Reference identity failed')` raises `ValueError` on a failed identity, including stale model input.

## Closed-loop control (v2)

[generative.py](../../scripts/generative.py) books round trips. The [two-site simulator](simulator.md) charges outbound trips. Keep their effort values separate.

```pycon
>>> from scripts.generative import Settings, microcase, simulate
>>> run = simulate(1, Settings(travel_budget=0), "anonymous")
>>> run["status"], run["time"], run["travel"]
('deadline', 36, 0)
>>> microcase()["copy_variance_change"]
0.0

```

| Call | Contract |
| --- | --- |
| `world(seed, scenario)` | Choose `moderate-copy` or `high-copy-far-access`. Return `public` traces by policy, `truth`, `scores` and `recovery`. A correct unique quorum scores one. Unresolved runs use horizon plus one for recovery. |
| `simulate(seed, settings, policy)` | Run one `Settings` instance under `count`, `private`, `anonymous` or `provenance`. Return outcome, time, travel, score, counts, `policy_trace` and `contacts`. Unknown policies and unknown world scenarios raise `ValueError`. |
| `inspection(seed, quality, scout, site, lineage, index, shared_variance)` | Produce a `Report` whose `identity` is the scout, site and inspection index. |
| `posterior_site(reports, shared_variance, *, use_provenance)` | Return mean and variance. With provenance enabled, collapse copied identities and account for shared errors. |
| `select(policy, own, heard, routes, feasible, shared_variance, rng)` | Choose a site index from feasible routes using the supplied reports and random stream. |
| `microcase()` | Return copy, independence, revisit and simultaneous-quorum checks. See [the numerical expectations](../generative.md). |

## Recompute without overwriting an analysis

Import these modules under `scripts`. The functions below compute in memory. Running the files as programs writes the corresponding records under `evidence/`. Follow the [contribution procedure](../HANDOFF.md) before proposing any replacement.

| Module | Calls and result |
| --- | --- |
| [paper_data](../../scripts/paper_data.py) | `build_evidence()` returns the pilot panels, microcases and seeded runs. |
| [robustness](../../scripts/robustness.py) | `classify(outcome, better, worse)` labels one outcome. `paired_counts(before, after)` tabulates matched transitions. `measure()` returns the shared-error comparison. |
| [model_study](../../scripts/model_study.py) | `travel_cell(start, a, b)` compares both policies over 64 seeds starting at `start` with travel times `a` and `b`. |
| [extension](../../scripts/extension.py) | `episode(seed, policy, threshold, travel)` returns an independently replayed result. `summarize(values)` returns mean and standard error. `build()` crosses access and quorum settings. |
| [domain_check](../../scripts/domain_check.py) | `decide(assignments, threshold, *, batched, reverse=False)` returns reached labels. `label(outcome)` names the outcome. `build()` enumerates same-tick arrival orders. |

The last four modules also expose `recompute()` for serialized JSON bytes. The separate [exploratory analysis](../../exploratory/README.md) reuses public labels. Run [sensitivity.py](../../exploratory/sensitivity.py) in a fresh interpreter per study because `run(repo, key, smoke=False)` selects modules using the supplied checkout. Its comparisons are descriptive.
