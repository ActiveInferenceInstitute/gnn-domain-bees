# Interpretation of the original control

Distinct inspections improve the working estimate under the stated noise model. The near-zero correct-quorum contrasts show that this gain need not carry through to the colony’s terminal choice. A belief update can affect subsequent travel, contacts and stop timing before it changes who reaches a site. The exact control isolates information in the reports. The paired colony regimes measure the consequences of different actions under a common cap.

Earlier access experiments changed inhibition, uncertainty-triggered revisits and signal discounting together. Their gains for the better but farther site came with additional travel at the larger thresholds. The revised study gives the two focal rules the same booking cap and action formula. Its timing remains a simplifying model. In particular, source labels are observable in the provenance arm, lineage is fixed within each simulation, and contact draws do not represent observed interactions. The high-copy held-out regime also changes the route and lineage variation. Its mean cannot identify separate effects of these changes.

Field observations distinguish attendance, dance signaling and preparation for departure [@seeley2004quorum; @seeley2003choosing]. A prospective validation would record cavity visits and dance reports with linked scout identifiers, preserve censoring at departures and observation deadlines, and estimate dependence on one set of colonies. Held-out colonies and route contrasts could then check calibration of the predicted inspection differences and observed unique-quorum frequencies. The two simulated routes and fixed dwell provide no conversion to field minutes. Inhibition and attrition would need separate measurement [@seeley2008sensory].

# Two linked experiments

The first experiment isolates a mechanism in the original problem. The second asks a distinct question with a new observation and decision model. Both use synthetic worlds. The development sample comprises 64 seeds. Two held-out settings reuse 128 new seeds, so estimates across these settings are dependent. Each contrast uses a single paired difference per world. A world containing multiple agents, events or factorial cells contributes one observation.

## Independent inspections and timely physical quorum

Nest-site quorum sensing depends on scouts assembling at a candidate site [@seeley2004quorum]. Collective choice also depends on the balance between independent assessments and socially transmitted reports [@list2009independence]. This study asks whether treating repeats of a single inspection as one assessment improves the probability that the superior site receives a physical quorum when it may be harder to reach. The experiment separates the quality estimate made before departure from occupancy measured after scouts travel.

Two sites have different fixed qualities. Several founders at each site draw private noisy inspection values. One randomly chosen founder per site can generate multiple identical dance packets. Each policy sees only imperfect ratings, packet origins, nominal route durations and the configured quorum size. Both dispatch the same cohort to the site with the better estimated quality. The packet policy averages all received values, while the origin policy averages over distinct inspections. For example, the physical quorum criterion at chosen site $i$ with arrivals $A_s$, dwell length $D$, deadline $T$ and threshold $Q$ is

$$
\max_{0\leq t\leq T}\sum_s \mathbf 1\{A_s\leq t<A_s+D\}\geq Q.
$$ {#eq:mc22b3da153cc}

Matched factorial cells independently vary copy amplification, unequal route duration and quorum size. Site quality, founder ratings and the scout-specific departure hesitations are shared. Correct quorum requires the chosen site to be superior and to meet the occupancy threshold. A fractional shortfall records how far the best superior-site occupancy falls below the threshold, including cases in which no scouts are dispatched there. We expect provenance to matter when repeated dances amplify unreliable ratings. Longer routes and higher thresholds can constrain that benefit even when the site ranking is correct.

The model assumes reliable origin tags and a coordinated dispatch, whereas natural scouts use private visits and social signals asynchronously. A validation experiment would place instrumented nest boxes along routes of graded duration and randomize which route leads to the superior box. Video tracking would link dance sequences to founding inspections and record distinct simultaneous arrivals. Held-out swarms would test whether origin counts improve ranking at comparable packet volume and whether independently measured route and dwell times predict timely physical quorum.

### Paired estimates

The comparator is packet mean. The proposed rule is origin mean. The score measures fraction of swarms with timely quorum at superior site, with higher scores preferred. The difference subtracts the comparator from the proposed rule. The last column counts identical scores.

| Setting | Worlds | Comparator | Proposed | Difference | Paired SE | Ties |
|:---|---:|---:|---:|---:|---:|---:|
| Development | 64 | 0.8594 | 0.8438 | -0.01562 | 0.01562 | 60 |
| Mechanism | 128 | 0.8555 | 0.8945 | 0.03906 | 0.01426 | 114 |
| Stress | 128 | 0.6348 | 0.6855 | 0.05078 | 0.01496 | 106 |

Under stress the mean favors the proposed rule. The proposed rule improves the score in 19 stress worlds and worsens it in 3. Stored decision records differ in 22 worlds. The recovery measure is defined as follows. Mean fraction of the required superior-site quorum missing by the dispatch deadline. Its stress means are 0.2132 for the comparator and 0.1533 for the proposal.

Known origin tags and one coordinated dispatch simplify asynchronous recruitment.

## Adaptive allocation following turnover in nectar supply

A patch that has rewarded many consecutive trips can retain a high estimated value after its nectar supply changes. We ask whether discounting older returns allows a foraging cohort to reallocate more quickly to the new rich patch. This study concerns ongoing food collection with patch-specific sampling and adjustable allocation each interval. Site choice and physical quorum do not enter the decision criterion.

Two patches offer different probabilities of a unit nectar load. The identity of the richer patch reverses at a hidden interval drawn around a nominal turnover time. Independent sentinel trips provide one potentially missing binary return per patch and interval. Their outcomes become visible only in the next interval. Both policies have access to the same time-ordered sentinel outcomes and no access to the reward probabilities. For patch $i$, let $I_{i,t}$ identify an observed return and $R_{i,t}$ give its unit load, with $R_{i,t}=0$ when missing. The discounted reward estimate is

$$
\widehat q_{i,t}=\frac{1/2+\sum_{s<t}\lambda^{t-1-s}I_{i,s}R_{i,s}}
{1+\sum_{s<t}\lambda^{t-1-s}I_{i,s}}.
$$ {#eq:mf806bf21a018}

The comparator sets $\lambda=1$ and the adaptive policy retains less than one. Each gives most of its foraging effort to the higher estimated value and retains a fixed fraction at the other patch. We compare expected nectar foregone relative to a fully informed allocation. Early recovery uses the first six intervals from turnover. Discounting should reduce the influence of obsolete returns after turnover. When sentinel outcomes are scarce, a weak prior may dominate before enough new evidence accumulates, and discounting may increase allocation variance in stable periods.

Reward probabilities and sentinel sampling are unaffected by the allocation, so patch depletion and communication feedback are absent. A validation study would instrument two feeders with matched routes and independently vary the timing of a concentration reversal and the sentinel sample schedule. Individual returns, feeder visits and load measurements would establish sampling delay and realized nectar yield. Parameters estimated from training colonies would be held fixed to test predicted allocation over time in separate colonies.

### Paired estimates

The comparator is cumulative returns. The proposed rule is discounted returns. The score measures nectar units foregone per interval, with lower scores preferred. The difference subtracts the comparator from the proposed rule. The last column counts identical scores.

| Setting | Worlds | Comparator | Proposed | Difference | Paired SE | Ties |
|:---|---:|---:|---:|---:|---:|---:|
| Development | 64 | 1.972 | 1.043 | -0.929 | 0.03625 | 0 |
| Mechanism | 128 | 1.863 | 1.075 | -0.7871 | 0.03225 | 0 |
| Stress | 128 | 1.487 | 1.025 | -0.4614 | 0.0314 | 3 |

Under stress the mean favors the proposed rule. The proposed rule improves the score in 115 stress worlds and worsens it in 10. Stored decision records differ in 128 worlds. The recovery measure is defined as follows. Mean allocation regret over the first six intervals beginning at turnover. Its stress means are 2.479 for the comparator and 1.617 for the proposal.

Sentinel exploration and expected patch yields omit depletion feedback and dance dynamics.

## Interpreting the contrasts

In [@fig:paired], a positive value favors the proposed policy after orienting each outcome to its preferred direction. Intervals describe Monte Carlo uncertainty under each specified generator. Reusing a seed across settings need not preserve every draw when program branches change. The intervals do not address model misspecification, repeated comparisons or uncertainty about real population parameters. A tie in a finite simulation leaves open differences on other histories.

![Squares show the original 128 pairs and circles the 512 new pairs. Whiskers extend 1.96 paired standard errors either side of each mean. Panels use different units.](figures/paired.png){#fig:paired width=100% fig-alt="Original and independently generated estimates under mechanism and stress. Positive differences favor the proposed rule."}

## How the advantage changes under stress

A score improvement counts as a win. We estimate the chance of a decisive pair and, conditional on a difference, the chance of a win. Both probabilities have independent symmetric beta priors with half-unit shapes. The table gives the posterior predictive probability of a win in a fresh simulation under each setting. When every pair ties, the conditional win probability stays at its prior.

For the magnitude comparison we orient each score difference $g$ so positive favors the proposal. We keep the same seed label $i$ across the two settings and calculate

$$
s_i=g_{i,\mathrm{stress}}-g_{i,\mathrm{mechanism}}.
$$ {#eq:md0883ca386be}

Shift is the mean of these changes in each study’s own score units. SD is the posterior standard deviation of the mean under uniform simplex weights on the observed seed labels. It describes sensitivity to their relative weights and cannot capture outcomes absent from the simulations.

| Study | Mechanism | Stress | Shift | SD |
|:---|---:|---:|---:|---:|
| Quorum | 0.09367 | 0.1479 | 0.01172 | 0.008962 |
| Foraging | 0.9691 | 0.8918 | −0.3257 | 0.0362 |

The two endpoints react differently. Distinguishing recruitment origins helps somewhat more often under stress, yet most quorum comparisons still tie. The foraging advantage narrows when the rich patch moves. Colony-level validation should record scout identity and patch returns on a common clock so that repeated reports can be separated from repeated visits.

JAX computes the paired moments and predictive probabilities [@jaxteam]. RxInfer independently fits both probability factors [@bagaev2023]. Both use the same outcome records. Agreement checks the computations, while the simulation assumptions require separate validation.

# Independent validation

Deduplication changed the quorum outcome in a minority of worlds. Rapid forgetting remained beneficial under turnover, although missed returns reduced its advantage. In the following table, study I measures successful quorum fraction and study II measures nectar loss per interval. A positive gain favors the proposed policy. Each row has 512 paired comparisons. SE denotes the Monte Carlo standard error.

| Study and setting | Gain | SE | Wins | Ties | Losses |
|:---|---:|---:|---:|---:|---:|
| I · mechanism | 0.04102 | 0.008211 | 58 | 438 | 16 |
| I · stress | 0.04321 | 0.007249 | 72 | 420 | 20 |
| II · mechanism | 0.7893 | 0.01591 | 497 | 4 | 11 |
| II · stress | 0.4479 | 0.01511 | 442 | 22 | 48 |

## Study I. Copied recruitment and physical quorum

Dispersing scouts among five nearby nest boxes delayed worker piping and swarm departure relative to a single box in paired trials [@seeley2004quorum]. That manipulation concerns the concentration of scouts at a cavity. Here copied reports can change the dispatch choice, while travel and residence times determine whether enough scouts are simultaneously present after dispatch.

Separating the quality of a decision from the timing of arrivals clarifies what a missed quorum means. The independent evaluator records two events per scout, arrival and departure. It sums their signed changes at a common time before updating peak occupancy, so a departure at the instant another scout arrives cannot inflate the peak. A correct dispatch that misses quorum contributes to a separate access failure rate. An incorrect dispatch contributes a full shortfall even when the inferior site fills quickly.

The independent generator preserves the founders’ reports and each scout’s hesitation across access and quorum treatments. A development check increases the number of identical reports from one founding inspection while holding travel fixed. It records how often the packet rule changes dispatch and checks that grouping by origin preserves the original choice. This invariance relies on accurate inspection identity. Repeated visits that supply new information would violate the copying assumption.

A prospective test would annotate founding visits, dance repetitions and time-stamped occupancy independently. Estimate travel and dwell distributions on separate swarms, then assess the dispatch and access errors on held-out swarms with unequal travel times.

Stress changed the mean gain by 0.002197 (paired SE 0.004182). The complete policy outputs differed in 74 mechanism worlds and 92 stress worlds. The recovery endpoint was mean fraction of the required superior-site quorum missing by the dispatch deadline. Its proposed-minus-comparator contrast was -0.04102 under the mechanism and -0.04924 under stress.

Changing the symmetric beta shape from one half to one changed the predicted probability of a stress win from 0.1406 to 0.1405.

## Study II. Adaptive foraging under patch turnover

Seeley and colleagues related changes in nectar profitability to both recruitment and abandonment of food sources [@seeley1991nectar]. Those two processes can change the apparent speed of reallocation even if individual memory remains fixed. The sentinel design holds sampling independent of recruitment to isolate the effect of discounting past returns.

A sentinel flight samples the patch at departure, and the compartment for the next interval receives the result. The generator separates load variability from the chance that an observer records a return. Within each matched development example, changing the observation rate therefore leaves the underlying loads fixed. The evaluation charges the fraction of the cohort sent to the poorer patch times the current reward gap and the size of the cohort.

The development calculation holds the reversal time fixed and compares complete observation, partial observation and total loss of sentinel reports. As a check on the recursive policy, it reconstructs each patch estimate directly from all available past reports, including the decay during missing intervals. A numerical tie can depend on summation order. The check compares the direction of preference only when the direct estimates differ by more than one trillionth.

An empirical test would change the reward at paired feeders and record both attempted visits and observed returns. Hold out entire colony sessions and compare the first six intervals of resource loss. Detection that depends on nectar load would invalidate the independent missingness assumption and should be measured before interpreting differences in memory length.

Stress changed the mean gain by -0.3414 (paired SE 0.01625). The complete policy outputs differed in 510 mechanism worlds and 509 stress worlds. The recovery endpoint was mean allocation regret over the first six intervals beginning at turnover. Its proposed-minus-comparator contrast was -1.302 under the mechanism and -0.8258 under stress.

Changing the symmetric beta shape from one half to one changed the predicted probability of a stress win from 0.8617 to 0.8601.

# Prospective replication and sensitivity

We committed each protocol and the executable scoring rules to the public repository before drawing any labels for this replication. We used 512 fresh labels per study. Each label defines a matched comparison under the mechanism and stress settings. A diagnostic run restores one factor in the stress setting to its mechanism value. It shares that label and contributes no extra independent observation.

The primary estimate is the mean gain under stress. A positive gain favors the proposed policy in the study’s own units. Write $g_i(s)$ for the signed gain on label $i$ in setting $s$. If $r$ restores a single factor of the stress setting $s$, the paired sensitivity estimate and its Monte Carlo standard error are

$$
d_i = g_i(r)-g_i(s), \qquad
\bar d=\frac{1}{n}\sum_i d_i, \qquad
\mathrm{SE}(\bar d)=\sqrt{\frac{\sum_i(d_i-\bar d)^2}{n(n-1)}}.
$$ {#eq:pairedrestore}

The effect in [@eq:pairedrestore] measures how the policy comparison changes. A positive value can arise even when both policies deteriorate. Parentheses below give paired standard errors. A tie means equal utility on one label. The last column counts ties on which the full reference outputs differ, including differences in reported probabilities.

## Copied recruitment and physical quorum

Will faster departures restore the value of counting independent inspections when access constrains the quorum? The diagnostic changes `hesitation` from 5 to 3. We measure gain in fraction of swarms with timely quorum at superior site.

| Setting | Gain (SE) | Wins | Ties | Losses | Changed ties |
|:---|---:|---:|---:|---:|---:|
| Mechanism | 0.02539 (0.008671) | 53 | 432 | 27 | 0 |
| Stress | 0.02563 (0.00703) | 65 | 419 | 28 | 0 |
| Restored | 0.03271 (0.008698) | 65 | 419 | 28 | 0 |

Stress minus mechanism was 0.0002441 (0.004038). Restoration minus stress was 0.00708 (0.002885). The recovery endpoint was mean fraction of the required superior-site quorum missing by the dispatch deadline. Its stress difference, proposed minus baseline, was −0.03345 (0.008668).

In the fresh swarms, both policies often reached the same decision. Reducing hesitation made origin weighting somewhat more valuable. The remaining failures are compatible with poorly timed arrivals even when the site ranking is sound.

**Decision boundary.** With scout times and dispatch held fixed, lowering the quorum changes success exactly when dispatch is correct and peak occupancy reaches the lower threshold but falls short of the higher one.

## Adaptive foraging under patch turnover

Does a higher chance of fresh sampling shorten the loss after a patch change? The diagnostic changes `sampling` from 0.62 to 0.86. We measure gain in nectar units foregone per interval.

| Setting | Gain (SE) | Wins | Ties | Losses | Changed ties |
|:---|---:|---:|---:|---:|---:|
| Mechanism | 0.7674 (0.01616) | 494 | 3 | 15 | 3 |
| Stress | 0.4573 (0.01499) | 455 | 10 | 47 | 10 |
| Restored | 0.4869 (0.01401) | 464 | 9 | 39 | 8 |

Stress minus mechanism was −0.31 (0.01697). Restoration minus stress was 0.02953 (0.01182). The recovery endpoint was mean allocation regret over the first six intervals beginning at turnover. Its stress difference, proposed minus baseline, was −0.8127 (0.02995).

Restoring sampling recovered only part of the difference between settings. Even frequent observations can mislead when an old patch keeps contributing to a cumulative return. A field comparison would need timestamps for failed visits as well as successful ones.

**Decision boundary.** For one interval, shifting a positive share toward a patch reduces regret exactly when its reward exceeds the other patch’s reward. After a reward reversal the same shift increases regret.

## Limits of the comparison

The two studies use different labels. The three settings within a study reuse labels, and the paired errors preserve this dependence. The restoration changes one parameter at the stressed values of all others. Its effect can differ at another point in the model. The Lean results establish conditional statements. The matching executable checks test their boundaries on constructed examples. Neither step establishes that the assumed data-generating process holds in the field.


# Exploratory sensitivity of the comparisons

We chose the following diagnostics after examining the registered outcomes. All calculations reuse the public labels. The comparisons describe what happens inside the simulators and supply no independent replication.

## Changing two assumptions together

Write $g_i(a,b)$ for the oriented gain on label $i$. The registered parameter moves from the stressed value $a_0$ to the restored value $a_1$. We repeat that comparison after changing a second parameter from $b_0$ to $b_1$. For each label we calculate

$$
I_i = [g_i(a_1,b_1)-g_i(a_0,b_1)]-[g_i(a_1,b_0)-g_i(a_0,b_0)].
$$ {#eq:twofactors}

The interaction in [@eq:twofactors] has the units of gain. We average it over 512 labels and calculate the standard error from the paired interactions. A small interaction can coexist with different gains throughout the grid. In a sequential simulation the same random stream can yield a different event sequence after the first parameter change.

## Timely quorum

Does reducing the high quorum by one scout make earlier departures consequential?

The proposal `origin_mean` competes with `packet_mean`. Gain is measured in fraction of swarms with timely quorum at superior site. The two gain columns vary `quorum_high`.

| Hesitation | Original 6, gain (SE) | Alternate 5, gain (SE) |
| --- | --- | --- |
| 5 | 0.025635 (0.0070297) | 0.031982 (0.0085689) |
| 4 | 0.031982 (0.0080069) | 0.033936 (0.00897) |
| 3 | 0.032715 (0.0086984) | 0.035645 (0.0092036) |

The original endpoint change was 0.0070801 (0.0028849). The alternative change was 0.0036621 (0.0016313). Their paired interaction was **-0.003418 (0.0026728)** in the same units.

At the original setting of the second parameter, moving between endpoints changed the released observations for 0 labels, the pair of policy outputs for 0 and the pair of scores for 218. The gain changed for 48 labels. The winning policy switched strictly for 0. A policy output can include a probability even when the terminal action stays the same.

Earlier departures alter realized occupancy even when both policies emit exactly the same records as before. Changing the quorum from six to five scouts roughly halves the endpoint contrast. A field test would need arrival times and physical occupancy separately from inspection messages.

## Nectar saved per interval

Does longer memory blunt the benefit of extra sampling after turnover?

The proposal `discounted_returns` competes with `cumulative_returns`. Gain is measured in nectar units foregone per interval. The two gain columns vary `retention`.

| Sampling | Original 0.73, gain (SE) | Alternate 0.9, gain (SE) |
| --- | --- | --- |
| 0.62 | 0.45733 (0.014987) | 0.32929 (0.011217) |
| 0.68 | 0.4709 (0.015112) | 0.33935 (0.01105) |
| 0.74 | 0.47447 (0.014581) | 0.34234 (0.011197) |
| 0.8 | 0.47746 (0.0142) | 0.34708 (0.011163) |
| 0.86 | 0.48686 (0.014006) | 0.35882 (0.010692) |

The original endpoint change was 0.029531 (0.011818). The alternative change was 0.029531 (0.0098257). Their paired interaction was **0 (0.0078773)** in the same units.

At the original setting of the second parameter, moving between endpoints changed the released observations for 512 labels, the pair of policy outputs for 494 and the pair of scores for 484. The gain changed for 469 labels. The winning policy switched strictly for 35. A policy output can include a probability even when the terminal action stays the same.

Increasing sampling helps discounted returns at both memory settings. Longer retention reduces the advantage at every sampled rate, yet the two endpoint slopes agree to display precision. The intermediate gains differ. Sampling and forgetting cannot be estimated from a single endpoint difference.

The two cover panels show these gains in their respective units. Bars represent one paired standard error within a cell. A line joins evaluated settings to guide the eye. It does not specify an interpolation law.

## What is recovery worth?

Let $g$ denote mean gain and $r$ the proposed policy’s mean recovery loss minus the baseline’s. A nonnegative weight $t$ converts recovery units into score units. For this hypothetical tradeoff,

$$
U(t)=g-tr,\qquad
(\forall t\geq 0,\ U(t)>0)\ \Longleftrightarrow\ (g>0\ \land\ r\leq 0).
$$ {#eq:recoverysign}

The equivalence in [@eq:recoverysign] follows by testing zero and allowing arbitrarily large weights. Recovery may already contribute to the primary score. The weight measures an additional preference and needs a separate justification before practical use.

## How concentrated is a strict lead?

Orient individual contributions $x_i$ toward the leading arm. For any threshold $z\geq 0$, removing a set $D$ of at most $k$ labels discards a total bounded by

$$
\sum_{i\in D} x_i\ \leq\ kz+\sum_i\max(0,x_i-z).
$$ {#eq:omitpairs}

Each term is at most its capped part plus the positive excess. Sorting contributions from largest to smallest attains the worst removal. We report the smallest prefix that can erase the lead while retaining at least one label. A zero denotes an initial tie. If every pair favors one policy, no such prefix exists. The bound in [@eq:omitpairs] holds regardless of the probability that a particular pair goes missing.

| Setting | Study I omissions | Study II omissions |
|:---|---:|---:|
| Mechanism | 26 | 474 |
| Stress | 27 | 388 |
| Restored | 34 | 417 |

In the mechanism setting, removing the 26 most favorable swarms erases the quorum advantage. Erasing the allocation advantage requires 474 selected omissions. The two scores have different units, but each sensitivity calculation uses 512 pairs. The difference shows how strongly the first result depends on a small set of favorable outcomes.

The accompanying Lean development proves the conditional inequalities and checks recorded comparisons. The proofs do not establish field validity or the appropriateness of any recovery weight.

## What travel and recruitment can each explain

Counting inspection origins removes one source of dependence in the simulated ratings. A real swarm has another route to the same outcome. Scouts can direct stop signals toward supporters of a competing site [@seeley2012stop]. A decline in repeated recruitment could therefore reflect cross-inhibition even if no scout recognizes two dances as copies. The distinction matters here because a better ranking still has to produce enough simultaneous visitors before the deadline.

A prospective comparison could pair time-stamped dance records with independent counts at candidate sites. Fix the prediction time before inspecting outcomes. For each swarm, score the predicted superior site first, then the time to sustained occupancy at that site. Compare models using packet count, distinct marked visitors, and observed stop signals. A marked visitor can inspect a site more than once, so visitor identity alone cannot define a founding inspection. Repeat the analysis on visits with complete departure and return histories. If the distinct-visit advantage vanishes after conditioning on inhibition and trip time in held-out swarms, the copy explanation loses support.

Patch turnover gives a different test. Rapid reallocation can follow more frequent encounters with the changed patch even when the weight on each return is constant. Align foraging records by independently measured changes in reward and compare reallocations after the same number of fresh returns. A benefit that tracks elapsed time alone favors a clock-based decay rule. A benefit that follows the arrival of new samples favors an update driven by encounters. Hold out whole colonies so shared experience cannot appear in both calibration and evaluation.
