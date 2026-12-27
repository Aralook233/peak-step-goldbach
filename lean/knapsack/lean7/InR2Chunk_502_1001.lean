import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_502_1001_decide :
    (∀ a : Fin 500, ¬ inR2 (502 + a.val) → coveredByWitness20 (502 + a.val)) := by
  decide

theorem InR2_chunk_502_1001 (a : ℕ) (hlo : 502 ≤ a) (hhi : a ≤ 1001) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 502 < 500 := by omega
  have hsum : 502 + (a - 502) = a := by omega
  have hnot' : ¬ inR2 (502 + (a - 502)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (502 + (a - 502)) :=
    InR2_chunk_502_1001_decide ⟨a - 502, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
