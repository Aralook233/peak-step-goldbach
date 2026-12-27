import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_6502_7001_decide :
    (∀ a : Fin 500, ¬ inR2 (6502 + a.val) → coveredByWitness20 (6502 + a.val)) := by
  decide

theorem InR2_chunk_6502_7001 (a : ℕ) (hlo : 6502 ≤ a) (hhi : a ≤ 7001) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 6502 < 500 := by omega
  have hsum : 6502 + (a - 6502) = a := by omega
  have hnot' : ¬ inR2 (6502 + (a - 6502)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (6502 + (a - 6502)) :=
    InR2_chunk_6502_7001_decide ⟨a - 6502, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
