# Results

## Primary prospective findings

The preassigned primary estimate is the mean paired gain under stress over 512 fresh paired worlds per study, oriented so positive values favor the proposed policy. In Study I, counting each founding inspection once rather than crediting every anonymous packet increased the fraction of swarms with timely quorum at the superior site by 0.02563 (paired SE 0.00703; 65 wins, 419 ties, 28 losses). The mean recovery contrast, proposed minus baseline on the fraction of the required superior-site quorum missing by the deadline, was −0.03345 (SE 0.008668), so the provenance arm also had a smaller mean shortfall. Under the mechanism setting the gain was 0.02539 (SE 0.008671; 53 wins, 432 ties, 27 losses), and restoring the single stress factor—lowering hesitation from 5 to 3—raised the gain to 0.03271 (SE 0.008698; 65 wins, 419 ties, 28 losses). Stress minus mechanism was 0.0002441 (SE 0.004038), and restoration minus stress was 0.00708 (SE 0.002885); no ties changed their underlying full outputs in any setting. These estimates and counts appear in [@tbl:prospective-quorum].

| Setting | Gain (SE) | Wins | Ties | Losses | Changed ties |
|:---|---:|---:|---:|---:|---:|
| Mechanism | 0.02539 (0.008671) | 53 | 432 | 27 | 0 |
| Stress | 0.02563 (0.00703) | 65 | 419 | 28 | 0 |
| Restored | 0.03271 (0.008698) | 65 | 419 | 28 | 0 |

: Prospective public replication for Study I (copied recruitment and physical quorum). Gain is the paired provenance-minus-anonymous fraction of swarms with timely quorum at the superior site; the 512 paired labels per study are reused across settings. {#tbl:prospective-quorum}

In Study II, discounting older sentinel returns rather than cumulating them saved 0.4573 nectar units foregone per interval under stress (paired SE 0.01499; 455 wins, 10 ties, 47 losses). The recovery contrast, proposed minus baseline on mean allocation regret over the first six intervals after turnover, was −0.8127 (SE 0.02995). Under mechanism the gain was 0.7674 (SE 0.01616; 494 wins, 3 ties, 15 losses), and restoring sampling from 0.62 to 0.86 raised the stress gain to 0.4869 (SE 0.01401; 464 wins, 9 ties, 39 losses). Stress minus mechanism was −0.31 (SE 0.01697), and restoration minus stress was 0.02953 (SE 0.01182); changed ties were 3 under mechanism, 10 under stress and 8 under restored conditions. These estimates appear in [@tbl:prospective-foraging]. In both studies, the restoration moves the estimate in the expected direction but does not recover the full mechanism-setting advantage, and the quorum comparison remains dominated by ties.

| Setting | Gain (SE) | Wins | Ties | Losses | Changed ties |
|:---|---:|---:|---:|---:|---:|
| Mechanism | 0.7674 (0.01616) | 494 | 3 | 15 | 3 |
| Stress | 0.4573 (0.01499) | 455 | 10 | 47 | 10 |
| Restored | 0.4869 (0.01401) | 464 | 9 | 39 | 8 |

: Prospective public replication for Study II (adaptive foraging under patch turnover). Gain is the paired nectar saved per interval (cumulative minus discounted loss, oriented positive); the 512 paired labels per study are reused across settings. {#tbl:prospective-foraging}

[@fig:evidence-forest] places the prospective estimates alongside the earlier paired studies and independent validation. The direction agrees across streams, but the magnitude differs by setting and sample, and settings within a sample reuse labels.

![Oriented paired gains across earlier paired studies, independent validation and prospective replication for both studies. Points show paired mean gains and whiskers span ±1.96 paired SE; panels use study-specific units and settings within a sample reuse labels.](figures/evidence-forest.png){#fig:evidence-forest width=100% fig-alt="Forest plots of paired gains with 95% intervals. Study I: Earlier · dev (n=64) -0.0156 (SE 0.0156); Earlier · mech (n=128) +0.0391 (SE 0.0143); Earlier · stress (n=128) +0.0508 (SE 0.0150); Validation · mech (n=512) +0.0410 (SE 0.0082); Validation · stress (n=512) +0.0432 (SE 0.0072); Prospective · mech (n=512) +0.0254 (SE 0.0087); Prospective · stress (n=512) +0.0256 (SE 0.0070); Prospective · restored (n=512) +0.0327 (SE 0.0087) | Study II: Earlier · dev (n=64) +0.9290 (SE 0.0363); Earlier · mech (n=128) +0.7871 (SE 0.0323); Earlier · stress (n=128) +0.4614 (SE 0.0314); Validation · mech (n=512) +0.7893 (SE 0.0159); Validation · stress (n=512) +0.4479 (SE 0.0151); Prospective · mech (n=512) +0.7674 (SE 0.0162); Prospective · stress (n=512) +0.4573 (SE 0.0150); Prospective · restored (n=512) +0.4869 (SE 0.0140)."}

## Independent validation, earlier paired studies and posterior summaries

The original paired studies (64 development, 128 mechanism and 128 stress worlds per study) provide a separate historical reference. For Study I the comparator is packet mean and the proposal is origin mean; the score is the fraction of swarms with timely quorum at the superior site, higher is better, and the difference subtracts comparator from proposed ([@tbl:original-quorum]). Under stress the mean favors the proposed rule; the proposal improves the score in 19 stress worlds and worsens it in 3, and stored decision records differ in 22 worlds. Mean recovery under stress is 0.2132 for the comparator and 0.1533 for the proposal. Development is slightly adverse, with 60 of 64 worlds tied.

| Setting | Worlds | Comparator | Proposed | Difference | Paired SE | Ties |
|:---|---:|---:|---:|---:|---:|---:|
| Development | 64 | 0.8594 | 0.8438 | −0.01562 | 0.01562 | 60 |
| Mechanism | 128 | 0.8555 | 0.8945 | 0.03906 | 0.01426 | 114 |
| Stress | 128 | 0.6348 | 0.6855 | 0.05078 | 0.01496 | 106 |

: Earlier paired estimates for Study I. The comparator is packet mean and the proposed rule is origin mean; difference is proposed minus comparator in fraction of swarms with timely quorum at the superior site. {#tbl:original-quorum}

For Study II the comparator is cumulative returns and the proposal is discounted returns; the score is nectar units foregone per interval, lower is better, and the difference subtracts comparator from proposed ([@tbl:original-foraging]). Under stress the proposal improves the score in 115 worlds and worsens it in 10, and stored decision records differ in 128 worlds. Mean recovery under stress is 2.479 for the comparator and 1.617 for the proposal. The development and mechanism differences are larger in oriented saving than the stress difference, matching the pattern in the public replication.

| Setting | Worlds | Comparator | Proposed | Difference | Paired SE | Ties |
|:---|---:|---:|---:|---:|---:|---:|
| Development | 64 | 1.972 | 1.043 | −0.929 | 0.03625 | 0 |
| Mechanism | 128 | 1.863 | 1.075 | −0.7871 | 0.03225 | 0 |
| Stress | 128 | 1.487 | 1.025 | −0.4614 | 0.0314 | 3 |

: Earlier paired estimates for Study II. The comparator is cumulative returns and the proposed rule is discounted returns; negative differences mean lower nectar loss for the proposal. {#tbl:original-foraging}

The independent validation sample draws 512 fresh labels per study, reused across mechanism and stress settings, with a separate generator and evaluator. Its results are summarised in [@tbl:validation]. For Study I, stress changed the mean gain by 0.002197 (paired SE 0.004182); complete policy outputs differed in 74 mechanism worlds and 92 stress worlds; the recovery contrast was −0.04102 under mechanism and −0.04924 under stress. Changing the symmetric beta shape from 1/2 to 1 changed the predicted probability of a stress win from 0.1406 to 0.1405. For Study II, stress changed the mean gain by −0.3414 (paired SE 0.01625); policy outputs differed in 510 mechanism worlds and 509 stress worlds; the recovery contrast was −1.302 under mechanism and −0.8258 under stress. Changing the beta shape from 1/2 to 1 changed the predicted stress-win probability from 0.8617 to 0.8601.

| Study and setting | Gain | SE | Wins | Ties | Losses |
|:---|---:|---:|---:|---:|---:|
| I · mechanism | 0.04102 | 0.008211 | 58 | 438 | 16 |
| I · stress | 0.04321 | 0.007249 | 72 | 420 | 20 |
| II · mechanism | 0.7893 | 0.01591 | 497 | 4 | 11 |
| II · stress | 0.4479 | 0.01511 | 442 | 22 | 48 |

: Independent validation with 512 paired labels per study, reused across mechanism and stress settings. Units follow each study: fraction of swarms with timely quorum at the superior site (Study I, higher better) and nectar saved per interval (Study II, oriented positive). {#tbl:validation}

[@fig:paired] compares the original paired studies with independent validation for mechanism and stress. Intervals describe Monte Carlo uncertainty under each specified generator; reusing a seed across settings need not preserve every draw when program branches change, and the intervals do not address model misspecification, repeated comparisons or uncertainty about real population parameters. A tie in a finite simulation leaves open differences on other histories.

![Squares show original paired studies (128 worlds per setting) and circles independent validation (512 fresh labels per study, reused across mechanism and stress) under mechanism and stress. Points are oriented mean gains, whiskers span ±1.96 paired SE, and panels use different units.](figures/paired.png){#fig:paired width=100% fig-alt="Two panels of oriented paired gains with 95% intervals. Study I (fraction timely quorum at superior site): mechanism original 0.0391 (SE 0.0143), validation 0.0410 (SE 0.0082); stress original 0.0508 (SE 0.0150), validation 0.0432 (SE 0.0072). Study II (nectar units saved per interval): mechanism original 0.787 (SE 0.0323), validation 0.789 (SE 0.0159); stress original 0.461 (SE 0.0314), validation 0.448 (SE 0.0151). Positive values favor the proposed rule."}

The posterior predictive summary of winning in a fresh simulation is shown through the mechanism and stress settings and through the paired stress-minus-mechanism shift in [@tbl:shift]. Both decisive and conditional win probabilities use independent symmetric Beta(1/2, 1/2) priors; when every pair ties the conditional win probability stays at its prior. For the magnitude comparison we orient each score difference so positive favors the proposal and subtract mechanism from stress within seed label. The quorum endpoints react differently: distinguishing recruitment origins helps somewhat more often under stress, yet most quorum comparisons still tie. The foraging advantage narrows when the rich patch moves. JAX computes the paired moments and predictive probabilities [@jaxteam], while RxInfer independently fits both probability factors [@bagaev2023]; both use the same outcome records. Agreement checks the computations, not the simulation assumptions.

| Study | Mechanism | Stress | Shift | SD |
|:---|---:|---:|---:|---:|
| Quorum | 0.09367 | 0.1479 | 0.01172 | 0.008962 |
| Foraging | 0.9691 | 0.8918 | −0.3257 | 0.0362 |

: Posterior predictive win probabilities and paired stress-minus-mechanism shifts. Mechanism and stress columns are predictive probabilities of a win; shift and SD are in each study's own score units. {#tbl:shift}

## Held-out closed-loop comparison and fixture illustrations

The closed-loop provenance model compares four policies in development (64 moderate-copy worlds) and held-out worlds (128 high-copy-far-access worlds). [@tbl:heldout] reports the mean correct unique quorum per world in each regime. The two working-estimate policies differed by one net correct quorum in each regime with opposite signs: provenance was slightly lower in development and slightly higher in held-out worlds. In held-out worlds, mean time to unique quorum with unresolved outcomes charged at the deadline penalty was 9.04 ticks for anonymous and 8.85 for provenance. Count and private-rating controls use different visit rules, so their differences do not isolate provenance.

| Regime | Worlds | Count | Private | Anonymous | Origin | Gain (SE) |
|:--|--:|--:|--:|--:|--:|--:|
| Moderate copies | 64 | 23.44% | 53.125% | 64.06% | 62.50% | −1.56 (1.56) |
| More copies and longer far route | 128 | 31.25% | 52.34% | 54.69% | 55.47% | +0.78 (1.75) |

: Held-out closed-loop comparison of correct unique quorum per world. Gain is origin minus anonymous in percentage points with paired SE in parentheses; rows use separate seeds and jointly different environments. {#tbl:heldout}

In the hand control, the reported variance is unchanged by duplicating an inspection. A second distinct inspection from the same scout lowers the variance to 0.02420, while a second inspection from an independent lineage lowers it to 0.01902. A batch with two scouts at each of two sites and a threshold of two records both sites. With five copies of one assessment, the correlation sum is 25, yielding one effective sample by [@def:effective-endorsement] and [@eq:m67a05a605bad]. Five distinct scouts in groups of three and two add eight ordered within-lineage pairs to the diagonal contribution of five; at $\rho=0.60$ the denominator is $5+8(0.60)=9.8$, yielding 2.55 effective samples. Five distinct independent scouts yield $25/5=5$. Under every assignment, the five public dances left the colony physically empty and the event tape ended at the deadline. The arrival microcase reached A at tick 2 with occupancies A = 4 and B = 1 despite A having lower quality; a separate tape with four arrivals at each site in the same batch produced a simultaneous quorum with no winner. [@fig:panel1] visualizes these effective sample counts, their correlations and the zero-arrival deadline.


The four seed-17 fixture trajectories share base draws and are reported in [@tbl:seed17]. Here $\rho$ is the shared variance fraction. Tick and occupancy refer to the terminal event; travel is measured in booked scout-ticks. All four runs selected the higher-quality site B. The default local run produced two dance actions and four uncertainty-triggered visits, booked 38 scout-ticks of travel, and finished at tick 11 with seven scouts at B; its cumulative travel charge was 1.90 cost units. Changing the common variance fraction from 0 to 0.60 changed the count-policy arrival time by two ticks in this world. The two local trajectories reached quorum at the same tick and differed in both travel and terminal occupancy. These descriptive comparisons contain one paired draw and do not estimate an error rate. Plates [@fig:panel2], [@fig:panel3] and [@fig:panel4] display the terminal occupancy, physical quorum timing and booked travel for these runs.

| Policy | $\rho$ | Tick | At A | At B | Travel | Winner |
|:--|--:|--:|--:|--:|--:|:--|
| Count | 0.00 | 7 | 0 | 5 | 26 | B |
| Count | 0.60 | 9 | 0 | 5 | 28 | B |
| Local | 0.00 | 11 | 1 | 7 | 36 | B |
| Local | 0.60 | 11 | 2 | 7 | 38 | B |

: Paired seed-17 fixture trajectories. Tick and occupancy are terminal values; travel is booked scout-ticks over the episode. {#tbl:seed17}




An independent event reader reproduced the terminal ticks, occupancy, travel costs and score from each tape. Relabeling the two physical sites reproduced the same terminal ticks and interchanged the winner counts over the test seed set, including at equal true quality.

Across the 64 paired seeds of the seed-sensitivity analysis, [@tbl:sensitivity] counts terminal outcomes at each policy and shared-error fraction. Under count, ten better-site wins at $\rho=0$ changed to seven worse-site wins and three simultaneous quorums at $\rho=0.60$; four originally worse-site wins switched to the better site, giving a net change of −6 better-site wins out of 64 (paired SE 5.8 percentage points). Under local, two better-site wins changed to worse-site wins and no seed gained a better-site win, giving a net change of −2 out of 64 (paired SE 2.2 percentage points). [@fig:panel5] shows the outcome composition and these paired shifts with all terminal outcomes in the denominator.

| Policy | $\rho$ | Better site | Worse site | Simultaneous | Deadline |
|:--|--:|--:|--:|--:|--:|
| Count | 0.00 | 50 | 14 | 0 | 0 |
| Count | 0.60 | 44 | 17 | 3 | 0 |
| Local | 0.00 | 60 | 4 | 0 | 0 |
| Local | 0.60 | 58 | 6 | 0 | 0 |

: Paired seed sensitivity over 64 matched seeds. Each row counts all terminal outcomes; better-site selections use all 64 worlds as denominator. {#tbl:sensitivity}

![Over 64 paired seeds, raising shared rating error from 0.00 to 0.60 changed unique better-site selections from 50 to 44 under count (paired Δ −9.4 percentage points, SE 5.8) and from 60 to 58 under local (Δ −3.1 percentage points, SE 2.2); all terminal outcomes remain in the denominator.](figures/panel-5.png){#fig:panel5 width=94% fig-alt="Stacked bars of terminal outcomes out of 64 paired worlds. Count rho 0.00: better 50, worse 14, simultaneous 0, deadline 0. Count rho 0.60: better 44, worse 17, simultaneous 3, deadline 0. Local rho 0.00: better 60, worse 4, simultaneous 0, deadline 0. Local rho 0.60: better 58, worse 6, simultaneous 0, deadline 0. Paired changes: count net -6 wins; local net -2 wins."}

## Access asymmetry, thresholds and event order

The access factorial is exploratory and uses two 64-seed blocks; [@tbl:access] reports unique quorums at B and total extra travel under local recruitment in scout-ticks from [@eq:md5bac06938d9]. When the better site B took longer to reach, local minus count yielded +25 and +26 better-site wins in the two blocks. When the worse site A took longer, the differences were −1 and +3. All eight paired comparisons required more booked travel under local recruitment. In the first block the small reversal with slower access to A comprised five seeds won only by count and four won only by local; in the second block three seeds favored count alone and six favored local alone.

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

: Exploratory site-access factorial. Count and Local are unique better-site quorums per 64 seeds; $\Delta W$ and total extra travel $\Delta T$ are local minus count. {#tbl:access}

The physical-quorum extension crosses thresholds 2, 4 and 6 with routes (4,2), (3,3) and (2,4) on 32 matched seeds. [@tbl:quorum-access] reports the local-minus-count better-site contrast in percentage points for each route and the far-minus-near change with its paired standard error. The near, equal and far columns are local minus counting in percentage points; the change subtracts near from far; extra travel on the far route is measured in scout-ticks. At equal routes and quorum two, 10 local and 9 count runs were unresolved; at quorum six with B far, two runs per rule were unresolved. The win indicator keeps those runs in the denominator. [@fig:panel6] displays the far-minus-near change with 95% intervals and the route components; the quorum-2 interval includes zero, so the access-amplification pattern is clearest at quorums 4 and 6.

| Quorum | Near | Equal | Far | Change (SE) | Travel |
|--:|--:|--:|--:|--:|--:|
| 2 | −6.25 | 0.00 | 3.125 | 9.38 (5.24) | −0.125 |
| 4 | −6.25 | 3.125 | 28.125 | 34.38 (10.63) | 15.00 |
| 6 | 0.00 | 6.25 | 31.25 | 31.25 (8.32) | 22.88 |

: Exploratory quorum-by-access contrast in percentage points. Change is far minus near with paired SE; Travel is mean far-route local-minus-count travel per episode in scout-ticks. {#tbl:quorum-access}

::: {#ex:quorum-winner-switch .example title="A threshold can reverse the elected site"}
In the local run of seed 256 with B far, quorum two elected the worse site at tick 4 after 18 booked scout-ticks. Quorum four elected the better site at tick 15 after 90 booked scout-ticks. The runs share their event history up to the earlier stop.
:::

The replay in [@ex:quorum-winner-switch] illustrates the distinction between a later stopping time and a different winner, and shows the conditional boundary in [@prop:threshold-decision-boundary] on a recorded case. The extension evidence retains wins, unresolved flags, terminal ticks and travel per seed. [@fig:panel6] shows why an aggregate access contrast depends on threshold and route asymmetry.

![Local-minus-count better-site wins when B is farther, minus the same contrast when B is nearer: 9.38 (SE 5.24) at quorum 2, 34.38 (SE 10.63) at quorum 4, 31.25 (SE 8.32) at quorum 6 percentage points; each cell uses 32 matched seeds and whiskers span ±1.96 paired SE.](figures/panel-6.png){#fig:panel6 width=94% fig-alt="Access-by-quorum contrast in percentage points with 95% intervals: quorum 2: far-minus-near change 9.38 (SE 5.24), near -6.250, far +3.125, extra far travel -0.125 scout-ticks, quorum 4: far-minus-near change 34.38 (SE 10.63), near -6.250, far +28.125, extra far travel +15.000 scout-ticks, quorum 6: far-minus-near change 31.25 (SE 8.32), near +0.000, far +31.250, extra far travel +22.875 scout-ticks."}

The same-tick arrival census tests whether serializing a log can manufacture a unique winner. [@tbl:arrival-order] counts ordered assignments at each threshold. Batch counts simultaneous crossings, Unique counts ties that became unique wins under first crossing, and Reversed counts cases where reversing stored rows changed the winner. Each row covers 256 ordered assignments. The batched scorer matched independent site counts under every permutation and exchanged the reached sites under relabeling; first crossing agreed with the batch when at most one site reached quorum. At quorum five both methods retained 70 deadline outcomes. These entries count ordered tapes under explicit stress conditions and assign no probability to a natural arrival order. The census is consistent with the batch-order statement in [@prop:batch-order].

| Quorum | Batch | Unique | Reversed |
|--:|--:|--:|--:|
| 3 | 182 | 182 | 92 |
| 4 | 70 | 70 | 40 |
| 5 | 0 | 0 | 0 |

: Exhaustive same-tick arrival census over 256 ordered assignments per threshold. Batch is simultaneous outcomes; Unique is conversions to unique winners by first crossing; Reversed is winner switches under row reversal. {#tbl:arrival-order}

## Exploratory sensitivity, recovery trade-offs and omissions

The two-factor sensitivity diagnostics reuse the public labels and receive no independent replication. Each grid cell has 512 paired labels; the two settings columns within a row and the intermediate rows reuse those labels. For Study I, [@tbl:grid-quorum] varies hesitation and the high quorum. The original endpoint change was 0.0070801 (paired SE 0.0028849), the alternative change was 0.0036621 (SE 0.0016313), and their paired interaction in [@eq:twofactors] was −0.003418 (SE 0.0026728). At the original setting of the second parameter, moving between endpoints changed released observations for 0 labels, the pair of policy outputs for 0 and the pair of scores for 218; the gain changed for 48 labels and the winning policy switched strictly for 0. A policy output can include a probability even when the terminal action stays the same. Earlier departures alter realized occupancy even when both policies emit exactly the same records as before. Changing the quorum from six to five scouts roughly halves the endpoint contrast.

| Hesitation | Original 6, gain (SE) | Alternate 5, gain (SE) |
| --- | --- | --- |
| 5 | 0.025635 (0.0070297) | 0.031982 (0.0085689) |
| 4 | 0.031982 (0.0080069) | 0.033936 (0.00897) |
| 3 | 0.032715 (0.0086984) | 0.035645 (0.0092036) |

: Exploratory Study I grid of paired gain in fraction timely quorum at the superior site by hesitation and high-quorum setting (n = 512 paired labels per cell). {#tbl:grid-quorum}

For Study II, [@tbl:grid-foraging] varies sampling and retention. The original endpoint change was 0.029531 (paired SE 0.011818), the alternative change was 0.029531 (SE 0.0098257), and their paired interaction was 0 (SE 0.0078773). At the original setting of the second parameter, moving between endpoints changed the released observations for 512 labels, the pair of policy outputs for 494 and the pair of scores for 484; the gain changed for 469 labels and the winning policy switched strictly for 35. A policy output can include a probability even when the terminal action stays the same. Increasing sampling helps discounted returns at both memory settings; longer retention reduces the advantage at every sampled rate, yet the two endpoint slopes agree to display precision while intermediate gains differ. Sampling and forgetting cannot be estimated from a single endpoint difference.

| Sampling | Original 0.73, gain (SE) | Alternate 0.9, gain (SE) |
| --- | --- | --- |
| 0.62 | 0.45733 (0.014987) | 0.32929 (0.011217) |
| 0.68 | 0.4709 (0.015112) | 0.33935 (0.01105) |
| 0.74 | 0.47447 (0.014581) | 0.34234 (0.011197) |
| 0.8 | 0.47746 (0.0142) | 0.34708 (0.011163) |
| 0.86 | 0.48686 (0.014006) | 0.35882 (0.010692) |

: Exploratory Study II grid of paired gain in nectar units foregone per interval by sampling and retention (n = 512 paired labels per cell). {#tbl:grid-foraging}

Under the hypothetical recovery trade-off in [@eq:recoverysign], recovery may already contribute to the primary score, so the weight $t$ measures an additional preference and needs separate justification before practical use. Omission sensitivity in [@tbl:omissions] reports the smallest number of most favorable pairs whose removal erases a strict lead, based on the capped bound in [@eq:omitpairs]. In the mechanism setting, removing the 26 most favorable swarms erases the quorum advantage, whereas erasing the allocation advantage requires 474 selected omissions. Both calculations use 512 pairs, though the scores have different units. The difference shows how strongly the first result depends on a small set of favorable outcomes: the quorum gain is concentrated, while the foraging gain is spread more broadly across pairs. The accompanying Lean development proves the conditional inequalities and checks recorded comparisons; the proofs do not establish field validity or the appropriateness of any recovery weight.

| Setting | Study I omissions | Study II omissions |
|:---|---:|---:|
| Mechanism | 26 | 474 |
| Stress | 27 | 388 |
| Restored | 34 | 417 |

: Smallest prefix of most favorable pairs that can erase the strict lead while retaining at least one label (512 pairs per cell). {#tbl:omissions}

## Optional sensing control

At the base fees the best fixed schedule scored 0.491287 nats and the conditional rule scored 0.491287 nats. The largest reduction on the fee grid was 0.000060 nats at a multiplier of 2. Ten deterministic plans were evaluated by exact enumeration, so the fee grid has no sampling error. These scores concern prediction of the binary state under the specified channels and prices; they cannot be converted to the domain outcome. [@eq:m8f4953e2faf6] defines the value being evaluated.

## What the evidence supports—and what it does not

The evidence supports several bounded conclusions inside the specified simulators. First, both proposals improve the primary stress mean in the 512-world prospective replication: Study I by +0.02563 (paired SE 0.00703) and Study II by +0.4573 (SE 0.01499), with the same positive direction in the earlier paired control and independent validation ([@fig:evidence-forest], [@fig:paired]). Second, single-factor restorations move the estimates in the expected direction—faster departures +0.00708 (SE 0.002885) and higher sampling +0.02953 (SE 0.01182)—but only partially close the gap to mechanism settings. Third, the formal results establish conditional identities for batch ordering, precision, quorum-boundary success and regret direction ([@prop:swarm-v2-batch], [@prop:quorum-prefix], [@prop:batch-order], [@prop:threshold-decision-boundary], [@prop:regret-shift]), and the arrival census shows that among 256 ordered assignments at quorum four, first crossing converts all 70 simultaneous outcomes into unique winners and reverses 40 of those winners under row reversal ([@tbl:arrival-order]). Fourth, access asymmetry amplifies the local-versus-count contrast at quorums 4 and 6, while local recruitment always booked more travel ([@fig:panel6], [@tbl:access], [@tbl:quorum-access]); these comparisons are exploratory.

The evidence does **not** establish uniform or field-level benefit. The original quorum development contrast was negative (−0.01562, SE 0.01562), and the held-out closed-loop comparison was near zero (+0.00781, SE 0.01752; 3 favorable, 123 ties, 2 adverse; [@fig:panel7]). Most prospective quorum worlds tied (419 of 512 under stress), so the mean gain is carried by a minority of decisive worlds, while the foraging gain is more broadly distributed but also ignores depletion and communication feedback. The high-copy held-out regime jointly changes copy amplification, lineage variance and access asymmetry, so it cannot isolate one cause. The two-factor Study I interaction is small and unresolved (−0.003418, SE 0.0026728), the Study II endpoint slopes agree but intermediate gains differ, and these grids reuse the same 512 labels with no multiplicity correction. The recovery weights and omission counts are descriptive; the arrival census is exhaustive over constructed same-tick batches but assigns no natural probability; and the optional sensing control lives in nats and a binary state rather than in honeybee outcomes. Most importantly, no field data enter these analyses: provenance tags are observable only in the provenance arm, lineage is fixed, and real colonies may recognize copies, forget at different rates, or respond through stop signals and physical timing not represented here.
