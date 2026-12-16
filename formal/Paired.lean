import FepSketches.finite_probability
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace BeesPaired

/-- Repeating an equal report leaves its average unchanged for any positive copy count. -/
theorem copied_rating_average (copies value : ℝ) (positive : 0 < copies) :
    copies * value / copies = value := by
  apply (div_eq_iff (ne_of_gt positive)).2
  ring

/-- During a missing sample, a reward contrast decays by the retention factor. -/
theorem missing_reward_difference (retention here there : ℝ) :
    retention * here - retention * there = retention * (here - there) := by
  ring

#print axioms copied_rating_average
#print axioms missing_reward_difference

end BeesPaired
