# A gap in the addition table lets a coloring reach 21

[Worked example](../book/en/natural-numbers.md#schur-weights) · [Search and SK replay](schur_weights.py) · [Earlier Schur colorings](schur_boxes.md)

Color the integers **2 through n**. Forbid a monochromatic triple
whenever a+b=c **or** ab=c. Repeated inputs count. Under these rules
two colors reach 8 and three colors reach 21. What happens if the
coloring has to come from a simpler description?

Give each prime p a positive integer weight. Add the weights of all
prime factors of m, including repetitions, to obtain W(m). Choose the
color of m by reading position W(m) of a palette. Require that the
palette itself have no monochromatic sum among any of its defined
positions. A complete palette defines every position from 1 to its
last index. A partial one may have gaps, but **every input from 2 to n
must still receive a color**.

| Three-color rule | Largest n |
|---|---:|
| Give every prime weight 1 | 4 |
| Choose weights but insist on a full palette of length 13 | 15 |
| Choose weights and any full palette | 20 |
| Permit one unused position | 21 |
| Arbitrary coloring of the inputs | 21 |

For the first row one may choose any full palette. For the fourth row
the smallest possible largest index is 12, even allowing more gaps.
The limits here concern integer weights and this specific palette rule.
A table that checks only sums coming from actual products is a different
model. No novelty claim is intended.

## Why weights work so well for products alone

W(ab) = W(a) + W(b), so a valid palette always handles the product rule.
Let s be the **last feasible** endpoint for the additive problem on
1 through s. With products alone on 2 through n the last feasible n is
2^(s+1) − 1. Unit weights suffice up to there since r prime factors
give a number at least 2^r. Conversely, the colors of 2, 4, 8, …, 2^(s+1)
would color the exponents 1 through s+1 without a monochromatic sum.
This is the classical argument of [Aragão et al., `6.2](https://link.springer.com/article/10.1007/s00493-025-00183-x).
They count the first forbidden endpoint. Here the last product-only
endpoints are 31 and 16,383 for two and three colors.

With the sum rule added, 2+3=5 defeats unit weights for every palette
because all three primes have the same weight. Through 4 we can use AB.

## The unrestricted mixed boundary

Name colors in order of first occurrence. First solve just the sum
constraints on 2 through 22. Of 221 three-color rows, the following
table groups them by **all** their monochromatic product equations.

| Product violations | Rows |
|---|---:|
| 3 × 3 = 9 alone | 44 |
| 4 × 5 = 20 alone | 81 |
| Both of the above | 86 |
| 4 × 5 = 20 and 3 × 7 = 21 | 10 |

Consequently just two products suffice to rule out every row. They are
also both necessary for such an exclusion using product constraints,
by the first two rows. There are 33 solutions on 2 through 21 under
both rules. For two colors the only sum-safe row through 9 is AABBBBAA,
blocked by 3 × 3 = 9. Two rows survive through 8.

The program checks this in two ways. One grows the prefix and checks
constraints as soon as the result is assigned. The other chooses a
position with the fewest colors left and propagates exclusions forward
and backward along every incident constraint. Repeated inputs collapse
to one variable. Empty domains stop the branch. Both searches try only
one fresh color at each split, and compare whole solution sets after
canonical relabeling. Failure at an endpoint rules out longer rows by
restriction.

## The first three-color obstruction uses only powers of two

All full palettes of length 13 are `ABBACC?CCABBA` up to renaming, with
one free choice at 7. No full palette reaches 14. These are [known
Schur results](https://arxiv.org/pdf/1711.08076#page=3), rechecked by the
earlier search. If 16 is present, h = W(2) is at most 3 since W(16) = 4h.
The palette entries at h, 2h, 3h, 4h color 2, 4, 8, 16.

| h | Colors | Forbidden sum |
|---|---|---|
| 1 | ABBA | 4 + 4 = 8 |
| 2 | BACC | 8 + 8 = 16 |
| 3 | BCCB | 4 + 4 = 8 |

Thus no choice for any other prime helps. Shortening the palette
removes that particular rigidity.

## Constructions and the missing position

Weight lists below follow the primes 2, 3, 5, 7, 11, 13, 17, 19 up
to the endpoint. Each listed coloring starts at **2**.

| n | Palette | Weights | Result |
|---:|---|---|---|
| 8 | ABA | 1,1,2,2 | AABBBBA |
| 15 | ABBACCACCABBA | 2,1,3,5,5,1 | BAABBCCBCCCAAA |
| 20 | ABCCABBA | 2,1,3,4,1,2,1,2 | BACCCCBBAAABBCAACBB |
| 21 | BACBAABCCC-B | 2,5,1,1,3,3,1,1 | AABBBBACCCCCCACBBBAA |

In the last row W(11) = 3. The missing **index** 11 is never read.
But filling it with A would break 5+6=11, B would break 4+7=11,
and C would break 3+8=11. The palette records addition of weights
to protect products. None of these three sums needs an output position
for products inside the input interval.

### Why a different full palette cannot work

Length 13 was ruled out above. For a palette with last index at most 12,
project each of the 33 mixed rows onto numbers whose only prime factors
are 2, 3, 5 and 7. Other primes exceed 21/2 and only occur by themselves.
The powers 16 and 9 force the weights of 2 and 3 to be at most 3 and 6.
For each weight tuple, reject labels above 12, inconsistent colors for
equal labels and monochromatic sums on just the forced indices. This
is a necessary-condition test. Failure is conclusive before choosing
any large prime weight or filling any unused cell.

959 weight tuples respect the cap. Across all projected rows the only
surviving pairs of weights and forced palettes, in first-occurrence
color names on the inputs, are

```text
(2, 5, 1, 1)   BACBAABCCC-B
(2, 5, 1, 7)   BACBAABCCC-B
```

Both require position 12. Both already block every choice for 11.
This proves the full-palette limit and the minimal span of the partial
one. The explicit row through 21 proves that a surviving projection
really extends.

### Independent short check

The following standalone check lists the small-prime weights explicitly
and uses no SK or project helpers. It takes the length-13 classification
above as given.

```python
from itertools import product

rows = [""]
for z in range(2, 22):
    rows = [r+c for r in rows for c in "ABC"[:len(set(r))+1]
            if all(r[i-2] != c or r[j-2] != c
                   for i in range(2,z) for j in range(i,z)
                   if i+j == z or i*j == z)]
assert len(rows) == 33
places = (2,3,4,5,6,7,8,9,10,12,14,15,16,18,20,21)
survivors = set()
tested = 0
for x,y,z,t in product(range(1,4), range(1,7), range(1,13), range(1,13)):
    indices = (x,y,2*x,z,x+y,t,3*x,2*y,x+z,2*x+y,x+t,y+z,4*x,x+2*y,2*x+z,y+t)
    if max(indices) > 12:
        continue
    tested += 1
    for row in rows:
        cells = [set() for _ in range(13)]
        for m,i in zip(places, indices):
            cells[i].add(row[m-2])
        if any(len(c) > 1 for c in cells):
            continue
        if any(cells[a] & cells[b] & cells[a+b]
               for a in range(1,13) for b in range(1,13-a)):
            continue
        survivors.add((x,y,z,t,"".join(next(iter(c),"-") for c in cells[1:])))
assert tested == 959
assert survivors == {(2,5,1,t,"BACBAABCCC-B") for t in (1,7)}
```

## SK replay and scope

Run `python3 -B research/schur_weights.py`. The four constructions are
explicit witnesses. Python factors inputs and builds lists of weights.
The existing [TOTAL](factorial_marks.py) sums a list in SK. The
[AT](forward_steps.py) reader selects a color, with a separate selector
for a gap. For each sum or product and each color, three unevaluated
lookups feed the earlier [Safe](schur_boxes.md) term. Independent
position reads ensure that no gap can pass as a valid color. Both
reduction paths agree on 843 calls. The largest uses 1,537 steps with
a budget of 500,000 per call. A timeout would be unknown.

The choice of weight model, the power arguments and the reduction to
four primes are by hand. The finite searches, enumeration of constraints,
factorization and comparison of solution sets run outside SK.
