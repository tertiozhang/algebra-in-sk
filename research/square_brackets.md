# What parentheses can erase

[Try a missing search](https://tertiozhang.github.io/algebra-in-sk/#numbers/brackets) · [Lesson](../book/en/natural-numbers.md#can-parentheses-skip-a-search) · [Program](square_brackets.py) · [中文推导](../研究日志.md#L4057)

For x²+y²=n with natural numbers x≤y, we ask either for the smallest x or for the smallest gap y−x. The [previous experiment](square_covers.md) used Python to decide when to ask another grid. Here four closed SK programs, two objectives times two groupings, make the decisions themselves. The results on total searches obey associativity. The sets of inputs actually needed can differ. With an endless input even termination can differ.

## The SK operator

For the smallest gap, use the [three-way choice C](../book/en/natural-numbers.md#a-comparison-can-choose-a-computation) and addition A. Brackets before a body denote elimination of its variables by SK abstraction.

```text
Hit  := [xyab] a x y
Miss := K I
Best := [xyuv] C x u (Hit u v) (Hit x y) (Hit x y)
Keep := [bqxy] C y (A x b) (Hit x y) (Hit x y)
                            (q (Best x y) (Hit x y))
Cut  := [bpq] p (Keep b q) q
```

The fields passed into Keep come from one invocation of p. Rebuilding a Hit from them avoids rerunning the search for p. On a miss, p passes control to q. On a hit, y≤x+b suffices to erase q, whose gaps are at least b. Otherwise use the result of q if it improves the old hit. On sorted pairs of **equal norm**, the larger x is exactly the smaller gap. A tie gives the same pair. For smallest x, change the first comparison in Keep to x against b and swap the less and greater arms of Best. The two Cut terms have 466 and 433 leaves respectively.

At build time, Python derives the [mod-eight grids](square_covers.py), sorts them by their lower bound and compiles a tree for each row. At a node the bound is the first lower bound of its right subtree. Empty rows give Miss. Singleton rows run [Search](diophantine_squares.md) with the corresponding decoder. An eight-state version of [Route](square_grids.md#one-operator-chooses-another) selects the row from the Church numeral. Its initial state is I wrapped in seven Ks. Each tick sends the initial state to the current one, removing a K or returning to the start. This compilation uses the bound on the objective. It omits the earlier optional test on the norm of the grid origin. An origin already too high leads to a miss in Search because the predecessor of zero is zero and Scan stops there.

## A hole that exposes the difference

Take n=65 and minimize the gap. In the notation of the preceding lesson U, W and V are the grids in order of gap bounds 1, 1 and 3. Let u, w and v be the corresponding search terms, with the gap as the first coordinate of each search. They return (4,7), Miss and (1,8).

```text
L := Cut 3 (Cut 1 u w) v
R := Cut 1 u (Cut 3 w v)
```

The first decision in L must try w since the gap 3 from u exceeds 1. It then carries that gap into the final comparison, which erases v. In R, u cannot rule out the whole right subtree. Its inner decision sees only a miss from w and asks for v.

| Closest pair for 65 | L | R |
|---|---:|---:|
| SK steps including row selection and readout | 31,902 | 43,176 |
| SK steps starting at the selected row, including readout | 31,148 | 42,401 |
| Same row with v left open | (4,7) after 31,148 | hole at the head after 29,498 |
| Same row with v replaced by Ω | (4,7) after 31,148 | no head result |

The open observation stops as soon as the unknown term is at the head. Its cost is a prefix, never a completed miss. Inserting I before each original slot separately adds (2,2,0) steps on L and (2,2,2) on R, independently checking demand. The two reducers use leftmost outermost contraction with no shortcut for I.

Let D=S I I and Ω=D D. For any X, D X reduces to (I X)(I X). Starting with X=D and always exposing the left operand gives successive heads D applied to I D, I(I D), and so on. More precisely D (Iᵏ D) reduces by the S step and left-spine I steps to D (Iᵏ⁺¹ D), also in front of any trailing arguments. It can never supply a head answer. Substituting Ω in the open right run reproduces the same head prefix up to the demand, then follows this infinite path. This is a proof about the reduction strategy. No timeout is used to infer divergence. Ω is a deliberate partial input in place of a valid solver.

## A criterion for any number of searches

Index leaves from zero. Leaf i has a known lower bound bᵢ, in nondecreasing order, and returns a key kᵢ≥bᵢ or a miss of key ∞. All leaves are initially total. A merge asks the left child first, discards the right child if the left result is at most the right lower bound, and otherwise takes the better result, breaking ties to the left. Induction gives the leftmost minimum for every bracketing.

For i<j let h(i,j) be the first leaf of the right child of the smallest subtree containing both. Define H(i,j)=b at that index. Then

```text
j is skipped  ⇔  some i < j has kᵢ ≤ H(i,j).
```

While walking from the root to j, the left siblings at right turns partition the earlier leaves. Each sibling supplies the minimum of its own interval. If any test would erase j, either that test does so or an earlier one already did. This also proves the converse.

Consequently T demands a subset of the leaves demanded by U **on every legal input** exactly when H of T is at least H of U for every pair. Sufficiency follows by the formula. For necessity, where H of T is smaller, let only i hit with key H of U. This is a legal key and j separates the two runs. The criterion handles repeated bounds. For example, with equal bounds throughout, all parentheses have the same demands.

If some leaves diverge on demand, temporarily replace them by misses. The original computation finishes exactly when the totalized run asks for none of the replacements. Up to a first request their execution is identical. Thus demand inclusion for all total inputs is equivalent to reverse inclusion of the sets of partial inputs that finish. To witness a failed inclusion, replace just the distinguishing leaf j by a loop. This statement uses leaves that return total keys or diverge before revealing an answer.

## Recovering the Tamari order

With strictly increasing bounds, T demands a subset of U on every input exactly when T reaches U by right rotations ((A B) C) → (A (B C)). These rotations define the classical Tamari order. For the standard pointwise description see [Bourke and Lack, section 3.2](https://arxiv.org/pdf/1708.06087#page=8). We give the argument to fix the orientation and separate the known order from its interpretation here.

At the unique split just before j, let L(j) be the first leaf of the left child. A right rotation increases one L entry and leaves the others alone. Conversely, suppose L of T is pointwise at most L of U. If the root split of U is s, the split s in T also starts at zero. It is on the left spine. Rotate it up to the root. At each step a displaced split r>s changes its left endpoint from zero to s, still at most its endpoint in U because r lies in U's right subtree. Recurse inside the two now matching subintervals, using their local origins. This constructs a rotation path.

For each i<j, h(i,j) is the largest r in (i,j] with L(r)≤i. The common split qualifies, and every later split through j lies entirely on its right. Thus smaller L gives larger H. Conversely a test with only i hitting at bⱼ skips j precisely when L(j)≤i. These single-hit tests recover all the L entries. In particular the fully left-associated tree minimizes demanded leaves. This does not minimize SK steps in general.

## Actual two-square inputs suffice to distinguish the trees

Arbitrary lists of keys need not arise from one fixed mod-eight search. The following separate construction realizes the separating tests with a fixed partition for each arity. Let tⱼ=j(j+1)/2, b₀=0, bⱼ=2^tⱼ+1 for j>0, and m one above the last bound. Put residue bᵢ of x into group i. For each i<j put the additional residue

```text
a(i,j) = 2^(t_(j−1)+i+1)
```

into group i. These powers are distinct and strictly between b_(j−1) and bⱼ. Assign all unused residues to group zero. This is a disjoint partition of the entire sorted quadrant into groups of grids with exact lower bounds bᵢ for x. It stays fixed across all test equations.

For n=2a(i,j)², the only sorted solution is (a,a). A sum of squares divisible by four forces both entries even. Divide by four repeatedly until the norm is two. Only (1,1) remains. The unique hit in group i therefore crosses exactly the same bound thresholds as bⱼ. This realizes the single-hit tests with ordinary equations, without asserting that these large moduli are efficient. The construction is a proof and an integer check. The four executable SK plans use modulus eight.

### A three-leaf witness in pure SK

At three leaves the construction gives bounds 0, 3 and 9 with modulus 10. For i=0 and j=2 it selects a=4 and n=32. Group zero finds (4,4). The next group misses. The left grouping erases the last group and the right grouping demands it. In this small case we can replay the entire fixed partition with actual SK searches. Run from `research/`.

```python
from square_brackets import CUT, LOOP, first_head
from square_grids import decode
from diophantine_squares import SEARCH, READ, observe
from natural_numbers import app, numeral

def merge(b, p, q):
    return app(CUT[0], numeral(b), p, q)

def group(offsets, n):
    def slot(a):
        return app(SEARCH, decode((10, a, 1, 0), False), numeral(n))
    out = slot(offsets[0])
    for a in offsets[1:]:
        out = merge(a, out, slot(a))
    return out

p, q, z = [group(row, 32) for row in ([0, 1, 2, 4, 5, 6, 7], [3, 8], [9])]
def left(v):
    return app(merge(9, merge(3, p, q), v), READ, "m")
def right(v):
    return app(merge(3, p, merge(9, q, v)), READ, "m")

print(observe(left(z)), observe(right(z)))
print(observe(left(LOOP)), first_head(right("hole")))
```

With all inputs present, the two answers are (4,4) in 78,119 and 80,638 steps respectively. L still reads (4,4) with Ω in the last slot. R exposes the hole at step 77,462.

## Checks and limits

Run `python3 -B research/square_brackets.py` and `node research/check_symbols.js`. The 264 full normal-order computations through 65 compare two reducers with independent lattice enumeration. The limit is 250,000 steps per run, with exhaustion recorded as unknown. The six interactive targets each replay both groupings with a complete and an open last slot. The page starts after row selection.

| Objective, n=0 through 65 | L steps | R steps | L cheaper | Equal | R cheaper |
|---|---:|---:|---:|---:|---:|
| Smallest x | 581,366 | 579,750 | 0 | 58 | 8 |
| Smallest gap | 652,421 | 661,468 | 2 | 57 | 7 |

For n=1 both groupings skip both remaining leaves, yet L pays for another comparison. The selected row costs 1,225 versus 909 steps. At n=65, L does save a whole search. These comparisons concern two versions of this controller. They do not establish general superiority over earlier solvers.

The program checks demand under rotations on 54,067 scalar assignments up to six leaves, including ties. Through eight leaves it compares rotation reachability, vectors and single-hit tests for every ordered pair of trees. At eight leaves there are 429 trees and 16,965 comparable pairs in the forward direction including equality. The controller, tests and partition construction were designed by hand. The proofs are independent of these finite checks. No priority claim is made.

Run this additional check from `research/`. It checks the pair criterion on 63,239 tree and key combinations. For the distinguishing equations it checks the bounds and demands up to eight leaves, with direct square enumeration up to five leaves.

```python
from math import isqrt
from itertools import product
from square_brackets import demand, first, trees, vector

def boundary(t, i, j):
    l, r = t
    k = first(r)
    if i < k <= j:
        return k
    return boundary(l if j < k else r, i, j)

checked = 0
for size in range(2, 6):
    for t in trees(0, size):
        edges = [(i, j, boundary(t, i, j)) for j in range(1, size) for i in range(j)]
        for b in (range(size), [i//2 for i in range(size)]):
            for keys in product(*(range(x, size+1) for x in b)):
                omitted = {j for i, j, h in edges if keys[i] <= b[h]}
                _, mask = demand(t, keys, b)
                assert omitted == {j for j in range(size) if not mask & (1 << j)}
                checked += 1
print("threshold checks", checked)

def triangle(j):
    return j*(j+1)//2

for size in range(2, 9):
    bounds = [0] + [2**triangle(j)+1 for j in range(1, size)]
    m = bounds[-1]+1
    assigned = {b:i for i, b in enumerate(bounds)}
    tests = []
    for j in range(1, size):
        for i in range(j):
            t = 2**(triangle(j-1)+i+1)
            assert bounds[j-1] < t < bounds[j] and t not in assigned
            assigned[t] = i
            tests.append((i, j, t))
    for i, j, t in tests:
        assert assigned.get(t % m, 0) == i
        if size <= 5:
            n = 2*t*t
            pairs = [(x, isqrt(n-x*x)) for x in range(t+1)]
            assert [(x,y) for x,y in pairs if x*x+y*y == n] == [(t,t)]
        keys = [m]*size
        keys[i] = t
        for tree in trees(0, size):
            _, used = demand(tree, keys, bounds)
            assert bool(used & (1 << j)) == (i < vector(tree)[j-1])
    print(size, len(tests), len(trees(0, size)))
```
