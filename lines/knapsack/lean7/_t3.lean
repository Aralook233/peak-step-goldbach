import SymVReverse
set_option autoImplicit false
namespace KnapsackSymV

-- Test 1: norm_num on up-arm ZMod equality
example : ((5 * 6 : ℕ) : ZMod 19) = (11 : ZMod 19) := by
  norm_num

-- Test 2: norm_num on a bigger up-arm equality (k=886 mod 887)
example : ((886 * 887 : ℕ) : ZMod 887) = (0 : ZMod 887) := by
  norm_num

-- Test 3: norm_num on down-arm ZMod equality (r=522, d=3, q=887)
-- value = (523*524 + 3*(1045-3)) mod 887 = (274052 + 3126) mod 887 = 277178 mod 887
example : (((522 : ZMod 887) + 1) * ((522 : ZMod 887) + 2) +
    (3 : ZMod 887) * (2 * (522 : ZMod 887) + 1 - (3 : ZMod 887))) = ((277178 % 887) : ZMod 887) := by
  norm_num

-- Test 4: decide on individual up-arm equality (k=886)
set_option maxRecDepth 1000000 in
set_option maxHeartbeats 0 in
example : ((886 * 887 : ℕ) : ZMod 887) = (0 : ZMod 887) := by
  decide

end KnapsackSymV
