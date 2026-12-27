import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_19002_19501_decide :
    (∀ a : Fin 500, ¬ inR2 (19002 + a.val) → coveredByWitness20 (19002 + a.val)) := by
  decide

theorem InR2_chunk_19002_19501 (a : ℕ) (hlo : 19002 ≤ a) (hhi : a ≤ 19501) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 19002 < 500 := by omega
  have hsum : 19002 + (a - 19002) = a := by omega
  have hnot' : ¬ inR2 (19002 + (a - 19002)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (19002 + (a - 19002)) :=
    InR2_chunk_19002_19501_decide ⟨a - 19002, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
