import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_10502_11001_decide :
    (∀ a : Fin 500, ¬ inR2 (10502 + a.val) → coveredByWitness20 (10502 + a.val)) := by
  decide

theorem InR2_chunk_10502_11001 (a : ℕ) (hlo : 10502 ≤ a) (hhi : a ≤ 11001) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 10502 < 500 := by omega
  have hsum : 10502 + (a - 10502) = a := by omega
  have hnot' : ¬ inR2 (10502 + (a - 10502)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (10502 + (a - 10502)) :=
    InR2_chunk_10502_11001_decide ⟨a - 10502, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
