import SymVReverse
set_option autoImplicit false
namespace KnapsackSymV

lemma coversVmod_191_39 : coversVmod 191 (39 : ZMod 191) := by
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

lemma coversVmod_211_93 : coversVmod 211 (93 : ZMod 211) := by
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

lemma coversVmod_887_522 : coversVmod 887 (522 : ZMod 887) := by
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


end KnapsackSymV

