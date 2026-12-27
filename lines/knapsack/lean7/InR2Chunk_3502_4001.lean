import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_3502_4001_decide :
    (∀ a : Fin 500, ¬ inR2 (3502 + a.val) → coveredByWitness20 (3502 + a.val)) := by
  decide

theorem InR2_chunk_3502_4001 (a : ℕ) (hlo : 3502 ≤ a) (hhi : a ≤ 4001) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 3502 < 500 := by omega
  have hsum : 3502 + (a - 3502) = a := by omega
  have hnot' : ¬ inR2 (3502 + (a - 3502)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (3502 + (a - 3502)) :=
    InR2_chunk_3502_4001_decide ⟨a - 3502, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
