## Adaptive allocation following turnover in nectar supply

A patch that has rewarded many consecutive trips can retain a high estimated value after its nectar supply changes. We ask whether discounting older returns allows a foraging cohort to reallocate more quickly to the new rich patch. This study concerns ongoing food collection with patch-specific sampling and adjustable allocation each interval. Site choice and physical quorum do not enter the decision criterion.

Two patches offer different probabilities of a unit nectar load. The identity of the richer patch reverses at a hidden interval drawn around a nominal turnover time. Independent sentinel trips provide one potentially missing binary return per patch and interval. Their outcomes become visible only in the next interval. Both policies have access to the same time-ordered sentinel outcomes and no access to the reward probabilities. For patch $i$, let $I_{i,t}$ identify an observed return and $R_{i,t}$ give its unit load, with $R_{i,t}=0$ when missing. The discounted reward estimate is

$$
\widehat q_{i,t}=\frac{1/2+\sum_{s<t}\lambda^{t-1-s}I_{i,s}R_{i,s}}
{1+\sum_{s<t}\lambda^{t-1-s}I_{i,s}}.

$$

The comparator sets $\lambda=1$ and the adaptive policy retains less than one. Each gives most of its foraging effort to the higher estimated value and retains a fixed fraction at the other patch. We compare expected nectar foregone relative to a fully informed allocation. Early recovery uses the first six intervals from turnover. Discounting should reduce the influence of obsolete returns after turnover. When sentinel outcomes are scarce, a weak prior may dominate before enough new evidence accumulates, and discounting may increase allocation variance in stable periods.

Reward probabilities and sentinel sampling are unaffected by the allocation, so patch depletion and communication feedback are absent. A validation study would instrument two feeders with matched routes and independently vary the timing of a concentration reversal and the sentinel sample schedule. Individual returns, feeder visits and load measurements would establish sampling delay and realized nectar yield. Parameters estimated from training colonies would be held fixed to test predicted allocation over time in separate colonies.
