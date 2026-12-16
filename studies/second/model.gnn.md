# Adaptive foraging under patch turnover

## GNNSection
ActInfPOMDP

## GNNVersionAndFlags
GNN v1

## ModelName
Adaptive foraging under patch turnover

## ModelAnnotation
Does recent nectar evidence improve allocation after the rewarding patch changes? Discount older nectar returns when estimating current patch value. Each node carries one structured episode. The score node is restricted to evaluation.

## StateSpaceBlock
patch_reward[1,type=float]
sentinel_returns[1,type=float]
forager_share[1,type=float]
outcome[1,type=float]

## Connections
patch_reward>sentinel_returns
sentinel_returns>forager_share
forager_share>outcome
patch_reward>outcome

## InitialParameterization
ticks=30
turnover=13
turnover_jitter=3
high=0.83
low=0.33
foragers=8
sampling=0.86
retention=0.73
exploration=0.15

## Equations
sentinel_returns=observe(patch_reward)
forager_share=decide(sentinel_returns)
outcome=score(patch_reward,forager_share)

## Time
Dynamic
DiscreteTime
ModelTimeHorizon=1

## ActInfOntologyAnnotation
patch_reward=HiddenState
sentinel_returns=Observation
forager_share=Action
outcome=Outcome

## Footer
The episode unfolds inside the declared operators. This graph describes the information available at their boundaries.
