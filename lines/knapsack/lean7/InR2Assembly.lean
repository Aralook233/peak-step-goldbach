import SymVReverse

import InR2Chunk_2_501
import InR2Chunk_502_1001
import InR2Chunk_1002_1501
import InR2Chunk_1502_2001
import InR2Chunk_2002_2501
import InR2Chunk_2502_3001
import InR2Chunk_3002_3501
import InR2Chunk_3502_4001
import InR2Chunk_4002_4501
import InR2Chunk_4502_5001
import InR2Chunk_5002_5501
import InR2Chunk_5502_6001
import InR2Chunk_6002_6501
import InR2Chunk_6502_7001
import InR2Chunk_7002_7501
import InR2Chunk_7502_8001
import InR2Chunk_8002_8501
import InR2Chunk_8502_9001
import InR2Chunk_9002_9501
import InR2Chunk_9502_10001
import InR2Chunk_10002_10501
import InR2Chunk_10502_11001
import InR2Chunk_11002_11501
import InR2Chunk_11502_12001
import InR2Chunk_12002_12501
import InR2Chunk_12502_13001
import InR2Chunk_13002_13501
import InR2Chunk_13502_14001
import InR2Chunk_14002_14501
import InR2Chunk_14502_15001
import InR2Chunk_15002_15501
import InR2Chunk_15502_16001
import InR2Chunk_16002_16501
import InR2Chunk_16502_17001
import InR2Chunk_17002_17501
import InR2Chunk_17502_18001
import InR2Chunk_18002_18501
import InR2Chunk_18502_19001
import InR2Chunk_19002_19501
import InR2Chunk_19502_20001

set_option autoImplicit false

namespace KnapsackSymV

/-- **(C) InR2, full range.** -/
theorem InR2_full (a : ℕ) (ha2 : 2 ≤ a) (ha : a ≤ 20000) (hnot : ¬ inR2 a) :
    ∃ q : ℕ, q ≤ 887 ∧ Nat.Prime q ∧ coversVmod q (a : ZMod q) := by
  have ha' : a < 20001 := by omega
  have hcov : coveredByWitness20 a := by
    by_cases h0 : a ≤ 501
    · exact InR2_chunk_2_501 a ha2 h0 hnot
    · have g0 : 502 ≤ a := by omega
      by_cases h1 : a ≤ 1001
      · exact InR2_chunk_502_1001 a g0 h1 hnot
      · have g1 : 1002 ≤ a := by omega
        by_cases h2 : a ≤ 1501
        · exact InR2_chunk_1002_1501 a g1 h2 hnot
        · have g2 : 1502 ≤ a := by omega
          by_cases h3 : a ≤ 2001
          · exact InR2_chunk_1502_2001 a g2 h3 hnot
          · have g3 : 2002 ≤ a := by omega
            by_cases h4 : a ≤ 2501
            · exact InR2_chunk_2002_2501 a g3 h4 hnot
            · have g4 : 2502 ≤ a := by omega
              by_cases h5 : a ≤ 3001
              · exact InR2_chunk_2502_3001 a g4 h5 hnot
              · have g5 : 3002 ≤ a := by omega
                by_cases h6 : a ≤ 3501
                · exact InR2_chunk_3002_3501 a g5 h6 hnot
                · have g6 : 3502 ≤ a := by omega
                  by_cases h7 : a ≤ 4001
                  · exact InR2_chunk_3502_4001 a g6 h7 hnot
                  · have g7 : 4002 ≤ a := by omega
                    by_cases h8 : a ≤ 4501
                    · exact InR2_chunk_4002_4501 a g7 h8 hnot
                    · have g8 : 4502 ≤ a := by omega
                      by_cases h9 : a ≤ 5001
                      · exact InR2_chunk_4502_5001 a g8 h9 hnot
                      · have g9 : 5002 ≤ a := by omega
                        by_cases h10 : a ≤ 5501
                        · exact InR2_chunk_5002_5501 a g9 h10 hnot
                        · have g10 : 5502 ≤ a := by omega
                          by_cases h11 : a ≤ 6001
                          · exact InR2_chunk_5502_6001 a g10 h11 hnot
                          · have g11 : 6002 ≤ a := by omega
                            by_cases h12 : a ≤ 6501
                            · exact InR2_chunk_6002_6501 a g11 h12 hnot
                            · have g12 : 6502 ≤ a := by omega
                              by_cases h13 : a ≤ 7001
                              · exact InR2_chunk_6502_7001 a g12 h13 hnot
                              · have g13 : 7002 ≤ a := by omega
                                by_cases h14 : a ≤ 7501
                                · exact InR2_chunk_7002_7501 a g13 h14 hnot
                                · have g14 : 7502 ≤ a := by omega
                                  by_cases h15 : a ≤ 8001
                                  · exact InR2_chunk_7502_8001 a g14 h15 hnot
                                  · have g15 : 8002 ≤ a := by omega
                                    by_cases h16 : a ≤ 8501
                                    · exact InR2_chunk_8002_8501 a g15 h16 hnot
                                    · have g16 : 8502 ≤ a := by omega
                                      by_cases h17 : a ≤ 9001
                                      · exact InR2_chunk_8502_9001 a g16 h17 hnot
                                      · have g17 : 9002 ≤ a := by omega
                                        by_cases h18 : a ≤ 9501
                                        · exact InR2_chunk_9002_9501 a g17 h18 hnot
                                        · have g18 : 9502 ≤ a := by omega
                                          by_cases h19 : a ≤ 10001
                                          · exact InR2_chunk_9502_10001 a g18 h19 hnot
                                          · have g19 : 10002 ≤ a := by omega
                                            by_cases h20 : a ≤ 10501
                                            · exact InR2_chunk_10002_10501 a g19 h20 hnot
                                            · have g20 : 10502 ≤ a := by omega
                                              by_cases h21 : a ≤ 11001
                                              · exact InR2_chunk_10502_11001 a g20 h21 hnot
                                              · have g21 : 11002 ≤ a := by omega
                                                by_cases h22 : a ≤ 11501
                                                · exact InR2_chunk_11002_11501 a g21 h22 hnot
                                                · have g22 : 11502 ≤ a := by omega
                                                  by_cases h23 : a ≤ 12001
                                                  · exact InR2_chunk_11502_12001 a g22 h23 hnot
                                                  · have g23 : 12002 ≤ a := by omega
                                                    by_cases h24 : a ≤ 12501
                                                    · exact InR2_chunk_12002_12501 a g23 h24 hnot
                                                    · have g24 : 12502 ≤ a := by omega
                                                      by_cases h25 : a ≤ 13001
                                                      · exact InR2_chunk_12502_13001 a g24 h25 hnot
                                                      · have g25 : 13002 ≤ a := by omega
                                                        by_cases h26 : a ≤ 13501
                                                        · exact InR2_chunk_13002_13501 a g25 h26 hnot
                                                        · have g26 : 13502 ≤ a := by omega
                                                          by_cases h27 : a ≤ 14001
                                                          · exact InR2_chunk_13502_14001 a g26 h27 hnot
                                                          · have g27 : 14002 ≤ a := by omega
                                                            by_cases h28 : a ≤ 14501
                                                            · exact InR2_chunk_14002_14501 a g27 h28 hnot
                                                            · have g28 : 14502 ≤ a := by omega
                                                              by_cases h29 : a ≤ 15001
                                                              · exact InR2_chunk_14502_15001 a g28 h29 hnot
                                                              · have g29 : 15002 ≤ a := by omega
                                                                by_cases h30 : a ≤ 15501
                                                                · exact InR2_chunk_15002_15501 a g29 h30 hnot
                                                                · have g30 : 15502 ≤ a := by omega
                                                                  by_cases h31 : a ≤ 16001
                                                                  · exact InR2_chunk_15502_16001 a g30 h31 hnot
                                                                  · have g31 : 16002 ≤ a := by omega
                                                                    by_cases h32 : a ≤ 16501
                                                                    · exact InR2_chunk_16002_16501 a g31 h32 hnot
                                                                    · have g32 : 16502 ≤ a := by omega
                                                                      by_cases h33 : a ≤ 17001
                                                                      · exact InR2_chunk_16502_17001 a g32 h33 hnot
                                                                      · have g33 : 17002 ≤ a := by omega
                                                                        by_cases h34 : a ≤ 17501
                                                                        · exact InR2_chunk_17002_17501 a g33 h34 hnot
                                                                        · have g34 : 17502 ≤ a := by omega
                                                                          by_cases h35 : a ≤ 18001
                                                                          · exact InR2_chunk_17502_18001 a g34 h35 hnot
                                                                          · have g35 : 18002 ≤ a := by omega
                                                                            by_cases h36 : a ≤ 18501
                                                                            · exact InR2_chunk_18002_18501 a g35 h36 hnot
                                                                            · have g36 : 18502 ≤ a := by omega
                                                                              by_cases h37 : a ≤ 19001
                                                                              · exact InR2_chunk_18502_19001 a g36 h37 hnot
                                                                              · have g37 : 19002 ≤ a := by omega
                                                                                by_cases h38 : a ≤ 19501
                                                                                · exact InR2_chunk_19002_19501 a g37 h38 hnot
                                                                                · have g38 : 19502 ≤ a := by omega
                                                                                  by_cases h39 : a ≤ 20001
                                                                                  · exact InR2_chunk_19502_20001 a g38 h39 hnot
                                                                                  · have : a ≤ 20001 := by omega
                                                                                    exfalso; omega
  rcases hcov with h3 | h5 | h7 | h11 | h13 | h17 | h19 | h23 | h29 | h31 | h37 | h41 | h43 | h47 | h59 | h61 | h71 | h191 | h211 | h887
  · exact ⟨3, by norm_num, by norm_num, covers_of_mem_3 a h3⟩
  · exact ⟨5, by norm_num, by norm_num, covers_of_mem_5 a h5⟩
  · exact ⟨7, by norm_num, by norm_num, covers_of_mem_7 a h7⟩
  · exact ⟨11, by norm_num, by norm_num, covers_of_mem_11 a h11⟩
  · exact ⟨13, by norm_num, by norm_num, covers_of_mem_13 a h13⟩
  · exact ⟨17, by norm_num, by norm_num, covers_of_mem_17 a h17⟩
  · exact ⟨19, by norm_num, by norm_num, covers_of_mem_19 a h19⟩
  · exact ⟨23, by norm_num, by norm_num, covers_of_mem_23 a h23⟩
  · exact ⟨29, by norm_num, by norm_num, covers_of_mem_29 a h29⟩
  · exact ⟨31, by norm_num, by norm_num, covers_of_mem_31 a h31⟩
  · exact ⟨37, by norm_num, by norm_num, covers_of_mem_37 a h37⟩
  · exact ⟨41, by norm_num, by norm_num, covers_of_mem_41 a h41⟩
  · exact ⟨43, by norm_num, by norm_num, covers_of_mem_43 a h43⟩
  · exact ⟨47, by norm_num, by norm_num, covers_of_mem_47 a h47⟩
  · exact ⟨59, by norm_num, by norm_num, covers_of_mem_59 a h59⟩
  · exact ⟨61, by norm_num, by norm_num, covers_of_mem_61 a h61⟩
  · exact ⟨71, by norm_num, by norm_num, covers_of_mem_71 a h71⟩
  · exact ⟨191, by norm_num, by norm_num, covers_of_mem_191 a h191⟩
  · exact ⟨211, by norm_num, by norm_num, covers_of_mem_211 a h211⟩
  · exact ⟨887, by norm_num, by norm_num, covers_of_mem_887 a h887⟩

/-- **(C, actual level).** -/
theorem InR2_full_coversV (a : ℕ) (ha888 : 888 ≤ a) (ha : a ≤ 20000) (hnot : ¬ inR2 a) :
    ∃ q : ℕ, q ≤ 887 ∧ Nat.Prime q ∧ coversV a q := by
  rcases InR2_full a (by omega) ha hnot with ⟨q, hqle, hqprime, hqcov⟩
  refine ⟨q, hqle, hqprime, ?_⟩
  have hqpos : 0 < q := Nat.Prime.pos hqprime
  have hqle_a : q + 1 ≤ a := by omega
  exact (coversV_iff_coversVmod a q hqle_a hqpos).2 hqcov

end KnapsackSymV
