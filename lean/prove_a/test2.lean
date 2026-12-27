import Mathlib

#check Nat.card_Icc
#check Nat.card_Ico
#check nsmul_eq_mul
#check Nat.mul_le_mul_right
#check Finset.mem_insert_self
#check Finset.mem_inter
#check Finset.sum_congr
#check Finset.mem_range
#check Finset.mem_singleton
#check Finset.card_insert_of_not_mem
#check Finset.card_singleton

example (j k : ℕ) (h : 2 * (j + 1) < 2 * k) : j + 2 ≤ k := by omega
example (j k : ℕ) (h : 2 * (j + 1) < 2 * k) : 2 * (j + 2) ≤ 2 * k := by omega
example (a b : ℕ) (h1 : a ≠ b) (h2 : ¬ (a < b)) : b < a := by omega
example (i j : ℕ) (h : i ≤ j) : j - i + i = j := by omega
example (a b c : ℕ) (h1 : a ≤ b) (h2 : b < c) : a + 1 ≤ c := by omega
example (n i : ℕ) (h : i + 1 < n) : i ≤ n - 2 := by omega
example (n i : ℕ) (h : i + 1 < n) : i + 2 ≤ n := by omega
example (n i : ℕ) (h0 : 0 < i) (h : i ≤ n) : n - (i - 1) = n - i + 1 := by omega
example (s : ℕ) : s • 3 = 3 * s := by simp
example (n m k : ℕ) (h1 : n - 2 - m ≤ 3 * (m + 1)) (h2 : m + 2 ≤ n)
    (h3 : 30 ≤ n) (h4 : 5 * m < n) : False := by omega
example (n m : ℕ) (h1 : 3 * m ≤ n) (h2 : 2 * n < 5 * m) : False := by omega
example (j i d : ℕ) (h : j + 1 ≤ d + i) (h2 : i ≤ j) : j - i + 1 ≤ d := by omega
example (a b : ℕ) (h : a ≠ b) : a < b ∨ b < a := by omega
example (p q : ℕ) (h : p < q) (h1 : q ≠ p + 1) (h2 : q ≠ p + 2) : p + 3 ≤ q := by omega
example (n : ℕ) (h : 30 ≤ n) (h2 : n ≤ 4 * 7 + 5) : False := by omega
