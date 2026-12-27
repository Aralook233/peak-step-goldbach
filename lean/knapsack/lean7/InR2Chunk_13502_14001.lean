import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_13502_14001_decide :
    (∀ a : Fin 500, ¬ inR2 (13502 + a.val) → coveredByWitness20 (13502 + a.val)) := by
  decide

theorem InR2_chunk_13502_14001 (a : ℕ) (hlo : 13502 ≤ a) (hhi : a ≤ 14001) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 13502 < 500 := by omega
  have hsum : 13502 + (a - 13502) = a := by omega
  have hnot' : ¬ inR2 (13502 + (a - 13502)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (13502 + (a - 13502)) :=
    InR2_chunk_13502_14001_decide ⟨a - 13502, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
