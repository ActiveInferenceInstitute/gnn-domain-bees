import FepSketches.finite_probability
import Mathlib.Tactic.Ring

namespace ValidationBees

theorem deduplicate_inspection (origins : Finset ℕ) (scout : ℕ) :
    insert scout (insert scout origins) = insert scout origins := by
  simp

#print axioms deduplicate_inspection

theorem report_is_delayed (flight decision : ℕ) (h : flight + 1 ≤ decision) :
    flight < decision := by
  omega

#print axioms report_is_delayed

end ValidationBees
