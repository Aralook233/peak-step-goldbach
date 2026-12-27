import Mathlib

-- Independent transcription, literally following prepare_hpe.json's template.
def Gset (N : ℕ) : Finset ℕ :=
  (Finset.Icc 3 (N-3)).filter (fun p => Nat.Prime p ∧ Nat.Prime (N-p))

def adj (S : Finset ℕ) (a b : ℕ) : Prop :=
  a < b ∧ ∀ x ∈ S, a < x → b ≤ x

def stepF (S : Finset ℕ) : Finset ℕ :=
  S.filter (fun b => ∃ a ∈ S, ∃ c ∈ S, ∃ d ∈ S,
    adj S a b ∧ adj S b c ∧ adj S c d ∧ b-a < c-b ∧ d-c < c-b)

def kOf (N : ℕ) : ℕ := 1 + Nat.log 2 N
def TOf (N : ℕ) : ℕ := kOf N / 5

#eval (Gset 31624).card
#eval TOf 31624
#eval (stepF (Gset 31624)).card
#eval ((stepF^[2]) (Gset 31624)).card
#eval ((stepF^[3]) (Gset 31624)).card
#eval ((stepF^[4]) (Gset 31624)).card
-- whole statement evaluation for a few N (boolean, true = passes all t<T)
def passesAt (N : ℕ) : Bool :=
  let T := TOf N
  let G := Gset N
  (List.range T).all (fun t =>
    let S := (stepF^[t]) G
    0 < S.card && S.card ≤ 5 * (stepF S).card && 5 * (stepF S).card ≤ 2 * S.card)
#eval (List.range 20).map (fun i => let N := 32 + 2*i; (N, passesAt N))
#eval (passesAt 31624, passesAt 31626, passesAt 50000)
