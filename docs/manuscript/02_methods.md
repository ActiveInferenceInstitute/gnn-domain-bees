# Methods

## Design at a glance

The two studies share a paired synthetic-world logic but differ in unit, observation process, policy and outcome. [@tbl:design] summarises the inferential target and design of each; [@fig:design] maps the arms, information boundaries, settings and four evidence streams. Values in the table come from the study protocols and settings.

| Element | Study I · Copied recruitment and physical quorum | Study II · Adaptive foraging under patch turnover |
|:--|:--|:--|
| Research question | Does counting each founding inspection once improve correct physical quorum under unequal access? | Does recent nectar evidence improve allocation after the rewarding patch changes? |
| Unit of analysis | Paired synthetic world (label); one contrast per world and setting. Earlier paired cells average across eight within-world factorial conditions. | Paired synthetic world (label); one contrast per world and setting. Scores average over 30 intervals. |
| Arms and comparators | Proposal provenance (origin mean) counts each founding inspection once; baseline anonymous/packet mean credits every dance packet. Supplementary count and private-rating controls. Earlier paired control compares origin mean with packet mean. | Proposal discounted returns (retention 0.73) versus baseline cumulative returns (retention 1.0); exploration 0.15, eight foragers, weak prior for missing samples. |
| Information boundary | Policies see noisy ratings, nominal routes, quorum and—only in the provenance arm—simulated origin tags. Hidden site quality is evaluator-only. | The rules use delayed binary returns, which can be missing. The evaluator retains the realized reward sequence and reversal time. Allocation does not affect rewards. |
| Primary outcome | Fraction of swarms with timely quorum at the superior site (correct unique quorum per world); higher is better. | Nectar units foregone per interval relative to a fully informed allocation; lower is better, so oriented gains are positive when nectar is saved. |
| Secondary endpoint | Mean fraction of the required superior-site quorum missing by the dispatch deadline. | Mean allocation regret over the first six intervals after turnover. |
| Pairing and dependence | Matched worlds share site quality, founding ratings, hesitation, routes and addressed draws. Mechanism and stress reuse labels (and restored reuses them again); development uses separate seeds. Validation and prospective samples reuse 512 labels per study across settings. Samples are analysed separately. | Matched worlds share reward sequence, turnover time and sentinel draws. Mechanism and stress reuse labels (and restored reuses them again); development uses separate seeds. Validation and prospective samples reuse 512 labels per study across settings. Samples are analysed separately. |
| Sample sizes | Earlier paired control: 64 development, 128 mechanism, 128 stress worlds. Independent validation and prospective replication: 512 fresh paired labels per study, reused across settings (validation mechanism and stress; prospective mechanism, stress and restored). Closed-loop provenance sample: 64 moderate-copy development (seeds 1000–1063) and 128 high-copy-far-access held-out worlds (seeds 50000–50127). Fixture controls: 64 seeds for sensitivity and access blocks (0–63 and 64–127); 32 matched seeds (256–287) per quorum cell; 256 ordered assignments per arrival threshold. | Earlier paired control: 64 development, 128 mechanism, 128 stress worlds. Independent validation and prospective replication: 512 fresh paired labels per study, reused across settings (validation mechanism and stress; prospective mechanism, stress and restored). Exploratory two-factor grid reuses the 512 public labels. |
| Uncertainty | Paired Monte Carlo standard error, $\mathrm{SD}(d_i)/\sqrt{n}$; displayed intervals use ±1.96 paired SE. Posterior predictive beta-binomial summaries use symmetric Beta(1/2, 1/2) or Beta(1,1) priors. No population or model-misspecification uncertainty is estimated. | Paired Monte Carlo standard error, $\mathrm{SD}(d_i)/\sqrt{n}$; displayed intervals use ±1.96 paired SE. Recovery is evaluated on the same paired labels. No field-sampling or structural uncertainty is estimated. |

: Design at a glance for the two paired studies. All outcomes are synthetic; paired Monte Carlo uncertainty describes the specified generators only. {#tbl:design}

![Design of the two paired synthetic studies: arms, information boundaries, stress and restored factors, endpoints, and the four evidence streams (earlier paired control, independent validation, prospective public replication, and exploratory reanalysis).](figures/design.png){#fig:design width=100% fig-alt="Protocol schematic. Study I compares provenance-aware with anonymous recruitment on fraction of swarms with timely quorum at superior site; settings vary copies (3/5/8), far route (4/5/6), hesitation stress 5, restored 3. Study II compares discounted with cumulative returns on nectar units foregone per interval; sampling is 0.95/0.86/0.62, restored 0.86, with retention 0.73 and 8 foragers. Evidence streams are earlier paired control, independent validation, prospective replication (512 paired worlds per study) and exploratory reanalysis of the same public labels."}

### Evidence streams and pairing

Four evidence streams are kept distinct in prose, tables and figures. The **earlier paired control** contains 64 development worlds and 128 worlds in each of two evaluation settings (mechanism and stress) per study. The **closed-loop provenance sample** for Study I contains 64 moderate-copy development worlds and 128 high-copy-far-access held-out worlds drawn by a second implementation. The **independent validation** sample draws 512 fresh labels per study, reused across the mechanism and stress settings, with an independent generator and evaluator. The **prospective public replication** draws 512 fresh paired worlds per study across mechanism, stress and restored settings under a protocol and executable scoring rules committed before labels were drawn. Exploratory analyses reuse the 512 public labels and supply no independent replication.

Pairing means that each contrast is formed within a world before averaging. Because settings within a sample reuse labels, differences between settings are also paired. Different samples, including development, validation and prospective replication, contain separate draws and are never pooled into a single standard error. The original fixture studies and the closed-loop provenance model use different colony sizes, parameter values and scoring conventions; [@fig:design] and the descriptions below keep their information boundaries separate.

## Study I: Copied recruitment and physical quorum

### Paired dispatch model and independent validation

The paired Study I model represents two sites with a fixed quality gap of 0.17 around quality 0.5, four founders per site whose ratings receive Gaussian reporting noise, eight scouts, and a coordinated dispatch to the site with the higher estimated quality (shorter route on a tie). One founder per site can be copied a configurable number of times; packet mean averages every received packet, whereas origin mean first averages by founding inspection identifier and then averages those origin values. The score for each dispatch is whether the chosen site is the superior site and its scout arrival wave reaches the configured quorum by the deadline, where arrival times combine route duration, scout-specific hesitation and a fixed dwell. Averaged over the within-world factorial conditions, the primary unit is the fraction of swarms with timely quorum at the superior site. The secondary recovery endpoint is the mean fraction of the required superior-site quorum missing by the dispatch deadline. A correct dispatch that misses quorum contributes to access failure; an incorrect dispatch contributes a full shortfall even when the inferior site fills quickly.

The development setting uses three copies, a far route of four ticks and report noise 0.19. The mechanism setting uses five copies, a far route of five ticks and noise 0.24. The stress setting crosses eight copies, a far route of six ticks, hesitation 5 (versus the base 3) and a high quorum of 6 (versus 5). The near route is two ticks, the low quorum is three, the deadline is 10 ticks and dwell is 4 ticks. [@tbl:design] lists the sample sizes.

For a chosen site with arrivals $A_s$, dwell $D$, deadline $T$ and threshold $Q$, the physical quorum criterion is

$$
\max_{0\leq t\leq T}\sum_s \mathbf 1\{A_s\leq t<A_s+D\}\geq Q.
$$ {#eq:mc22b3da153cc}

The event in [@eq:mc22b3da153cc] is evaluated after all arrivals and departures on a tick are batched, so a departure at the instant another scout arrives cannot inflate peak occupancy. The independent validation implementation draws its worlds from a separate random stream, preserves founder reports and hesitation across access and quorum treatments, and scores arrivals from scratch [@morris2019simulation]. Development diagnostics vary copy amplification while holding travel fixed, verify that origin grouping is invariant to copy count when inspection identity is preserved, and check that a single correct dispatch missing quorum is not counted as a successful quorum.

### Closed-loop provenance model

A second, independent closed-loop model addresses the same provenance question with feedback between signals and visits. Each colony has eight scouts, two sites, a four-scout quorum, a 36-tick deadline and a 96 scout-tick round-trip travel budget. An addressed draw assigns quality 0.68 to one site and 0.38 to the other. Two founders initially visit different sites. A booking pays both legs of the route up front; scouts inspect on arrival, remain four ticks, traverse the return leg and then transmit their latest inspection. A transmitted value becomes visible at the next tick to idle scouts reached by the contact draw. Development worlds show two copies of each transmission and routes of 2 and 4 ticks; held-out worlds show four copies and routes of 2 and 5 ticks. Choosing among reachable sites uses estimated quality and uncertainty with the same route penalty and tie handling across focal policies. The provenance rule counts each inspection once, pools inspection residuals within scout, and combines scout means within lineage; the anonymous rule credits every observation at its marginal precision. A count policy and a private-rating policy are supplementary controls. A correct unique quorum scores one; wrong, simultaneous and deadline outcomes score zero. The secondary endpoint is time to unique quorum with unresolved worlds charged 37 ticks. Outcomes are compared over development seeds 1000–1063 and held-out seeds 50000–50127.

For site $s$, scout $i$ in lineage $\ell(i)$ and its $n$th inspection, the observation is

$$
R_{sin} = q_s + L_{s,\ell(i)} + S_{si} + E_{sin}.
$$ {#eq:swarm-v2-inspection}

The three zero-mean Gaussian terms in [@eq:swarm-v2-inspection] are independent at their addresses. The shared lineage standard deviation is 0.23 in development and 0.30 in held-out worlds; scout and new-inspection variances are 0.01 and 0.0225. A dance copy preserves $(s,i,n)$ and its value, whereas a fresh site visit increments $n$. The working Gaussian site prior has mean 0.5 and variance 0.04; it summarizes a given sample and supplies a visit score. The quality generator fixes a gap and the realized sample is endogenous, so the score is a working estimate for the agent rather than an exact posterior over simulated worlds. The held-out regime jointly changes copy count, lineage variance and route asymmetry, so its mean contrast describes that configuration rather than isolating the effect of one parameter.

### Fixture two-site simulator and event-order controls

The fixture simulator (`fixtures/small.json`, `src/gnn_swarm_choice/`) supplies the microcase checks, seed-17 illustrations, paired seed sensitivity, site-access factorial, quorum-threshold extension and arrival-order census analyzed in the results and plates. It contains twelve scouts and two sites with fixed dimensionless qualities $q_A=0.40$ and $q_B=0.65$. A trip takes two ticks and an arrival adds two ticks of occupancy; two founders leave at tick zero, one for each site. Other scouts begin at the cluster. Site access time and the quality gap are configurable. The physical threshold is four scouts and the deadline is tick 30.

Let $Z_\ell$ be a lineage shock and $E_i$ a scout-specific residual. Both are drawn once per episode from independent standard normal distributions. The rating for scout $i$ at site $s$, visiting with lineage $\ell$, is

$$
Y_{is\ell}=q_s+\sigma\left(\sqrt{\rho}\,Z_\ell+
\sqrt{1-\rho}\,E_i\right),
\qquad \sigma=0.30,\quad \rho\in[0,1].
$$ {#eq:m9249ce271407}

For distinct scouts within a fixed lineage the error correlation is $\rho$ in [@eq:m9249ce271407]. A second report copied from an earlier assessment has identical error. Revisiting the same site with the same lineage reuses the assessment and its identifier; revisiting another site shares the scout residual. The simulator retains raw Gaussian ratings, including values outside the interval of the true site-quality inputs. Paired worlds retain their quality, travel duration and base draws; their single changed parameter is $\rho$, which reallocates the fixed variance $\sigma^2$ between common and private error. Event opportunities can diverge as policies respond to realized ratings.

Each scout holds the latest direct rating at each site. With normal prior mean $\mu_0=0.50$, variance $v_0=0.09$, and one direct rating of variance $\sigma^2$, its per-site estimate is

$$
g=\frac{v_0}{v_0+\sigma^2},\qquad
\mu_s=\mu_0+g(Y_{is\ell}-\mu_0),\qquad
v_s=(1-g)v_0.
$$ {#eq:mf2055075d8e2}

An unvisited site retains its prior in [@eq:mf2055075d8e2]. This is a marginal update for each site; the local rule uses the sum of the two marginal variances as a heuristic uncertainty measure for the gap and does not fit a joint posterior for two ratings measured by one scout. Social contact is Bernoulli with probability 0.70 per eligible sender and recipient, using only the prior tick's signals. The count policy samples recruited destinations in proportion to visible dance counts. The local policy discounts larger anonymous counts, uses targeted stops to suppress advertising, and can make one alternative-site visit prompted by a stop or uncertainty. Each scout may advertise twice, inhibit once and revisit once by default; exploration probability is 0.08, uncertainty width 0.55 and redundancy discount 0.35. Both policies use the same travel rules and direct-assessment memory.

For scout $i$ with entry tick $a_i$ and exit tick $d_i$ at site $s$, occupancy is

$$
N_s(t)=\sum_i \mathbf 1\{a_i \le t < d_i\}.
$$ {#eq:ma930a5387c7c}

All exits and entries take effect before either site's occupancy in [@eq:ma930a5387c7c] is checked. One qualifying site elects a winner, two qualifying sites yield a simultaneous quorum, and tick 30 terminates with deadline status if neither qualifies. Travel costs 0.05 dimensionless cost units per booked scout-tick. The simulator charges at booking and includes trips interrupted by a terminal event.

::: {#prop:swarm-v2-batch .proposition title="Identity-preserving event order"}
If departures and arrivals are valid and are permuted separately while retaining each scout's site, resulting occupancy is unchanged. A new independent positive contribution to precision decreases the inverse-precision variance of the working estimate.
:::

Lean verifies the two claims in [@prop:swarm-v2-batch]. The first statement assumes the simulator has validated the events; the second works on the contribution after accounting for shared terms. The executable control uses a literal repeated record, a new visit to the same site by one scout and a visit by a scout from a distinct lineage.

### Fixed-endorsement contrast

::: {#def:effective-endorsement .definition title="Variance-equivalent endorsement count"}
For $n$ reports about one site with common marginal variance and pairwise error correlations $r_{jk}$ ($1\le j,k\le n$), the variance-equivalent independent sample count $n_{\mathrm{eff}}$ is the squared report count divided by the sum of all ordered pairwise correlations, as given in [@eq:m67a05a605bad]. A copied report carries correlation one with its source; distinct reports within a lineage carry the shared correlation $\rho$.
:::

For $n$ reports about one site with common marginal variance and pairwise error correlations $r_{jk}$, the variance-equivalent independent sample count of their mean is

$$
n_{\mathrm{eff}}=
\frac{n^2}{\sum_{j=1}^n\sum_{k=1}^n r_{jk}}.
$$ {#eq:m67a05a605bad}

The definition in [@def:effective-endorsement] uses [@eq:m67a05a605bad] to compare five reports under three evaluator assignments: five copies of one assessment, five distinct assessments split 3:2 over two lineages, and five distinct independent assessments. Replaying the same five public endorsements holds public activity fixed and contains zero arrivals. The four seed-17 variant trajectories are separate examples of the full fixture simulator, with feedback between signals and visits. The hand control also records the marginal variance after duplicating an inspection, adding a second distinct inspection from the same scout, or adding an inspection from a distinct lineage; the arrival microcase tests a four-against-one visit batch and a simultaneous four-against-four batch.

### Paired seed sensitivity

We run the full fixture simulator under count and local policies at $\rho=0$ and $\rho=0.60$ for the same 64 seeds, numbered 0 through 63. The four conditions hold the site quality gap, travel and deadline at the fixture settings. Within each policy we pair the two values of $\rho$ by seed, which preserves the draws used to generate rating errors. Each world contributes one outcome to its condition. The outcome is a unique quorum at the better site, a unique quorum at the worse site, a simultaneous quorum, or a deadline without quorum. We count transitions between these four outcomes and independently replay every event tape to check its terminal status.

### Site access and paired policy comparisons

To separate a delay common to both routes from a delay specific to one destination, we set each site's travel duration to two or four ticks in a complete factorial design. We retain the higher quality at B and $\rho=0.60$ in every cell. Seeds 0 through 63 overlap the preceding sensitivity analysis and seeds 64 through 127 form a separate simulation block. Both blocks are exploratory. Comparing them checks sensitivity to the particular draws within this simulator.

For policy $p$ and matched seed $i$, let $W_{ip}$ indicate a unique quorum at B and let $T_{ip}$ sum all booked scout travel ticks. We report differences in totals for local ($L$) versus count ($C$) within an equal-sized block.

$$
\Delta W=\sum_i (W_{iL}-W_{iC}),\qquad
\Delta T=\sum_i (T_{iL}-T_{iC}).
$$ {#eq:md5bac06938d9}

A simultaneous quorum and a deadline both contribute zero to the win indicator in [@eq:md5bac06938d9] and remain separate outcomes in the recorded data. The independent reader reconstructs the terminal batch and travel expenditure from each event tape. We retain the numbers of seeds where only one policy chose B to distinguish a small difference from agreement.

### Crossing quorum and access

::: {#def:occupancy-stopping .definition title="Quorum stopping time"}
An episode terminates at the first tick when post-batch occupancy reaches threshold $k$ at either site, or at the deadline $D$. The set of qualifying sites at that tick determines whether the result is a unique winner, a simultaneous quorum, or a deadline with no quorum.
:::

For a fixed policy and seed, use the occupancy process through the deadline with stopping suppressed. The terminal tick in [@def:occupancy-stopping] is

$$
\tau_k = \min\!\left(D,\inf\{t\geq0:\max(N_A(t),N_B(t))\geq k\}\right).
$$ {#eq:quorum-stopping-time}

::: {#prop:quorum-prefix .proposition title="Later stopping at a higher threshold"}
On a common noise tape, increasing $k$ in [@eq:quorum-stopping-time] weakly increases terminal time and travel booked before termination.

*Proof.* The scout decision function never sees the threshold. Addressed draws and states therefore coincide until the lower-threshold episode terminates. The ticks satisfying the higher threshold are a subset of those satisfying the lower one. The stricter run retains every prior booking and can only add nonnegative travel. The qualifying sites can change because the order of crossings can change.
:::

We run thresholds 2, 4 and 6 on seeds 256 through 287, holding $\rho=0.60$, quality, dwell and deadline fixed. The route pairs $(A,B)$ are $(4,2)$, $(3,3)$ and $(2,4)$ ticks. For each seed we calculate local minus count on the binary better-site win indicator and compare that difference when B is farther versus nearer. The standard error is the sample standard deviation of the paired differences divided by $\sqrt{32}$. We independently replay every public tape and check terminal ticks and booked travel against [@prop:quorum-prefix].

::: {#prop:threshold-decision-boundary .proposition title="Quorum-boundary condition for success"}
Fix the dispatched site and the scout arrival and departure times. Let $P$ be peak occupancy at the dispatched site and let $k_{\mathrm{low}}<k_{\mathrm{high}}$ be two quorum thresholds. Success occurs at the lower threshold but not at the higher threshold if and only if the dispatched site is the superior site and $k_{\mathrm{low}}\le P<k_{\mathrm{high}}$.

*Proof sketch.* By the definition of dispatch success, the lower clause holds exactly when the right site is chosen and $k_{\mathrm{low}}\le P$; it fails at the higher threshold exactly when $k_{\mathrm{high}}>P$. Combining the two clauses gives the stated interval. The Lean theorem `Integrated.Bees.primary_quorum_gain` in `formal/Integrated.lean` verifies this equivalence, and `primary_incorrect_even_at_peak` records that an incorrect dispatch fails even when peak occupancy is high. A diagnostic intervention that changes only hesitation tests how this conditional boundary behaves when arrival timing is altered; it does not identify threshold effects in real colonies.
:::

The formal statement in [@prop:threshold-decision-boundary] is conditional on fixed dispatch and occupancy. It explains why lowering a quorum can expose a timing benefit only when a correct dispatch has enough scouts for the lower threshold but not the higher one.

### Same-tick arrival order

To test whether a unique choice can arise from record serialization alone, we place eight distinct scouts in a single arrival tick with no prior occupants or departures. The census enumerates all binary assignments of those scouts to sites A and B in row order. At thresholds three, four and five, the synchronous arm applies the full batch before checking occupancy. The first-crossing control checks after each row and stops on the first qualifying occupancy. For each order we also reverse the rows while preserving each scout's site, and we exchange the site labels. The threshold-five arm makes dual crossing impossible with eight arrivals because a simple majority cannot be attained by both sites.

::: {#prop:batch-order .proposition title="Batch order and first crossing"}
For an empty-start arrival batch, permuting the records preserves the set of sites reaching quorum. If both sites are below quorum, adding one scout can never take both sites to quorum on the same update.
:::

The first statement in [@prop:batch-order] follows by counting arrivals per site. In the second, the count at the other site stays fixed. This explains why first crossing cannot preserve a simultaneous outcome even though both arms use the same scouts, sites and threshold. The Lean module `formal/Domain.lean` checks these counting properties, including extension to any finite law of arrivals. The executable comparison applies the production quorum scorer to both event conventions.

## Study II: Adaptive foraging under patch turnover

### Paired foraging model and independent validation

The paired Study II model represents two patches with reward probabilities high and low. The identity of the rich patch reverses at a hidden turnover time drawn around a nominal time with jitter. Independent sentinel trips provide one binary return per patch and interval, with probability of observation set by the sampling parameter; the generator places each sample in the following interval. Missing returns are recorded as missing. The frozen rules receive the same sequence of delayed reports and the configured high and low reward levels. They compute shares in order without using either level. The evaluator alone receives the realized assignment of levels to patches and the actual reversal time. The interval trace enforces the reporting deadline separately. For patch $i$, let $I_{i,t}$ identify an observed return and $R_{i,t}$ give its unit binary load, with $R_{i,t}=0$ when missing. The discounted reward estimate is

$$
\widehat q_{i,t}=\frac{1/2+\sum_{s<t}\lambda^{t-1-s}I_{i,s}R_{i,s}}
{1+\sum_{s<t}\lambda^{t-1-s}I_{i,s}}.
$$ {#eq:mf806bf21a018}

The cumulative baseline sets $\lambda=1$ in [@eq:mf806bf21a018], while the discounted proposal uses $\lambda=0.73$. Each policy gives the larger share to the higher estimated value and retains a fixed exploration share 0.15 at the other patch; exact ties split equally. The model uses eight foragers, 30 ticks, nominal turnover 13 ticks, mechanism reward probabilities 0.83 and 0.33, mechanism sampling 0.86 and turnover jitter 3. Development uses sampling 0.95 and jitter 1. Stress lowers the high reward to 0.73, lowers sampling to 0.62 and raises jitter to 5. The score is expected nectar units foregone per interval relative to a fully informed allocation, averaged over the episode; lower is better. The recovery endpoint is the mean allocation regret over the first six intervals beginning at turnover. Reward probabilities and sentinel sampling are unaffected by allocation, so patch depletion and communication feedback are absent.

The independent validation implementation draws its own regimes and sentinel streams, preserves reward sequence and turnover within matched worlds, and reconstructs regret from realized shares. It also holds reversal time fixed and compares complete observation, partial observation and total loss of sentinel reports; it reconstructs each patch estimate directly from all available past reports, including decay during missing intervals, and compares the direction of preference only when estimates differ by more than one trillionth to avoid summation-order ties.

### Decision rule, regret and Lean boundary

::: {#prop:regret-shift .proposition title="Reward ordering determines the direction of regret"}
Let $R(n,a,b,x)$ be the one-interval allocation regret from [@eq:regret] for $n>0$ foragers, reward probabilities $a$ and $b$ at patches A and B, and share $x\in[0,1]$ allocated to patch A. For $0\le x<y\le1$, increasing the share to patch A from $x$ to $y$ reduces regret if and only if $a>b$.

*Proof sketch.* By the piecewise formula in [@eq:regret], subtracting the two regrets gives $R(n,a,b,x)-R(n,a,b,y)=n(y-x)(a-b)$ when $a\ne b$, and zero when $a=b$. Because $n(y-x)>0$, the difference is positive exactly when $a>b$. If the reward ordering reverses, the sign of $a-b$ changes and the same shift increases regret. The Lean theorems `Integrated.Bees.second_regret_delta`, `Integrated.Bees.second_shift` and `Integrated.Bees.second_reversal` verify the algebra and the reversal case.
:::

For $x$ the share of foragers allocated to patch A and $n$ the number of foragers, the regret formula used with [@prop:regret-shift] is

$$
R(n,a,b,x)=n\,|a-b|\begin{cases}x,& b>a,\\ 1-x,& b\le a.\end{cases}
$$ {#eq:regret}

In words, [@eq:regret] charges the fraction of foragers misallocated times the current reward gap. After a hidden reward reversal the labels $a$ and $b$ exchange values, so the same allocation shift changes from beneficial to harmful. This conditional identity does not assume that a colony knows the reward ordering or implements the discounted rule; it identifies the boundary that any real allocation response would face.

## Estimation, prospective protocol and exploratory analyses

### Paired estimator and shift comparison

Let $g_{ic}$ be the score gain for world $i$ in condition $c$, oriented so a benefit is positive. Each label is reused across the mechanism and stress conditions, and across the restored condition in the public protocol. The unit of uncertainty is the paired world. For $n=512$ we estimate the change in effect and its Monte Carlo variance by

$$
d_i = g_{i,S}-g_{i,M}, \qquad
\widehat{\Delta}=\frac{1}{n}\sum_{i=1}^{n}d_i, \qquad
\widehat{\mathrm{Var}}(\widehat{\Delta}) =
\frac{\sum_{i=1}^{n}(d_i-\widehat{\Delta})^2}{n(n-1)}.
$$ {#eq:m5e24285ad9e2}

The estimator in [@eq:m5e24285ad9e2] retains within-label dependence. Differences between settings can combine several changes to the world law; single-factor restorations and exploratory grids isolate particular changes. Uncertainty about a real population or a misspecified simulator is outside this calculation.

For a single-factor diagnostic, write $g_i(s)$ for the signed gain on label $i$ in setting $s$. If $r$ restores one factor of the stress setting $s$, the paired sensitivity estimate and its Monte Carlo standard error are

$$
d_i = g_i(r)-g_i(s), \qquad
\bar d=\frac{1}{n}\sum_i d_i, \qquad
\mathrm{SE}(\bar d)=\sqrt{\frac{\sum_i(d_i-\bar d)^2}{n(n-1)}}.
$$ {#eq:pairedrestore}

In Study I the restored factor changes hesitation from 5 to 3 while all other stress values remain fixed. In Study II it changes sampling from 0.62 to 0.86. The diagnostic estimates from [@eq:pairedrestore] measure how the policy comparison changes; a positive value can arise even when both policies deteriorate. A tie means equal utility on one label. We also report the number of ties on which the full reference outputs differ, including differences in reported probabilities.

To compare the magnitude of the advantage across settings, we orient each score difference $g$ so positive favors the proposal, keep the same seed label $i$ across mechanism and stress, and calculate

$$
s_i=g_{i,\mathrm{stress}}-g_{i,\mathrm{mechanism}}.
$$ {#eq:md0883ca386be}

Shift is the mean of the paired changes in [@eq:md0883ca386be] in each study's own score units. Its posterior standard deviation under uniform simplex weights on the observed seed labels describes sensitivity to their relative weights and cannot capture outcomes absent from the simulations. The inference record also fits independent symmetric beta priors with half-unit shapes to decisive and conditional win counts; the table reports posterior predictive probabilities under that model, and Beta(1,1) is used as a sensitivity check.

### Exploratory two-factor sensitivity

After examining registered outcomes we chose two-factor diagnostics that reuse the public labels. Write $g_i(a,b)$ for the oriented gain on label $i$. The registered parameter moves from stressed $a_0$ to restored $a_1$; a second parameter moves from $b_0$ to $b_1$. For each label the interaction is

$$
I_i = [g_i(a_1,b_1)-g_i(a_0,b_1)]-[g_i(a_1,b_0)-g_i(a_0,b_0)].
$$ {#eq:twofactors}

The interaction in [@eq:twofactors] has the units of gain. We average it over 512 labels and calculate the standard error from the paired interactions. In Study I the registered factor is hesitation (5 to 3) and the second factor is the high quorum (6 to 5), evaluated on a $3\times2$ grid. In Study II the registered factor is sampling (0.62 to 0.86) and the second factor is retention (0.73 to 0.90), evaluated on a $5\times2$ grid. A small interaction can coexist with different gains throughout the grid, and in a sequential simulation the same random stream can yield a different event sequence after a parameter change. The diagnostics are descriptive and receive no multiple-comparison correction or independent replication.

### Recovery trade-off and omission bound

Let $g$ denote mean gain and $r$ the proposed policy's mean recovery loss minus the baseline's. A nonnegative weight $t$ converts recovery units into score units. For a hypothetical linear trade-off,

$$
U(t)=g-tr,\qquad
(\forall t\geq 0,\ U(t)>0)\ \Longleftrightarrow\ (g>0\ \land\ r\leq 0).
$$ {#eq:recoverysign}

The equivalence in [@eq:recoverysign] follows by testing zero and allowing arbitrarily large weights. Recovery may already contribute to the primary score; the weight measures an additional preference and needs separate justification before practical use.

To describe how concentrated a strict lead is, orient individual contributions $x_i$ toward the leading arm. For any threshold $z\geq 0$, removing a set $D$ of at most $k$ labels discards a total bounded by

$$
\sum_{i\in D} x_i\ \leq\ kz+\sum_i\max(0,x_i-z).
$$ {#eq:omitpairs}

Each term in [@eq:omitpairs] is at most its capped part plus its positive excess. Sorting contributions from largest to smallest attains the worst removal. We report the smallest prefix that can erase the lead while retaining at least one label; a zero denotes an initial tie and no such prefix exists when every pair favors one policy. The bound holds regardless of the probability that a particular pair is missing. The accompanying Lean development checks the conditional inequalities and recorded comparisons; the proofs do not establish field validity or the appropriateness of any recovery weight.

### Optional binary sensing control

The binary state asks which site is better. A repeated endorsement can copy the original signal, whereas a fresh reading samples independently; two reads cannot represent travel time, quorum formation or the delay imposed by a distant site. We therefore treat a separate auxiliary binary model as an investigation of when to buy a reading rather than as a domain policy. The first opportunity uses a repeat channel conditional on the original positive signal; the last uses a fresh channel. The state persists, an unavailable report is observed, and skipping yields no signal. Let $b$ be the predicted probability of the first state at the final opportunity, $H$ binary entropy in nats and $c$ the price of the final reading. If $b_y$ denotes the posterior after observing $y$, the minimum expected terminal loss is

$$
V(b)=\min\left\{H(b),\ c+\sum_{y:\,p(y)>0}p(y)H(b_y)\right\}.
$$ {#eq:m8f4953e2faf6}

We compare buying the first reading with skipping it in [@eq:m8f4953e2faf6], adding the first fee only on purchase. We integrate over all possible reports and propagate each posterior through the transition before evaluating $V$. A fixed schedule commits to both decisions at the outset; ten deterministic policies are evaluated, including schedules that ignore the first outcome. Independent enumeration of hidden paths checks the solution for every fee pair. Base costs are 0.012 and 0.06, and both fees scale together from zero through eight times their base values. The units are nats and the model's conclusions depend on the specified channels and prices; they cannot be converted to domain outcomes.

### Scope of formal and numerical checks

The Lean modules state conditional rather than empirical claims. `formal/Domain.lean` proves batch permutation invariance, the single-arrival crossing bound, invariance of the outcome law under pointwise reserialization, and positive-precision variance contraction. `formal/Integrated.lean` proves the quorum-boundary and regret-shift statements used in [@prop:threshold-decision-boundary] and [@prop:regret-shift]. `formal/Paired.lean` checks identities for copied averages and decay of reward differences; `formal/Validation.lean` checks inspection deduplication and delayed-report arithmetic; `formal/PaidRead.lean` and `formal/ReportMarket.lean` address the separate report-pricing control. Proof obligations are indexed in `formal/obligations.json` and `formal/integrated-obligations.json`. A valid proof establishes the stated conditional implication, not that the assumed synthetic data-generating process holds in the field or that an implementation matches the model.
