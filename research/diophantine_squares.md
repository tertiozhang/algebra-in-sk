# Which solution does an SK program find first?

[Try the equation](https://tertiozhang.github.io/algebra-in-sk/#numbers/squares) · [Lesson](../book/en/natural-numbers.md#which-solution-comes-first) · [Source](diophantine_squares.py) · [中文推导](../研究日志.md#L3235)

For a natural number n, ask for one integer solution of x² + y² = n, or a proof that none exists. Taking absolute values and sorting preserves this equation. We count solutions up to sign and exchange, using 0 ≤ x ≤ y. A negative target is impossible by nonnegativity and lies outside the program's input type.

**Claim.** One fixed search program, given two different coordinate maps, finds opposite ends of the sorted solution list. A change in the implementation of addition alone preserves the selected pair, but can change the reduction cost.

## What runs in SK?

A numeral k acts on f and a by applying f to a exactly k times. We observe numerals by this action. Juxtaposition associates to the left. Brackets compile variables away before reduction. To eliminate z from a body, replace z itself by I, a body M free of z by K M, and M z by M when z is absent from M. Otherwise translate L R to S ([z]L) ([z]R). Eliminate the rightmost binder first. The alternate addition uses the [three-rule compiler](book_replay.py) that omits the M z shortcut.

```text
I = S K K       B = S (K S) K       0 = K I       1 = I
N = S B         A = B S (B B)       A′ = [mnfx] m f (n f x)
F = [xy] A (B x x) (B y y)
XY  = [uvh] h u v
Gap = [uvh] h v (A u v)
Alt = [uvh] h v (A′ u v)
Hit = [xyab] a x y                  Miss = [ab] b
```

The argument h lets the same decoder hand its two numbers to F for testing or to Hit for reporting. Write Q(u,v) for `d u v F`. The following is a compact definition of the program. `C m n l e g` picks l, e or g according as m is below, equal to or above n. Each name expands into SK using [predecessor](number_steps.py) and [three-way comparison](number_choice.py).

```text
T = S (K (S I)) K       D = K 0       H = S (K T) (T N)
P = [n] n H D I         V = S (S S) (K (S K))
C m n l e g ≔ m T (S V (K (K (K l)))) (n T D) (K e) g

Scan = [rdnuv] C (d u v F) n
                 (r r d n (N u) v)
                 (d u v Hit)
                 (C v 0 Miss Miss (r r d n u (P v)))
Grow = [rdnv] C (d 0 v F) n
                (r r d n (N v))
                (d 0 v Hit)
                (Scan Scan d n 0 (P v))
Search = [dn] Grow Grow d n 0
```

C is an inline expansion. Self-application supplies the next iteration. Normal order lets each comparison discard the unchosen branches. Search contains 2,570 S/K leaves. XY, Gap and Alt contain 19, 31 and 86 respectively. We designed the coordinates and the search rule by hand. **The SK term chooses the candidates**, including the point where the growing phase stops.

## Why a miss is conclusive

For XY the score is u² + v². For both gap decoders it is v² + (u+v)². Both scores strictly increase along each nonnegative axis and satisfy Q(u,v) ≥ max(u²,v²). XY visits the full quadrant. Gap covers every sorted pair exactly once, with inverse (u,v) = (y−x,x).

Grow starts at (0,0) and raises v until Q(0,v) ≥ n. Equality already gives the least possible u. On overshoot v is positive, and every row at or above v is too large. Scan starts one row lower.

At (u,v), every remaining solution has first coordinate at least u and second coordinate between 0 and v. A low score eliminates the entire remaining column u. A high score eliminates the entire remaining row v. If v is already zero, the remaining set is empty and Miss follows. Equality gives the least u because all earlier columns have been ruled out. This also explains why a low score at v = 0 must still advance u.

Growth reaches its bound by v = ⌈√n⌉. During the scan v only decreases and u never needs to exceed ⌊√n⌋ + 1. This gives O(1 + √n) score probes, measured in the **value** of n. A probe may require many SK reductions. The proof uses the iteration laws of the arithmetic terms, independently of the finite audit.

## Why the first solutions differ

XY minimizes x, so a returned pair with x > y is impossible by exchange. Gap minimizes y−x. At fixed n, increasing x strictly decreases y among distinct sorted solutions. Thus y−x strictly decreases too. Whenever there are at least two sorted pairs, the two searches necessarily select different ones. Both gap decoders visit the same mathematical coordinates in the same order. The Church numeral representation stays fixed throughout.

| n | XY · pair / steps | Gap · pair / steps | Alt · pair / steps |
|---:|---:|---:|---:|
| 7 | none / 5,457 | none / 5,279 | none / 6,280 |
| 13 | (2,3) / 5,288 | (2,3) / 4,528 | (2,3) / 5,376 |
| 25 | (0,5) / 3,233 | (3,4) / 7,279 | (3,4) / 8,534 |
| 50 | (1,7) / 14,706 | (5,5) / 5,477 | (5,5) / 6,670 |
| 65 | (1,8) / 18,958 | (4,7) / 31,346 | (4,7) / 35,089 |

Run `python3 -B research/diophantine_squares.py` from the repository root. Two normal-order tree reducers without sharing check the final forms and step counts for `Search d n Read m`, where `Read x y` supplies `p (x f a) (y g b)`. These free markers only expose the output. The count includes that readout. A guard of 250,000 steps yields **unknown** on exhaustion. The test also deliberately exhausts a ten-step guard.

Across n = 0 through 65, all 198 runs agreed with an independent arithmetic enumeration of the required extremum or absence of solutions. There were 35 unsolvable targets. Only 25, 50 and 65 had distinct first answers. XY used fewer reductions than Gap on 52 targets, Gap on 14. The [browser reducer](../docs/symbols.js) computes the answers for eight selectable targets. Its [tests](check_symbols.js) compare all 24 observations against the Python audit.

## Beyond this equation

For any integer polynomial equation one can replace each integer variable by a difference of naturals, expand, and move negative terms to the other side. Both sides can then be computed using natural addition and multiplication. Testing all tuples in order of increasing total eventually reaches any witness. For the general problem an unsuccessful search can continue forever. The [negative solution of Hilbert’s tenth problem](https://www.mathnet.ru/eng/im1910) rules out a uniform algorithm that always decides existence for arbitrary integer polynomials. Here the monotone bounds justify termination for this particular family.
