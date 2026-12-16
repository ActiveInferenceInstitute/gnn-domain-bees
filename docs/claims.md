# Evidence and claim provenance

| Claim | Source or executable measurement | Scope |
|---|---|---|
| Scout buildup was associated with piping. Dancer agreement was neither necessary nor sufficient. | Seeley and Visscher (2003), p. 511 abstract and pp. 515–517 results, [article](https://bees.ucr.edu/sites/default/files/2020-06/bes54.pdf). The abstract reports the monitoring design and contrasts the two proposed signals. | Four experimental swarms. The simulator’s thresholds were authored separately. |
| Stopping and booked travel are weakly monotone in quorum. | src/gnn_swarm_choice/simulation.py checks quorum before decisions and uses addressed randomness. scripts/extension.py checks both implications over all matched comparisons. | Assumes quorum changes stopping only. |
| How far access moved the policy contrast depends on quorum. | scripts/extension.py::build → evidence/extension.json, cells and interaction. scripts/robustness.py::replay checks occupancy and travel. The worked example is at 4:B far, seed 256. | Paired Monte Carlo errors describe 32 seeds under one quality gap and shared-noise fraction. |
| Cue, shared rating error and access results in the earlier studies. | evidence/pilot.json, evidence/robustness.json, evidence/model-study.json and evidence/acquisition.json. | Synthetic fixture studies. |

Natural thresholds, heterogeneous colony sizes and the separate contribution of each bundled recruitment feature remain unverified.

## Same-tick event ordering

- The synchronous scorer preserves both qualifying sites on a common tick. First crossing converted 70 of 256 tapes to unique choices at quorum four, and reverse serialization changed 40 of those choices. See the [census](../evidence/domain-check.json), [generator](../scripts/domain_check.py), and [independent count controls](../tests/test_domain_check.py).
- [The Lean module](../formal/Domain.lean) proves batch permutation invariance and rules out dual first crossing on a single new arrival from below threshold. It covers the stated empty-start batch model and the one-arrival counting step.
- The same [Lean module](../formal/Domain.lean) lifts batch permutation invariance to any finite distribution of arrival worlds. This is a property of reserializing a fixed batch, with no intervention on the generative arrival process.

## Binding the formal and numerical controls

Read [the exact domain statements](../formal/Domain.lean) alongside [the domain experiment](../evidence/domain-check.json), its [implementation](../scripts/domain_check.py) and [tests](../tests/test_domain_check.py). The proof obligation and the reproducible numerical comparison have different scopes.

The [price and classification comparison](../evidence/report-market.json) comes from [the finite experiment](../scripts/report_market.py), with [negative controls](../tests/test_report_market.py). [ReportMarket.lean](../formal/ReportMarket.lean) treats supported decoders under a finite prior. [PaidRead.lean](../formal/PaidRead.lean) handles the single reading and the inclusion of fixed plans. [Blackwell (1953)](https://doi.org/10.1214/aoms/1177729032) supplies the comparison-of-experiments context. The publication metadata and DOI were cross-checked against the local benchmark bibliography and the FEP Formal bibliography. The particular swap kernel, price rule and measurements are local derivations.

## Generative study

Does provenance-aware recruitment improve correct physical quorum under copied reports and unequal access?

The [study protocol](generative.md) specifies the estimand and an independent small example. The [matched results](../evidence/generative.json) bind the settings, implementation, two ledgers and split-level summaries. The contrast is provenance minus anonymous. This synthetic colony has fixed anonymous contact probabilities and observed simulated source tags in the provenance policy. It does not quantify field performance.
