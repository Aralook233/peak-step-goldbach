import Mathlib
import HpeGlue

open scoped Classical

namespace Probe

-- sanity: goldbachSet and step are computable (decidable) on small N
def gb (N : ℕ) : ℕ := (HpeGlue.goldbachSet N).card

-- a tiny computable chain check using the frozen step/goldbachSet directly
def roundOk (S : Finset ℕ) : Prop :=
  0 < S.card ∧ S.card ≤ 5 * (HpeGlue.step S).card ∧ 5 * (HpeGlue.step S).card ≤ 2 * S.card

def chainOk (S : Finset ℕ) (r : ℕ) : Bool :=
  match r with
  | 0 => true
  | r + 1 =>
      let n := S.card
      let m := (HpeGlue.step S).card
      if n > 0 && n ≤ 5 * m && 5 * m ≤ 2 * n then chainOk (HpeGlue.step S) r else false

def deskPassesBool (N : ℕ) : Bool :=
  chainOk (HpeGlue.goldbachSet N) ((1 + Nat.log 2 N) / 5)

#eval gb 32
#eval gb 100
#eval deskPassesBool 32
#eval deskPassesBool 100
#eval deskPassesBool 5188
#eval deskPassesBool 8656

-- tiny census: failures below 200
def failureSet (X : ℕ) : Finset ℕ :=
  (Finset.range (X + 1)).filter (fun N => Even N ∧ 32 ≤ N ∧ deskPassesBool N = false)

-- check against the census3 prefix (first failures: 32,34,36,38,40,42,44,46,48,50,52,54,56,58,60,62,64,66,68,70,72,74,76,80,...)
theorem probe_failures_below_200 :
    failureSet 200 = {32,34,36,38,40,42,44,46,48,50,52,54,56,58,60,62,64,66,68,70,72,74,76,80,82,84,86,88,92,94,96,98,100,104,108,110,112,116,118,120,122,124,126,128,130,136,138,142,144,148,152,154,156,158,160,162,164,166,170,172,176,180,182,184,186,188,190,194,196,200} := by
  native_decide

end Probe
