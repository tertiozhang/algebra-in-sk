# Growing admissible tuples without moving old points

[Lesson 54](../book/en/primes.md#nested-tuples) · [Try the seven-point obstruction](https://tertiozhang.github.io/algebra-in-sk/#numbers/nested-tuples) · [Reproduce the finite proof](nested_tuples.py)

A finite set $A$ of distinct integer offsets is **admissible** if it misses a residue class modulo every prime. Otherwise some fixed prime divides at least one of the shifted entries for every translation. That entry can itself equal the divisor in exceptional cases. Admissibility alone does not prove that any translate consists entirely of primes.

Write $D(A)=\max A-\min A$ and let $H(j)$ be the smallest diameter of an admissible set of size $j$. The classical single-size problem is discussed in [D. H. J. Polymath, Theorem 3.3 and Section 10](https://arxiv.org/pdf/1407.4897#page=74), including $H(50)=246$. We recompute those widths as inputs to a different optimization. No priority claim is made for the nested question.

## The question and the answer

Start with one point. At each step add one point without moving earlier ones. How small can we make the **worst extra span** over the entire construction?

$$
E(k)=\min_{A_1\subset\cdots\subset A_k}
       \max_{1\le j\le k}\bigl(D(A_j)-H(j)\bigr),
\qquad |A_j|=j,\quad A_k\ \text{admissible}.
$$

Every subset of an admissible set is admissible. The final set need not have minimum diameter. The answer is optimized separately for each stopping size $k$.

| Stopping size $k$ | $E(k)$ | If additions must always be to the right |
|---|---|---|
| 1–5 | 0 | 0 |
| 6 | 0 | 2 |
| 7–19 | 2 | 2 |
| 20–26 | 4 | 4 |
| 27–50 | 6 | 6 |

In particular a chain reaching size 50 can stay within six units of the optimum at every step **and** finish at diameter 246. Among the 22 minimum-diameter final sets translated to start at zero, exactly two allow this. They are reflections of each other. One coincides with [Figure 1 of the Polymath paper](https://arxiv.org/pdf/1407.4897#page=74). The search generated the sets from residue constraints. The comparison with the figure was made afterwards.

## The first obstruction by hand

The six-point optimum is uniquely $\{0,4,6,10,12,16\}$ up to translation. An order keeping all intermediate spans optimal is $4,6,10,12,0,16$. If points must always be appended to the right, the first two would be 0 and 4, costing two extra units.

At seven points, the two tightest sets are $\{0,2,6,8,12,18,20\}$ and its reflection. Removing either end leaves diameter 18. Removing an interior point leaves diameter 20. Thus the optimal six-point stage cannot precede an optimal seven-point stage. The finite enumeration below establishes that these lists are complete.

## Two reductions of the search space

**Choose missing residues.** Translate the minimum to zero. For size at least two, all points must be even. Work with half-coordinates $0,\ldots,\lfloor d/2\rfloor$ for a proposed diameter bound $d$. For each odd prime $p\le k$, multiplication by 2 permutes the residues. Remove one nonzero residue class of half-coordinates. Zero cannot be removed. Larger primes automatically miss a class.

A branch with fewer than $k$ survivors is dead. If the current set already misses a residue, keep the entire set. Every subset inherits that omission, so all further deletions at this prime are redundant. Merge identical survivor sets. Conversely any valid tuple survives some branch at every step, by choosing one of its missing classes. At the end, any $k$ survivors containing zero give a valid tuple. If a survivor set has more than $k$ members it represents many possibilities. Every final set in the decisive table below has exactly $k$ members, checked explicitly.

For size 50 and diameter at most 246, the parity and translation conditions alone leave $\binom{123}{49}>6\cdot10^{34}$ raw choices. The missing-residue procedure produces 22 sets. At diameter at most 244 it produces none. All spans are even, so this proves the minimum. The same calculation gives the following inputs, ten sizes per line starting at size one.

```text
  0   2   6   8  12  16  20  26  30  32
 36  42  48  50  56  60  66  70  76  80
 84  90  94 100 110 114 120 126 130 136
140 146 152 156 158 162 168 176 182 186
188 196 200 210 212 216 226 236 240 246
```

**Try only two deletions.** Fix the final sorted set $X$. Take any successful chain and let $I_j$ be the interval from the first to last point of its $j$th set. These intervals are nested. Start with the same singleton. Given a contiguous block of $j-1$ entries of $X$ inside $I_{j-1}$, extend it by a neighbor inside $I_j$. Such a neighbor exists because $I_j$ contains at least $j$ entries of $X$. The new span is no greater than the original one. At size $k$ the block is all of $X$. Thus we can work backwards, deleting only the leftmost or rightmost point. This argument works for any per-stage diameter limits.

## What SK does

For a proposed allowance $s$, Python builds the tree of contiguous blocks. It emits `Dead` immediately if a block of length $j$ exceeds $H(j)+s$, and `Tip` at a surviving singleton. At every other node the two subtrees $a,b$ are combined as $S\,(S\,I\,a)\,b$. Giving that term a branching operator $g$ produces $g\,(a\,g)\,(b\,g)$.

The closed [`Fork` term](../book/en/primes.md#nested-tuples) receives success and failure continuations. It first asks the subtree retaining the left block for a path. On success it prepends the left marker. On failure it asks the right subtree instead. When both fail it returns failure. Induction on block length proves correctness. One SK reduction to normal form per final set returns the complete deletion path or failure. Python reverses the path and checks every insertion. A two-million-step limit per tree leaves exhaustion unknown.

The independent numerical check uses

$$
F(i,j)=\max\left(x_j-x_i-H(j-i+1),\min(F(i+1,j),F(i,j-1))\right),
\qquad F(i,i)=0.
$$

The maximum pays for the current span and the best remaining path. The minimum chooses which end to drop. At most $k(k+1)/2$ different contiguous blocks occur.

## Finite certificates

Each row tests every final set within its stated bound. Reflections remain distinct. The last column counts successful orders constrained to start at the minimum and increase. The SK column counts final sets admitting at least one successful order.

| Size | Final span at most | Allowance | Sets tested | SK successes | Increasing successes |
|---|---|---|---|---|---|
| 5 | 12 | 0 | 2 | 2 | 1 |
| 6 | 16 | 0 | 1 | 1 | 0 |
| 7 | 20 | 0 | 2 | 0 | 0 |
| 19 | 78 | 2 | 16 | 2 | 1 |
| 20 | 82 | 2 | 4 | 0 | 0 |
| 26 | 118 | 4 | 32 | 2 | 1 |
| 27 | 124 | 4 | 48 | 0 | 0 |
| 50 | 246 | 6 | 22 | 2 | 1 |

For each failed row the final bound is exactly $H(k)+s$, so every possible success was considered. In particular at size 27 we allow diameter 124, even though 120 is possible. Every successful row supplies an upper bound, including the stronger endpoint restriction at 50. Truncating any successful construction gives a construction for every smaller size with the same allowance. Thus each optimum is nondecreasing. Together with even spans these eight checks give every entry in the answer table.

To inspect the complete 50-point construction run `python3 -B research/nested_tuples.py`. The increasing order printed for 50 first pays the full six units at size 20. It need not attain the separate best allowance for every stopping size. This distinction is already visible at sizes six and seven.

The run checks the SK decisions against the numerical recurrence, compares missing-residue searches with direct combinations through size eight in the tested diameter bands and checks the two-end reduction against all deletions on the nonempty subsets of $\{0,2,\ldots,18\}$ of sizes up to nine. The theorem concerns the stated finite range. It gives no bound for arbitrary $k$ and no improvement to the known prime gap theorem.

### Replaying the reflection check

From `research/` the following extracts both successful minimum-diameter sets without fixing their insertion orders.

```python
from nested_tuples import covers, optimum, points, widths

ds = widths(50)
all_sets = [points(v) for v in covers(50, ds[50])]
a, b = [xs for xs in all_sets if optimum(xs, ds) <= 6]
assert a == tuple(246-x for x in reversed(b))
assert [i for i,x in enumerate(a,1) if x-ds[i] == 6] == [20,21,22]
```
