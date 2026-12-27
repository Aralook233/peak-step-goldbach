import SymVReverse
set_option autoImplicit false
namespace KnapsackSymV

lemma coversVmod_19_1 : coversVmod 19 (1 : ZMod 19) := by
  intro t
  rw [← ZMod.natCast_zmod_val t]
  have htval : t.val < 19 := ZMod.val_lt t
  interval_cases t.val
  · left; refine ⟨⟨0, by decide⟩, by decide⟩
  · left; refine ⟨⟨4, by decide⟩, by decide⟩
  · left; refine ⟨⟨1, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨5, by decide⟩, by decide⟩
  · left; refine ⟨⟨6, by decide⟩, by decide⟩
  · right; right; right; refine ⟨⟨9, by decide⟩, by decide⟩
  · left; refine ⟨⟨2, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨6, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨1, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨9, by decide⟩, by decide⟩
  · right; right; left; refine ⟨⟨6, by decide⟩, by decide⟩
  · left; refine ⟨⟨5, by decide⟩, by decide⟩
  · left; refine ⟨⟨3, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨11, by decide⟩, by decide⟩
  · left; refine ⟨⟨9, by decide⟩, by decide⟩
  · left; refine ⟨⟨8, by decide⟩, by decide⟩
  · right; left; refine ⟨⟨7, by decide⟩, by decide⟩
  · right; right; right; refine ⟨⟨7, by decide⟩, by decide⟩
  · left; refine ⟨⟨7, by decide⟩, by decide⟩

end KnapsackSymV

