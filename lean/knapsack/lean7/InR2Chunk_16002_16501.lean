import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_16002_16501_decide :
    (∀ a : Fin 500, ¬ inR2 (16002 + a.val) → coveredByWitness20 (16002 + a.val)) := by
  decide

theorem InR2_chunk_16002_16501 (a : ℕ) (hlo : 16002 ≤ a) (hhi : a ≤ 16501) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 16002 < 500 := by omega
  have hsum : 16002 + (a - 16002) = a := by omega
  have hnot' : ¬ inR2 (16002 + (a - 16002)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (16002 + (a - 16002)) :=
    InR2_chunk_16002_16501_decide ⟨a - 16002, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
