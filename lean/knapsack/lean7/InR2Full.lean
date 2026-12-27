import SymVReverse

/-!
# InR2_full — the full engine-certified range for L-goldbach-hpe18v-peaks

Chunked proof: for each of the 20 witness primes `q`, the used residue set
`CqSet20 q` (from the witness table) is checked by cheap Finset membership in
40 `decide` chunks (≈500 consecutive `a`-values each), then assembled with the
`coversVmod` bridge (the C_q law) into `InR2_full`.
-/

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000 in
set_option maxHeartbeats 0 in

/-! ## 1. The used residue sets `CqSet20` (witness table) -/

/-- For each witness prime `q`, the residues `a mod q` that actually occur as
    the least covering prime `q(a)` for some `a ≤ 20000` (witness table).
    These are the *used* subsets of the full `C_q` law, enough to reproduce
    `q(a)` exactly. -/
def CqSet20 (q : ℕ) : Finset ℕ :=
  match q with
  | 3 => {2}
  | 5 => {1, 2, 4}
  | 7 => {1, 4, 6}
  | 11 => {1, 2, 3, 6, 7, 8, 10}
  | 13 => {1, 2, 5, 6, 9, 10, 12}
  | 17 => {2, 5, 6, 7, 8, 9, 10, 13}
  | 19 => {1, 4, 5, 6, 11, 12, 13, 16, 18}
  | 23 => {2, 5, 7, 14, 19}
  | 29 => {3, 4, 6, 7, 8, 10, 17, 19, 20, 21, 23, 24, 28}
  | 31 => {1, 2, 10, 19, 27, 28}
  | 37 => {7, 10, 15, 20, 25, 28}
  | 41 => {1, 12, 17, 22, 27, 38, 40}
  | 43 => {8, 17, 24}
  | 47 => {8, 19, 20, 25}
  | 59 => {9, 48}
  | 61 => {39, 40}
  | 71 => {57}
  | 191 => {39}
  | 211 => {93}
  | 887 => {522}
  | _ => ∅

/-- `a` is covered by one of the 20 witness primes (modular residue-set form). -/
abbrev coveredByWitness20 (a : ℕ) : Prop :=
  a % 3 ∈ CqSet20 3 ∨
  a % 5 ∈ CqSet20 5 ∨
  a % 7 ∈ CqSet20 7 ∨
  a % 11 ∈ CqSet20 11 ∨
  a % 13 ∈ CqSet20 13 ∨
  a % 17 ∈ CqSet20 17 ∨
  a % 19 ∈ CqSet20 19 ∨
  a % 23 ∈ CqSet20 23 ∨
  a % 29 ∈ CqSet20 29 ∨
  a % 31 ∈ CqSet20 31 ∨
  a % 37 ∈ CqSet20 37 ∨
  a % 41 ∈ CqSet20 41 ∨
  a % 43 ∈ CqSet20 43 ∨
  a % 47 ∈ CqSet20 47 ∨
  a % 59 ∈ CqSet20 59 ∨
  a % 61 ∈ CqSet20 61 ∨
  a % 71 ∈ CqSet20 71 ∨
  a % 191 ∈ CqSet20 191 ∨
  a % 211 ∈ CqSet20 211 ∨
  a % 887 ∈ CqSet20 887

/-! ## 2. The modular cover lemmas (C_q law, forward) -/

/-- Cast a specific residue cover to the `ℕ`-level cover. -/
lemma covers_of_mem (a q r : ℕ) (hr : r < q) (h : a % q = r)
    (hcov : coversVmod q (r : ZMod q)) : coversVmod q (a : ZMod q) := by
  have ha : (a : ZMod q) = (r : ZMod q) := by
    rw [ZMod.natCast_eq_natCast_iff']
    simpa [Nat.mod_eq_of_lt hr] using h
  rwa [ha]

lemma coverWitness_3_2 : coversVmod 3 (2 : ZMod 3) := by
  decide


lemma coverWitness_5_1 : coversVmod 5 (1 : ZMod 5) := by
  decide


lemma coverWitness_5_2 : coversVmod 5 (2 : ZMod 5) := by
  decide


lemma coverWitness_5_4 : coversVmod 5 (4 : ZMod 5) := by
  decide


lemma coverWitness_7_1 : coversVmod 7 (1 : ZMod 7) := by
  decide


lemma coverWitness_7_4 : coversVmod 7 (4 : ZMod 7) := by
  decide


lemma coverWitness_7_6 : coversVmod 7 (6 : ZMod 7) := by
  decide


lemma coverWitness_11_1 : coversVmod 11 (1 : ZMod 11) := by
  decide


lemma coverWitness_11_2 : coversVmod 11 (2 : ZMod 11) := by
  decide


lemma coverWitness_11_3 : coversVmod 11 (3 : ZMod 11) := by
  decide


lemma coverWitness_11_6 : coversVmod 11 (6 : ZMod 11) := by
  decide


lemma coverWitness_11_7 : coversVmod 11 (7 : ZMod 11) := by
  decide


lemma coverWitness_11_8 : coversVmod 11 (8 : ZMod 11) := by
  decide


lemma coverWitness_11_10 : coversVmod 11 (10 : ZMod 11) := by
  decide


lemma coverWitness_13_1 : coversVmod 13 (1 : ZMod 13) := by
  decide


lemma coverWitness_13_2 : coversVmod 13 (2 : ZMod 13) := by
  decide


lemma coverWitness_13_5 : coversVmod 13 (5 : ZMod 13) := by
  decide


lemma coverWitness_13_6 : coversVmod 13 (6 : ZMod 13) := by
  decide


lemma coverWitness_13_9 : coversVmod 13 (9 : ZMod 13) := by
  decide


lemma coverWitness_13_10 : coversVmod 13 (10 : ZMod 13) := by
  decide


lemma coverWitness_13_12 : coversVmod 13 (12 : ZMod 13) := by
  decide


lemma coverWitness_17_2 : coversVmod 17 (2 : ZMod 17) := by
  decide


lemma coverWitness_17_5 : coversVmod 17 (5 : ZMod 17) := by
  decide


lemma coverWitness_17_6 : coversVmod 17 (6 : ZMod 17) := by
  decide


lemma coverWitness_17_7 : coversVmod 17 (7 : ZMod 17) := by
  decide


lemma coverWitness_17_8 : coversVmod 17 (8 : ZMod 17) := by
  decide


lemma coverWitness_17_9 : coversVmod 17 (9 : ZMod 17) := by
  decide


lemma coverWitness_17_10 : coversVmod 17 (10 : ZMod 17) := by
  decide


lemma coverWitness_17_13 : coversVmod 17 (13 : ZMod 17) := by
  decide


lemma coverWitness_19_1 : coversVmod 19 (1 : ZMod 19) := by
  decide


lemma coverWitness_19_4 : coversVmod 19 (4 : ZMod 19) := by
  decide


lemma coverWitness_19_5 : coversVmod 19 (5 : ZMod 19) := by
  decide


lemma coverWitness_19_6 : coversVmod 19 (6 : ZMod 19) := by
  decide


lemma coverWitness_19_11 : coversVmod 19 (11 : ZMod 19) := by
  decide


lemma coverWitness_19_12 : coversVmod 19 (12 : ZMod 19) := by
  decide


lemma coverWitness_19_13 : coversVmod 19 (13 : ZMod 19) := by
  decide


lemma coverWitness_19_16 : coversVmod 19 (16 : ZMod 19) := by
  decide


lemma coverWitness_19_18 : coversVmod 19 (18 : ZMod 19) := by
  decide


lemma coverWitness_23_2 : coversVmod 23 (2 : ZMod 23) := by
  decide


lemma coverWitness_23_5 : coversVmod 23 (5 : ZMod 23) := by
  decide


lemma coverWitness_23_7 : coversVmod 23 (7 : ZMod 23) := by
  decide


lemma coverWitness_23_14 : coversVmod 23 (14 : ZMod 23) := by
  decide


lemma coverWitness_23_19 : coversVmod 23 (19 : ZMod 23) := by
  decide


lemma coverWitness_29_3 : coversVmod 29 (3 : ZMod 29) := by
  decide


lemma coverWitness_29_4 : coversVmod 29 (4 : ZMod 29) := by
  decide


lemma coverWitness_29_6 : coversVmod 29 (6 : ZMod 29) := by
  decide


lemma coverWitness_29_7 : coversVmod 29 (7 : ZMod 29) := by
  decide


lemma coverWitness_29_8 : coversVmod 29 (8 : ZMod 29) := by
  decide


lemma coverWitness_29_10 : coversVmod 29 (10 : ZMod 29) := by
  decide


lemma coverWitness_29_17 : coversVmod 29 (17 : ZMod 29) := by
  decide


lemma coverWitness_29_19 : coversVmod 29 (19 : ZMod 29) := by
  decide


lemma coverWitness_29_20 : coversVmod 29 (20 : ZMod 29) := by
  decide


lemma coverWitness_29_21 : coversVmod 29 (21 : ZMod 29) := by
  decide


lemma coverWitness_29_23 : coversVmod 29 (23 : ZMod 29) := by
  decide


lemma coverWitness_29_24 : coversVmod 29 (24 : ZMod 29) := by
  decide


lemma coverWitness_29_28 : coversVmod 29 (28 : ZMod 29) := by
  decide


lemma coverWitness_31_1 : coversVmod 31 (1 : ZMod 31) := by
  decide


lemma coverWitness_31_2 : coversVmod 31 (2 : ZMod 31) := by
  decide


lemma coverWitness_31_10 : coversVmod 31 (10 : ZMod 31) := by
  decide


lemma coverWitness_31_19 : coversVmod 31 (19 : ZMod 31) := by
  decide


lemma coverWitness_31_27 : coversVmod 31 (27 : ZMod 31) := by
  decide


lemma coverWitness_31_28 : coversVmod 31 (28 : ZMod 31) := by
  decide


lemma coverWitness_37_7 : coversVmod 37 (7 : ZMod 37) := by
  decide


lemma coverWitness_37_10 : coversVmod 37 (10 : ZMod 37) := by
  decide


lemma coverWitness_37_15 : coversVmod 37 (15 : ZMod 37) := by
  decide


lemma coverWitness_37_20 : coversVmod 37 (20 : ZMod 37) := by
  decide


lemma coverWitness_37_25 : coversVmod 37 (25 : ZMod 37) := by
  decide


lemma coverWitness_37_28 : coversVmod 37 (28 : ZMod 37) := by
  decide


lemma coverWitness_41_1 : coversVmod 41 (1 : ZMod 41) := by
  decide


lemma coverWitness_41_12 : coversVmod 41 (12 : ZMod 41) := by
  decide


lemma coverWitness_41_17 : coversVmod 41 (17 : ZMod 41) := by
  decide


lemma coverWitness_41_22 : coversVmod 41 (22 : ZMod 41) := by
  decide


lemma coverWitness_41_27 : coversVmod 41 (27 : ZMod 41) := by
  decide


lemma coverWitness_41_38 : coversVmod 41 (38 : ZMod 41) := by
  decide


lemma coverWitness_41_40 : coversVmod 41 (40 : ZMod 41) := by
  decide


lemma coverWitness_43_8 : coversVmod 43 (8 : ZMod 43) := by
  decide


lemma coverWitness_43_17 : coversVmod 43 (17 : ZMod 43) := by
  decide


lemma coverWitness_43_24 : coversVmod 43 (24 : ZMod 43) := by
  decide


lemma coverWitness_47_8 : coversVmod 47 (8 : ZMod 47) := by
  decide


lemma coverWitness_47_19 : coversVmod 47 (19 : ZMod 47) := by
  decide


lemma coverWitness_47_20 : coversVmod 47 (20 : ZMod 47) := by
  decide


lemma coverWitness_47_25 : coversVmod 47 (25 : ZMod 47) := by
  decide


lemma coverWitness_59_9 : coversVmod 59 (9 : ZMod 59) := by
  decide


lemma coverWitness_59_48 : coversVmod 59 (48 : ZMod 59) := by
  decide


lemma coverWitness_61_39 : coversVmod 61 (39 : ZMod 61) := by
  decide


lemma coverWitness_61_40 : coversVmod 61 (40 : ZMod 61) := by
  decide


lemma coverWitness_71_57 : coversVmod 71 (57 : ZMod 71) := by
  decide


lemma coverWitness_191_39 : coversVmod 191 (39 : ZMod 191) := by
  intro t
  rw [← ZMod.natCast_zmod_val t]
  have htval : t.val < 191 := ZMod.val_lt t
  interval_cases t.val
  · left; refine ⟨⟨0, by decide⟩, by decide⟩
  · left; refine ⟨⟨88, by decide⟩, by decide⟩
  · left; refine ⟨⟨1, by decide⟩, by decide⟩
  · left; refine ⟨⟨41, by decide⟩, by decide⟩
  · left; refine ⟨⟨70, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨9, by decide⟩, by decide⟩
  · left; refine ⟨⟨2, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨65, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨96, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨62, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨77, by decide⟩, by decide⟩
  · left; refine ⟨⟨74, by decide⟩, by decide⟩
  · left; refine ⟨⟨3, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨52, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨16, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨13, by decide⟩, by decide⟩
  · left; refine ⟨⟨87, by decide⟩, by decide⟩
  · left; refine ⟨⟨79, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨25, by decide⟩, by decide⟩
  · left; refine ⟨⟨14, by decide⟩, by decide⟩
  · left; refine ⟨⟨4, by decide⟩, by decide⟩
  · left; refine ⟨⟨63, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨116, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨122, by decide⟩, by decide⟩
  · left; refine ⟨⟨55, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨44, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨37, by decide⟩, by decide⟩
  · left; refine ⟨⟨24, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨50, by decide⟩, by decide⟩
  · left; refine ⟨⟨66, by decide⟩, by decide⟩
  · left; refine ⟨⟨5, by decide⟩, by decide⟩
  · left; refine ⟨⟨60, by decide⟩, by decide⟩
  · left; refine ⟨⟨39, by decide⟩, by decide⟩
  · left; refine ⟨⟨86, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨29, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨48, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨108, by decide⟩, by decide⟩
  · left; refine ⟨⟨31, by decide⟩, by decide⟩
  · left; refine ⟨⟨20, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨94, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨69, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨73, by decide⟩, by decide⟩
  · left; refine ⟨⟨6, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨7, by decide⟩, by decide⟩
  · left; refine ⟨⟨34, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨112, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨15, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨28, by decide⟩, by decide⟩
  · left; refine ⟨⟨28, by decide⟩, by decide⟩
  · left; refine ⟨⟨15, by decide⟩, by decide⟩
  · left; refine ⟨⟨78, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨34, by decide⟩, by decide⟩
  · left; refine ⟨⟨85, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨6, by decide⟩, by decide⟩
  · left; refine ⟨⟨73, by decide⟩, by decide⟩
  · left; refine ⟨⟨69, by decide⟩, by decide⟩
  · left; refine ⟨⟨7, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨82, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨102, by decide⟩, by decide⟩
  · left; refine ⟨⟨57, by decide⟩, by decide⟩
  · left; refine ⟨⟨48, by decide⟩, by decide⟩
  · left; refine ⟨⟨46, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨92, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨23, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨18, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨5, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨66, by decide⟩, by decide⟩
  · left; refine ⟨⟨50, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨24, by decide⟩, by decide⟩
  · left; refine ⟨⟨37, by decide⟩, by decide⟩
  · left; refine ⟨⟨44, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨124, by decide⟩, by decide⟩
  · left; refine ⟨⟨8, by decide⟩, by decide⟩
  · left; refine ⟨⟨84, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨84, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨2, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨14, by decide⟩, by decide⟩
  · left; refine ⟨⟨25, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨79, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨87, by decide⟩, by decide⟩
  · left; refine ⟨⟨21, by decide⟩, by decide⟩
  · left; refine ⟨⟨16, by decide⟩, by decide⟩
  · left; refine ⟨⟨52, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨86, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨88, by decide⟩, by decide⟩
  · left; refine ⟨⟨77, by decide⟩, by decide⟩
  · left; refine ⟨⟨62, by decide⟩, by decide⟩
  · left; refine ⟨⟨42, by decide⟩, by decide⟩
  · left; refine ⟨⟨65, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨109, by decide⟩, by decide⟩
  · left; refine ⟨⟨9, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨70, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨125, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨1, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨118, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨24, by decide⟩, by decide⟩
  · left; refine ⟨⟨83, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨19, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨53, by decide⟩, by decide⟩
  · left; refine ⟨⟨72, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨5, by decide⟩, by decide⟩
  · left; refine ⟨⟨32, by decide⟩, by decide⟩
  · left; refine ⟨⟨59, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨27, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨13, by decide⟩, by decide⟩
  · left; refine ⟨⟨54, by decide⟩, by decide⟩
  · left; refine ⟨⟨29, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨8, by decide⟩, by decide⟩
  · left; refine ⟨⟨68, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨80, by decide⟩, by decide⟩
  · left; refine ⟨⟨10, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨126, by decide⟩, by decide⟩
  · left; refine ⟨⟨40, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨100, by decide⟩, by decide⟩
  · left; refine ⟨⟨35, by decide⟩, by decide⟩
  · left; refine ⟨⟨17, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨23, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨15, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨90, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨33, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨95, by decide⟩, by decide⟩
  · left; refine ⟨⟨82, by decide⟩, by decide⟩
  · left; refine ⟨⟨76, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨103, by decide⟩, by decide⟩
  · left; refine ⟨⟨22, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨25, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨45, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨119, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨127, by decide⟩, by decide⟩
  · left; refine ⟨⟨26, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨12, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨47, by decide⟩, by decide⟩
  · left; refine ⟨⟨11, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨114, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨92, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨18, by decide⟩, by decide⟩
  · left; refine ⟨⟨56, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨64, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨37, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨93, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨110, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨81, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨38, by decide⟩, by decide⟩
  · left; refine ⟨⟨95, by decide⟩, by decide⟩
  · left; refine ⟨⟨94, by decide⟩, by decide⟩
  · left; refine ⟨⟨38, by decide⟩, by decide⟩
  · left; refine ⟨⟨71, by decide⟩, by decide⟩
  · left; refine ⟨⟨93, by decide⟩, by decide⟩
  · left; refine ⟨⟨81, by decide⟩, by decide⟩
  · left; refine ⟨⟨64, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨56, by decide⟩, by decide⟩
  · left; refine ⟨⟨18, by decide⟩, by decide⟩
  · left; refine ⟨⟨92, by decide⟩, by decide⟩
  · left; refine ⟨⟨61, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨11, by decide⟩, by decide⟩
  · left; refine ⟨⟨47, by decide⟩, by decide⟩
  · left; refine ⟨⟨12, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨26, by decide⟩, by decide⟩
  · left; refine ⟨⟨49, by decide⟩, by decide⟩
  · left; refine ⟨⟨91, by decide⟩, by decide⟩
  · left; refine ⟨⟨45, by decide⟩, by decide⟩
  · left; refine ⟨⟨75, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨83, by decide⟩, by decide⟩
  · left; refine ⟨⟨67, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨76, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨16, by decide⟩, by decide⟩
  · left; refine ⟨⟨30, by decide⟩, by decide⟩
  · left; refine ⟨⟨33, by decide⟩, by decide⟩
  · left; refine ⟨⟨90, by decide⟩, by decide⟩
  · left; refine ⟨⟨51, by decide⟩, by decide⟩
  · left; refine ⟨⟨23, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨17, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨107, by decide⟩, by decide⟩
  · left; refine ⟨⟨43, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨115, by decide⟩, by decide⟩
  · left; refine ⟨⟨58, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨131, by decide⟩, by decide⟩
  · left; refine ⟨⟨80, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨68, by decide⟩, by decide⟩
  · left; refine ⟨⟨89, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨87, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨54, by decide⟩, by decide⟩
  · left; refine ⟨⟨13, by decide⟩, by decide⟩
  · left; refine ⟨⟨27, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨21, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨32, by decide⟩, by decide⟩
  · left; refine ⟨⟨36, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨121, by decide⟩, by decide⟩
  · left; refine ⟨⟨53, by decide⟩, by decide⟩
  · left; refine ⟨⟨19, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨1, by decide⟩, by decide⟩


lemma coverWitness_211_93 : coversVmod 211 (93 : ZMod 211) := by
  intro t
  rw [← ZMod.natCast_zmod_val t]
  have htval : t.val < 211 := ZMod.val_lt t
  interval_cases t.val
  · left; refine ⟨⟨0, by decide⟩, by decide⟩
  · left; refine ⟨⟨32, by decide⟩, by decide⟩
  · left; refine ⟨⟨1, by decide⟩, by decide⟩
  · left; refine ⟨⟨75, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨17, by decide⟩, by decide⟩
  · left; refine ⟨⟨38, by decide⟩, by decide⟩
  · left; refine ⟨⟨2, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨77, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨29, by decide⟩, by decide⟩
  · left; refine ⟨⟨83, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨17, by decide⟩, by decide⟩
  · left; refine ⟨⟨97, by decide⟩, by decide⟩
  · left; refine ⟨⟨3, by decide⟩, by decide⟩
  · left; refine ⟨⟨52, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨93, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨9, by decide⟩, by decide⟩
  · left; refine ⟨⟨54, by decide⟩, by decide⟩
  · left; refine ⟨⟨25, by decide⟩, by decide⟩
  · left; refine ⟨⟨50, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨56, by decide⟩, by decide⟩
  · left; refine ⟨⟨4, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨22, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨39, by decide⟩, by decide⟩
  · left; refine ⟨⟨63, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨59, by decide⟩, by decide⟩
  · left; refine ⟨⟨88, by decide⟩, by decide⟩
  · left; refine ⟨⟨29, by decide⟩, by decide⟩
  · left; refine ⟨⟨56, by decide⟩, by decide⟩
  · left; refine ⟨⟨96, by decide⟩, by decide⟩
  · left; refine ⟨⟨15, by decide⟩, by decide⟩
  · left; refine ⟨⟨5, by decide⟩, by decide⟩
  · left; refine ⟨⟨48, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨20, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨38, by decide⟩, by decide⟩
  · left; refine ⟨⟨41, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨65, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨66, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨94, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨33, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨42, by decide⟩, by decide⟩
  · left; refine ⟨⟨21, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨51, by decide⟩, by decide⟩
  · left; refine ⟨⟨6, by decide⟩, by decide⟩
  · left; refine ⟨⟨78, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨16, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨87, by decide⟩, by decide⟩
  · left; refine ⟨⟨58, by decide⟩, by decide⟩
  · left; refine ⟨⟨95, by decide⟩, by decide⟩
  · left; refine ⟨⟨71, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨83, by decide⟩, by decide⟩
  · left; refine ⟨⟨68, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨31, by decide⟩, by decide⟩
  · left; refine ⟨⟨46, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨46, by decide⟩, by decide⟩
  · left; refine ⟨⟨82, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨68, by decide⟩, by decide⟩
  · left; refine ⟨⟨7, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨71, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨12, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨58, by decide⟩, by decide⟩
  · left; refine ⟨⟨87, by decide⟩, by decide⟩
  · left; refine ⟨⟨16, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨7, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨6, by decide⟩, by decide⟩
  · left; refine ⟨⟨74, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨21, by decide⟩, by decide⟩
  · left; refine ⟨⟨36, by decide⟩, by decide⟩
  · left; refine ⟨⟨33, by decide⟩, by decide⟩
  · left; refine ⟨⟨94, by decide⟩, by decide⟩
  · left; refine ⟨⟨26, by decide⟩, by decide⟩
  · left; refine ⟨⟨65, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨41, by decide⟩, by decide⟩
  · left; refine ⟨⟨8, by decide⟩, by decide⟩
  · left; refine ⟨⟨60, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨48, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨71, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨54, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨96, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨49, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨29, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨88, by decide⟩, by decide⟩
  · left; refine ⟨⟨44, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨63, by decide⟩, by decide⟩
  · left; refine ⟨⟨39, by decide⟩, by decide⟩
  · left; refine ⟨⟨22, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨4, by decide⟩, by decide⟩
  · left; refine ⟨⟨30, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨85, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨25, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨28, by decide⟩, by decide⟩
  · left; refine ⟨⟨9, by decide⟩, by decide⟩
  · left; refine ⟨⟨93, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨60, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨57, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨97, by decide⟩, by decide⟩
  · left; refine ⟨⟨17, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨83, by decide⟩, by decide⟩
  · left; refine ⟨⟨86, by decide⟩, by decide⟩
  · left; refine ⟨⟨77, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨6, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨38, by decide⟩, by decide⟩
  · left; refine ⟨⟨81, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨75, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨86, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨32, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨11, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨14, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨47, by decide⟩, by decide⟩
  · left; refine ⟨⟨62, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨25, by decide⟩, by decide⟩
  · left; refine ⟨⟨10, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨22, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨189, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨35, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨66, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨79, by decide⟩, by decide⟩
  · left; refine ⟨⟨92, by decide⟩, by decide⟩
  · left; refine ⟨⟨70, by decide⟩, by decide⟩
  · left; refine ⟨⟨42, by decide⟩, by decide⟩
  · left; refine ⟨⟨53, by decide⟩, by decide⟩
  · left; refine ⟨⟨51, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨61, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨99, by decide⟩, by decide⟩
  · left; refine ⟨⟨27, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨72, by decide⟩, by decide⟩
  · left; refine ⟨⟨67, by decide⟩, by decide⟩
  · left; refine ⟨⟨55, by decide⟩, by decide⟩
  · left; refine ⟨⟨73, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨45, by decide⟩, by decide⟩
  · left; refine ⟨⟨49, by decide⟩, by decide⟩
  · left; refine ⟨⟨23, by decide⟩, by decide⟩
  · left; refine ⟨⟨18, by decide⟩, by decide⟩
  · left; refine ⟨⟨11, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨64, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨5, by decide⟩, by decide⟩
  · left; refine ⟨⟨34, by decide⟩, by decide⟩
  · left; refine ⟨⟨85, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨28, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨24, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨89, by decide⟩, by decide⟩
  · left; refine ⟨⟨37, by decide⟩, by decide⟩
  · left; refine ⟨⟨57, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨68, by decide⟩, by decide⟩
  · left; refine ⟨⟨91, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨90, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨45, by decide⟩, by decide⟩
  · left; refine ⟨⟨47, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨90, by decide⟩, by decide⟩
  · left; refine ⟨⟨31, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨102, by decide⟩, by decide⟩
  · left; refine ⟨⟨80, by decide⟩, by decide⟩
  · left; refine ⟨⟨64, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨59, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨91, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨55, by decide⟩, by decide⟩
  · left; refine ⟨⟨76, by decide⟩, by decide⟩
  · left; refine ⟨⟨12, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨92, by decide⟩, by decide⟩
  · left; refine ⟨⟨105, by decide⟩, by decide⟩
  · left; refine ⟨⟨104, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨79, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨73, by decide⟩, by decide⟩
  · left; refine ⟨⟨103, by decide⟩, by decide⟩
  · left; refine ⟨⟨40, by decide⟩, by decide⟩
  · left; refine ⟨⟨59, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨58, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨50, by decide⟩, by decide⟩
  · left; refine ⟨⟨102, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨27, by decide⟩, by decide⟩
  · left; refine ⟨⟨19, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨47, by decide⟩, by decide⟩
  · left; refine ⟨⟨45, by decide⟩, by decide⟩
  · left; refine ⟨⟨90, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨91, by decide⟩, by decide⟩
  · left; refine ⟨⟨101, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨32, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨193, by decide⟩, by decide⟩
  · left; refine ⟨⟨84, by decide⟩, by decide⟩
  · left; refine ⟨⟨24, by decide⟩, by decide⟩
  · left; refine ⟨⟨28, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨85, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨34, by decide⟩, by decide⟩
  · left; refine ⟨⟨13, by decide⟩, by decide⟩
  · left; refine ⟨⟨100, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨11, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨18, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨23, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨194, by decide⟩, by decide⟩
  · left; refine ⟨⟨69, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨73, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨55, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨65, by decide⟩, by decide⟩
  · left; refine ⟨⟨72, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨9, by decide⟩, by decide⟩
  · left; refine ⟨⟨99, by decide⟩, by decide⟩
  · left; refine ⟨⟨61, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨195, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨53, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨3, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨48, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨92, by decide⟩, by decide⟩
  · left; refine ⟨⟨79, by decide⟩, by decide⟩
  · left; refine ⟨⟨66, by decide⟩, by decide⟩
  · left; refine ⟨⟨89, by decide⟩, by decide⟩
  · left; refine ⟨⟨43, by decide⟩, by decide⟩
  · left; refine ⟨⟨35, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨34, by decide⟩, by decide⟩
  · left; refine ⟨⟨98, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨197, by decide⟩, by decide⟩
  · left; refine ⟨⟨20, by decide⟩, by decide⟩
  · left; refine ⟨⟨14, by decide⟩, by decide⟩


lemma coverWitness_887_522 : coversVmod 887 (522 : ZMod 887) := by
  intro t
  rw [← ZMod.natCast_zmod_val t]
  have htval : t.val < 887 := ZMod.val_lt t
  interval_cases t.val
  · left; refine ⟨⟨0, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨79, by decide⟩, by decide⟩
  · left; refine ⟨⟨1, by decide⟩, by decide⟩
  · left; refine ⟨⟨428, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨131, by decide⟩, by decide⟩
  · left; refine ⟨⟨136, by decide⟩, by decide⟩
  · left; refine ⟨⟨2, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨270, by decide⟩, by decide⟩
  · left; refine ⟨⟨168, by decide⟩, by decide⟩
  · left; refine ⟨⟨208, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨81, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨37, by decide⟩, by decide⟩
  · left; refine ⟨⟨3, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨189, by decide⟩, by decide⟩
  · left; refine ⟨⟨111, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨301, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨497, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨355, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨342, by decide⟩, by decide⟩
  · left; refine ⟨⟨254, by decide⟩, by decide⟩
  · left; refine ⟨⟨4, by decide⟩, by decide⟩
  · left; refine ⟨⟨343, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨124, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨20, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨347, by decide⟩, by decide⟩
  · left; refine ⟨⟨107, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨265, by decide⟩, by decide⟩
  · left; refine ⟨⟨89, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨233, by decide⟩, by decide⟩
  · left; refine ⟨⟨398, by decide⟩, by decide⟩
  · left; refine ⟨⟨5, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨250, by decide⟩, by decide⟩
  · left; refine ⟨⟨42, by decide⟩, by decide⟩
  · left; refine ⟨⟨389, by decide⟩, by decide⟩
  · left; refine ⟨⟨427, by decide⟩, by decide⟩
  · left; refine ⟨⟨115, by decide⟩, by decide⟩
  · left; refine ⟨⟨126, by decide⟩, by decide⟩
  · left; refine ⟨⟨160, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨394, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨292, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨418, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨163, by decide⟩, by decide⟩
  · left; refine ⟨⟨6, by decide⟩, by decide⟩
  · left; refine ⟨⟨30, by decide⟩, by decide⟩
  · left; refine ⟨⟨84, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨253, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨387, by decide⟩, by decide⟩
  · left; refine ⟨⟨409, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨69, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨295, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨278, by decide⟩, by decide⟩
  · left; refine ⟨⟨236, by decide⟩, by decide⟩
  · left; refine ⟨⟨188, by decide⟩, by decide⟩
  · left; refine ⟨⟨247, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨458, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨46, by decide⟩, by decide⟩
  · left; refine ⟨⟨7, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨86, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨366, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨260, by decide⟩, by decide⟩
  · left; refine ⟨⟨94, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨28, by decide⟩, by decide⟩
  · left; refine ⟨⟨266, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨168, by decide⟩, by decide⟩
  · left; refine ⟨⟨279, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨75, by decide⟩, by decide⟩
  · left; refine ⟨⟨206, by decide⟩, by decide⟩
  · left; refine ⟨⟨426, by decide⟩, by decide⟩
  · left; refine ⟨⟨103, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨440, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨255, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨484, by decide⟩, by decide⟩
  · left; refine ⟨⟨8, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨337, by decide⟩, by decide⟩
  · left; refine ⟨⟨381, by decide⟩, by decide⟩
  · left; refine ⟨⟨319, by decide⟩, by decide⟩
  · left; refine ⟨⟨352, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨386, by decide⟩, by decide⟩
  · left; refine ⟨⟨357, by decide⟩, by decide⟩
  · left; refine ⟨⟨195, by decide⟩, by decide⟩
  · left; refine ⟨⟨73, by decide⟩, by decide⟩
  · left; refine ⟨⟨368, by decide⟩, by decide⟩
  · left; refine ⟨⟨133, by decide⟩, by decide⟩
  · left; refine ⟨⟨261, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨161, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨62, by decide⟩, by decide⟩
  · left; refine ⟨⟨312, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨329, by decide⟩, by decide⟩
  · left; refine ⟨⟨119, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨419, by decide⟩, by decide⟩
  · left; refine ⟨⟨9, by decide⟩, by decide⟩
  · left; refine ⟨⟨271, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨244, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨430, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨38, by decide⟩, by decide⟩
  · left; refine ⟨⟨52, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨401, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨169, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨190, by decide⟩, by decide⟩
  · left; refine ⟨⟨296, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨100, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨18, by decide⟩, by decide⟩
  · left; refine ⟨⟨425, by decide⟩, by decide⟩
  · left; refine ⟨⟨293, by decide⟩, by decide⟩
  · left; refine ⟨⟨374, by decide⟩, by decide⟩
  · left; refine ⟨⟨31, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨435, by decide⟩, by decide⟩
  · left; refine ⟨⟨176, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨405, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨184, by decide⟩, by decide⟩
  · left; refine ⟨⟨10, by decide⟩, by decide⟩
  · left; refine ⟨⟨79, by decide⟩, by decide⟩
  · left; refine ⟨⟨60, by decide⟩, by decide⟩
  · left; refine ⟨⟨299, by decide⟩, by decide⟩
  · left; refine ⟨⟨238, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨120, by decide⟩, by decide⟩
  · left; refine ⟨⟨408, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨274, by decide⟩, by decide⟩
  · left; refine ⟨⟨43, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨318, by decide⟩, by decide⟩
  · left; refine ⟨⟨397, by decide⟩, by decide⟩
  · left; refine ⟨⟨67, by decide⟩, by decide⟩
  · left; refine ⟨⟨163, by decide⟩, by decide⟩
  · left; refine ⟨⟨181, by decide⟩, by decide⟩
  · left; refine ⟨⟨347, by decide⟩, by decide⟩
  · left; refine ⟨⟨290, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨1, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨215, by decide⟩, by decide⟩
  · left; refine ⟨⟨334, by decide⟩, by decide⟩
  · left; refine ⟨⟨330, by decide⟩, by decide⟩
  · left; refine ⟨⟨362, by decide⟩, by decide⟩
  · left; refine ⟨⟨204, by decide⟩, by decide⟩
  · left; refine ⟨⟨11, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨227, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨54, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨466, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨446, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨267, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨191, by decide⟩, by decide⟩
  · left; refine ⟨⟨424, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨34, by decide⟩, by decide⟩
  · left; refine ⟨⟨171, by decide⟩, by decide⟩
  · left; refine ⟨⟨388, by decide⟩, by decide⟩
  · left; refine ⟨⟨99, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨281, by decide⟩, by decide⟩
  · left; refine ⟨⟨302, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨258, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨485, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨217, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨273, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨361, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨174, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨225, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨127, by decide⟩, by decide⟩
  · left; refine ⟨⟨256, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨179, by decide⟩, by decide⟩
  · left; refine ⟨⟨12, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨158, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨381, by decide⟩, by decide⟩
  · left; refine ⟨⟨338, by decide⟩, by decide⟩
  · left; refine ⟨⟨249, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨247, by decide⟩, by decide⟩
  · left; refine ⟨⟨326, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨223, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨137, by decide⟩, by decide⟩
  · left; refine ⟨⟨287, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨369, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨104, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨251, by decide⟩, by decide⟩
  · left; refine ⟨⟨32, by decide⟩, by decide⟩
  · left; refine ⟨⟨276, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨16, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨80, by decide⟩, by decide⟩
  · left; refine ⟨⟨123, by decide⟩, by decide⟩
  · left; refine ⟨⟨146, by decide⟩, by decide⟩
  · left; refine ⟨⟨149, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨116, by decide⟩, by decide⟩
  · left; refine ⟨⟨130, by decide⟩, by decide⟩
  · left; refine ⟨⟨423, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨340, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨417, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨350, by decide⟩, by decide⟩
  · left; refine ⟨⟨13, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨406, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨475, by decide⟩, by decide⟩
  · left; refine ⟨⟨240, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨315, by decide⟩, by decide⟩
  · left; refine ⟨⟨407, by decide⟩, by decide⟩
  · left; refine ⟨⟨193, by decide⟩, by decide⟩
  · left; refine ⟨⟨186, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨387, by decide⟩, by decide⟩
  · left; refine ⟨⟨143, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨356, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨95, by decide⟩, by decide⟩
  · left; refine ⟨⟨152, by decide⟩, by decide⟩
  · left; refine ⟨⟨305, by decide⟩, by decide⟩
  · left; refine ⟨⟨315, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨263, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨375, by decide⟩, by decide⟩
  · left; refine ⟨⟨380, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨287, by decide⟩, by decide⟩
  · left; refine ⟨⟨53, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨409, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨15, by decide⟩, by decide⟩
  · left; refine ⟨⟨202, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨345, by decide⟩, by decide⟩
  · left; refine ⟨⟨44, by decide⟩, by decide⟩
  · left; refine ⟨⟨90, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨162, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨61, by decide⟩, by decide⟩
  · left; refine ⟨⟨14, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨14, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨53, by decide⟩, by decide⟩
  · left; refine ⟨⟨396, by decide⟩, by decide⟩
  · left; refine ⟨⟨85, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨74, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨358, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨140, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨262, by decide⟩, by decide⟩
  · left; refine ⟨⟨422, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨276, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨486, by decide⟩, by decide⟩
  · left; refine ⟨⟨342, by decide⟩, by decide⟩
  · left; refine ⟨⟨284, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨426, by decide⟩, by decide⟩
  · left; refine ⟨⟨166, by decide⟩, by decide⟩
  · left; refine ⟨⟨140, by decide⟩, by decide⟩
  · left; refine ⟨⟨322, by decide⟩, by decide⟩
  · left; refine ⟨⟨74, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨85, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨252, by decide⟩, by decide⟩
  · left; refine ⟨⟨155, by decide⟩, by decide⟩
  · left; refine ⟨⟨367, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨441, by decide⟩, by decide⟩
  · left; refine ⟨⟨61, by decide⟩, by decide⟩
  · left; refine ⟨⟨33, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨333, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨44, by decide⟩, by decide⟩
  · left; refine ⟨⟨112, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨313, by decide⟩, by decide⟩
  · left; refine ⟨⟨15, by decide⟩, by decide⟩
  · left; refine ⟨⟨108, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨53, by decide⟩, by decide⟩
  · left; refine ⟨⟨373, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨380, by decide⟩, by decide⟩
  · left; refine ⟨⟨268, by decide⟩, by decide⟩
  · left; refine ⟨⟨263, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨467, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨305, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨257, by decide⟩, by decide⟩
  · left; refine ⟨⟨95, by decide⟩, by decide⟩
  · left; refine ⟨⟨356, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨143, by decide⟩, by decide⟩
  · left; refine ⟨⟨387, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨40, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨193, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨407, by decide⟩, by decide⟩
  · left; refine ⟨⟨68, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨240, by decide⟩, by decide⟩
  · left; refine ⟨⟨351, by decide⟩, by decide⟩
  · left; refine ⟨⟨406, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨30, by decide⟩, by decide⟩
  · left; refine ⟨⟨421, by decide⟩, by decide⟩
  · left; refine ⟨⟨308, by decide⟩, by decide⟩
  · left; refine ⟨⟨242, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨423, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨130, by decide⟩, by decide⟩
  · left; refine ⟨⟨116, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨269, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨197, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨123, by decide⟩, by decide⟩
  · left; refine ⟨⟨80, by decide⟩, by decide⟩
  · left; refine ⟨⟨16, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨244, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨32, by decide⟩, by decide⟩
  · left; refine ⟨⟨251, by decide⟩, by decide⟩
  · left; refine ⟨⟨104, by decide⟩, by decide⟩
  · left; refine ⟨⟨221, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨476, by decide⟩, by decide⟩
  · left; refine ⟨⟨137, by decide⟩, by decide⟩
  · left; refine ⟨⟨223, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨2, by decide⟩, by decide⟩
  · left; refine ⟨⟨219, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨249, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨311, by decide⟩, by decide⟩
  · left; refine ⟨⟨200, by decide⟩, by decide⟩
  · left; refine ⟨⟨158, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨12, by decide⟩, by decide⟩
  · left; refine ⟨⟨179, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨256, by decide⟩, by decide⟩
  · left; refine ⟨⟨127, by decide⟩, by decide⟩
  · left; refine ⟨⟨225, by decide⟩, by decide⟩
  · left; refine ⟨⟨174, by decide⟩, by decide⟩
  · left; refine ⟨⟨361, by decide⟩, by decide⟩
  · left; refine ⟨⟨273, by decide⟩, by decide⟩
  · left; refine ⟨⟨217, by decide⟩, by decide⟩
  · left; refine ⟨⟨45, by decide⟩, by decide⟩
  · left; refine ⟨⟨258, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨302, by decide⟩, by decide⟩
  · left; refine ⟨⟨281, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨22, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨388, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨171, by decide⟩, by decide⟩
  · left; refine ⟨⟨34, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨424, by decide⟩, by decide⟩
  · left; refine ⟨⟨191, by decide⟩, by decide⟩
  · left; refine ⟨⟨17, by decide⟩, by decide⟩
  · left; refine ⟨⟨420, by decide⟩, by decide⟩
  · left; refine ⟨⟨395, by decide⟩, by decide⟩
  · left; refine ⟨⟨54, by decide⟩, by decide⟩
  · left; refine ⟨⟨227, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨11, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨55, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨362, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨330, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨278, by decide⟩, by decide⟩
  · left; refine ⟨⟨215, by decide⟩, by decide⟩
  · left; refine ⟨⟨346, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨290, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨189, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨353, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨309, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨67, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨422, by decide⟩, by decide⟩
  · left; refine ⟨⟨318, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨43, by decide⟩, by decide⟩
  · left; refine ⟨⟨379, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨408, by decide⟩, by decide⟩
  · left; refine ⟨⟨120, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨293, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨299, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨41, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨338, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨10, by decide⟩, by decide⟩
  · left; refine ⟨⟨184, by decide⟩, by decide⟩
  · left; refine ⟨⟨405, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨176, by decide⟩, by decide⟩
  · left; refine ⟨⟨229, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨402, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨374, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨15, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨425, by decide⟩, by decide⟩
  · left; refine ⟨⟨18, by decide⟩, by decide⟩
  · left; refine ⟨⟨100, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨296, by decide⟩, by decide⟩
  · left; refine ⟨⟨213, by decide⟩, by decide⟩
  · left; refine ⟨⟨169, by decide⟩, by decide⟩
  · left; refine ⟨⟨333, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨52, by decide⟩, by decide⟩
  · left; refine ⟨⟨311, by decide⟩, by decide⟩
  · left; refine ⟨⟨134, by decide⟩, by decide⟩
  · left; refine ⟨⟨244, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨271, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨9, by decide⟩, by decide⟩
  · left; refine ⟨⟨419, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨119, by decide⟩, by decide⟩
  · left; refine ⟨⟨329, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨468, by decide⟩, by decide⟩
  · left; refine ⟨⟨62, by decide⟩, by decide⟩
  · left; refine ⟨⟨161, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨505, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨331, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨368, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨488, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨195, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨357, by decide⟩, by decide⟩
  · left; refine ⟨⟨386, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨241, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨319, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨264, by decide⟩, by decide⟩
  · left; refine ⟨⟨337, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨305, by decide⟩, by decide⟩
  · left; refine ⟨⟨231, by decide⟩, by decide⟩
  · left; refine ⟨⟨35, by decide⟩, by decide⟩
  · left; refine ⟨⟨198, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨297, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨395, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨206, by decide⟩, by decide⟩
  · left; refine ⟨⟨75, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨279, by decide⟩, by decide⟩
  · left; refine ⟨⟨19, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨322, by decide⟩, by decide⟩
  · left; refine ⟨⟨211, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨94, by decide⟩, by decide⟩
  · left; refine ⟨⟨372, by decide⟩, by decide⟩
  · left; refine ⟨⟨366, by decide⟩, by decide⟩
  · left; refine ⟨⟨86, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨385, by decide⟩, by decide⟩
  · left; refine ⟨⟨46, by decide⟩, by decide⟩
  · left; refine ⟨⟨91, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨418, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨271, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨236, by decide⟩, by decide⟩
  · left; refine ⟨⟨278, by decide⟩, by decide⟩
  · left; refine ⟨⟨295, by decide⟩, by decide⟩
  · left; refine ⟨⟨69, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨409, by decide⟩, by decide⟩
  · left; refine ⟨⟨325, by decide⟩, by decide⟩
  · left; refine ⟨⟨253, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨406, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨30, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨6, by decide⟩, by decide⟩
  · left; refine ⟨⟨298, by decide⟩, by decide⟩
  · left; refine ⟨⟨418, by decide⟩, by decide⟩
  · left; refine ⟨⟨292, by decide⟩, by decide⟩
  · left; refine ⟨⟨394, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨42, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨171, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨115, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨454, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨389, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨42, by decide⟩, by decide⟩
  · left; refine ⟨⟨404, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨23, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨398, by decide⟩, by decide⟩
  · left; refine ⟨⟨233, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨427, by decide⟩, by decide⟩
  · left; refine ⟨⟨265, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨107, by decide⟩, by decide⟩
  · left; refine ⟨⟨55, by decide⟩, by decide⟩
  · left; refine ⟨⟨20, by decide⟩, by decide⟩
  · left; refine ⟨⟨124, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨343, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨9, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨254, by decide⟩, by decide⟩
  · left; refine ⟨⟨341, by decide⟩, by decide⟩
  · left; refine ⟨⟨355, by decide⟩, by decide⟩
  · left; refine ⟨⟨209, by decide⟩, by decide⟩
  · left; refine ⟨⟨301, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨111, by decide⟩, by decide⟩
  · left; refine ⟨⟨189, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨489, by decide⟩, by decide⟩
  · left; refine ⟨⟨289, by decide⟩, by decide⟩
  · left; refine ⟨⟨81, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨3, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨367, by decide⟩, by decide⟩
  · left; refine ⟨⟨270, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨2, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨448, by decide⟩, by decide⟩
  · left; refine ⟨⟨131, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨382, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨356, by decide⟩, by decide⟩
  · left; refine ⟨⟨96, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨238, by decide⟩, by decide⟩
  · left; refine ⟨⟨350, by decide⟩, by decide⟩
  · left; refine ⟨⟨36, by decide⟩, by decide⟩
  · left; refine ⟨⟨246, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨58, by decide⟩, by decide⟩
  · left; refine ⟨⟨260, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨309, by decide⟩, by decide⟩
  · left; refine ⟨⟨164, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨59, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨437, by decide⟩, by decide⟩
  · left; refine ⟨⟨314, by decide⟩, by decide⟩
  · left; refine ⟨⟨417, by decide⟩, by decide⟩
  · left; refine ⟨⟨378, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨508, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨323, by decide⟩, by decide⟩
  · left; refine ⟨⟨360, by decide⟩, by decide⟩
  · left; refine ⟨⟨109, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨478, by decide⟩, by decide⟩
  · left; refine ⟨⟨177, by decide⟩, by decide⟩
  · left; refine ⟨⟨21, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨410, by decide⟩, by decide⟩
  · left; refine ⟨⟨113, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨469, by decide⟩, by decide⟩
  · left; refine ⟨⟨235, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨16, by decide⟩, by decide⟩
  · left; refine ⟨⟨147, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨429, by decide⟩, by decide⟩
  · left; refine ⟨⟨321, by decide⟩, by decide⟩
  · left; refine ⟨⟨196, by decide⟩, by decide⟩
  · left; refine ⟨⟨304, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨157, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨363, by decide⟩, by decide⟩
  · left; refine ⟨⟨150, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨375, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨336, by decide⟩, by decide⟩
  · left; refine ⟨⟨286, by decide⟩, by decide⟩
  · left; refine ⟨⟨144, by decide⟩, by decide⟩
  · left; refine ⟨⟨207, by decide⟩, by decide⟩
  · left; refine ⟨⟨385, by decide⟩, by decide⟩
  · left; refine ⟨⟨47, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨210, by decide⟩, by decide⟩
  · left; refine ⟨⟨63, by decide⟩, by decide⟩
  · left; refine ⟨⟨172, by decide⟩, by decide⟩
  · left; refine ⟨⟨105, by decide⟩, by decide⟩
  · left; refine ⟨⟨182, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨59, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨392, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨78, by decide⟩, by decide⟩
  · left; refine ⟨⟨403, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨376, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨399, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨232, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨41, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨246, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨490, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨98, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨173, by decide⟩, by decide⟩
  · left; refine ⟨⟨153, by decide⟩, by decide⟩
  · left; refine ⟨⟨117, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨316, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨399, by decide⟩, by decide⟩
  · left; refine ⟨⟨393, by decide⟩, by decide⟩
  · left; refine ⟨⟨275, by decide⟩, by decide⟩
  · left; refine ⟨⟨22, by decide⟩, by decide⟩
  · left; refine ⟨⟨416, by decide⟩, by decide⟩
  · left; refine ⟨⟨141, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨72, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨510, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨369, by decide⟩, by decide⟩
  · left; refine ⟨⟨345, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨178, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨327, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨259, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨122, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨390, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨28, by decide⟩, by decide⟩
  · left; refine ⟨⟨37, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨190, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨220, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨154, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨423, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨24, by decide⟩, by decide⟩
  · left; refine ⟨⟨237, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨129, by decide⟩, by decide⟩
  · left; refine ⟨⟨371, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨411, by decide⟩, by decide⟩
  · left; refine ⟨⟨255, by decide⟩, by decide⟩
  · left; refine ⟨⟨76, by decide⟩, by decide⟩
  · left; refine ⟨⟨56, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨335, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨230, by decide⟩, by decide⟩
  · left; refine ⟨⟨307, by decide⟩, by decide⟩
  · left; refine ⟨⟨70, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨160, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨192, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨188, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨331, by decide⟩, by decide⟩
  · left; refine ⟨⟨365, by decide⟩, by decide⟩
  · left; refine ⟨⟨205, by decide⟩, by decide⟩
  · left; refine ⟨⟨283, by decide⟩, by decide⟩
  · left; refine ⟨⟨156, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨359, by decide⟩, by decide⟩
  · left; refine ⟨⟨101, by decide⟩, by decide⟩
  · left; refine ⟨⟨128, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨269, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨479, by decide⟩, by decide⟩
  · left; refine ⟨⟨248, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨44, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨252, by decide⟩, by decide⟩
  · left; refine ⟨⟨23, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨223, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨462, by decide⟩, by decide⟩
  · left; refine ⟨⟨138, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨512, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨214, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨199, by decide⟩, by decide⟩
  · left; refine ⟨⟨167, by decide⟩, by decide⟩
  · left; refine ⟨⟨87, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨491, by decide⟩, by decide⟩
  · left; refine ⟨⟨415, by decide⟩, by decide⟩
  · left; refine ⟨⟨187, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨61, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨433, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨148, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨226, by decide⟩, by decide⟩
  · left; refine ⟨⟨332, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨58, by decide⟩, by decide⟩
  · left; refine ⟨⟨121, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨470, by decide⟩, by decide⟩
  · left; refine ⟨⟨402, by decide⟩, by decide⟩
  · left; refine ⟨⟨92, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨27, by decide⟩, by decide⟩
  · left; refine ⟨⟨317, by decide⟩, by decide⟩
  · left; refine ⟨⟨194, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨40, by decide⟩, by decide⟩
  · left; refine ⟨⟨48, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨303, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨210, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨102, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨216, by decide⟩, by decide⟩
  · left; refine ⟨⟨336, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨389, by decide⟩, by decide⟩
  · left; refine ⟨⟨328, by decide⟩, by decide⟩
  · left; refine ⟨⟨377, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨327, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨165, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨288, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨170, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨203, by decide⟩, by decide⟩
  · left; refine ⟨⟨239, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨118, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨514, by decide⟩, by decide⟩
  · left; refine ⟨⟨38, by decide⟩, by decide⟩
  · left; refine ⟨⟨267, by decide⟩, by decide⟩
  · left; refine ⟨⟨82, by decide⟩, by decide⟩
  · left; refine ⟨⟨384, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨62, by decide⟩, by decide⟩
  · left; refine ⟨⟨24, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨435, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨243, by decide⟩, by decide⟩
  · left; refine ⟨⟨354, by decide⟩, by decide⟩
  · left; refine ⟨⟨159, by decide⟩, by decide⟩
  · left; refine ⟨⟨392, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨428, by decide⟩, by decide⟩
  · left; refine ⟨⟨262, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨220, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨222, by decide⟩, by decide⟩
  · left; refine ⟨⟨203, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨376, by decide⟩, by decide⟩
  · left; refine ⟨⟨64, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨275, by decide⟩, by decide⟩
  · left; refine ⟨⟨310, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨286, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨436, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨300, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨313, by decide⟩, by decide⟩
  · left; refine ⟨⟨414, by decide⟩, by decide⟩
  · left; refine ⟨⟨135, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨344, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨438, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨492, by decide⟩, by decide⟩
  · left; refine ⟨⟨280, by decide⟩, by decide⟩
  · left; refine ⟨⟨359, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨185, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨132, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨26, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨362, by decide⟩, by decide⟩
  · left; refine ⟨⟨340, by decide⟩, by decide⟩
  · left; refine ⟨⟨349, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨63, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨25, by decide⟩, by decide⟩
  · left; refine ⟨⟨324, by decide⟩, by decide⟩
  · left; refine ⟨⟨272, by decide⟩, by decide⟩
  · left; refine ⟨⟨97, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨34, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨114, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨433, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨438, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨415, by decide⟩, by decide⟩
  · left; refine ⟨⟨175, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨201, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨170, by decide⟩, by decide⟩
  · left; refine ⟨⟨57, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨518, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨268, by decide⟩, by decide⟩
  · left; refine ⟨⟨180, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨439, by decide⟩, by decide⟩
  · left; refine ⟨⟨25, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨110, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨411, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨71, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨519, by decide⟩, by decide⟩
  · left; refine ⟨⟨401, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨440, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨314, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨354, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨125, by decide⟩, by decide⟩
  · left; refine ⟨⟨250, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨386, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨257, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨64, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨521, by decide⟩, by decide⟩
  · left; refine ⟨⟨443, by decide⟩, by decide⟩
  · left; refine ⟨⟨442, by decide⟩, by decide⟩
  · left; refine ⟨⟨241, by decide⟩, by decide⟩
  · left; refine ⟨⟨257, by decide⟩, by decide⟩
  · left; refine ⟨⟨441, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨288, by decide⟩, by decide⟩
  · left; refine ⟨⟨125, by decide⟩, by decide⟩
  · left; refine ⟨⟨370, by decide⟩, by decide⟩
  · left; refine ⟨⟨39, by decide⟩, by decide⟩
  · left; refine ⟨⟨440, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨471, by decide⟩, by decide⟩
  · left; refine ⟨⟨49, by decide⟩, by decide⟩
  · left; refine ⟨⟨71, by decide⟩, by decide⟩
  · left; refine ⟨⟨413, by decide⟩, by decide⟩
  · left; refine ⟨⟨110, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨199, by decide⟩, by decide⟩
  · left; refine ⟨⟨439, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨180, by decide⟩, by decide⟩
  · left; refine ⟨⟨162, by decide⟩, by decide⟩
  · left; refine ⟨⟨77, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨57, by decide⟩, by decide⟩
  · left; refine ⟨⟨170, by decide⟩, by decide⟩
  · left; refine ⟨⟨201, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨325, by decide⟩, by decide⟩
  · left; refine ⟨⟨192, by decide⟩, by decide⟩
  · left; refine ⟨⟨438, by decide⟩, by decide⟩
  · left; refine ⟨⟨294, by decide⟩, by decide⟩
  · left; refine ⟨⟨114, by decide⟩, by decide⟩
  · left; refine ⟨⟨297, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨97, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨272, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨365, by decide⟩, by decide⟩
  · left; refine ⟨⟨364, by decide⟩, by decide⟩
  · left; refine ⟨⟨106, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨11, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨339, by decide⟩, by decide⟩
  · left; refine ⟨⟨437, by decide⟩, by decide⟩
  · left; refine ⟨⟨26, by decide⟩, by decide⟩
  · left; refine ⟨⟨132, by decide⟩, by decide⟩
  · left; refine ⟨⟨185, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨359, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨312, by decide⟩, by decide⟩
  · left; refine ⟨⟨291, by decide⟩, by decide⟩
  · left; refine ⟨⟨391, by decide⟩, by decide⟩
  · left; refine ⟨⟨344, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨135, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨248, by decide⟩, by decide⟩
  · left; refine ⟨⟨313, by decide⟩, by decide⟩
  · left; refine ⟨⟨300, by decide⟩, by decide⟩
  · left; refine ⟨⟨436, by decide⟩, by decide⟩
  · left; refine ⟨⟨320, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨183, by decide⟩, by decide⟩
  · left; refine ⟨⟨383, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨481, by decide⟩, by decide⟩
  · left; refine ⟨⟨376, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨383, by decide⟩, by decide⟩
  · left; refine ⟨⟨222, by decide⟩, by decide⟩
  · left; refine ⟨⟨220, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨262, by decide⟩, by decide⟩
  · left; refine ⟨⟨277, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨206, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨35, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨354, by decide⟩, by decide⟩
  · left; refine ⟨⟨224, by decide⟩, by decide⟩
  · left; refine ⟨⟨435, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨24, by decide⟩, by decide⟩
  · left; refine ⟨⟨218, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨450, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨174, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨5, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨38, by decide⟩, by decide⟩
  · left; refine ⟨⟨88, by decide⟩, by decide⟩
  · left; refine ⟨⟨118, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨263, by decide⟩, by decide⟩
  · left; refine ⟨⟨412, by decide⟩, by decide⟩
  · left; refine ⟨⟨400, by decide⟩, by decide⟩
  · left; refine ⟨⟨288, by decide⟩, by decide⟩
  · left; refine ⟨⟨65, by decide⟩, by decide⟩
  · left; refine ⟨⟨226, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨67, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨368, by decide⟩, by decide⟩
  · left; refine ⟨⟨434, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨310, by decide⟩, by decide⟩
  · left; refine ⟨⟨216, by decide⟩, by decide⟩
  · left; refine ⟨⟨102, by decide⟩, by decide⟩
  · left; refine ⟨⟨243, by decide⟩, by decide⟩
  · left; refine ⟨⟨303, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨48, by decide⟩, by decide⟩
  · left; refine ⟨⟨40, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨194, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨187, by decide⟩, by decide⟩
  · left; refine ⟨⟨27, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨92, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨402, by decide⟩, by decide⟩
  · left; refine ⟨⟨93, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨237, by decide⟩, by decide⟩
  · left; refine ⟨⟨58, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨191, by decide⟩, by decide⟩
  · left; refine ⟨⟨83, by decide⟩, by decide⟩
  · left; refine ⟨⟨148, by decide⟩, by decide⟩
  · left; refine ⟨⟨433, by decide⟩, by decide⟩
  · left; refine ⟨⟨228, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨68, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨415, by decide⟩, by decide⟩
  · left; refine ⟨⟨145, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨253, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨169, by decide⟩, by decide⟩
  · left; refine ⟨⟨199, by decide⟩, by decide⟩
  · left; refine ⟨⟨214, by decide⟩, by decide⟩
  · left; refine ⟨⟨264, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨138, by decide⟩, by decide⟩
  · left; refine ⟨⟨50, by decide⟩, by decide⟩
  · left; refine ⟨⟨151, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨23, by decide⟩, by decide⟩
  · left; refine ⟨⟨252, by decide⟩, by decide⟩
  · left; refine ⟨⟨165, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨323, by decide⟩, by decide⟩
  · left; refine ⟨⟨353, by decide⟩, by decide⟩
  · left; refine ⟨⟨269, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨377, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨101, by decide⟩, by decide⟩
  · left; refine ⟨⟨432, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨294, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨69, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨374, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨439, by decide⟩, by decide⟩
  · left; refine ⟨⟨331, by decide⟩, by decide⟩
  · left; refine ⟨⟨142, by decide⟩, by decide⟩
  · left; refine ⟨⟨285, by decide⟩, by decide⟩
  · left; refine ⟨⟨358, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨70, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨307, by decide⟩, by decide⟩
  · left; refine ⟨⟨230, by decide⟩, by decide⟩
  · left; refine ⟨⟨335, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨56, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨482, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨255, by decide⟩, by decide⟩
  · left; refine ⟨⟨411, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨279, by decide⟩, by decide⟩
  · left; refine ⟨⟨129, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨306, by decide⟩, by decide⟩
  · left; refine ⟨⟨212, by decide⟩, by decide⟩
  · left; refine ⟨⟨306, by decide⟩, by decide⟩
  · left; refine ⟨⟨154, by decide⟩, by decide⟩
  · left; refine ⟨⟨431, by decide⟩, by decide⟩
  · left; refine ⟨⟨190, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨457, by decide⟩, by decide⟩
  · left; refine ⟨⟨28, by decide⟩, by decide⟩
  · left; refine ⟨⟨390, by decide⟩, by decide⟩
  · left; refine ⟨⟨122, by decide⟩, by decide⟩
  · left; refine ⟨⟨259, by decide⟩, by decide⟩
  · left; refine ⟨⟨327, by decide⟩, by decide⟩
  · left; refine ⟨⟨178, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨345, by decide⟩, by decide⟩
  · left; refine ⟨⟨369, by decide⟩, by decide⟩
  · left; refine ⟨⟨348, by decide⟩, by decide⟩
  · left; refine ⟨⟨72, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨304, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨416, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨71, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨298, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨393, by decide⟩, by decide⟩
  · left; refine ⟨⟨399, by decide⟩, by decide⟩
  · left; refine ⟨⟨316, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨245, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨153, by decide⟩, by decide⟩
  · left; refine ⟨⟨173, by decide⟩, by decide⟩
  · left; refine ⟨⟨98, by decide⟩, by decide⟩
  · left; refine ⟨⟨139, by decide⟩, by decide⟩
  · left; refine ⟨⟨430, by decide⟩, by decide⟩
  · left; refine ⟨⟨41, by decide⟩, by decide⟩
  · left; refine ⟨⟨232, by decide⟩, by decide⟩
  · left; refine ⟨⟨339, by decide⟩, by decide⟩
  · left; refine ⟨⟨382, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨72, by decide⟩, by decide⟩
  · left; refine ⟨⟨78, by decide⟩, by decide⟩
  · left; refine ⟨⟨245, by decide⟩, by decide⟩
  · left; refine ⟨⟨274, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨182, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨178, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨27, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨231, by decide⟩, by decide⟩
  · left; refine ⟨⟨210, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨47, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨337, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨390, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨496, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨73, by decide⟩, by decide⟩
  · left; refine ⟨⟨183, by decide⟩, by decide⟩
  · left; refine ⟨⟨375, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨416, by decide⟩, by decide⟩
  · left; refine ⟨⟨363, by decide⟩, by decide⟩
  · left; refine ⟨⟨157, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨304, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨196, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨225, by decide⟩, by decide⟩
  · left; refine ⟨⟨429, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨228, by decide⟩, by decide⟩
  · left; refine ⟨⟨282, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨330, by decide⟩, by decide⟩
  · left; refine ⟨⟨197, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨321, by decide⟩, by decide⟩
  · left; refine ⟨⟨410, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨21, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨445, by decide⟩, by decide⟩
  · left; refine ⟨⟨29, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨109, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨75, by decide⟩, by decide⟩
  · left; refine ⟨⟨323, by decide⟩, by decide⟩
  · left; refine ⟨⟨66, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨49, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨451, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨473, by decide⟩, by decide⟩
  · left; refine ⟨⟨51, by decide⟩, by decide⟩
  · left; refine ⟨⟨59, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨483, by decide⟩, by decide⟩
  · left; refine ⟨⟨309, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨397, by decide⟩, by decide⟩
  · left; refine ⟨⟨234, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨77, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨265, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨281, by decide⟩, by decide⟩


/-! ## 3. The per-prime bridge `a % q ∈ CqSet20 q → coversVmod q (a mod q)` -/

lemma covers_of_mem_3 (a : ℕ) (h : a % 3 ∈ CqSet20 3) :
    coversVmod 3 (a : ZMod 3) := by
  have hcases : a % 3 = 2 := by
    simpa [CqSet20] using h
  exact covers_of_mem a 3 2 (by decide) hcases coverWitness_3_2

lemma covers_of_mem_5 (a : ℕ) (h : a % 5 ∈ CqSet20 5) :
    coversVmod 5 (a : ZMod 5) := by
  have hcases : a % 5 = 1 ∨ a % 5 = 2 ∨ a % 5 = 4 := by
    simpa [CqSet20] using h
  rcases hcases with h0 | h1 | h2
  · exact covers_of_mem a 5 1 (by decide) h0 coverWitness_5_1
  · exact covers_of_mem a 5 2 (by decide) h1 coverWitness_5_2
  · exact covers_of_mem a 5 4 (by decide) h2 coverWitness_5_4

lemma covers_of_mem_7 (a : ℕ) (h : a % 7 ∈ CqSet20 7) :
    coversVmod 7 (a : ZMod 7) := by
  have hcases : a % 7 = 1 ∨ a % 7 = 4 ∨ a % 7 = 6 := by
    simpa [CqSet20] using h
  rcases hcases with h0 | h1 | h2
  · exact covers_of_mem a 7 1 (by decide) h0 coverWitness_7_1
  · exact covers_of_mem a 7 4 (by decide) h1 coverWitness_7_4
  · exact covers_of_mem a 7 6 (by decide) h2 coverWitness_7_6

lemma covers_of_mem_11 (a : ℕ) (h : a % 11 ∈ CqSet20 11) :
    coversVmod 11 (a : ZMod 11) := by
  have hcases : a % 11 = 1 ∨ a % 11 = 2 ∨ a % 11 = 3 ∨ a % 11 = 6 ∨ a % 11 = 7 ∨ a % 11 = 8 ∨ a % 11 = 10 := by
    simpa [CqSet20] using h
  rcases hcases with h0 | h1 | h2 | h3 | h4 | h5 | h6
  · exact covers_of_mem a 11 1 (by decide) h0 coverWitness_11_1
  · exact covers_of_mem a 11 2 (by decide) h1 coverWitness_11_2
  · exact covers_of_mem a 11 3 (by decide) h2 coverWitness_11_3
  · exact covers_of_mem a 11 6 (by decide) h3 coverWitness_11_6
  · exact covers_of_mem a 11 7 (by decide) h4 coverWitness_11_7
  · exact covers_of_mem a 11 8 (by decide) h5 coverWitness_11_8
  · exact covers_of_mem a 11 10 (by decide) h6 coverWitness_11_10

lemma covers_of_mem_13 (a : ℕ) (h : a % 13 ∈ CqSet20 13) :
    coversVmod 13 (a : ZMod 13) := by
  have hcases : a % 13 = 1 ∨ a % 13 = 2 ∨ a % 13 = 5 ∨ a % 13 = 6 ∨ a % 13 = 9 ∨ a % 13 = 10 ∨ a % 13 = 12 := by
    simpa [CqSet20] using h
  rcases hcases with h0 | h1 | h2 | h3 | h4 | h5 | h6
  · exact covers_of_mem a 13 1 (by decide) h0 coverWitness_13_1
  · exact covers_of_mem a 13 2 (by decide) h1 coverWitness_13_2
  · exact covers_of_mem a 13 5 (by decide) h2 coverWitness_13_5
  · exact covers_of_mem a 13 6 (by decide) h3 coverWitness_13_6
  · exact covers_of_mem a 13 9 (by decide) h4 coverWitness_13_9
  · exact covers_of_mem a 13 10 (by decide) h5 coverWitness_13_10
  · exact covers_of_mem a 13 12 (by decide) h6 coverWitness_13_12

lemma covers_of_mem_17 (a : ℕ) (h : a % 17 ∈ CqSet20 17) :
    coversVmod 17 (a : ZMod 17) := by
  have hcases : a % 17 = 2 ∨ a % 17 = 5 ∨ a % 17 = 6 ∨ a % 17 = 7 ∨ a % 17 = 8 ∨ a % 17 = 9 ∨ a % 17 = 10 ∨ a % 17 = 13 := by
    simpa [CqSet20] using h
  rcases hcases with h0 | h1 | h2 | h3 | h4 | h5 | h6 | h7
  · exact covers_of_mem a 17 2 (by decide) h0 coverWitness_17_2
  · exact covers_of_mem a 17 5 (by decide) h1 coverWitness_17_5
  · exact covers_of_mem a 17 6 (by decide) h2 coverWitness_17_6
  · exact covers_of_mem a 17 7 (by decide) h3 coverWitness_17_7
  · exact covers_of_mem a 17 8 (by decide) h4 coverWitness_17_8
  · exact covers_of_mem a 17 9 (by decide) h5 coverWitness_17_9
  · exact covers_of_mem a 17 10 (by decide) h6 coverWitness_17_10
  · exact covers_of_mem a 17 13 (by decide) h7 coverWitness_17_13

lemma covers_of_mem_19 (a : ℕ) (h : a % 19 ∈ CqSet20 19) :
    coversVmod 19 (a : ZMod 19) := by
  have hcases : a % 19 = 1 ∨ a % 19 = 4 ∨ a % 19 = 5 ∨ a % 19 = 6 ∨ a % 19 = 11 ∨ a % 19 = 12 ∨ a % 19 = 13 ∨ a % 19 = 16 ∨ a % 19 = 18 := by
    simpa [CqSet20] using h
  rcases hcases with h0 | h1 | h2 | h3 | h4 | h5 | h6 | h7 | h8
  · exact covers_of_mem a 19 1 (by decide) h0 coverWitness_19_1
  · exact covers_of_mem a 19 4 (by decide) h1 coverWitness_19_4
  · exact covers_of_mem a 19 5 (by decide) h2 coverWitness_19_5
  · exact covers_of_mem a 19 6 (by decide) h3 coverWitness_19_6
  · exact covers_of_mem a 19 11 (by decide) h4 coverWitness_19_11
  · exact covers_of_mem a 19 12 (by decide) h5 coverWitness_19_12
  · exact covers_of_mem a 19 13 (by decide) h6 coverWitness_19_13
  · exact covers_of_mem a 19 16 (by decide) h7 coverWitness_19_16
  · exact covers_of_mem a 19 18 (by decide) h8 coverWitness_19_18

lemma covers_of_mem_23 (a : ℕ) (h : a % 23 ∈ CqSet20 23) :
    coversVmod 23 (a : ZMod 23) := by
  have hcases : a % 23 = 2 ∨ a % 23 = 5 ∨ a % 23 = 7 ∨ a % 23 = 14 ∨ a % 23 = 19 := by
    simpa [CqSet20] using h
  rcases hcases with h0 | h1 | h2 | h3 | h4
  · exact covers_of_mem a 23 2 (by decide) h0 coverWitness_23_2
  · exact covers_of_mem a 23 5 (by decide) h1 coverWitness_23_5
  · exact covers_of_mem a 23 7 (by decide) h2 coverWitness_23_7
  · exact covers_of_mem a 23 14 (by decide) h3 coverWitness_23_14
  · exact covers_of_mem a 23 19 (by decide) h4 coverWitness_23_19

lemma covers_of_mem_29 (a : ℕ) (h : a % 29 ∈ CqSet20 29) :
    coversVmod 29 (a : ZMod 29) := by
  have hcases : a % 29 = 3 ∨ a % 29 = 4 ∨ a % 29 = 6 ∨ a % 29 = 7 ∨ a % 29 = 8 ∨ a % 29 = 10 ∨ a % 29 = 17 ∨ a % 29 = 19 ∨ a % 29 = 20 ∨ a % 29 = 21 ∨ a % 29 = 23 ∨ a % 29 = 24 ∨ a % 29 = 28 := by
    simpa [CqSet20] using h
  rcases hcases with h0 | h1 | h2 | h3 | h4 | h5 | h6 | h7 | h8 | h9 | h10 | h11 | h12
  · exact covers_of_mem a 29 3 (by decide) h0 coverWitness_29_3
  · exact covers_of_mem a 29 4 (by decide) h1 coverWitness_29_4
  · exact covers_of_mem a 29 6 (by decide) h2 coverWitness_29_6
  · exact covers_of_mem a 29 7 (by decide) h3 coverWitness_29_7
  · exact covers_of_mem a 29 8 (by decide) h4 coverWitness_29_8
  · exact covers_of_mem a 29 10 (by decide) h5 coverWitness_29_10
  · exact covers_of_mem a 29 17 (by decide) h6 coverWitness_29_17
  · exact covers_of_mem a 29 19 (by decide) h7 coverWitness_29_19
  · exact covers_of_mem a 29 20 (by decide) h8 coverWitness_29_20
  · exact covers_of_mem a 29 21 (by decide) h9 coverWitness_29_21
  · exact covers_of_mem a 29 23 (by decide) h10 coverWitness_29_23
  · exact covers_of_mem a 29 24 (by decide) h11 coverWitness_29_24
  · exact covers_of_mem a 29 28 (by decide) h12 coverWitness_29_28

lemma covers_of_mem_31 (a : ℕ) (h : a % 31 ∈ CqSet20 31) :
    coversVmod 31 (a : ZMod 31) := by
  have hcases : a % 31 = 1 ∨ a % 31 = 2 ∨ a % 31 = 10 ∨ a % 31 = 19 ∨ a % 31 = 27 ∨ a % 31 = 28 := by
    simpa [CqSet20] using h
  rcases hcases with h0 | h1 | h2 | h3 | h4 | h5
  · exact covers_of_mem a 31 1 (by decide) h0 coverWitness_31_1
  · exact covers_of_mem a 31 2 (by decide) h1 coverWitness_31_2
  · exact covers_of_mem a 31 10 (by decide) h2 coverWitness_31_10
  · exact covers_of_mem a 31 19 (by decide) h3 coverWitness_31_19
  · exact covers_of_mem a 31 27 (by decide) h4 coverWitness_31_27
  · exact covers_of_mem a 31 28 (by decide) h5 coverWitness_31_28

lemma covers_of_mem_37 (a : ℕ) (h : a % 37 ∈ CqSet20 37) :
    coversVmod 37 (a : ZMod 37) := by
  have hcases : a % 37 = 7 ∨ a % 37 = 10 ∨ a % 37 = 15 ∨ a % 37 = 20 ∨ a % 37 = 25 ∨ a % 37 = 28 := by
    simpa [CqSet20] using h
  rcases hcases with h0 | h1 | h2 | h3 | h4 | h5
  · exact covers_of_mem a 37 7 (by decide) h0 coverWitness_37_7
  · exact covers_of_mem a 37 10 (by decide) h1 coverWitness_37_10
  · exact covers_of_mem a 37 15 (by decide) h2 coverWitness_37_15
  · exact covers_of_mem a 37 20 (by decide) h3 coverWitness_37_20
  · exact covers_of_mem a 37 25 (by decide) h4 coverWitness_37_25
  · exact covers_of_mem a 37 28 (by decide) h5 coverWitness_37_28

lemma covers_of_mem_41 (a : ℕ) (h : a % 41 ∈ CqSet20 41) :
    coversVmod 41 (a : ZMod 41) := by
  have hcases : a % 41 = 1 ∨ a % 41 = 12 ∨ a % 41 = 17 ∨ a % 41 = 22 ∨ a % 41 = 27 ∨ a % 41 = 38 ∨ a % 41 = 40 := by
    simpa [CqSet20] using h
  rcases hcases with h0 | h1 | h2 | h3 | h4 | h5 | h6
  · exact covers_of_mem a 41 1 (by decide) h0 coverWitness_41_1
  · exact covers_of_mem a 41 12 (by decide) h1 coverWitness_41_12
  · exact covers_of_mem a 41 17 (by decide) h2 coverWitness_41_17
  · exact covers_of_mem a 41 22 (by decide) h3 coverWitness_41_22
  · exact covers_of_mem a 41 27 (by decide) h4 coverWitness_41_27
  · exact covers_of_mem a 41 38 (by decide) h5 coverWitness_41_38
  · exact covers_of_mem a 41 40 (by decide) h6 coverWitness_41_40

lemma covers_of_mem_43 (a : ℕ) (h : a % 43 ∈ CqSet20 43) :
    coversVmod 43 (a : ZMod 43) := by
  have hcases : a % 43 = 8 ∨ a % 43 = 17 ∨ a % 43 = 24 := by
    simpa [CqSet20] using h
  rcases hcases with h0 | h1 | h2
  · exact covers_of_mem a 43 8 (by decide) h0 coverWitness_43_8
  · exact covers_of_mem a 43 17 (by decide) h1 coverWitness_43_17
  · exact covers_of_mem a 43 24 (by decide) h2 coverWitness_43_24

lemma covers_of_mem_47 (a : ℕ) (h : a % 47 ∈ CqSet20 47) :
    coversVmod 47 (a : ZMod 47) := by
  have hcases : a % 47 = 8 ∨ a % 47 = 19 ∨ a % 47 = 20 ∨ a % 47 = 25 := by
    simpa [CqSet20] using h
  rcases hcases with h0 | h1 | h2 | h3
  · exact covers_of_mem a 47 8 (by decide) h0 coverWitness_47_8
  · exact covers_of_mem a 47 19 (by decide) h1 coverWitness_47_19
  · exact covers_of_mem a 47 20 (by decide) h2 coverWitness_47_20
  · exact covers_of_mem a 47 25 (by decide) h3 coverWitness_47_25

lemma covers_of_mem_59 (a : ℕ) (h : a % 59 ∈ CqSet20 59) :
    coversVmod 59 (a : ZMod 59) := by
  have hcases : a % 59 = 9 ∨ a % 59 = 48 := by
    simpa [CqSet20] using h
  rcases hcases with h0 | h1
  · exact covers_of_mem a 59 9 (by decide) h0 coverWitness_59_9
  · exact covers_of_mem a 59 48 (by decide) h1 coverWitness_59_48

lemma covers_of_mem_61 (a : ℕ) (h : a % 61 ∈ CqSet20 61) :
    coversVmod 61 (a : ZMod 61) := by
  have hcases : a % 61 = 39 ∨ a % 61 = 40 := by
    simpa [CqSet20] using h
  rcases hcases with h0 | h1
  · exact covers_of_mem a 61 39 (by decide) h0 coverWitness_61_39
  · exact covers_of_mem a 61 40 (by decide) h1 coverWitness_61_40

lemma covers_of_mem_71 (a : ℕ) (h : a % 71 ∈ CqSet20 71) :
    coversVmod 71 (a : ZMod 71) := by
  have hcases : a % 71 = 57 := by
    simpa [CqSet20] using h
  exact covers_of_mem a 71 57 (by decide) hcases coverWitness_71_57

lemma covers_of_mem_191 (a : ℕ) (h : a % 191 ∈ CqSet20 191) :
    coversVmod 191 (a : ZMod 191) := by
  have hcases : a % 191 = 39 := by
    simpa [CqSet20] using h
  exact covers_of_mem a 191 39 (by decide) hcases coverWitness_191_39

lemma covers_of_mem_211 (a : ℕ) (h : a % 211 ∈ CqSet20 211) :
    coversVmod 211 (a : ZMod 211) := by
  have hcases : a % 211 = 93 := by
    simpa [CqSet20] using h
  exact covers_of_mem a 211 93 (by decide) hcases coverWitness_211_93

lemma covers_of_mem_887 (a : ℕ) (h : a % 887 ∈ CqSet20 887) :
    coversVmod 887 (a : ZMod 887) := by
  have hcases : a % 887 = 522 := by
    simpa [CqSet20] using h
  exact covers_of_mem a 887 522 (by decide) hcases coverWitness_887_522

/-! ## 4. The chunk theorems (decide over ~500 consecutive a-values) -/

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_2_501 :
    (∀ a : Fin 20001, 2 ≤ a.val → a.val ≤ 501 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_502_1001 :
    (∀ a : Fin 20001, 502 ≤ a.val → a.val ≤ 1001 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_1002_1501 :
    (∀ a : Fin 20001, 1002 ≤ a.val → a.val ≤ 1501 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_1502_2001 :
    (∀ a : Fin 20001, 1502 ≤ a.val → a.val ≤ 2001 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_2002_2501 :
    (∀ a : Fin 20001, 2002 ≤ a.val → a.val ≤ 2501 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_2502_3001 :
    (∀ a : Fin 20001, 2502 ≤ a.val → a.val ≤ 3001 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_3002_3501 :
    (∀ a : Fin 20001, 3002 ≤ a.val → a.val ≤ 3501 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_3502_4001 :
    (∀ a : Fin 20001, 3502 ≤ a.val → a.val ≤ 4001 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_4002_4501 :
    (∀ a : Fin 20001, 4002 ≤ a.val → a.val ≤ 4501 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_4502_5001 :
    (∀ a : Fin 20001, 4502 ≤ a.val → a.val ≤ 5001 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_5002_5501 :
    (∀ a : Fin 20001, 5002 ≤ a.val → a.val ≤ 5501 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_5502_6001 :
    (∀ a : Fin 20001, 5502 ≤ a.val → a.val ≤ 6001 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_6002_6501 :
    (∀ a : Fin 20001, 6002 ≤ a.val → a.val ≤ 6501 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_6502_7001 :
    (∀ a : Fin 20001, 6502 ≤ a.val → a.val ≤ 7001 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_7002_7501 :
    (∀ a : Fin 20001, 7002 ≤ a.val → a.val ≤ 7501 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_7502_8001 :
    (∀ a : Fin 20001, 7502 ≤ a.val → a.val ≤ 8001 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_8002_8501 :
    (∀ a : Fin 20001, 8002 ≤ a.val → a.val ≤ 8501 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_8502_9001 :
    (∀ a : Fin 20001, 8502 ≤ a.val → a.val ≤ 9001 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_9002_9501 :
    (∀ a : Fin 20001, 9002 ≤ a.val → a.val ≤ 9501 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_9502_10001 :
    (∀ a : Fin 20001, 9502 ≤ a.val → a.val ≤ 10001 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_10002_10501 :
    (∀ a : Fin 20001, 10002 ≤ a.val → a.val ≤ 10501 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_10502_11001 :
    (∀ a : Fin 20001, 10502 ≤ a.val → a.val ≤ 11001 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_11002_11501 :
    (∀ a : Fin 20001, 11002 ≤ a.val → a.val ≤ 11501 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_11502_12001 :
    (∀ a : Fin 20001, 11502 ≤ a.val → a.val ≤ 12001 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_12002_12501 :
    (∀ a : Fin 20001, 12002 ≤ a.val → a.val ≤ 12501 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_12502_13001 :
    (∀ a : Fin 20001, 12502 ≤ a.val → a.val ≤ 13001 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_13002_13501 :
    (∀ a : Fin 20001, 13002 ≤ a.val → a.val ≤ 13501 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_13502_14001 :
    (∀ a : Fin 20001, 13502 ≤ a.val → a.val ≤ 14001 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_14002_14501 :
    (∀ a : Fin 20001, 14002 ≤ a.val → a.val ≤ 14501 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_14502_15001 :
    (∀ a : Fin 20001, 14502 ≤ a.val → a.val ≤ 15001 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_15002_15501 :
    (∀ a : Fin 20001, 15002 ≤ a.val → a.val ≤ 15501 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_15502_16001 :
    (∀ a : Fin 20001, 15502 ≤ a.val → a.val ≤ 16001 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_16002_16501 :
    (∀ a : Fin 20001, 16002 ≤ a.val → a.val ≤ 16501 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_16502_17001 :
    (∀ a : Fin 20001, 16502 ≤ a.val → a.val ≤ 17001 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_17002_17501 :
    (∀ a : Fin 20001, 17002 ≤ a.val → a.val ≤ 17501 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_17502_18001 :
    (∀ a : Fin 20001, 17502 ≤ a.val → a.val ≤ 18001 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_18002_18501 :
    (∀ a : Fin 20001, 18002 ≤ a.val → a.val ≤ 18501 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_18502_19001 :
    (∀ a : Fin 20001, 18502 ≤ a.val → a.val ≤ 19001 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_19002_19501 :
    (∀ a : Fin 20001, 19002 ≤ a.val → a.val ≤ 19501 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

theorem InR2_chunk_19502_20001 :
    (∀ a : Fin 20001, 19502 ≤ a.val → a.val ≤ 20001 → ¬ inR2 a.val → coveredByWitness20 a.val) := by
  decide

/-! ## 5. Assembly -/

/-- **(C) InR2, full range, natural-number level.** -/
theorem InR2_full (a : ℕ) (ha2 : 2 ≤ a) (ha : a ≤ 20000) (hnot : ¬ inR2 a) :
    ∃ q : ℕ, q ≤ 887 ∧ Nat.Prime q ∧ coversVmod q (a : ZMod q) := by
  have ha' : a < 20001 := by omega
  have hcov : coveredByWitness20 a := by
    by_cases h0 : a ≤ 501
    · exact InR2_chunk_2_501 ⟨a, ha'⟩ (by omega) h0 hnot
    · have g0 : 502 ≤ a := by omega
      by_cases h1 : a ≤ 1001
      · exact InR2_chunk_502_1001 ⟨a, ha'⟩ (by omega) h1 hnot
      · have g1 : 1002 ≤ a := by omega
        by_cases h2 : a ≤ 1501
        · exact InR2_chunk_1002_1501 ⟨a, ha'⟩ (by omega) h2 hnot
        · have g2 : 1502 ≤ a := by omega
          by_cases h3 : a ≤ 2001
          · exact InR2_chunk_1502_2001 ⟨a, ha'⟩ (by omega) h3 hnot
          · have g3 : 2002 ≤ a := by omega
            by_cases h4 : a ≤ 2501
            · exact InR2_chunk_2002_2501 ⟨a, ha'⟩ (by omega) h4 hnot
            · have g4 : 2502 ≤ a := by omega
              by_cases h5 : a ≤ 3001
              · exact InR2_chunk_2502_3001 ⟨a, ha'⟩ (by omega) h5 hnot
              · have g5 : 3002 ≤ a := by omega
                by_cases h6 : a ≤ 3501
                · exact InR2_chunk_3002_3501 ⟨a, ha'⟩ (by omega) h6 hnot
                · have g6 : 3502 ≤ a := by omega
                  by_cases h7 : a ≤ 4001
                  · exact InR2_chunk_3502_4001 ⟨a, ha'⟩ (by omega) h7 hnot
                  · have g7 : 4002 ≤ a := by omega
                    by_cases h8 : a ≤ 4501
                    · exact InR2_chunk_4002_4501 ⟨a, ha'⟩ (by omega) h8 hnot
                    · have g8 : 4502 ≤ a := by omega
                      by_cases h9 : a ≤ 5001
                      · exact InR2_chunk_4502_5001 ⟨a, ha'⟩ (by omega) h9 hnot
                      · have g9 : 5002 ≤ a := by omega
                        by_cases h10 : a ≤ 5501
                        · exact InR2_chunk_5002_5501 ⟨a, ha'⟩ (by omega) h10 hnot
                        · have g10 : 5502 ≤ a := by omega
                          by_cases h11 : a ≤ 6001
                          · exact InR2_chunk_5502_6001 ⟨a, ha'⟩ (by omega) h11 hnot
                          · have g11 : 6002 ≤ a := by omega
                            by_cases h12 : a ≤ 6501
                            · exact InR2_chunk_6002_6501 ⟨a, ha'⟩ (by omega) h12 hnot
                            · have g12 : 6502 ≤ a := by omega
                              by_cases h13 : a ≤ 7001
                              · exact InR2_chunk_6502_7001 ⟨a, ha'⟩ (by omega) h13 hnot
                              · have g13 : 7002 ≤ a := by omega
                                by_cases h14 : a ≤ 7501
                                · exact InR2_chunk_7002_7501 ⟨a, ha'⟩ (by omega) h14 hnot
                                · have g14 : 7502 ≤ a := by omega
                                  by_cases h15 : a ≤ 8001
                                  · exact InR2_chunk_7502_8001 ⟨a, ha'⟩ (by omega) h15 hnot
                                  · have g15 : 8002 ≤ a := by omega
                                    by_cases h16 : a ≤ 8501
                                    · exact InR2_chunk_8002_8501 ⟨a, ha'⟩ (by omega) h16 hnot
                                    · have g16 : 8502 ≤ a := by omega
                                      by_cases h17 : a ≤ 9001
                                      · exact InR2_chunk_8502_9001 ⟨a, ha'⟩ (by omega) h17 hnot
                                      · have g17 : 9002 ≤ a := by omega
                                        by_cases h18 : a ≤ 9501
                                        · exact InR2_chunk_9002_9501 ⟨a, ha'⟩ (by omega) h18 hnot
                                        · have g18 : 9502 ≤ a := by omega
                                          by_cases h19 : a ≤ 10001
                                          · exact InR2_chunk_9502_10001 ⟨a, ha'⟩ (by omega) h19 hnot
                                          · have g19 : 10002 ≤ a := by omega
                                            by_cases h20 : a ≤ 10501
                                            · exact InR2_chunk_10002_10501 ⟨a, ha'⟩ (by omega) h20 hnot
                                            · have g20 : 10502 ≤ a := by omega
                                              by_cases h21 : a ≤ 11001
                                              · exact InR2_chunk_10502_11001 ⟨a, ha'⟩ (by omega) h21 hnot
                                              · have g21 : 11002 ≤ a := by omega
                                                by_cases h22 : a ≤ 11501
                                                · exact InR2_chunk_11002_11501 ⟨a, ha'⟩ (by omega) h22 hnot
                                                · have g22 : 11502 ≤ a := by omega
                                                  by_cases h23 : a ≤ 12001
                                                  · exact InR2_chunk_11502_12001 ⟨a, ha'⟩ (by omega) h23 hnot
                                                  · have g23 : 12002 ≤ a := by omega
                                                    by_cases h24 : a ≤ 12501
                                                    · exact InR2_chunk_12002_12501 ⟨a, ha'⟩ (by omega) h24 hnot
                                                    · have g24 : 12502 ≤ a := by omega
                                                      by_cases h25 : a ≤ 13001
                                                      · exact InR2_chunk_12502_13001 ⟨a, ha'⟩ (by omega) h25 hnot
                                                      · have g25 : 13002 ≤ a := by omega
                                                        by_cases h26 : a ≤ 13501
                                                        · exact InR2_chunk_13002_13501 ⟨a, ha'⟩ (by omega) h26 hnot
                                                        · have g26 : 13502 ≤ a := by omega
                                                          by_cases h27 : a ≤ 14001
                                                          · exact InR2_chunk_13502_14001 ⟨a, ha'⟩ (by omega) h27 hnot
                                                          · have g27 : 14002 ≤ a := by omega
                                                            by_cases h28 : a ≤ 14501
                                                            · exact InR2_chunk_14002_14501 ⟨a, ha'⟩ (by omega) h28 hnot
                                                            · have g28 : 14502 ≤ a := by omega
                                                              by_cases h29 : a ≤ 15001
                                                              · exact InR2_chunk_14502_15001 ⟨a, ha'⟩ (by omega) h29 hnot
                                                              · have g29 : 15002 ≤ a := by omega
                                                                by_cases h30 : a ≤ 15501
                                                                · exact InR2_chunk_15002_15501 ⟨a, ha'⟩ (by omega) h30 hnot
                                                                · have g30 : 15502 ≤ a := by omega
                                                                  by_cases h31 : a ≤ 16001
                                                                  · exact InR2_chunk_15502_16001 ⟨a, ha'⟩ (by omega) h31 hnot
                                                                  · have g31 : 16002 ≤ a := by omega
                                                                    by_cases h32 : a ≤ 16501
                                                                    · exact InR2_chunk_16002_16501 ⟨a, ha'⟩ (by omega) h32 hnot
                                                                    · have g32 : 16502 ≤ a := by omega
                                                                      by_cases h33 : a ≤ 17001
                                                                      · exact InR2_chunk_16502_17001 ⟨a, ha'⟩ (by omega) h33 hnot
                                                                      · have g33 : 17002 ≤ a := by omega
                                                                        by_cases h34 : a ≤ 17501
                                                                        · exact InR2_chunk_17002_17501 ⟨a, ha'⟩ (by omega) h34 hnot
                                                                        · have g34 : 17502 ≤ a := by omega
                                                                          by_cases h35 : a ≤ 18001
                                                                          · exact InR2_chunk_17502_18001 ⟨a, ha'⟩ (by omega) h35 hnot
                                                                          · have g35 : 18002 ≤ a := by omega
                                                                            by_cases h36 : a ≤ 18501
                                                                            · exact InR2_chunk_18002_18501 ⟨a, ha'⟩ (by omega) h36 hnot
                                                                            · have g36 : 18502 ≤ a := by omega
                                                                              by_cases h37 : a ≤ 19001
                                                                              · exact InR2_chunk_18502_19001 ⟨a, ha'⟩ (by omega) h37 hnot
                                                                              · have g37 : 19002 ≤ a := by omega
                                                                                by_cases h38 : a ≤ 19501
                                                                                · exact InR2_chunk_19002_19501 ⟨a, ha'⟩ (by omega) h38 hnot
                                                                                · have g38 : 19502 ≤ a := by omega
                                                                                  by_cases h39 : a ≤ 20001
                                                                                  · exact InR2_chunk_19502_20001 ⟨a, ha'⟩ (by omega) h39 hnot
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

/-! ## 6. The actual-template version (`coversV`) via the reverse bridge -/

/-- **(C, actual level).** -/
theorem InR2_full_coversV (a : ℕ) (ha888 : 888 ≤ a) (ha : a ≤ 20000) (hnot : ¬ inR2 a) :
    ∃ q : ℕ, q ≤ 887 ∧ Nat.Prime q ∧ coversV a q := by
  rcases InR2_full a (by omega) ha hnot with ⟨q, hqle, hqprime, hqcov⟩
  refine ⟨q, hqle, hqprime, ?_⟩
  have hqpos : 0 < q := Nat.Prime.pos hqprime
  have hqle_a : q + 1 ≤ a := by omega
  exact (coversV_iff_coversVmod a q hqle_a hqpos).2 hqcov

end KnapsackSymV
