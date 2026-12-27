import Mathlib.Algebra.Field.ZMod
import Mathlib.Data.Nat.GCD.BigOperators
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Tactic

set_option autoImplicit false

#check ZMod
#check ZMod.natCast_eq_zero_iff
#check ZMod.natCast_zmod_val
#check ZMod.val_lt
#check (inferInstance : Field (ZMod 3))
#check Units.mk0
#check Units.mulRight
#check Nat.Prime
#check Nat.Coprime
#check Nat.coprime_primes
#check Nat.Coprime.prod_right
#check Nat.Coprime.mul_dvd_of_dvd_of_dvd
#check Finset.card_le_card
#check Finset.card_doubleton
#check Finset.mul_sum
#check Finset.sum_add_distrib
#check Fact

example (x : ℤ) : 3 * (2 * x) + 1 = 6 * x + 1 := by ring
example : (2 + 2 : ℕ) = 4 := by norm_num
