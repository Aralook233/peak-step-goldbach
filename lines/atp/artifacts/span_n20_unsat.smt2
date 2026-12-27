(set-logic QF_LIA)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun g0 () Int)
(declare-fun g1 () Int)
(declare-fun g2 () Int)
(declare-fun g3 () Int)
(declare-fun g4 () Int)
(declare-fun g5 () Int)
(declare-fun g6 () Int)
(declare-fun g7 () Int)
(declare-fun g8 () Int)
(declare-fun g9 () Int)
(declare-fun g10 () Int)
(declare-fun g11 () Int)
(declare-fun g12 () Int)
(declare-fun g13 () Int)
(declare-fun g14 () Int)
(declare-fun g15 () Int)
(declare-fun g16 () Int)
(declare-fun g17 () Int)
(declare-fun g18 () Int)
(assert
 (>= g0 2))
(assert
 (= (mod g0 2) 0))
(assert
 (<= g0 80))
(assert
 (>= g1 2))
(assert
 (= (mod g1 2) 0))
(assert
 (<= g1 80))
(assert
 (>= g2 2))
(assert
 (= (mod g2 2) 0))
(assert
 (<= g2 80))
(assert
 (>= g3 2))
(assert
 (= (mod g3 2) 0))
(assert
 (<= g3 80))
(assert
 (>= g4 2))
(assert
 (= (mod g4 2) 0))
(assert
 (<= g4 80))
(assert
 (>= g5 2))
(assert
 (= (mod g5 2) 0))
(assert
 (<= g5 80))
(assert
 (>= g6 2))
(assert
 (= (mod g6 2) 0))
(assert
 (<= g6 80))
(assert
 (>= g7 2))
(assert
 (= (mod g7 2) 0))
(assert
 (<= g7 80))
(assert
 (>= g8 2))
(assert
 (= (mod g8 2) 0))
(assert
 (<= g8 80))
(assert
 (>= g9 2))
(assert
 (= (mod g9 2) 0))
(assert
 (<= g9 80))
(assert
 (>= g10 2))
(assert
 (= (mod g10 2) 0))
(assert
 (<= g10 80))
(assert
 (>= g11 2))
(assert
 (= (mod g11 2) 0))
(assert
 (<= g11 80))
(assert
 (>= g12 2))
(assert
 (= (mod g12 2) 0))
(assert
 (<= g12 80))
(assert
 (>= g13 2))
(assert
 (= (mod g13 2) 0))
(assert
 (<= g13 80))
(assert
 (>= g14 2))
(assert
 (= (mod g14 2) 0))
(assert
 (<= g14 80))
(assert
 (>= g15 2))
(assert
 (= (mod g15 2) 0))
(assert
 (<= g15 80))
(assert
 (>= g16 2))
(assert
 (= (mod g16 2) 0))
(assert
 (<= g16 80))
(assert
 (>= g17 2))
(assert
 (= (mod g17 2) 0))
(assert
 (<= g17 80))
(assert
 (>= g18 2))
(assert
 (= (mod g18 2) 0))
(assert
 (<= g18 80))
(assert
 (= g0 g18))
(assert
 (= g1 g17))
(assert
 (= g2 g16))
(assert
 (= g3 g15))
(assert
 (= g4 g14))
(assert
 (= g5 g13))
(assert
 (= g6 g12))
(assert
 (= g7 g11))
(assert
 (= g8 g10))
(assert
 (let ((?x1320 (+ (ite (and (> g1 g0) (> g1 g2)) 1 0) (ite (and (> g2 g1) (> g2 g3)) 1 0) (ite (and (> g3 g2) (> g3 g4)) 1 0) (ite (and (> g4 g3) (> g4 g5)) 1 0) (ite (and (> g5 g4) (> g5 g6)) 1 0) (ite (and (> g6 g5) (> g6 g7)) 1 0) (ite (and (> g7 g6) (> g7 g8)) 1 0) (ite (and (> g8 g7) (> g8 g9)) 1 0) (ite (and (> g9 g8) (> g9 g10)) 1 0) (ite (and (> g10 g9) (> g10 g11)) 1 0) (ite (and (> g11 g10) (> g11 g12)) 1 0) (ite (and (> g12 g11) (> g12 g13)) 1 0) (ite (and (> g13 g12) (> g13 g14)) 1 0) (ite (and (> g14 g13) (> g14 g15)) 1 0) (ite (and (> g15 g14) (> g15 g16)) 1 0) (ite (and (> g16 g15) (> g16 g17)) 1 0) (ite (and (> g17 g16) (> g17 g18)) 1 0))))
 (> (* 5 ?x1320) 40)))
(assert
 (let ((?x745 (+ g0 g1 g2 g3 g4 g5 g6 g7 g8 g9 g10 g11 g12 g13 g14 g15 g16 g17 g18)))
(<= ?x745 55)))
(check-sat)

(check-sat)
