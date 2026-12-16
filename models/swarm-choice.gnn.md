# Recruitment dependence and nest-site occupancy

## GNNSection
Dynamic multi-agent generative process

## GNNVersionAndFlags
GNN v1
Project-specific executable bindings

## ModelName
Recruitment dependence and nest-site occupancy

## ModelAnnotation
There are two physical sites and two founding recruitment lineages. Site quality is fixed within each episode. Assignment of a visit to a lineage and the rated quality of the visit are evaluator variables. A scout observes its own ratings, prior-tick local dances, targeted stops and reachability. Occupancy is a separate physical process. Default axis sizes are given below for the small fixture.

## StateSpaceBlock
quality[2,type=float]
lineage_noise[2,type=float]
private_noise[12,type=float]
rating[12,2,type=float]
dances[12,2,type=int]
stops[12,2,type=int]
occupancy[2,type=int]
memory[12,2,type=float]
preference[12,2,type=float]
action[12,type=int]
clock[31,type=int]
terminal[1,type=int]
score[1,type=float]

## Connections
quality>rating
lineage_noise>rating
private_noise>rating
rating>memory
memory>preference
memory>action
preference>action
dances>action
stops>action
clock>action
action>dances
action>stops
action>occupancy
clock>occupancy
occupancy>terminal
clock>terminal
terminal>score
quality>score
action>score

## InitialParameterization
scout_count=12
lineage_count=2
qualities=[0.4,0.65]
travel_ticks=[2,2]
deadline_ticks=30
dwell_ticks=2
quorum=4
assessment_sd=0.3
common_fraction=0.6
prior_mean=0.5
prior_sd=0.3
explore_probability=0.08
contact_probability=0.7
dance_budget=2
stop_budget=1
revisit_budget=1
uncertainty_width=0.55
redundancy_discount=0.35
travel_cost_per_tick=0.05

## AxisBindings
site=2:Config.sites
scout=12:Config.scout_count
lineage=2:Config.lineage_count
clock=31:Rules.deadline_ticks+1
action=4:Action

## FactorBindings
quality=site:Site.quality
lineage_noise=lineage:Noise.draw
private_noise=scout:Noise.draw
rating=scout,site:Noise.assess
dances=scout,site:SiteView.dances
stops=scout,site:SiteView.stops
occupancy=site:Quorum.apply_batch
memory=scout,site:SiteView.own_rating
preference=scout,site:belief
action=scout:choose
clock=clock:generate
terminal=scalar:Quorum.check
score=scalar:score

## ActionSpace
wait
visit
dance
inhibit

## Equations
rating[i,s] = quality[s] + assessment_sd*(sqrt(common_fraction)*lineage_noise[l] + sqrt(1-common_fraction)*private_noise[i])
lineage_noise[l] ~ Normal(0,1)
private_noise[i] ~ Normal(0,1)
preference[i,s] = Normal(prior_mean,prior_sd^2) updated by the most recent direct rating with variance assessment_sd^2
occupancy[s,t] = count(i : arrival[i,s] <= t < departure[i,s])
terminal[t] = simultaneous if both occupancy counts meet quorum, decided if one meets quorum, else deadline if t reaches deadline_ticks
travel_cost = travel_cost_per_tick * sum(booked_visit_travel_ticks)

## Time
Dynamic
DiscreteTime
ModelTimeHorizon=30
TimeUnit=tick

## Footer
Rating and memory axes describe addressed values at a tick, with missing rating or memory represented by absence in code. Terminal and score are procedural records. No conversion to biological minutes or assumed active-inference optimizer is supplied.
