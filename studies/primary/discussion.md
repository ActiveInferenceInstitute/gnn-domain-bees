## Independent inspections and timely physical quorum

Nest-site quorum sensing depends on scouts assembling at a candidate site [@seeley2004quorum]. Collective choice also depends on the balance between independent assessments and socially transmitted reports [@list2009independence]. This study asks whether treating repeats of a single inspection as one assessment improves the probability that the superior site receives a physical quorum when it may be harder to reach. The experiment separates the quality estimate made before departure from occupancy measured after scouts travel.

Two sites have different fixed qualities. Several founders at each site draw private noisy inspection values. One randomly chosen founder per site can generate multiple identical dance packets. Each policy sees only imperfect ratings, packet origins, nominal route durations and the configured quorum size. Both dispatch the same cohort to the site with the better estimated quality. The packet policy averages all received values, while the origin policy averages over distinct inspections. For example, the physical quorum criterion at chosen site $i$ with arrivals $A_s$, dwell length $D$, deadline $T$ and threshold $Q$ is

$$
\max_{0\leq t\leq T}\sum_s \mathbf 1\{A_s\leq t<A_s+D\}\geq Q.

$$

Matched factorial cells independently vary copy amplification, unequal route duration and quorum size. Site quality, founder ratings and the scout-specific departure hesitations are shared. Correct quorum requires the chosen site to be superior and to meet the occupancy threshold. A fractional shortfall records how far the best superior-site occupancy falls below the threshold, including cases in which no scouts are dispatched there. We expect provenance to matter when repeated dances amplify unreliable ratings. Longer routes and higher thresholds can constrain that benefit even when the site ranking is correct.

The model assumes reliable origin tags and a coordinated dispatch, whereas natural scouts use private visits and social signals asynchronously. A validation experiment would place instrumented nest boxes along routes of graded duration and randomize which route leads to the superior box. Video tracking would link dance sequences to founding inspections and record distinct simultaneous arrivals. Held-out swarms would test whether origin counts improve ranking at comparable packet volume and whether independently measured route and dwell times predict timely physical quorum.
