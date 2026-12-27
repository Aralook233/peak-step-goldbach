import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_11002_11501_decide :
    (∀ a : Fin 500, ¬ inR2 (11002 + a.val) → coveredByWitness20 (11002 + a.val)) := by
  decide

theorem InR2_chunk_11002_11501 (a : ℕ) (hlo : 11002 ≤ a) (hhi : a ≤ 11501) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 11002 < 500 := by omega
  have hsum : 11002 + (a - 11002) = a := by omega
  have hnot' : ¬ inR2 (11002 + (a - 11002)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (11002 + (a - 11002)) :=
    InR2_chunk_11002_11501_decide ⟨a - 11002, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
