(set-logic QF_BV)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () (_ BitVec 16))
(declare-fun k () (_ BitVec 16))
(assert
 (and (distinct d (_ bv0 16)) true))
(assert
 (bvult d (_ bv13 16)))
(assert
 (and (distinct k (_ bv0 16)) true))
(assert
 (bvult k (_ bv13 16)))
(assert
 (= (bvurem (bvmul d k) (_ bv13 16)) (_ bv0 16)))
(check-sat)

(check-sat)
