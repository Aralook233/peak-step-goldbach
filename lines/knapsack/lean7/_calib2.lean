import SymVReverse
set_option autoImplicit false
namespace KnapsackSymV

set_option maxRecDepth 1000000 in
set_option maxHeartbeats 0 in
theorem calib_191 : coversVmod 191 (39 : ZMod 191) := by decide

set_option maxRecDepth 1000000 in
set_option maxHeartbeats 0 in
theorem calib_211 : coversVmod 211 (93 : ZMod 211) := by decide

set_option maxRecDepth 1000000 in
set_option maxHeartbeats 0 in
theorem calib_887 : coversVmod 887 (522 : ZMod 887) := by decide

end KnapsackSymV
