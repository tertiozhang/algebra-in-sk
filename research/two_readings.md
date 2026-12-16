# Two values determine an entire projection

[Interactive example](https://tertiozhang.github.io/algebra-in-sk/#numbers/two-readings) · [Program](two_readings.py) · [Lesson](../book/en/natural-numbers.md#two-readings)

Let N = 3·2ᵏ, k ≥ 0. Two finite sets of nonnegative integers A and B
produce each integer from 0 through N−1 exactly once as a+b, with no
other sums. F(x) returns the A contribution. Either box may be {0}.

**Two observations suffice for every k.** The inputs are fixed in advance.

```text
u = F(2ᵏ−1)          v = F(2ᵏ⁺¹−1)
Recover u v x  ⇒  F(x)              for 0 ≤ x < N
```

For k ≥ 3 no single input suffices, even with the extra promise 1 ∈ A.
In contrast, the last input alone can leave as many as ⌈k/2⌉ possibilities
under that promise. The decoder uses only u and v. Its output agrees with
the original rule on the specified interval. It does not recover source
syntax, behaviour off the interval, or the interval size.

## The 24-total example

| Factor list | A | B | F(23) | F(7) | F(15) | F(11) |
|---|---|---|---|---|---|---|
| 2,2,2,3 | 0,1,4,5 | 0,2,8,10,16,18 | 5 | 5 | 5 | 1 |
| 6,4 | 0,1,2,3,4,5 | 0,6,12,18 | 5 | 1 | 3 | 5 |

For the second row (1,3) has two odd entries. Keep the lowest binary
place and halve the answers, dropping remainders. The new pair is (0,1).
The parities differ. Dividing their sum by 3 gives quotient 0, remainder
1. Keep the ternary place and stop. The result is the remainder modulo 6.

## The structural input

We use the [interval classification proved earlier](sum_boxes.md#peel-a-forced-block).
Compare [Huxley, Lettington and Schmidt, Theorem 9](https://arxiv.org/pdf/1712.05195#page=19).
A valid split is obtained by an ordered factorization of N. Read the
digits from low to high and alternate their recipients between boxes.
The first recipient gets 1. The list is unique after merging adjacent
places with the same recipient. Replacing a factor ab by two successive
factors a and b for the same recipient changes nothing, since the low
digit has the form i + a·j for 0 ≤ i < a, 0 ≤ j < b.

Refine into k binary places and one ternary place. Within its recipient's
run put the ternary place last. This fixes a canonical order. If a binary
place immediately follows the ternary one it has the opposite recipient.
We will say a place is *kept* if its recipient is A. The digit language
comes from the factorization theorem for this family.

## Decoding

Use Digit(d,e,f) for the action on x = d·q+r that returns e·r+d·f(q),
where e = 1 keeps the low digit and e = 0 skips it. Write R(u,v) for
the reconstructed action.

```text
u+v = 0           R(u,v) = constant zero
same parity       R(u,v) = Digit(2, u mod 2, R(⌊u/2⌋,⌊v/2⌋))
opposite parity   R(u,v) = Digit(3, e, R(h,h))  where u+v = 3h+e
```

**A binary place first.** Both test inputs are odd when k ≥ 1. The two
outputs have the same parity, indicating who gets this place. Removing
the low place leaves exactly the same test inputs for k−1.

**A ternary place first.** The test inputs have residues 0 and 1 modulo
3 in some order, since 2 has alternating powers modulo 3. Their quotients
sum to 2ᵏ−1, so the two k-place binary strings are complements. When k ≥ 1
the input of residue 1 has even quotient and that of residue 0 has odd
quotient. Consequently the first output parity in this ordering tells
who gets the ternary place and the other tells who gets the next binary
place. These owners differ by our canonical convention.

The sum of the outputs is 3h+e. Here e indicates whether the ternary
place is kept. The number h is the sum of the weights of the retained
binary places in the quotient, since each such place supplies a 1 on
exactly one test. Equal inputs (h,h) to the decoder copy this mask a
place at a time. For k = 0 the test inputs are 0 and 1 and there are no
binary places. The same opposite-parity branch keeps the sole place if
needed.

**Stopping.** Two zero answers mean every place is skipped. Indeed a
leading binary place then contributes nothing and can be dropped, and
a leading ternary place would give different parities unless k = 0
and it is skipped. The recursive sum strictly decreases in either
nonzero branch. This proves correctness and termination on all promised
pairs. No claim about recognizing invalid pairs is required.

## Why no single input works

For N = 24 even the 1 ∈ A family contains every independent allocation
of all but the first place in the fixed order 2,2,2,3. An identifying input
must have nonzero digits in all the freely assignable places. Otherwise
flipping one recipient produces the same answer. Hence x modulo 8 is
6 or 7. Using 3,2,2,2 the quotient on division by 3 must be 7. Only
22 and 23 survive both requirements. The two rows of the example give
the same answers on both, respectively 4 and 5.

This obstruction persists for any multiple 24m. Extend each original
B by adding the independent high part 24·j with 0 ≤ j < m. The new
left projection at x is the old one at x modulo 24. Thus even a single
carefully chosen input cannot be universal for these intervals.

## How much the endpoint forgets

Assume 1 ∈ A and k ≥ 1. Let t be the number of binary places below the
ternary place, 0 ≤ t ≤ k. At x = N−1 every digit takes its maximum.
Given the answer m and t, the digits of m in this order determine every
recipient: a kept binary place has digit 1, a kept ternary place digit 2.

If m is even, only t = 0 is possible, since the first place is kept.
For m odd we need t ≥ 1. For each t < k the ternary place and the next
binary place have opposite recipients. Exactly the residues 2 and 3
are therefore possible for ⌊m/2ᵗ⌋ modulo 6. Halving either residue and
rounding down gives 1 modulo 3, ruling out t+1. This also excludes t+1
when it would be the top place k. At most ⌈k/2⌉ indices survive.

For k ≥ 2 take m = 2ᵏ⁻¹ + 1. The top position t = k works. Each positive
t = k−2, k−4, … gives a quotient that is an odd power of two, hence
2 modulo 6. All these indices work, proving sharpness. For k = 1 use
m = 1. In particular, when the first recipient is known, one reading
suffices at k = 1,2 and two are necessary and sufficient thereafter.

## Closed SK terms

Use [Div](number_division.py) for division passing quotient and remainder
to a continuation, [Eq](strong_divisibility.py) for equality selecting
one of two branches, and [P](number_steps.py) for the predecessor.
Inputs and outputs here are Church numerals. Application associates left.
Bracket abstraction expands the following definitions into S and K.

```text
B := S (K S) K                 Add := B S (B B)
Digit := [defx] Div x d ([qr] Add (B e r) (B d (f q)))
Step := [guv] ([t] t (K (
          Div u 2 ([ai] Div v 2 ([bj]
            Eq i j (Digit 2 i (g g a b))
                   (Div t 3 ([he] Digit 3 e (g g h h)))))))
          (K 0)) (Add u v)
Recover := Step Step
Query := [wph] h (p (P w)) (p (P (B 2 w)))
Ask := [np] Query (n 2) p
Learn := [np] Ask n p Recover
```

A numeral t iterating a constant action in Step selects the recursive
case for positive t and the zero function otherwise. In Ask, n 2 denotes
2ⁿ and B 2 w denotes twice w. The caller can supply an existing projection
as p. Learn returns another SK action. Under tree reduction the two
arguments may be recomputed. The bound counts distinct input values
observed, not reduction steps or physical calls.

## Evidence and scope

Run `python3 -B research/two_readings.py`. The proof and decoder were
designed by hand. Python enumerates all normalized factor lists for
1 ≤ k ≤ 7, builds direct sum tables and checks the arithmetic decoder
for both recipients at every input. It checks maximal endpoint ambiguity
and searches all single inputs through k = 3. As a separate check of
the address expressions, Ask receives the identity for 0 ≤ k ≤ 5.

The SK experiment composes Learn with [Project](sum_boxes.py) for every
rule, both recipients and every target for k = 0 through 3. No intermediate
answer is decoded by the host. Each observation is capped at 500,000
contractions. Exceeding the cap leaves the result unknown. The browser
checks all 20 normalized rules on 24 totals against explicit sums. The
finite experiments and general mathematical proof have different roles.
We make no claim of priority for the reconstruction results.
