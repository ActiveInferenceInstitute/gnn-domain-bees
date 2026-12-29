# Two-site simulator and trace contract

[API guide](README.md) · [Command-line replay](cli.md) · [Simulation methods](../methods.md)

Use the modules under `src.gnn_swarm_choice` for the original event simulation. Its `count` and `local` policies run over individual scouts and an inclusive clock. The [primary study](studies.md) instead dispatches once per condition.

## Replay a fixture in memory

```pycon
>>> from src.gnn_swarm_choice.binding import FIXTURE, check_model
>>> from src.gnn_swarm_choice.sites import load_config
>>> from src.gnn_swarm_choice.simulation import generate
>>> config = load_config(FIXTURE)
>>> episode = generate(config, 17)
>>> result = episode.public["outcome"]
>>> result["winner"], result["tick"], result["occupancy"]
('B', 11, {'A': 2, 'B': 7})
>>> episode.evaluator["score"]["travel_ticks"], episode.evaluator["score"]["wrong_site"]
(38, False)
>>> episode.public["config_sha256"] == config.digest, len(check_model())
(True, 64)

```

[`generate(config, seed, policy=Policy.LOCAL)`](../../src/gnn_swarm_choice/simulation.py) returns an `Episode` containing two dictionaries. Use an integer seed and `Policy.COUNT` or `Policy.LOCAL` from [scouts](../../src/gnn_swarm_choice/scouts.py). The strings `"count"` and `"local"` also work. An unknown policy raises `ValueError`. The function does no file I/O.

## Load and check inputs

| Source | Call and result |
| --- | --- |
| [sites](../../src/gnn_swarm_choice/sites.py) | `load_config(path)` reads UTF-8 JSON from a `Path` and rejects duplicate keys. `parse_config(value)` accepts a decoded object. Both return a frozen `Config` and raise `ValueError` for invalid configuration fields. |
| [binding](../../src/gnn_swarm_choice/binding.py) | `check_model(path=MODEL, fixture=FIXTURE)` compares the [GNN declaration](../../models/swarm-choice.gnn.md) with the executable axes, factors, actions, clock, connections and fixture parameters. It returns the model file's SHA-256 hex digest. Binding drift raises `ValueError`. |

Start from [small.json](../../fixtures/small.json). The schema is `gnn-swarm-choice/config-v1`. Use the exact flat keys, including the `Rules` fields. Parsing groups them into `config.rules`. There must be two founding lineages, at least two scouts, a quorum between one and the scout count, and two distinct nonblank site labels. Each site's quality lies in [0, 1]. Its positive integer travel time must fit the deadline. Count fields reject booleans.

`json_bytes(value)` serializes sorted, two-space-indented JSON with a final newline and rejects nonfinite numbers. `Config.digest` hashes that encoding after flattening the rules. `addressed_rng(seed, stream, *address)` returns a deterministic `Random` for a stream and coordinates. On the evaluator side, `noise = Noise.draw(config, seed)` samples shared and individual noise. Call `noise.assess(config, site, scout, lineage)` with integer indexes to obtain a private rating.

## Decide, then score physical events

Each `ScoutView` contains a tick, last site, remaining budgets and a tuple of two `SiteView` records. A site view exposes an optional own rating, anonymous dance and stop counts from the previous tick, and reachability. It carries no true quality or origin ID.

| Call | Result |
| --- | --- |
| `belief(rating, rules)` | A `Belief` with mean and variance. A missing rating retains the prior. |
| `cue_weight(site, estimate, rules)` | A local recruitment weight using consistency, repeated dances and stops. |
| `choose(view, rules, policy, rng)` | A `Decision` with action, site index or `None`, and reason. Actions are `visit`, `dance`, `inhibit` and `wait`. A foreign view raises `TypeError`. |

Create [`q = Quorum(labels, threshold)`](../../src/gnn_swarm_choice/quorum.py) to track physical presence. Pass lists of `(scout, site_index)` pairs to `q.apply_batch(departures, arrivals)`. Departures precede arrivals. A mismatched departure or duplicate presence raises `ValueError`. Then `q.check(tick, deadline)` returns `None` to continue or an `Outcome` with `status`, `tick`, `winner`, `reached` and `occupancy`. A single crossing gives `decided`. Two crossings give `simultaneous`. No crossing at the last tick gives `deadline`. The last two cases have no winner.

`score(config, outcome, travel_ticks)` charges travel when booked, even for a trip interrupted by termination. It reports `best_sites`, `quality_loss`, `travel_cost`, `travel_ticks`, `unresolved` and `wrong_site`. Without a winner, loss and wrong-site status are `None`. With equal qualities and a single winner, loss is zero and wrong-site status is `None`.

## Pair the two records

- `gnn-swarm-choice/public-v1` records site labels, clock, quorum, events and outcome. Action events expose availability of private visits, decisions and costs. Ratings stay private.
- `gnn-swarm-choice/evaluator-v1` contains qualities, base noise, assessments, visit and endorsement links, private views and score. Event indexes refer to the public event array.
- Both carry `seed`, `policy` and `config_sha256`. Only the [CLI writer](../../experiment.py) adds `model_sha256` and `execution` with revision and tracked-change status. The evaluator's `public_sha256` hashes the public record including the model digest and excluding `execution`, using `json_bytes`.

The [independent scorer](../../tests/independent_scorer.py) reads a JSON object with `read_trace(path)`. Use the decoded configuration dictionary for `replay(public, config)`, which returns an outcome and booked travel ticks, and `tally(public, evaluator, config)`, which returns the score. `effective_count(ids, lineages, rho)` computes a variance-equivalent count for a nonempty fixed set of endorsements. The scorer CLI also checks the trace pair and invokes [`verify_seeded_trace(public, evaluator, config)`](../../tests/seeded_trace.py) to compare views, actions and private links.
