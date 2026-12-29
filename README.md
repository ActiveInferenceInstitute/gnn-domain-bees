# Social evidence in honeybee nest choice and adaptive foraging

[Archived preprint](paper/gnn-domain-bees.pdf) · [Manuscript source](docs/manuscript/) · [Reproduce the work](docs/release.md) · [Evidence](evidence/) · [Contribute](docs/HANDOFF.md) · [Source on main](https://github.com/ActiveInferenceInstitute/gnn-domain-bees/tree/main)

Daniel Ari Friedman · Active Inference Institute · [daniel@activeinference.institute](mailto:daniel@activeinference.institute)

**Preprint** · [DOI 10.5281/zenodo.25581147](https://doi.org/10.5281/zenodo.25581147) · [Concept DOI 10.5281/zenodo.25247831](https://doi.org/10.5281/zenodo.25247831) · [Source release v2026.12.23](https://github.com/ActiveInferenceInstitute/gnn-domain-bees/tree/v2026.12.23) · [Zenodo record 25581147](https://zenodo.org/records/25581147) · [alphaXiv AI Track discussion](https://www.alphaxiv.org/abs/2612.honeybee-social-evidence-nest-choice-foraging) · [Exploratory analysis](exploratory/) · [Offline HTML](paper/gnn-domain-bees.html)

For software citations, use the [GNN release index](https://github.com/ActiveInferenceInstitute/.github/blob/main/standards/gnn-releases.md) and the [core archive](https://doi.org/10.5281/zenodo.25306355). For an exact replay, follow the original engine revisions recorded with each result. The calendar date groups releases and does not override those pins.

## Copied recruitment and physical quorum

Does counting each founding inspection once improve correct quorum under unequal access?

Group copied dances by originating inspection before estimating site quality. The score measures the fraction of swarms with a timely quorum at the superior site. Higher raw scores are better.

[Design](studies/primary/discussion.md) · [GNN model](studies/primary/model.gnn.md) · [Operators](studies/primary/operators.py) · [Settings](settings/primary.json) · [Earlier results](evidence/primary.json) · [Validation results](evidence/validation-primary.json)

## Adaptive foraging under patch turnover

Does recent nectar evidence improve allocation after the rewarding patch changes?

Discount older nectar returns when estimating current patch value. The score measures nectar units foregone per interval. Lower raw scores are better.

[Design](studies/second/discussion.md) · [GNN model](studies/second/model.gnn.md) · [Interval policy](docs/api/second.md) · [Frozen operators](studies/second/operators.py) · [Settings](settings/second.json) · [Earlier results](evidence/second.json) · [Validation results](evidence/validation-second.json)

Run `python3.15 examples/trace.py second` to inspect each allocation. At tick zero both patches receive equal shares. At tick `t` the policy can use returns from samples taken through `t - 1`. Each interval records the digest of the observations released so far.

The [updated methods](docs/manuscript/02_methods.md) clarify the timing claim in the archived preprint. The frozen second-study runners pass the complete episode to the reference rules, which process returns in order. Their single observation digest covers the episode and cannot establish what was available at an earlier deadline. The [interval trace](examples/README.md) enforces that boundary separately and leaves the registered records unchanged.

Both studies use paired synthetic worlds. Keep their units separate. The evaluator can use hidden states when scoring those choices. A tied score can arise even when the actions differ.

[Research context](studies/synthesis.md) · [Formal assumptions](formal/README.md) · [Shared methods](https://github.com/ActiveInferenceInstitute/gnn-research) · [Independent checks](https://github.com/ActiveInferenceInstitute/gnn-benchmarks)

## Run the offline checks

Use Python 3.14 or 3.15, Git and a POSIX shell. Run the commands from the repository root. Only execute trusted local study components. `sh run.sh check` also verifies the shared methods lock and that both evidence summaries match their ledgers.

```sh
export PYTHON=python3.15
python3.15 scripts/verify_methods.py
sh run.sh quick
sh run.sh check
PYTHON=python3.14 sh run.sh check
```

## Compare the same sample across engines

Choose `primary` or `second` and specify the sample explicitly. The `historical` ledgers contain the original study runs. The `validation` ledgers use an independent generator and evaluator. The `registered` sample belongs to the subsequent public protocol. Run its full verification, including the preregistration commit check, after the corresponding draw and evidence have been committed; the ancestry check requires full Git history.

```sh
PYTHON=python3.15 sh run.sh round ancestry --all
PYTHON=python3.15 sh run.sh round verify --all
sh run.sh inference primary --sample registered --backend reference
sh run.sh inference second --sample validation --backend reference
sh run.sh inference primary --sample historical --backend reference
```

For the optional native checks, keep the same study and sample. Use a configured CPU JAX environment with 64-bit precision. RxInfer requires Julia and its pinned project dependencies. Install them before an offline run.

```sh
PYTHON=/path/to/jax/bin/python sh run.sh inference primary --sample registered --backend jax
PYTHON=python3.15 sh run.sh inference primary --sample registered --backend rxinfer
```

Compare only estimates that share the same labels, observation rules and prior. The two settings within a sample reuse worlds. Compute the change within each matched world before estimating its uncertainty. These simulations require separate empirical validation.

## Replay the earlier studies

```sh
sh run.sh study plan second
sh run.sh study verify primary
sh run.sh validate --all --quick
sh run.sh full
python3.15 examples/trace.py second
```

The earlier paired studies each use 64 development worlds and 128 worlds in each of two evaluation settings. The [validation summary](evidence/validation-summary.json) covers 512 fresh labels per study under each setting. Preserve the old ledgers when comparing new implementations.

## Earlier controls and reproduction notes

[Study protocol](docs/generative.md) · [Shared methodology](vendor/gnn_research/METHODS.md) · [Claims](docs/claims.md) · [Build the paper](docs/manuscript/README.md) · [License](LICENSE)

The original controls retain their historical model names and file identifiers. The new study protocols use separate records. The [developer guide](docs/README.md) covers the original fixtures.

**How many independent scouts does a swarm need?**

The two-site simulator tracks private assessments, dances and stop signals at the colony, and the scouts physically present at each site. It includes a count-based recruitment rule and a local rule with cross-inhibition and uncertainty-triggered site visits.

[Simulation methods](docs/methods.md) · [Domain GNN model](models/swarm-choice.gnn.md) · [Developer guide](docs/README.md) · [Handoff](docs/HANDOFF.md)

### Replay the swarm

Use Python 3.14 or 3.15. No third-party dependencies or credentials are needed.

```sh
sh run.sh
python3 experiment.py --config fixtures/small.json --seed 17 --output output/run-17.json
python3 tests/independent_scorer.py fixtures/small.json output/run-17.json output/run-17.evaluator.json
```

The default synthetic run elects B at tick 11, with two scouts at A and seven at B. Its total booked travel is 38 scout-ticks. The public JSON records actions and physical events. Its companion contains true site quality, visit ratings, source identities and the evaluator score. Add `--policy count` to choose the count-based rule.

### Run the separate v1 control

```sh
python3 reference.py
```

The [v1 model](models/reference.gnn.md) computes a one-step choice among a possibly copied report, a fresh report and stopping. It checks expected information gain in nats against expected posterior KL divergence. Its reference digest and [expected bytes](tests/expected.json) are independent of the domain simulator.

The domain fixture uses synthetic inputs. Its one-seed pilot and fixed-endorsement tapes illustrate the implemented mechanisms. The [evidence](evidence/pilot.json) records the measured simulator quantities, while the [methods](docs/methods.md) describe the limits of any biological inference.

[Agent instructions](AGENTS.md) · [Citation](CITATION.cff) · [License](LICENSE)

### Model analysis

Does the advantage of local recruitment survive unequal access to the sites?

When the better site took longer to reach, local minus count yielded +25 and +26 better-site wins in two blocks of 64 seeds. When the worse site took longer, the differences were -1 and +3. The comparison keeps the quality gap and shared error fixed and allows unequal travel expenditure.

Run `python3.15 scripts/model_study.py` for the [paired travel study](evidence/model-study.json). The [tests](tests/test_model_study.py) check pairing, travel accounting and agreement with the original equal-access condition.

### Follow-up analysis

How does shared rating error change unique better-site selection across paired seeds?

Across 64 paired seeds, raising shared error from 0.00 to 0.60 changed better-site selections from 50 to 44 under count and from 60 to 58 under local. These paired synthetic worlds use one quality gap, travel setting, and decision deadline.

Regenerate just this [analysis](evidence/robustness.json) with `sh run.sh robustness`. The [calculation](scripts/robustness.py) and [tests](tests/test_robustness.py) accompany the results. Run `sh run.sh evidence` for both the original pilot and the follow-up. Use `git diff --exit-code -- evidence` to check the regenerated records.

Reproduce the model comparison with `sh run.sh model`. Use `sh run.sh robustness` for sensitivity analysis. The [extension](evidence/extension.json), [integration checks](evidence/integration.json) and [assumption checks](evidence/domain-check.json) record different parts of the audit. Read the [public baseline and citation notes](docs/release.md) before interpreting them.
