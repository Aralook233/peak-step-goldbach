import SymVReverse
set_option autoImplicit false
namespace KnapsackSymV

set_option maxRecDepth 1000000 in
set_option maxHeartbeats 0 in
theorem calib_19 : coversVmod 19 (1 : ZMod 19) := by decide

set_option maxRecDepth 1000000 in
set_option maxHeartbeats 0 in
theorem calib_31 : coversVmod 31 (1 : ZMod 31) := by decide

set_option maxRecDepth 1000000 in
set_option maxHeartbeats 0 in
theorem calib_47 : coversVmod 47 (8 : ZMod 47) := by decide

set_option maxRecDepth 1000000 in
set_option maxHeartbeats 0 in
theorem calib_59 : coversVmod 59 (9 : ZMod 59) := by decide

set_option maxRecDepth 1000000 in
set_option maxHeartbeats 0 in
theorem calib_71 : coversVmod 71 (57 : ZMod 71) := by decide

end KnapsackSymV
