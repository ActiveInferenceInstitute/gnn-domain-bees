# Exploratory sensitivity to a second assumption

This exercise reuses the 512 recorded labels for each study. We chose the alternative settings after the original analyses. These comparisons give no new independent replication or empirical validation. All parameters outside the two named controls remain at their registered stress values. Each row reports the average paired gain and its standard error. Positive gain favors the proposal. The interaction is the change in gain from the first row to the last under the alternative assumption minus the same change under the original assumption. We form both differences within each label before taking their mean and standard error.

Run from a trusted domain checkout with Python 3.14 or 3.15. Each command replays both contexts, compares the two original endpoint ledgers exactly and checks the complete exploratory output.

```sh
python3.15 -I -B exploratory/sensitivity.py . primary --check exploratory/primary.json
python3.15 -I -B exploratory/sensitivity.py . second --check exploratory/second.json
python3.15 -I -B exploratory/test_sensitivity.py
```

The diagnostic counts exact changes in generated state, released observation, the pair of complete policy outputs, the pair of scores and the oriented gain. A policy output may include probabilities, timing or an internal record alongside a physical decision. A matched label reuses the random stream, while a changed generator parameter can change which events consume it. The two contexts share labels, so subtracting marginal standard errors is invalid. The tables are descriptive. We made no correction for inspecting multiple cells.

## Study I

Does reducing the high quorum by one scout make earlier departures consequential?

The proposal `origin_mean` competes with `packet_mean`. Gain is measured in fraction of swarms with timely quorum at superior site. The two columns vary `quorum_high`.

| `hesitation` | Original 6, gain (SE) | Alternative 5, gain (SE) |
| --- | --- | --- |
| 5 | 0.025635 (0.0070297) | 0.031982 (0.0085689) |
| 4 | 0.031982 (0.0080069) | 0.033936 (0.00897) |
| 3 | 0.032715 (0.0086984) | 0.035645 (0.0092036) |

The original endpoint change was 0.0070801 (0.0028849). The alternative change was 0.0036621 (0.0016313). Their paired interaction was **-0.003418 (0.0026728)** in the same units.

| Original context, first versus last row | Generated state | Observation | Policy output | Score | Gain | Strict preference reversal |
| --- | --- | --- | --- | --- | --- | --- |
| Labels changed out of 512 | 512 | 0 | 0 | 218 | 48 | 0 |

Earlier departures alter realized occupancy even when both policies emit exactly the same records as before. Changing the quorum from six to five scouts roughly halves the endpoint contrast. A field test would need arrival times and physical occupancy separately from inspection messages.

[Machine-readable grid](primary.json) · [Original protocol](../studies/primary/protocol.json) · [Source model](../studies/primary/operators.py) · [Independent generator and scoring](../studies/primary/validation.py)

## Study II

Does longer memory blunt the benefit of extra sampling after turnover?

The proposal `discounted_returns` competes with `cumulative_returns`. Gain is measured in nectar units foregone per interval. The two columns vary `retention`.

| `sampling` | Original 0.73, gain (SE) | Alternative 0.9, gain (SE) |
| --- | --- | --- |
| 0.62 | 0.45733 (0.014987) | 0.32929 (0.011217) |
| 0.68 | 0.4709 (0.015112) | 0.33935 (0.01105) |
| 0.74 | 0.47447 (0.014581) | 0.34234 (0.011197) |
| 0.8 | 0.47746 (0.0142) | 0.34708 (0.011163) |
| 0.86 | 0.48686 (0.014006) | 0.35882 (0.010692) |

The original endpoint change was 0.029531 (0.011818). The alternative change was 0.029531 (0.0098257). Their paired interaction was **0 (0.0078773)** in the same units.

| Original context, first versus last row | Generated state | Observation | Policy output | Score | Gain | Strict preference reversal |
| --- | --- | --- | --- | --- | --- | --- |
| Labels changed out of 512 | 512 | 512 | 494 | 484 | 469 | 35 |

Increasing sampling helps discounted returns at both memory settings. Longer retention reduces the advantage at every sampled rate, yet the two endpoint slopes agree to display precision. The intermediate gains differ. Sampling and forgetting cannot be estimated from a single endpoint difference.

[Machine-readable grid](second.json) · [Original protocol](../studies/second/protocol.json) · [Source model](../studies/second/operators.py) · [Independent generator and scoring](../studies/second/validation.py)
