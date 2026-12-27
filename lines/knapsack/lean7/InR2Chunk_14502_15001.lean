import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_14502_15001_decide :
    (∀ a : Fin 500, ¬ inR2 (14502 + a.val) → coveredByWitness20 (14502 + a.val)) := by
  decide

theorem InR2_chunk_14502_15001 (a : ℕ) (hlo : 14502 ≤ a) (hhi : a ≤ 15001) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 14502 < 500 := by omega
  have hsum : 14502 + (a - 14502) = a := by omega
  have hnot' : ¬ inR2 (14502 + (a - 14502)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (14502 + (a - 14502)) :=
    InR2_chunk_14502_15001_decide ⟨a - 14502, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
