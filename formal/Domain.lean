import FepSketches.finite_probability
import Mathlib.Data.List.Perm.Basic

namespace SolSwarmChoice

/-- An empty-start synchronous arrival batch is evaluated by site occupancy. -/
def reached (k : Nat) (arrivals : List Bool) (site : Bool) : Prop :=
  k ≤ arrivals.count site

/-- Any permutation of the arrival records has the same reached sites. -/
theorem batch_permutation_invariant (k : Nat) {left right : List Bool}
    (order : left.Perm right) (site : Bool) :
    reached k left site ↔ reached k right site := by
  unfold reached
  rw [order.count_eq site]

/-- With both sites below threshold, a single arrival cannot cross at both. -/
theorem single_arrival_cannot_cross_both (k : Nat) (previous : List Bool)
    (arrival : Bool) (hA : ¬ reached k previous false)
    (hB : ¬ reached k previous true) :
    ¬ (reached k (arrival :: previous) false ∧ reached k (arrival :: previous) true) := by
  cases arrival
  · exact fun h => hB (by simpa [reached, List.count_cons] using h.2)
  · exact fun h => hA (by simpa [reached, List.count_cons] using h.1)

def badge (k : Nat) (batch : List Bool) : Bool × Bool :=
  (decide (k ≤ batch.count false), decide (k ≤ batch.count true))

/-- The outcome distribution of any finite law of arrivals is unchanged by
a pointwise reserialization of synchronous batches. -/
theorem batch_outcome_law_invariant {World : Type*} [Fintype World]
    (prior : FEP.FiniteLaw World) (k : Nat) (left right : World → List Bool)
    (order : ∀ world, (left world).Perm (right world)) :
    prior.map (fun world => badge k (left world)) =
      prior.map (fun world => badge k (right world)) := by
  have same : (fun world => badge k (left world)) = (fun world => badge k (right world)) := by
    funext world
    simp only [badge, (order world).count_eq false, (order world).count_eq true]
  rw [same]

#print axioms batch_outcome_law_invariant
#print axioms batch_permutation_invariant
#print axioms single_arrival_cannot_cross_both

/-- Site occupancy after a validated synchronous departure and arrival batch.
Both lists retain scout identities. -/
def occupancyAfterBatch (before : Nat) (site : Bool)
    (departures arrivals : List (Nat × Bool)) : Nat :=
  before - (departures.map Prod.snd).count site + (arrivals.map Prod.snd).count site

/-- Reserializing either validated phase cannot change its resulting occupancy. -/
theorem physical_batch_permutation (before : Nat) (site : Bool)
    {departures departures' arrivals arrivals' : List (Nat × Bool)}
    (leave : departures.Perm departures') (enter : arrivals.Perm arrivals') :
    occupancyAfterBatch before site departures arrivals =
      occupancyAfterBatch before site departures' arrivals' := by
  unfold occupancyAfterBatch
  rw [(leave.map Prod.snd).count_eq site, (enter.map Prod.snd).count_eq site]

/-- A fresh positive contribution to precision contracts the working Gaussian
posterior variance. Replaying the same assessment contributes zero precision. -/
theorem positive_precision_reduces_variance (precision fresh : ℝ)
    (hp : 0 < precision) (hf : 0 < fresh) :
    1 / (precision + fresh) < 1 / precision := by
  apply (div_lt_div_iff₀ (add_pos hp hf) hp).2
  simpa using lt_add_of_pos_right precision hf

#print axioms physical_batch_permutation
#print axioms positive_precision_reduces_variance

end SolSwarmChoice
