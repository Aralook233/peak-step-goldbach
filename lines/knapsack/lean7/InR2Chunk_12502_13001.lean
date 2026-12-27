import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_12502_13001_decide :
    (∀ a : Fin 500, ¬ inR2 (12502 + a.val) → coveredByWitness20 (12502 + a.val)) := by
  decide

theorem InR2_chunk_12502_13001 (a : ℕ) (hlo : 12502 ≤ a) (hhi : a ≤ 13001) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 12502 < 500 := by omega
  have hsum : 12502 + (a - 12502) = a := by omega
  have hnot' : ¬ inR2 (12502 + (a - 12502)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (12502 + (a - 12502)) :=
    InR2_chunk_12502_13001_decide ⟨a - 12502, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
