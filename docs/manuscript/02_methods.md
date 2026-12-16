# Methods

## Inspection and recruitment under a travel cap

In the extended experiment each colony has eight scouts, two sites, a four-scout quorum and a 36-tick deadline. An addressed draw assigns quality 0.68 to one site and 0.38 to the other. Two founders initially visit different sites. A booking pays both legs of the route up front. Scouts inspect on arrival, remain for four ticks, traverse the return leg and then transmit their latest inspection. A transmitted value becomes visible at the next tick to idle scouts sampled by a contact draw. Two copies of each transmission are visible in the development regime and four in the higher-copy regime. All policies use the same 96 scout-tick round-trip cap. Routes are 2 and 4 ticks in development and 2 and 5 in held-out worlds. Each action can change later exposure and arrivals, so worlds share addressed exogenous draws rather than sharing the same event sequence.

For site $s$, scout $i$ in lineage $\ell(i)$ and its $n$th inspection, the observation is

$$
R_{sin} = q_s + L_{s,\ell(i)} + S_{si} + E_{sin}.
$$ {#eq:swarm-v2-inspection}

The three zero-mean Gaussian terms in [@eq:swarm-v2-inspection] are independent at their addresses. The shared lineage standard deviation is 0.23 in development and 0.30 in held-out worlds. Scout and new-inspection variances are 0.01 and 0.0225. A dance copy preserves $(s,i,n)$ and its value, whereas a fresh site visit increments $n$. The working Gaussian site prior has mean 0.5 and variance 0.04. It summarizes a given sample and supplies a visit score. The quality generator fixes a gap and the realized sample is endogenous, so the score is a working estimate for the agent rather than an exact posterior over simulated worlds.

Both focal policies rank reachable sites using estimated quality and uncertainty, with the same route penalty and tie handling. The anonymous rule credits every observation at its marginal precision. The provenance rule counts each inspection once, pools inspection residuals within scout, and then combines scout means within each lineage. An anonymous count policy and a private-rating policy are supplementary controls. The private rule uses its own ratings to choose a site. Social contact can still prompt the trip. Choice is scored after the full departure and arrival batch. A correct unique quorum scores one. Wrong, simultaneous and deadline outcomes score zero. The secondary endpoint is time to unique quorum with unresolved worlds assigned 37 ticks.

::: {#prop:swarm-v2-batch .proposition title="Identity-preserving event order"}
If departures and arrivals are valid and are permuted separately while retaining each scout’s site, resulting occupancy is unchanged. A new independent positive contribution to precision decreases the inverse-precision variance of the working estimate.
:::

Lean verifies the two claims in [@prop:swarm-v2-batch]. The first statement assumes the simulator has validated the events. The second works on the contribution after accounting for shared terms. The executable control uses a literal repeated record, a new visit to the same site by one scout and a visit by a scout from a distinct lineage.

We report matched world contrasts over development seeds 1000–1063 and held-out seeds 50000–50127. The paired standard error is variation in the world-level differences divided by the square root of the number of worlds. The selected regimes jointly change copies, lineage variance and route asymmetry. Their contrasts describe those configurations.

## World and observation model

The small world contains twelve scouts and two sites with fixed dimensionless qualities $q_A=0.40$ and $q_B=0.65$. A trip takes two ticks and an arrival adds two ticks of occupancy. Two founders leave at tick zero, one for each site. Other scouts begin at the cluster. Site access time and the quality gap are configurable. The physical threshold is four scouts and the deadline is tick 30.

Let $Z_\ell$ be a lineage shock and $E_i$ a scout-specific residual. Both are drawn once per episode from independent standard normal distributions. The rating for scout $i$ at site $s$, visiting with lineage $\ell$, is

$$
Y_{is\ell}=q_s+\sigma\left(\sqrt{\rho}\,Z_\ell+
\sqrt{1-\rho}\,E_i\right),
\qquad \sigma=0.30,\quad \rho\in[0,1].
$$ {#eq:m9249ce271407}

For distinct scouts within a fixed lineage the error correlation is $\rho$. A second report copied from an earlier assessment has identical error. Revisiting the same site with the same lineage reuses the assessment and its identifier. Revisiting another site shares the scout residual. The simulator retains raw Gaussian ratings, including values outside the interval of the true site-quality inputs. Paired worlds retain their quality, travel duration and base draws. Their single changed parameter is $\rho$, which reallocates the fixed variance $\sigma^2$ between common and private error. Event opportunities can diverge as policies respond to the realized ratings.

## Scout and colony processes

Each scout holds the latest direct rating at each site. With normal prior mean $\mu_0=0.50$, variance $v_0=0.09$, and one direct rating of variance $\sigma^2$, its per-site estimate is

$$
g=\frac{v_0}{v_0+\sigma^2},\qquad
\mu_s=\mu_0+g(Y_{is\ell}-\mu_0),\qquad
v_s=(1-g)v_0.
$$ {#eq:mf2055075d8e2}

An unvisited site retains its prior. This is a marginal update for each site. The local decision rule uses the sum of the two marginal variances as a heuristic uncertainty measure for the gap. It does not fit a joint posterior for two ratings measured by one scout. Social contact is Bernoulli with probability 0.70 per eligible sender and recipient, using only the prior tick's signals. The count policy samples recruited destinations in proportion to visible dance counts. The local policy discounts larger anonymous counts, uses targeted stops to suppress advertising, and can make one alternative-site visit prompted by a stop or uncertainty. Both policies use the same travel rules and direct-assessment memory.

For scout $i$ with entry tick $a_i$ and exit tick $d_i$ at site $s$, occupancy is

$$
N_s(t)=\sum_i \mathbf{1}\{a_i \le t < d_i\}.
$$ {#eq:ma930a5387c7c}

All exits and entries take effect before either site's occupancy is checked. One qualifying site elects a winner, two qualifying sites yield a simultaneous quorum, and tick 30 terminates with deadline status if neither qualifies. Travel costs 0.05 dimensionless cost units per booked scout-tick. The simulator charges at booking and includes trips interrupted by a terminal event.

## Fixed-endorsement contrast

For $n$ reports about one site with common marginal variance and pairwise error correlations $r_{jk}$, the variance-equivalent independent sample count of their mean is

$$
n_{\mathrm{eff}}=
\frac{n^2}{\sum_{j=1}^n\sum_{k=1}^n r_{jk}}.
$$ {#eq:m67a05a605bad}

We replay the same five public endorsements under three evaluator assignments: five copies of one assessment, five distinct assessments split 3:2 over two lineages, and five distinct independent assessments. The scripted replay holds public activity fixed and contains zero arrivals. The four seed-17 variant trajectories are separate examples of the full simulator, with feedback between signals and visits.

## Paired seed sensitivity

We run the full simulator under each policy at $\rho=0$ and $\rho=0.60$ for the same 64 seeds, numbered 0 through 63. The four conditions hold the site quality gap, travel and deadline at the fixture settings. Within each policy we pair the two values of $\rho$ by seed, which preserves the draws used to generate rating errors. Each world contributes one outcome to its condition. The outcome is a unique quorum at the better site, a unique quorum at the worse site, a simultaneous quorum, or a deadline without quorum. We count transitions between these four outcomes and independently replay every event tape to check its terminal status.

## Site access and paired policy comparisons

To separate a delay common to both routes from a delay specific to one destination, we set each site's travel duration to two or four ticks in a complete factorial design. We retain the higher quality at B and $\rho=0.60$ in every cell. Seeds 0 through 63 overlap the preceding sensitivity analysis. Seeds 64 through 127 form a separate simulation block. Both blocks are exploratory. Comparing them checks sensitivity to the particular draws within this simulator.

For policy $p$ and matched seed $i$, let $W_{ip}$ indicate a unique quorum at B and let $T_{ip}$ sum all booked scout travel ticks. We report differences in totals for local ($L$) versus count ($C$) within an equal-sized block.

$$
\Delta W=\sum_i (W_{iL}-W_{iC}),\qquad
\Delta T=\sum_i (T_{iL}-T_{iC}).
$$ {#eq:md5bac06938d9}

A simultaneous quorum and a deadline both contribute zero to the win indicator and remain separate outcomes in the recorded data. The independent reader reconstructs the terminal batch and travel expenditure from each event tape. We retain the numbers of seeds where only one policy chose B to distinguish a small difference from agreement.

## Crossing quorum and access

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

## Same-tick arrival order

To test whether a unique choice can arise from record serialization alone, we place eight distinct scouts in a single arrival tick with no prior occupants or departures. The census enumerates all binary assignments of those scouts to sites A and B in row order. At thresholds three, four and five, the synchronous arm applies the full batch before checking occupancy. The first-crossing control checks after each row and stops on the first qualifying occupancy. For each order we also reverse the rows and exchange the site labels. The threshold-five arm makes dual crossing impossible with eight arrivals.

::: {#prop:batch-order .proposition title="Batch order and first crossing"}
For an empty-start arrival batch, permuting the records preserves the set of sites reaching quorum. If both sites are below quorum, adding one scout can never take both sites to quorum on the same update.
:::

The first statement in [@prop:batch-order] follows by counting arrivals per site. In the second, the count at the other site stays fixed. This explains why first crossing cannot preserve a simultaneous outcome even though both arms use the same scouts, sites, and threshold. The Lean proof checks these counting properties. The executable comparison applies the production quorum scorer to both event conventions.

## What is a second measurement worth?

The binary state asks which site is better. A repeated endorsement can copy the original signal. Two reads cannot represent travel time, quorum formation or the delay imposed by a distant site.

We use an auxiliary binary model to separate the value of deciding *when* to read from the value of a particular domain policy. The first opportunity uses the repeat channel conditional on the original positive signal. The last uses the fresh channel. The state persists. An unavailable report is observed, whereas skipping yields no signal. Let $b$ be the predicted probability of the first state at the final opportunity, $H$ binary entropy in nats and $c$ the price of the final reading. If $b_y$ denotes the posterior after observing $y$, the minimum expected terminal loss is

$$
V(b)=\min\left\{H(b),\ c+\sum_{y:\,p(y)>0}p(y)H(b_y)\right\}.
$$ {#eq:m8f4953e2faf6}

We compare buying the first reading with skipping it, adding the first fee only on purchase. We integrate over all possible reports and propagate each posterior through the transition before evaluating $V$. A fixed schedule commits to both decisions at the outset. Independent enumeration of hidden paths checks the solution for every fee pair. Both fees scale together from zero through eight times their base values.

## Independent simulation protocol

The validation protocol separates the aims, data-generating mechanisms, estimands, methods and performance measures [@morris2019simulation]. A second implementation draws each world. Both policies receive the same admissible observations. A second evaluator reconstructs charges and recovery from the realized decisions. The experiment shares model assumptions and policy definitions with the earlier study.

Let $g_{ic}$ be the score gain for world $i$ in condition $c$, oriented so a benefit is positive. Each label is reused across the mechanism and stress conditions. The unit of uncertainty is the paired world. For $n=512$ we estimate the change in effect and its Monte Carlo variance by

$$
d_i = g_{i,S}-g_{i,M}, \qquad
\widehat{\Delta}=\frac{1}{n}\sum_{i=1}^{n}d_i, \qquad
\widehat{\mathrm{Var}}(\widehat{\Delta}) =
\frac{\sum_{i=1}^{n}(d_i-\widehat{\Delta})^2}{n(n-1)}.
$$ {#eq:m5e24285ad9e2}

This estimator retains within-label dependence. Differences between settings can combine several changes to the world law. Sensitivity checks using development labels isolate particular changes. Uncertainty about a real population or a misspecified simulator is outside this calculation.
