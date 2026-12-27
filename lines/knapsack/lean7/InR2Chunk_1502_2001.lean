import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_1502_2001_decide :
    (∀ a : Fin 500, ¬ inR2 (1502 + a.val) → coveredByWitness20 (1502 + a.val)) := by
  decide

theorem InR2_chunk_1502_2001 (a : ℕ) (hlo : 1502 ≤ a) (hhi : a ≤ 2001) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 1502 < 500 := by omega
  have hsum : 1502 + (a - 1502) = a := by omega
  have hnot' : ¬ inR2 (1502 + (a - 1502)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (1502 + (a - 1502)) :=
    InR2_chunk_1502_2001_decide ⟨a - 1502, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
