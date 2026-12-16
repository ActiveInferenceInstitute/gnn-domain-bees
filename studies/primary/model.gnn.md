# Copied recruitment and physical quorum

## GNNSection
ActInfPOMDP

## GNNVersionAndFlags
GNN v1

## ModelName
Copied recruitment and physical quorum

## ModelAnnotation
Does counting each founding inspection once improve correct quorum under unequal access? Group copied dances by originating inspection before estimating site quality. Each node carries one structured episode. The score node is restricted to evaluation.

## StateSpaceBlock
site_quality[1,type=float]
recruitment_packets[1,type=float]
dispatch_site[1,type=float]
outcome[1,type=float]

## Connections
site_quality>recruitment_packets
recruitment_packets>dispatch_site
dispatch_site>outcome
site_quality>outcome

## InitialParameterization
quality_gap=0.17
report_noise=0.24
founders=4
scouts=8
copies=5
near=2
far=5
quorum_low=3
quorum_high=5
deadline=10
dwell=4
hesitation=3

## Equations
recruitment_packets=observe(site_quality)
dispatch_site=decide(recruitment_packets)
outcome=score(site_quality,dispatch_site)

## Time
Dynamic
DiscreteTime
ModelTimeHorizon=1

## ActInfOntologyAnnotation
site_quality=HiddenState
recruitment_packets=Observation
dispatch_site=Action
outcome=Outcome

## Footer
The episode unfolds inside the declared operators. This graph describes the information available at their boundaries.
