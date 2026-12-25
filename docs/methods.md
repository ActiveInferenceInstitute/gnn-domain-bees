# Two-site simulation methods

## Units and inputs

`fixtures/small.json` is a strict config-v1 fixture. It defines two fixed site qualities (0.40 and 0.65), twelve scouts, two founding lineages, a thirty-tick deadline, a two-tick outbound trip and two-tick dwell at each site, and a physical quorum of four. A tick is an abstract simulation unit. Quality and cost units are dimensionless. Experimental configs can vary each site's quality and travel duration separately. The travel charge is 0.05 cost units per scout-tick booked, including travel whose arrival is cut off by early termination. The departure event models immediate return to the cluster, which can act on the departure tick.

## Draws, sources and views

`sites.Noise` draws one standard normal $Z_l$ per lineage and one standard normal $E_i$ per scout. A rating of site $s$ is $q_s+\sigma(\sqrt{\rho}Z_l+\sqrt{1-\rho}E_i)$. The default scale is 0.30 and the common variance fraction is 0.60. Changing only the common fraction pairs runs on true site quality, travel duration, marginal assessment variance and the underlying random draws. Same-scout revisit to the same site and lineage reuses the rating and ID. Different sites share that scout's residual. Different scouts in the same lineage are correlated. A dance points to the existing assessment that produced it. A recruited scout inherits the lineage of an evaluator-selected visible sponsor. Its own visit can add fresh private evidence without creating a new lineage.

At tick zero one founder is sent to each site. Founders have separate lineages. Other scouts begin at the cluster with alternating default lineage memberships for unguided exploration. Contacts, sponsor draws, world draws and policy sampling use separate keyed streams. A given seed controls all streams. A key uses stable integer physical coordinates such as scout IDs and tick, never display labels. Changing an event schedule can delete or create draw opportunities without shifting subsequent addressed draws.

A scout receives only its own last rating at each visited site, the previous tick's anonymous visible dance counts, targeted stops heard at the previous tick, reachability, and its own budgets. A stop can reach a scout whose latest visit was to the targeted site. Signals are restricted to the cluster and cannot be seen at their emission tick. A scout cannot contact itself. Missing private ratings retain the prior. Missing contacts yield integer zero. The action interface rejects foreign observation objects and does not provide hidden fields.

## Policy and event order

Each direct observation yields a marginal Gaussian update from mean 0.50, prior standard deviation 0.30 and observation standard deviation 0.30. The updated mean is the average of the prior mean and the rating, and variance is 0.045. A known rating is used at most once per site's marginal belief. Both policies have the same physical quorum, search rate and travel rules. A scout without a direct visit may follow a visible dance or explore. The count policy weights recruitment by raw visible counts and uses its own marginal estimates. The local policy applies a bounded consistency weight and a discount for repeated anonymous counts. When a received stop or small difference between marginal estimates warrants an alternative-site visit, it can spend its one optional revisit. Otherwise it can target the competitor with a stop if it sees a competing dance and supports its last site. A received stop also suppresses advertising. Each scout may advertise twice and inhibit once by default. Unresolved preference ties in the fallback site's ranking use the scout-specific policy stream.

For each inclusive tick from 0 to the deadline:

1. Remove all visits due to end and record the physical departures.
2. Add all trips due to arrive, look up or generate their private assessments, and record arrivals.
3. Check the threshold for both sites against the full physical snapshot. A single threshold crossing elects a winner. If both sites cross, the terminal status is simultaneous with no winner. If neither qualifies at the deadline, terminate unresolved. Quorum detection includes arrivals at the deadline.
4. For each scout available at the cluster, compute its view from the previous tick's signals and choose an action. Apply booked travel and collect this tick's new signals for the next tick.

Sites are occupied on half-open intervals from arrival until departure. The same scout cannot be present at two sites or count twice toward one threshold. Renaming display labels leaves the coupled outcome unchanged except for the names. True-quality equality does not affect the event mechanism. A sole physical winner at equal quality has zero quality loss and an undefined wrong-site indicator. Unresolved cases also have undefined wrong-site and quality loss values.

## Replay and scored claims

From this repository run the commands in the [README](../README.md). The public trace contains serialized pre-action frames with private values redacted to availability flags. The evaluator trace links assessments to arrival and dance rows by zero-based public event index. Its private-view rows also allow the corresponding direct ratings to be reconstructed for each policy action. The evaluator companion links to the public record by SHA-256 after removing execution metadata. The CLI reader independently recomputes occupancy, terminal status, travel cost, and evaluator scores from the physical tape. A separate simulator replay regenerates the public view, action, and reason at every event and compares its private assessment and view links with the evaluator companion. It uses the seed and checked-out implementation, so it checks reproducibility of policy decisions. The independent physical replay supplies the separate score calculation. Neither check writes individual ratings into the public trace. Both records include the seed, canonical config digest and domain model digest. The Git revision and tracked-dirty status are recorded as execution metadata. Reproduction uses the same config, policy, seed and implementation.

| Check | Expected | Replay evidence |
| --- | --- | --- |
| Five public dances and no arrivals | No election | Deadline tick 30, both occupancies zero |
| Visit-only microcase | Four at A and one at B elect A | A at tick 2, wrong site, 10 scout-ticks |
| Equal-tick four arrivals at each site | Simultaneous | No winner at tick 2 |
| Default config, local rule, seed 17 | B at tick 11, 38 scout-ticks | A = 2 and B = 7, cost 1.90, correct site |
| Fixed five-report uncertainty | Copies add no fresh evidence | Effective counts 1.00, 2.55 and 5.00 |

The effective sample count divides 25 by the sum of the five-by-five error correlation matrix. The independent scorer and test fixtures exercise these values. `python3 scripts/paper_data.py` regenerates the panel values and four seeded comparisons in [the evidence file](../evidence/pilot.json). The score's wrong-site indicator is an episode outcome. A probability estimate requires independent colonies and a prespecified treatment of unresolved outcomes.

## Scope and limitations

The model uses two synthetic lineages, Gaussian noise, fixed travel and dwell times per site, simple contact routing and a heuristic local policy. The rule does not recover hidden ancestry. Marginal uncertainty is a local approximation because ratings from one scout can be correlated. The model provides no fit of dance duration, stop effectiveness or timing to bee data. The paired closed-loop illustrations can produce different dance counts and therefore cannot isolate the effect of dependence while keeping signaling fixed. That control is exercised only in the scripted five-report fixture. The original single-step v1 report-valuation control remains separate.

## Independent GNN reader check

For the source check, set `GNN` to the standalone Generalized Notation Notation checkout at `574a43ed25670d52e1e6c0a8418ab25cb2f47041`. Run `python3 -I bind.py "$GNN"` for the original v1 control and `python3 -I scripts/verify_model.py "$GNN"` for the new domain declaration. Each command authenticates the parser files against the repository pin before loading them. The domain record in `models/domain-reader.json` captures source digest, declared axes, parameter names and connection count. Parsing establishes the declared graph structure. Tests and independent calculations separately exercise the executable semantics.

The linked study model records (`studies/primary/binding.json`, `studies/second/binding.json` and their matching `model.record.json` files) were produced with GNN reader commit `65363ceda82a1ee5e048e307bef96078de625829` (version 2026.12.12). This is a historical record-reader revision, not the current v6.0.0 repository pin `574a43ed25670d52e1e6c0a8418ab25cb2f47041`; its parser subset is not covered by `models/binding.json`. Because those records are frozen in both prospective protocols, re-parsing them under the current pin would change binding and model hashes and require a new dated protocol. They remain documented provenance records rather than first-class checks under the current pin.

## From a copied report to a delayed quorum

The generic decision control specifies how likely a report is to repeat a previous message. It has no travel clock. The domain process instead couples report origins to lineages and lets access time change the opportunity to recruit. A shared variance fraction is a correlation parameter, so substituting it for a copying probability would change the model.

Run `python3.15 scripts/model_study.py` to vary access to each cavity separately. Bookings are charged even when a quorum interrupts travel. Read the per-seed outcome arrays in `evidence/model-study.json` alongside the effort arrays. An advantage measured in unique better-site wins need not survive a fixed budget. The first block reuses all 64 earlier seeds. The second block uses separate draws. Both share the same physical and behavioral assumptions.

## Optional sensing and the domain experiment

The binary state asks which site is better. A repeated endorsement can copy the original signal. Two reads cannot represent travel time, quorum formation or the delay imposed by a distant site. The first opportunity uses the repeat channel conditional on the original positive signal. The last uses the fresh channel. The state persists. An unavailable report is observed, whereas skipping yields no signal.

[The model](../models/acquisition.gnn.md) extends the [frozen control](../models/reference.gnn.md). Its reader receipt records the graph variables and edges. [The executable solver](../scripts/acquisition.py) evaluates all 10 deterministic policies, including schedules that ignore the first outcome. It checks the optimum against a separate recursion. The input prior and observation parameters come from the source-bound reference record. Each loss combines terminal log loss and read fees in nats. A positive saving measures the value of waiting for information before committing to a second purchase.

| Multiplier | Early fee | Late fee | Fixed loss | Conditional loss | Saving |
|---:|---:|---:|---:|---:|---:|
| 0 | 0.0000 | 0.0000 | 0.419287 | 0.419287 | 0.000000 |
| 0.5 | 0.0060 | 0.0300 | 0.455287 | 0.455287 | 0.000000 |
| 1 | 0.0120 | 0.0600 | 0.491287 | 0.491287 | 0.000000 |
| 2 | 0.0240 | 0.1200 | 0.548331 | 0.548270 | 0.000060 |
| 4 | 0.0480 | 0.2400 | 0.572331 | 0.572331 | 0.000000 |
| 8 | 0.0960 | 0.4800 | 0.592953 | 0.592953 | 0.000000 |

At the base fees the best fixed schedule scored 0.491287 nats and the conditional rule scored 0.491287 nats. The largest reduction on the fee grid was 0.000060 nats at a multiplier of 2. The [branch probabilities and latent-path scores](../evidence/acquisition.json) are reproducible with `python3 scripts/acquisition.py`. Check the regression against the v1 likelihoods in [the reduction test](../tests/test_acquisition.py). The model comparison uses exact enumeration, so the fee grid has no sampling error. Its conclusions depend on the stated channels and prices.
