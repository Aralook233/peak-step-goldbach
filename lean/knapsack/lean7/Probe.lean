import SymVReverse
set_option autoImplicit false
namespace KnapsackSymV

set_option maxRecDepth 1000000 in
set_option maxHeartbeats 0 in
example : coversVmod 887 (3183 : ZMod 887) := by
  decide

end KnapsackSymV
