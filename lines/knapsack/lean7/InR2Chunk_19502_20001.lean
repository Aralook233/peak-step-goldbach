import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_19502_20001_decide :
    (∀ a : Fin 500, ¬ inR2 (19502 + a.val) → coveredByWitness20 (19502 + a.val)) := by
  decide

theorem InR2_chunk_19502_20001 (a : ℕ) (hlo : 19502 ≤ a) (hhi : a ≤ 20001) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 19502 < 500 := by omega
  have hsum : 19502 + (a - 19502) = a := by omega
  have hnot' : ¬ inR2 (19502 + (a - 19502)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (19502 + (a - 19502)) :=
    InR2_chunk_19502_20001_decide ⟨a - 19502, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
