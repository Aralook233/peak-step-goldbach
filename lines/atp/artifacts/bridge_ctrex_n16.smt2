(set-logic QF_LIA)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun s0 () Int)
(declare-fun s1 () Int)
(declare-fun s2 () Int)
(declare-fun s3 () Int)
(declare-fun s4 () Int)
(declare-fun s5 () Int)
(declare-fun s6 () Int)
(declare-fun s7 () Int)
(declare-fun s8 () Int)
(declare-fun s9 () Int)
(declare-fun s10 () Int)
(declare-fun s11 () Int)
(declare-fun s12 () Int)
(declare-fun s13 () Int)
(declare-fun s14 () Int)
(declare-fun s15 () Int)
(assert
 (>= s0 0))
(assert
 (<= s0 1))
(assert
 (>= s1 0))
(assert
 (<= s1 1))
(assert
 (>= s2 0))
(assert
 (<= s2 1))
(assert
 (>= s3 0))
(assert
 (<= s3 1))
(assert
 (>= s4 0))
(assert
 (<= s4 1))
(assert
 (>= s5 0))
(assert
 (<= s5 1))
(assert
 (>= s6 0))
(assert
 (<= s6 1))
(assert
 (>= s7 0))
(assert
 (<= s7 1))
(assert
 (>= s8 0))
(assert
 (<= s8 1))
(assert
 (>= s9 0))
(assert
 (<= s9 1))
(assert
 (>= s10 0))
(assert
 (<= s10 1))
(assert
 (>= s11 0))
(assert
 (<= s11 1))
(assert
 (>= s12 0))
(assert
 (<= s12 1))
(assert
 (>= s13 0))
(assert
 (<= s13 1))
(assert
 (>= s14 0))
(assert
 (<= s14 1))
(assert
 (>= s15 0))
(assert
 (<= s15 1))
(assert
 (let ((?x133 (+ (ite (and (distinct s0 s1) true) 1 0) (ite (and (distinct s1 s2) true) 1 0) (ite (and (distinct s2 s3) true) 1 0) (ite (and (distinct s3 s4) true) 1 0) (ite (and (distinct s4 s5) true) 1 0) (ite (and (distinct s5 s6) true) 1 0) (ite (and (distinct s6 s7) true) 1 0) (ite (and (distinct s7 s8) true) 1 0) (ite (and (distinct s8 s9) true) 1 0) (ite (and (distinct s9 s10) true) 1 0) (ite (and (distinct s10 s11) true) 1 0) (ite (and (distinct s11 s12) true) 1 0) (ite (and (distinct s12 s13) true) 1 0) (ite (and (distinct s13 s14) true) 1 0) (ite (and (distinct s14 s15) true) 1 0) (ite (and (distinct s15 s0) true) 1 0))))
 (> (* 3 ?x133) 32)))
(assert
 (let ((?x22 (- 1 s0)))
 (let ((?x21 (ite false ?x22 s0)))
 (let (($x1304 (and (distinct s4 ?x21) true)))
 (let ((?x43 (ite true ?x22 s0)))
 (let (($x40 (and (distinct s3 ?x43) true)))
 (let (($x47 (and (distinct s2 ?x21) true)))
 (let (($x58 (and (distinct s1 ?x43) true)))
 (let (($x25 (and (distinct s0 ?x21) true)))
 (or $x25 $x58 $x47 $x40 $x1304))))))))))
(assert
 (let ((?x2092 (- 1 s1)))
 (let ((?x2024 (ite false ?x2092 s1)))
 (let (($x2030 (and (distinct s5 ?x2024) true)))
 (let ((?x2018 (ite true ?x2092 s1)))
 (let (($x2091 (and (distinct s4 ?x2018) true)))
 (let (($x2042 (and (distinct s3 ?x2024) true)))
 (let (($x2107 (and (distinct s2 ?x2018) true)))
 (let (($x2088 (and (distinct s1 ?x2024) true)))
 (or $x2088 $x2107 $x2042 $x2091 $x2030))))))))))
(assert
 (let ((?x2036 (- 1 s2)))
 (let ((?x2109 (ite false ?x2036 s2)))
 (let (($x196 (and (distinct s6 ?x2109) true)))
 (let ((?x1434 (ite true ?x2036 s2)))
 (let (($x1344 (and (distinct s5 ?x1434) true)))
 (let (($x1331 (and (distinct s4 ?x2109) true)))
 (let (($x2541 (and (distinct s3 ?x1434) true)))
 (let (($x1306 (and (distinct s2 ?x2109) true)))
 (or $x1306 $x2541 $x1331 $x1344 $x196))))))))))
(assert
 (let ((?x1425 (- 1 s3)))
 (let ((?x1430 (ite false ?x1425 s3)))
 (let (($x987 (and (distinct s7 ?x1430) true)))
 (let ((?x36 (ite true ?x1425 s3)))
 (let (($x581 (and (distinct s6 ?x36) true)))
 (let (($x962 (and (distinct s5 ?x1430) true)))
 (let (($x1334 (and (distinct s4 ?x36) true)))
 (let (($x1348 (and (distinct s3 ?x1430) true)))
 (or $x1348 $x1334 $x962 $x581 $x987))))))))))
(assert
 (let ((?x725 (- 1 s4)))
 (let ((?x262 (ite false ?x725 s4)))
 (let (($x507 (and (distinct s8 ?x262) true)))
 (let ((?x344 (ite true ?x725 s4)))
 (let (($x743 (and (distinct s7 ?x344) true)))
 (let (($x284 (and (distinct s6 ?x262) true)))
 (let (($x424 (and (distinct s5 ?x344) true)))
 (let (($x612 (and (distinct s4 ?x262) true)))
 (or $x612 $x424 $x284 $x743 $x507))))))))))
(assert
 (let ((?x716 (- 1 s5)))
 (let ((?x2633 (ite false ?x716 s5)))
 (let (($x950 (and (distinct s9 ?x2633) true)))
 (let ((?x729 (ite true ?x716 s5)))
 (let (($x961 (and (distinct s8 ?x729) true)))
 (let (($x847 (and (distinct s7 ?x2633) true)))
 (let (($x607 (and (distinct s6 ?x729) true)))
 (let (($x512 (and (distinct s5 ?x2633) true)))
 (or $x512 $x607 $x847 $x961 $x950))))))))))
(assert
 (let ((?x720 (- 1 s6)))
 (let ((?x616 (ite false ?x720 s6)))
 (let (($x1112 (and (distinct s10 ?x616) true)))
 (let ((?x960 (ite true ?x720 s6)))
 (let (($x953 (and (distinct s9 ?x960) true)))
 (let (($x946 (and (distinct s8 ?x616) true)))
 (let (($x1075 (and (distinct s7 ?x960) true)))
 (let (($x956 (and (distinct s6 ?x616) true)))
 (or $x956 $x1075 $x946 $x953 $x1112))))))))))
(assert
 (let ((?x711 (- 1 s7)))
 (let ((?x504 (ite false ?x711 s7)))
 (let (($x1134 (and (distinct s11 ?x504) true)))
 (let ((?x728 (ite true ?x711 s7)))
 (let (($x714 (and (distinct s10 ?x728) true)))
 (let (($x849 (and (distinct s9 ?x504) true)))
 (let (($x735 (and (distinct s8 ?x728) true)))
 (let (($x599 (and (distinct s7 ?x504) true)))
 (or $x599 $x735 $x849 $x714 $x1134))))))))))
(assert
 (let ((?x2695 (- 1 s8)))
 (let ((?x1123 (ite false ?x2695 s8)))
 (let (($x1124 (and (distinct s12 ?x1123) true)))
 (let ((?x1093 (ite true ?x2695 s8)))
 (let (($x955 (and (distinct s11 ?x1093) true)))
 (let (($x2844 (and (distinct s10 ?x1123) true)))
 (let (($x945 (and (distinct s9 ?x1093) true)))
 (let (($x675 (and (distinct s8 ?x1123) true)))
 (or $x675 $x945 $x2844 $x955 $x1124))))))))))
(assert
 (let ((?x1009 (- 1 s9)))
 (let ((?x861 (ite false ?x1009 s9)))
 (let (($x734 (and (distinct s13 ?x861) true)))
 (let ((?x1147 (ite true ?x1009 s9)))
 (let (($x1002 (and (distinct s12 ?x1147) true)))
 (let (($x1000 (and (distinct s11 ?x861) true)))
 (let (($x125 (and (distinct s10 ?x1147) true)))
 (let (($x862 (and (distinct s9 ?x861) true)))
 (or $x862 $x125 $x1000 $x1002 $x734))))))))))
(assert
 (let ((?x2659 (- 1 s10)))
 (let ((?x425 (ite false ?x2659 s10)))
 (let (($x742 (and (distinct s14 ?x425) true)))
 (let ((?x885 (ite true ?x2659 s10)))
 (let (($x624 (and (distinct s13 ?x885) true)))
 (let (($x427 (and (distinct s12 ?x425) true)))
 (let (($x426 (and (distinct s11 ?x885) true)))
 (let (($x349 (and (distinct s10 ?x425) true)))
 (or $x349 $x426 $x427 $x624 $x742))))))))))
(assert
 (let ((?x241 (- 1 s11)))
 (let ((?x317 (ite false ?x241 s11)))
 (let (($x746 (and (distinct s15 ?x317) true)))
 (let ((?x757 (ite true ?x241 s11)))
 (let (($x1011 (and (distinct s14 ?x757) true)))
 (let (($x1101 (and (distinct s13 ?x317) true)))
 (let (($x1125 (and (distinct s12 ?x757) true)))
 (let (($x633 (and (distinct s11 ?x317) true)))
 (or $x633 $x1125 $x1101 $x1011 $x746))))))))))
(assert
 (let ((?x998 (- 1 s12)))
 (let ((?x999 (ite false ?x998 s12)))
 (let (($x838 (and (distinct s0 ?x999) true)))
 (let ((?x509 (ite true ?x998 s12)))
 (let (($x836 (and (distinct s15 ?x509) true)))
 (let (($x1016 (and (distinct s14 ?x999) true)))
 (let (($x346 (and (distinct s13 ?x509) true)))
 (let (($x845 (and (distinct s12 ?x999) true)))
 (or $x845 $x346 $x1016 $x836 $x838))))))))))
(assert
 (let ((?x835 (- 1 s13)))
 (let ((?x959 (ite false ?x835 s13)))
 (let (($x957 (and (distinct s1 ?x959) true)))
 (let ((?x592 (ite true ?x835 s13)))
 (let (($x594 (and (distinct s0 ?x592) true)))
 (let (($x128 (and (distinct s15 ?x959) true)))
 (let (($x1192 (and (distinct s14 ?x592) true)))
 (let (($x843 (and (distinct s13 ?x959) true)))
 (or $x843 $x1192 $x128 $x594 $x957))))))))))
(assert
 (let ((?x954 (- 1 s14)))
 (let ((?x1102 (ite false ?x954 s14)))
 (let (($x2724 (and (distinct s2 ?x1102) true)))
 (let ((?x703 (ite true ?x954 s14)))
 (let (($x2730 (and (distinct s1 ?x703) true)))
 (let (($x698 (and (distinct s0 ?x1102) true)))
 (let (($x834 (and (distinct s15 ?x703) true)))
 (let (($x608 (and (distinct s14 ?x1102) true)))
 (or $x608 $x834 $x698 $x2730 $x2724))))))))))
(assert
 (let ((?x31 (- 1 s15)))
(let ((?x27 (ite false ?x31 s15)))
(let (($x39 (and (distinct s3 ?x27) true)))
(let ((?x63 (ite true ?x31 s15)))
(let (($x23 (and (distinct s2 ?x63) true)))
(let (($x32 (and (distinct s1 ?x27) true)))
(let (($x65 (and (distinct s0 ?x63) true)))
(let (($x17 (and (distinct s15 ?x27) true)))
(or $x17 $x65 $x32 $x23 $x39))))))))))
(check-sat)

(check-sat)
