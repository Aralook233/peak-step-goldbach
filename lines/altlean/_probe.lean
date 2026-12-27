import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Int.Order.Basic

set_option autoImplicit false

-- probe: ZMod field instance for prime
example (p : ℕ) [Fact p.Prime] : Field (ZMod p) := inferInstance

-- probe: natCast zero iff dvd
#check ZMod.natCast_zmod_eq_zero_iff_dvd
#check ZMod.natCast_eq_zero

-- probe: nonzero from not-dvd
example (q : ℕ) [NeZero q] (a b : ℕ) (h : ¬ q ∣ a + b) : (a + b : ZMod q) ≠ 0 := by
  exact fun hz => h (ZMod.natCast_zmod_eq_zero_iff_dvd.mp hz)

-- probe: isUnit iff ne zero in field
#check isUnit_iff_ne_zero

-- probe: multiplication bijection from unit
#check Units.mulRight
#check Equiv.mulRight
#check Function.Bijective

-- probe: nat coprime lemmas
#check Nat.Coprime
#check Nat.Prime.coprime_iff_not_dvd
#check Nat.Coprime.dvd_of_dvd_mul_right
#check Nat.coprime_iff_gcd_eq_one

-- probe: primorial
#check Nat.primorial
#check Nat.primorial_eq
#check Nat.primorial_pos

-- probe: finset lemmas
#check Finset.card_filter
#check Finset.sum_filter
#check Finset.sum_const
#check Finset.sum_congr
#check Finset.card_union_of_disjoint
#check Finset.disjoint_left
#check Finset.card_image_of_injective

-- probe: Int.sign
#check Int.sign
#check Int.sign_apply
#check Int.sign_eq_one_iff_pos
#check Int.sign_eq_neg_one_iff_neg

-- probe: finset prod dvd
#check Finset.prod_dvd_prod
#check Nat.Coprime.finset_prod_left
#check Finset.prod_dvd_prod_of_subset
#check Nat.dvd_of_mul_right_dvd

#eval (1 + 1 : ℕ)
