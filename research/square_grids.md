# Compile the congruence into the coordinates

[Compare paths](https://tertiozhang.github.io/algebra-in-sk/#numbers/grids) · [Lesson](../book/en/natural-numbers.md#can-we-keep-impossible-pairs-out-of-the-search) · [Source](square_grids.py) · [中文推导](../研究日志.md#L3900)

The [short square checks](square_windows.md) leave many targets unresolved. Here we keep the complete [monotone SK search](diophantine_squares.md). We change which pairs a position represents before performing any probes. The target is a natural number n. Among solutions x²+y² = n with 0 ≤ x ≤ y, XY minimizes x and Gap minimizes y−x. Equality means equality of both decoded natural numbers, or a common miss.

**Results.** One exact grid per remainder works precisely for moduli 1, 2 and 4 in the smaller-number and gap coordinates. The mod-four program returns the same first answer as each original search. For every positive target it makes strictly fewer score probes, including on misses. Its SK contraction count can go either way.

## What a grid must represent

Let d = y−x and Q(x,d) = x²+(x+d)². For each target remainder r modulo m, require the set Q(x,d) ≡ r to be empty or exactly one Cartesian product of two progressions

```text
x = a u + b,    d = c v + e,    u,v ≥ 0,
a,c > 0,        0 ≤ b < a,      0 ≤ e < c.
```

This represents **every candidate passing the congruence**, including those whose actual norm differs from n. It permits neither an extra grid nor a residual filter. Swapping u,v lets the same set serve both search orders.

For the original coordinates (x,y) no m > 1 works even if we intersect a product with x ≤ y. The pairs (0,1) and (1,m) have norm 1 modulo m. A product containing both would contain (0,m), of norm 0 modulo m.

For (x,d) use the same two pairs. Their new coordinates are (0,1) and (1,m−1). A product must contain (1,1), representing the pair (1,2) of norm 5. Therefore m divides 5−1 = 4. This argument even allows arbitrary sets on each axis. Conversely the following grids follow from the fact that a square is 0 or 1 modulo four.

| n mod 4 | x | d | represented pair |
|---:|---|---|---|
| 0 | 2u | 2v | (2u, 2u+2v) |
| 1 | u | 2v+1 | (u, u+2v+1) |
| 2 | 2u+1 | 2v | (2u+1, 2u+2v+1) |
| 3 | — | — | empty |

Modulo two only the parity of d is fixed. Modulo one every pair works. This proves the classification. It also covers an affine map from the full natural quadrant onto a nonempty residue set in (x,d). Both column vectors must be nonnegative. The set contains rays going to infinity in each coordinate while the other stays fixed, by adding multiples of m. Hence one column must point along each axis. The least offsets must be smaller than the respective strides by periodicity and exact coverage.

The code infers grids by projecting the finite residue relation onto each axis. A missing corner is detected when the product of projection sizes exceeds the relation size. A progression containing one projection has stride dividing m and all its differences, since the set repeats every m. Their gcd gives the smallest candidate coset by inclusion. Count its entries to test equality. This avoids searching over pairs of arbitrary subsets or decoder trees. The finite audit through m = 128 is separate from the proof.

## One operator chooses another

Use `N` for successor, `A` for addition, `B 2` for doubling, and the [existing search and readout](diophantine_squares.md#what-runs-in-sk). The following is the XY version. For Gap interchange u and v in the bodies of D0, D1 and D2.

```text
Twice := B 2
D0 := [uvh] h (Twice u) (A (Twice u) (Twice v))
D1 := [uvh] h u (N (A u (Twice v)))
D2 := [uvh] h (N (Twice u)) (N (A (Twice u) (Twice v)))
Miss := K I
Skip := K (K Miss)
Send a := S I (K a)
R := K (K (K I))
Route := [n] n (Send R) R (K (K (K Skip))) (K (K (Send D2))) (K (Send D1)) (Send D0)
Plan := [jn] Route n j n
```

The four successive states are R, K (K I), K I and I. Indeed `Send R t` reduces to `t R`. Each K drops one argument, and I restores R. The four trailing options are padded with exactly enough Ks to ignore the remaining options. At remainders 0, 1 and 2 the selected `Send Dr` passes Dr to j. At remainder 3, `Skip j n` reduces to Miss even with j completely unspecified. The plan has 317 SK leaves for XY and 299 for Gap, excluding the shared search term. The SK selector itself reads n. No host-language case choice supplies the decoder to the SK search.

To see erasure directly, replace the solver by an open hole or by the self-application `(S I I)(S I I)`, which can reduce back to itself. Run this from `research/`.

```python
from square_grids import PLANS, SEARCH, READ, MISS, app, numeral, I, observe
from natural_numbers import S
from number_division import replay
self_apply = app(S, I, I)
loop = self_apply, self_apply
for plan in PLANS:
    for j in (SEARCH, "hole", loop):
        t = app(plan, j, numeral(7))
        assert replay(t, MISS) == 93
        assert observe(app(t, READ, "m")) == (None, 96)
```

All six calls use 93 contractions to reach Miss and 96 including readout. This uses normal order. A strategy that evaluates the cyclic argument first could continue forever.

## Why no first answer is lost

In each nonempty grid every solution occurs exactly once. The score grows strictly and without bound on each axis. The unchanged search increases v at u = 0 until it reaches or passes n. After an overshoot it steps down once, then increases u on a low score and decreases v on a high one. These decisions eliminate only positions whose scores cannot equal n. A high score at v = 0 is a conclusive miss. The origin scores 0, 1 or 2 according to the chosen grid, never above its target. Minimizing u therefore minimizes x or d as requested.

## Why the probe count strictly decreases

Count one probe per evaluation of the score in the Grow or Scan phase, including a repeated pair. Let r be the first v with score at (0,v) at least n. Add a prime to denote the grid version. The count is

```text
r+1                  on a hit during growth
2r+1+u−v             on a later hit at (u,v)
2r+1+l               on a miss, with l the first u of score above n at v=0.
```

After overshooting, the scan starts at (0,r−1). Counting the horizontal and vertical moves gives these formulas. For n ≡ 3 the new count is zero. In the remaining cases the new score at the same position never decreases. Thus r′ ≤ r and on a miss l′ ≤ l.

For XY write r = ⌈√n⌉. For even n put ε = 0 or 1 according as the remainder is 0 or 2. Then r′ ≤ ⌈r/2⌉, and for odd n, r′ = ⌊r/2⌋. For Gap write r = ⌈√(n/2)⌉. For even n again r′ ≤ ⌈r/2⌉. For odd n the grid probes the pairs (v,v+1) during growth.

* **Miss.** All targets below 3 have solutions. Apart from odd Gap we have r ≥ 2 and r′ < r. For odd Gap, the score on v = 0 changes from u² to (2u+1)², giving l′ < l.
* **Growth hit.** An original growth hit also wins during the new growth, since x = 0 or d = 0 stays on the first column. For positive n the relevant even coordinate is halved or the odd coordinate is reduced by one and halved, so r′ < r. A new growth hit after an original overshoot is already cheaper because the original needs at least one scan probe.
* **Both overshoot and hit.** Denote the common sorted answer by (x,y), with d = y−x. Substituting the two positions into the count gives the following savings.

| Order | n | Old probes minus new probes |
|---|---|---|
| XY | even | 2(r−r′) − (y−ε)/2 |
| XY | odd | 2(r−r′) − (x+y+1)/2 |
| Gap | even | 2(r−r′) + (d−x−ε)/2 |
| Gap | odd | 2(r−r′) + (d+1)/2 |

For even XY, r ≥ 2, y ≤ r−1 and 2(r−r′) ≥ r−1. For odd XY, x ≤ y ≤ r−1 and 2(r−r′) ≥ r. For even Gap, d ≥ 2, x ≤ r−1 and 2(r−r′) ≥ r−1. The last row is positive immediately. At zero both searches test the origin once.

## Checks, including a counterexample to step savings

Run `python3 -B research/square_grids.py` and `node research/check_symbols.js`. The two Python reducers check each normal-order SK computation including readout, with a budget of 250,000 contractions. Exhaustion is unknown. An independent integer simulation reconstructs probes. The browser repeats both SK computations in both orders for seven targets and checks their paths separately.

| Order, n = 0 through 65 | Original probes | Grid probes | Original SK steps | Grid SK steps | Fewer SK steps |
|---|---:|---:|---:|---:|---:|
| XY | 949 | 359 | 1,649,997 | 783,863 | 52/66 |
| Gap | 858 | 356 | 2,255,628 | 839,088 | 64/66 |

At n = 13 the XY answer is (2,3) either way. The count falls from eight probes to seven while the cost rises from 5,288 to 7,829 SK steps. At n = 50 the same change takes eleven probes down to four and 14,706 steps down to 5,809. No universal contraction speedup follows. The integer comparison with an independent lattice enumeration covers every n from 0 through 10,000. These are step counts, not timings.

The original XY search also permits x > y. To isolate the effect of the residue restriction, use the sorted grid (u,u+v) as another baseline. Run this from `research/`.

```python
from square_grids import decode, run, solve
tri = decode((1, 0, 1, 0), False)
plain = filtered = wins = 0
for n in range(66):
    a, c = solve(n, tri)
    b, k = run(n, 0)
    assert a == b
    plain += c
    filtered += k
    wins += k < c
print(plain, filtered, wins)
```

This gives 2,304,506 versus 783,863 steps with 64 strict improvements. The same equation and requested order can have quite different costs even before applying a congruence.

The representation, proof and compiler template were designed by hand. The program derives strides and offsets, and the closed SK wrapper selects a decoder or a miss. The classification concerns one exact grid per remainder. More general sieves and unions of grids are outside it. For earlier uses of congruence conditions in Diophantine search see [Elsenhans and Jahnel, sections 2 and 3](https://math.nyu.edu/~tschinke/WS04/pdf/jahnel.pdf). We make no historical priority claim.
