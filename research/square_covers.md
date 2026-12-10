# How many grids does a remainder need?

[Source](square_covers.py) · [First lesson](../book/en/natural-numbers.md#when-is-it-safe-to-stop) · [中文推导](../研究日志.md#L3979) · [One-grid case](square_grids.md)

For a natural number n, seek x²+y²=n with 0 ≤ x ≤ y. Fix m ≥ 1 and a remainder r. We must represent **every** pair passing the congruence, without any further congruence filter. A grid is a product of full arithmetic progressions with positive strides and least nonnegative offsets. In direct coordinates (x,y) we also impose x ≤ y. Every pair of residues still occurs in that triangle, by adding multiples of m to y. In gap coordinates the axes are x and d=y−x.

Here are the minimum numbers of grids modulo nine. The last line selects the cheaper representation separately for each remainder.

| r | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Direct | 1 | 4 | 12 | 0 | 4 | 12 | 0 | 4 | 12 | 49 |
| Gap | 1 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 49 |
| Choose per remainder | 1 | 4 | 8 | 0 | 4 | 8 | 0 | 4 | 8 | 37 |

This counts grids in a table. Program size, number of searches launched and SK reduction cost are separate questions.

## A unique minimum cover, even when overlaps are allowed

Write Q(x,d)=x²+(x+d)². Moving either coordinate by z changes Q by Lz+Cz²/2. The two (L,C) pairs are (4x+2d,4) and (2x+2d,2). A stride a preserves the residue along that entire line through the point precisely when

```text
m divides C a²          and          m divides L a + C a²/2.
```

These are the second and first differences. The change after j steps is j times the first difference plus j(j−1)/2 times the second, also for negative j. Let h be the least positive integer with m dividing C h². In the factorization of m/gcd(m,C), halve the exponents rounding up to get h. All possible strides are multiples of h. For a=kh the second difference at h vanishes modulo m, so the change is k times the change at h. The allowed strides are precisely the multiples of

```text
stride(m,C,L) = h m / gcd(m, L h + C h²/2).
```

In particular the least stride divides m, since m itself always works.

Let a,c be these least strides. Can the two moves interfere? Their mixed difference is 2ac. Since m divides both 4a² and 2c², the rational number 2ac/m has twice its square integral. In lowest terms its denominator squared divides two, hence its denominator is one. The mixed difference vanishes. **This step is specific to this form.** For the product xd modulo two, both axes at the origin allow unit steps but the point (1,1) fails.

The product through a point with the two least strides is therefore valid. Every valid grid through that point is contained in this product. Two such largest products meeting at any point must coincide, by applying containment at the meeting point and then at the original points. Thus they partition the row. Every cover has to supply at least one grid inside each part, and one suffices only by taking the whole part. This proves uniqueness and minimality. For direct coordinates the same proof uses (2x,2), (2y,2) and zero mixed difference. Intersecting with the triangle cannot hide a bad residue pair, since adding a common multiple of the y stride and m to y restores the order.

## Lifting only the requested remainder

Start at modulus one. To pass from m to pm for a prime p, keep only parents matching the target modulo m. In parent indices, each first and second difference and the mixed difference is a multiple of m. For odd p, moving p places on either axis preserves the new residue because p divides both p and p(p−1)/2. At p=2, moving two places works if the second difference is divisible by 2m. Otherwise take four. At most one axis needs four, since 4a² and 2c² have different powers of two dividing them. Sample the resulting period rectangle, expand passing points to their largest new grids and remove duplicates. Each new grid lies in one parent. The sampled rectangle meets every child because its period subgrids are valid and thus contained in the largest products.

A two-by-two split would lose (x,d)=(3,1) on the way from 4 to 8. The parent for remainder one has x unrestricted and d odd. Its point (1,1) gives 5 modulo 8, while (3,1) gives 1. An extra x bit matters. Each surviving parent costs at most eight samples at two, or p² at an odd prime. For m=2⁴⁰ and r=0 the program samples 160 positions in total and returns just x=2²⁰u, d=2²⁰v. Remainder 3 dies after eight samples. These are counts of modular evaluations, excluding factorization and grid construction. Large prime factors and many surviving parents can still be expensive.

## When do the two coordinate systems tie?

**Theorem.** For every odd m the two totals over all remainders agree. The minimum counts agree **for every individual remainder** exactly when m is odd and 2 is a square modulo every prime p with p² dividing m. In particular the best table that may switch between the two representations strictly improves on both fixed tables for any odd m failing this test.

A grid of strides a,c contains m²/(ac) residue points. Give each point weight ac/m² to count its grid once. In gap coordinates put s=2x+d and t=x+d. This is a bijection modulo m, with inverse x=s−t, d=2t−s. The total number of grids is therefore

```text
(sum over s of stride(m,4,2s)) (sum over t of stride(m,2,2t)) / m².
```

In direct coordinates use the second sum twice. This reduces the count from a square array to two linear sums. For odd m, factoring out the invertible 2 in the first direction makes its stride equal to the direct stride at s/2. As s varies these run through the same list. Thus the totals agree.

For the row claim, coprime moduli combine by the Chinese remainder theorem. A stride is legal precisely when legal at each factor, so the least strides multiply. Point weights factor, and each row count is the product of its local counts.

Take an odd prime power q=pᵏ. Put W(z)=q/gcd(z,p^⌊k/2⌋). By the stride formula, up to the common denominator q², weights are W(x)W(y) and W(x+y)W(y), respectively. For k=1 they coincide. In general

```text
M = max(W(x), W(y)) = max(W(x+y), W(y))
gap weight numerator − direct weight numerator = M (W(x+y) − W(x)).
```

Indeed the common power of p dividing both entries is invariant under this change. If W(y) is below M then both other weights equal M.

If 2 has a square root u modulo p, lift it to q. At level pʲ add a multiple of pʲ to u to cancel the next digit of u²−2, possible since 2u is a unit. The bijection (x,y) ↦ ((x+y)/u,(x−y)/u) preserves the norm, M and every row. Its first entry has weight W(x+y). Summing the difference on a row gives zero. Conversely if 2 has no square root and k ≥ 2, then on row 1, x+y cannot vanish modulo p, since that would give 2x²=1 modulo p. Hence W(x+y)=q and the difference is nonnegative everywhere, strictly positive at (0,1). Thus row 1 already distinguishes the representations for every odd modulus failing the test.

For 2ᵏ choose r=0 if k=2j+1 and r=4^(j−1) if k=2j with j ≥ 1. Divisibility of the norm by four forces both entries even. Repeating this forces both entries divisible by 2ʲ in the odd case or 2^(j−1) in the even case. After division, the entries must have equal parity in the odd case and opposite parity in the even case. Each requires exactly two direct products, as combining their parities would include a forbidden corner. A single gap product suffices, fixing just the parity of the scaled gap. For the odd part of m choose any nonempty row with direct count at least its gap count, which exists by equality of totals. Combining these local rows proves failure for every even m.

## Mixing coordinates inside a single remainder

Modulo 49 the two counts agree on every row. On row 1 each is 32, yet **20 grids suffice and are necessary** when we can mix them. Among the 56 residue points, the largest sets from either representation together leave six disjoint groups of seven and fourteen singletons after removing duplicates and proper subsets. They cover the row. Every legal grid lies inside one of them. This is a lower bound as well as a construction.

Here is a general rule for every modulus. Work in the common residue plane (x,y). Every point has a largest direct grid and a largest gap grid. It suffices to consider those grids since enlarging within a row never introduces a forbidden point. Draw one vertex per grid, keeping the two sides distinct. Join opposite vertices when their grids meet. Selecting grids to cover the row means touching every edge.

**Each connected component is complete bipartite.** To see this, first work modulo a prime power. At a point, let a,c be its direct strides, and b,c the gap strides. The second stride is the same because changing d alone changes y alone. We have

```text
lcm(a,c) = lcm(b,c) = lcm(a,b).
```

Along a diagonal move adding the same step to x and y, a, b and c govern preservation of x², the norm and y² respectively. Requiring any two to stay fixed modulo m for every multiple of that step forces the third. All three pairwise least common multiples therefore agree. For a prime power the strides are powers of a single prime. If a ≤ b then a divides b and c divides b, so the gap grid lies inside the direct grid. If b ≤ a the reverse inclusion follows in the same way. Thus intersecting local grids are nested. Since each side is a partition, each component is one grid meeting a collection of smaller grids, or a single edge.

For general m, inside a fixed row, grids on each side are products of their local grids by the Chinese remainder theorem. They intersect exactly when they intersect at every factor. Fix one local component at each factor. Every direct product of left vertices then meets every product of right vertices, and none has a neighbor outside this block. This proves the claim even when local inclusions point in opposite directions.

In each block we must take all vertices on at least one side, since omitting a vertex on each side leaves their common points uncovered. Taking the smaller side attains the bound. Equivalently sum c min(a,b)/m² over the points of the row. Within each block all grids on a given side have the same size. Locally, if a < b then b=c, so the smaller gap grids in that direct grid all have the same strides. The reverse case gives a=c, and products preserve uniformity. The summand is therefore the smaller of two constant weights in that block.

Run these two checks from `research/`. The first verifies the row of 49 directly. The second checks the complete blocks and the weight formula over all rows.

```python
from collections import Counter, defaultdict
from square_covers import through, stride

m = 49
xy, gap = defaultdict(set), defaultdict(set)
for x in range(m):
    for y in range(m):
        if (x*x+y*y) % m != 1:
            continue
        a, c = stride(m, 2, 2*x), stride(m, 2, 2*y)
        xy[a, x % a, c, y % c].add((x, y))
        gap[through(m, x, (y-x) % m)].add((x, y))
pool = {frozenset(g) for g in [*xy.values(), *gap.values()]}
parts = [g for g in pool if not any(g < h for h in pool)]
assert len(xy) == len(gap) == 32
assert Counter(map(len, parts)) == {7: 6, 1: 14}
assert len(set().union(*parts)) == sum(map(len, parts)) == 56
print(len(xy), len(gap), len(parts), Counter(map(len, parts)))
```

```python
from collections import defaultdict
from math import lcm
from square_covers import through, stride

def mixed(m):
    edges = defaultdict(set)
    seen = set()
    bound = total = 0
    for x in range(m):
        for y in range(m):
            a, c = stride(m, 2, 2*x), stride(m, 2, 2*y)
            g = through(m, x, (y-x) % m)
            assert lcm(a, c) == lcm(g[0], c) == lcm(a, g[0])
            u, v = (0, a, x % a, c, y % c), (1, *g)
            edges[u].add(v)
            edges[v].add(u)
            bound += min(a, g[0])*c
    for u in edges:
        if u in seen:
            continue
        right = edges[u]
        left = edges[next(iter(right))]
        assert all(edges[l] == right for l in left)
        assert all(edges[r] == left for r in right)
        total += min(len(left), len(right))
        seen.update(left | right)
    assert total*m*m == bound
    return total

for m in [*range(1, 65), 81, 225]:
    count = mixed(m)
    if m in (9, 49, 225):
        print(m, count)
```

The mixed totals at 9, 49 and 225 are 37, 1,597 and 13,837. This concerns only the two named coordinate systems. The argument supplies a way to choose grids, without a general search over subsets of grids.

## Search order still matters

For 65, the three gap grids modulo eight have (x,d) offsets (0,1), (1,3), (3,1) and strides (4,2), (4,4), (4,4). The first grid returns (4,7). For minimum x we must try the second. It returns (1,8), excluding the third since x ≥ 3 there. For minimum gap the third must be tried and misses. The second cannot improve on gap 3. Equal keys determine equal answers because the norm grows strictly with the other coordinate.

The Python scheduler sorts by lower bound and also skips grids whose origin exceeds the target. Each local call uses the existing [SK decoder template](square_grids.py) and [search term](diophantine_squares.py). On n=0 through 65 in both orders, 117 of 152 available grids were launched, taking 1,152,358 local SK contractions including readout. Both reducers agreed with independent enumeration. A 250,000-step exhaustion per call would be unknown. These figures exclude Python scheduling. The minimum-cover theorem does not assert a fastest program.

## Reproduction

Run `python3 -B research/square_covers.py`. It checks every residue point through modulus 96, and enumerates all 18,355 valid products with divisor strides through modulus 32 to check containment. Other strides project to divisor strides by taking gcd with m. The coordinates, proof and scheduling rule are hand-designed. The program computes the grids. For an independent direct-coordinate check through 160, run the following from `research/`.

```python
from collections import Counter
from square_covers import factors, through, norm

def direct(m):
    divs = [a for a in range(1, m+1) if m % a == 0]
    axes = set()
    for x in range(m):
        a = next(a for a in divs
                 if all((y*y-x*x) % m == 0 for y in range(x % a, m, a)))
        axes.add((a, x % a))
    return Counter((x*x+y*y) % m for _, x in axes for _, y in axes)

for m in range(1, 161):
    rows = {through(m, x, d) for x in range(m) for d in range(m)}
    gap = Counter(norm(x, d) % m for _, x, _, d in rows)
    xy = direct(m)
    fs = Counter(factors(m))
    agree = m % 2 == 1 and all(k == 1 or any((u*u-2) % p == 0 for u in range(p))
                               for p, k in fs.items())
    assert (xy == gap) == agree
    if m % 2:
        assert sum(xy.values()) == sum(gap.values())
    if m in (8, 9, 25, 49, 81):
        print(m, sum(xy.values()), sum(gap.values()), xy[1], gap[1], xy[2], gap[2])
```

For context, [Dwivedi, Mittal and Saxena](https://arxiv.org/abs/1902.07785) study root counting for univariate polynomials modulo prime powers. The argument here concerns covers of a two-variable congruence by products of progressions. No historical priority claim is intended.
