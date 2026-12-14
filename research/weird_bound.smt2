; Optional arithmetic check for weird_numbers.md. Expected: eight unsat lines.
; Real relaxations of necessary conditions for a counterexample.
; The number-theoretic reduction and the exhaustiveness of the cases
; are justified in the text. This file only checks the inequalities.
(set-logic QF_NRA)
(declare-const M Real)
(declare-const x Real)
(declare-const q Real)
(declare-const J Real)
(define-fun p () Real (+ M x))
(define-fun E () Real (- (* M (+ p 1)) (* x q)))
(define-fun D () Real (+ x J))

; M = 2^(k+1)-1, k >= 1. x = p-M is a positive even integer.
(assert (and (>= M 3) (or (<= M 7) (>= M 15))))
(assert (and (>= x 2) (< x M) (> q p)))
; Suppose the proposed bound fails. J = floor(E/q).
(assert (>= (* 3 E) (* (+ M 1) (+ M 2))))
(assert (and (<= (* J q) E) (< E (* (+ J 1) q))))
(push)
(assert (= J 0))
(check-sat)
(pop)

; Now J >= 1. The failed residues increase or decrease by s each step,
; so J*s <= x-2 and x*s > M. In particular s >= 2.
(assert (>= J 1))
(declare-const s Real)
(assert (and (>= s 2) (<= (* J s) (- x 2)) (> (* x s) M)))
; t >= 3. Keep the integer gap between steps 3 and 4.
(push)
(assert (>= q (- (* 3 p) s)))
(assert (or (<= s 3) (>= s 4)))
(check-sat)
(pop)

; t = 2, so s is odd.
(push)
(assert (>= q (- (* 2 p) s)))
(assert (>= s 5))
(check-sat)
(pop)
; s = 3. If 3x < p then the starting residue for -3 is p-3x.
(push)
(assert (= s 3))
(assert (= q (- (* 2 p) 3)))
(assert (=> (< (* 3 x) p) (> (- p (* 3 x)) M)))
(check-sat)
(pop)
; For +3, no wrap. 2D-M is odd.
(push)
(assert (= s 3))
(assert (= q (+ (* 2 p) 3)))
(assert (=> (< (* 3 x) p) (< (* 3 D) p)))
(assert (or (<= (* 2 D) (- M 3)) (>= (* 2 D) (- M 1))))
(check-sat)
(pop)

; t = 1. q = p+s, s is even. D-M is an integer.
(assert (= q (+ p s)))
(push)
(assert (>= s 6))
(check-sat)
(pop)
(push)
(assert (= s 2))
(assert (< (* 2 D) p))
(assert (or (<= D (- M 2)) (>= D (- M 1))))
(check-sat)
(pop)
(push)
(assert (= s 4))
(assert (< (* 4 D) (* 2 p)))
(assert (or (<= D (- M 4)) (= D (- M 3)) (>= D (- M 2))))
(assert (or (<= x (- M 6)) (>= x (- M 5))))
(assert (or (<= x (- M 4)) (>= x (- M 3))))
(check-sat)
(pop)
