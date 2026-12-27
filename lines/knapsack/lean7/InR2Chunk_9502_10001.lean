import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_9502_10001_decide :
    (∀ a : Fin 500, ¬ inR2 (9502 + a.val) → coveredByWitness20 (9502 + a.val)) := by
  decide

theorem InR2_chunk_9502_10001 (a : ℕ) (hlo : 9502 ≤ a) (hhi : a ≤ 10001) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 9502 < 500 := by omega
  have hsum : 9502 + (a - 9502) = a := by omega
  have hnot' : ¬ inR2 (9502 + (a - 9502)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (9502 + (a - 9502)) :=
    InR2_chunk_9502_10001_decide ⟨a - 9502, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
