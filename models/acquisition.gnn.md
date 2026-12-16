# Optional sensing for Nest-site verification

## GNNSection
ActInfPOMDP

## GNNVersionAndFlags
GNN v1

## ModelName
01-swarm-choice optional sensing

## ModelAnnotation
The binary state asks which site is better. A repeated endorsement can copy the original signal. Two reads cannot represent travel time, quorum formation or the delay imposed by a distant site.
The first opportunity uses the repeat channel conditional on the original positive signal. The last uses the fresh channel. The state persists. An unavailable report is observed, whereas skipping yields no signal.
State order matches reference.gnn.md. Read choices are skip or buy. Each sensor law is conditional on the corresponding hidden state. The fixed comparator must decide both purchases before any observations.

## StateSpaceBlock
state[2,type=float]
belief[2,type=float]
sensor[3,2,2,type=float]
transition[2,2,type=float]
read[2,type=int]
signal[3,type=int]
fee[2,type=float]
risk[1,type=float]

## Connections
state>sensor
read>sensor
sensor>signal
signal>belief
belief>transition
transition>state
fee>risk
belief>risk
risk>read

## InitialParameterization
prior_yes=0.72
early_cost=0.012
late_cost=0.06
outcomes=3

## Equations
observed_posterior=normalize(belief*likelihood)
predictive_belief=transition*observed_posterior
conditional_risk=minimum(skip_entropy,late_cost+expected_terminal_entropy)
initial_risk=minimum_over_early_choice(early_fee+expected_conditional_risk)

## Time
Dynamic
DiscreteTime
ModelTimeHorizon=2

## Footer
The observation laws come from the linked v1 reference. scripts/acquisition.py implements backward induction and exhaustive latent trajectory enumeration. Each cost scale multiplies both fees. No domain outcomes are used in fitting.
