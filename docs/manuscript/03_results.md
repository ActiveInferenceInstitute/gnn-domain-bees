# Results

## Report provenance under equal travel caps

The last column gives the paired difference in percentage points between provenance and anonymous scoring, with the standard error in parentheses.

| Regime | Worlds | Count | Private | Anonymous | Origin | Gain (SE) |
|:--|--:|--:|--:|--:|--:|--:|
| Moderate copies | 64 | 23.44% | 53.125% | 64.06% | 62.50% | −1.56 (1.56) |
| More copies and longer far route | 128 | 31.25% | 52.34% | 54.69% | 55.47% | +0.78 (1.75) |

The two working-estimate policies differed by one net correct quorum in each regime, with opposite signs. In held-out worlds the mean time to unique quorum with unresolved outcomes charged at the deadline penalty was 9.04 ticks for anonymous and 8.85 for provenance. Count and private-rating controls use different visit rules, so their differences do not isolate provenance.

In the hand control, the reported variance is unchanged by duplicating an inspection. A second distinct inspection from the same scout lowers the variance to 0.02420, while a second inspection from an independent lineage lowers it to 0.01902. A batch with two scouts at each of two sites and a threshold of two records both sites. This separates evidence precision from scoring order and from the closed-loop outcome.

With five copies of one assessment, the correlation sum was 25, yielding one effective sample. Five distinct scouts in groups of three and two added eight ordered within-lineage pairs to the diagonal contribution of five. At $\rho=0.60$, the denominator was $5+8(0.60)=9.8$, yielding 2.55 effective samples. Five distinct independent scouts yielded $25/5=5$. Under every assignment, the five public dances left the colony physically empty and the event tape ended at the deadline. The arrival microcase reached A at tick 2 with occupancies A = 4 and B = 1, despite A having lower quality. A separate tape with four arrivals at each site in the same batch produced a simultaneous quorum, with no winner.

| Policy | $\rho$ | Tick | At A | At B | Travel | Winner |
|:--|--:|--:|--:|--:|--:|:--|
| Count | 0.00 | 7 | 0 | 5 | 26 | B |
| Count | 0.60 | 9 | 0 | 5 | 28 | B |
| Local | 0.00 | 11 | 1 | 7 | 36 | B |
| Local | 0.60 | 11 | 2 | 7 | 38 | B |

The table reports one set of shared base draws at seed 17. Here $\rho$ is the shared variance fraction. Tick and occupancy refer to the terminal event. Travel is measured in booked scout-ticks. All four runs selected the higher-quality site. The default local run produced two dance actions and four uncertainty-triggered visits, booked 38 scout-ticks of travel, and finished at tick 11 with seven scouts at B. Its cumulative travel charge was 1.90 cost units. Changing the common variance fraction from 0 to 0.60 changed the count-policy arrival time by two ticks in this world. The two local trajectories reached quorum at the same tick and differed in both travel and terminal occupancy. The descriptive comparisons contain one paired draw and do not estimate an error rate.

An independent event reader reproduced the terminal ticks, occupancy, travel costs and score from each tape. Relabeling the two physical sites reproduced the same terminal ticks and interchanged the winner counts over the test seed set, including at equal true quality.

| Policy | $\rho$ | Better site | Worse site | Simultaneous | Deadline |
|:--|--:|--:|--:|--:|--:|
| Count | 0.00 | 50 | 14 | 0 | 0 |
| Count | 0.60 | 44 | 17 | 3 | 0 |
| Local | 0.00 | 60 | 4 | 0 | 0 |
| Local | 0.60 | 58 | 6 | 0 | 0 |

Each row counts terminal outcomes for all 64 seeds. Under count, ten better-site wins at $\rho=0$ changed to seven worse-site wins and three simultaneous quorums at $\rho=0.60$. Four originally worse-site wins switched to the better site, giving a net change of $-6$ better-site wins. Under local, two better-site wins changed to worse-site wins and no seeds gained a better-site win.

## Access time changes the policy comparison

When the better site took longer to reach, local minus count yielded +25 and +26 better-site wins in two blocks of 64 seeds. When the worse site took longer, the differences were -1 and +3. All eight paired comparisons required more booked travel under local recruitment. The table reports unique quorums at B per 64 seeds and total extra travel under local recruitment in scout-ticks.

| Block start | A ticks | B ticks | Count | Local | $\Delta W$ | $\Delta T$ |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 2 | 2 | 44 | 58 | 14 | 244 |
| 0 | 2 | 4 | 29 | 54 | 25 | 970 |
| 0 | 4 | 2 | 58 | 57 | −1 | 544 |
| 0 | 4 | 4 | 43 | 57 | 14 | 860 |
| 64 | 2 | 2 | 45 | 57 | 12 | 302 |
| 64 | 2 | 4 | 29 | 55 | 26 | 1202 |
| 64 | 4 | 2 | 57 | 60 | 3 | 562 |
| 64 | 4 | 4 | 47 | 59 | 12 | 796 |

The small reversal with slower access to A in the first block comprised five seeds won only by count and four won only by local. In the second block three seeds favored count alone and six favored local alone. The shared-error comparison below uses the original equal-access condition.



## Physical quorum changes the access comparison

The near, equal and far columns report the local rule minus counting in percentage points as the route to B varies. The change subtracts near from far with the paired standard error in parentheses. Extra travel on the far route is measured in scout-ticks.

| Quorum | Near | Equal | Far | Change (SE) | Travel |
|--:|--:|--:|--:|--:|--:|
| 2 | −6.25 | 0.00 | 3.125 | 9.38 (5.24) | −0.125 |
| 4 | −6.25 | 3.125 | 28.125 | 34.38 (10.63) | 15.00 |
| 6 | 0.00 | 6.25 | 31.25 | 31.25 (8.32) | 22.88 |

The extra travel column reports mean local-minus-count travel per episode. At equal routes and quorum two, 10 local and 9 count runs were unresolved. At quorum six with B far, two runs per rule were unresolved. The win indicator keeps those runs in the denominator.

::: {#ex:quorum-winner-switch .example title="A threshold can reverse the elected site"}
In the local run of seed 256 with B far, quorum two elected the worse site at tick 4 after 18 booked scout-ticks. Quorum four elected the better site at tick 15 after 90 booked scout-ticks. The runs share their event history up to the earlier stop.
:::

The replay in [@ex:quorum-winner-switch] illustrates the distinction between a later stopping time and a different winner. The extension evidence retains wins, unresolved flags, terminal ticks and travel per seed.

## A serialized log can manufacture a unique winner

Batch counts simultaneous crossings. Unique counts ties that became unique wins under first crossing. Reversed counts cases where reversing the stored rows changed the winner.

| Quorum | Batch | Unique | Reversed |
|--:|--:|--:|--:|
| 3 | 182 | 182 | 92 |
| 4 | 70 | 70 | 40 |
| 5 | 0 | 0 | 0 |

Each row covers 256 ordered assignments. The batched scorer matched independent site counts under every permutation and exchanged the reached sites under relabeling. First crossing agreed with the batch when at most one site reached quorum. At quorum five both methods retained 70 deadline outcomes. Table entries count ordered tapes under explicit stress conditions. They assign no probability to a natural arrival order.

## Optional sensing control

At the base fees the best fixed schedule scored 0.491287 nats and the conditional rule scored 0.491287 nats. The largest reduction on the fee grid was 0.000060 nats at a multiplier of 2. These scores concern prediction of the binary state under the specified channels. They cannot be converted to the domain outcome.

![Counts use all seeded worlds at each setting, including deadlines and simultaneous quorums.](figures/panel-5.png){#fig:panel5 width=94% fig-alt="worlds selecting better site. Count 0.00 50, Count 0.60 44, Local 0.00 60, Local 0.60 58."}

![Local-minus-count better-site wins when B is farther, minus the same contrast when B is nearer. Each point uses 32 matched seeds.](figures/panel-6.png){#fig:panel6 width=94% fig-alt="percentage points. Quorum 2 9.375, Quorum 4 34.375, Quorum 6 31.25."}
