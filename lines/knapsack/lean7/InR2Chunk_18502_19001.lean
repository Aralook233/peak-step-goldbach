import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_18502_19001_decide :
    (∀ a : Fin 500, ¬ inR2 (18502 + a.val) → coveredByWitness20 (18502 + a.val)) := by
  decide

theorem InR2_chunk_18502_19001 (a : ℕ) (hlo : 18502 ≤ a) (hhi : a ≤ 19001) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 18502 < 500 := by omega
  have hsum : 18502 + (a - 18502) = a := by omega
  have hnot' : ¬ inR2 (18502 + (a - 18502)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (18502 + (a - 18502)) :=
    InR2_chunk_18502_19001_decide ⟨a - 18502, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
