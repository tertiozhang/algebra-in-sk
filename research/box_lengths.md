# How many boxes remain when no box can split?

Let $T$ be a finite set of nonnegative integers containing 0. Write $T=A\oplus B$ when every element is the sum of **exactly one** pair and there are no other sums. All factors contain 0. Discard the trivial factor $\{0\}$. Call a set an **atom** when it has at least two elements and cannot be split into two nontrivial factors. Order does not distinguish factorizations.

For a full interval $[N]=\{0,\ldots,N-1\}$, [peeling a block](sum_boxes.md#peel-a-forced-block) expresses every factor as a sum of digit sets. A composite radix splits further, and a prime-sized set cannot split because sizes multiply. Every complete decomposition therefore has exactly $\Omega(N)$ boxes, counting prime factors with multiplicity.

What if some totals are missing? We found an example where the answer depends on which split is chosen first. We prove the minimum number of totals, check the smallest diameter, then turn the two answers into whole families of SK projections.

## Twelve totals, two incompatible answers

Let $T$ consist of 0 through 14 with 2, 12 and 13 missing. Its two complete decompositions are

```text
A = {0,1,3,6}    B = {0,4,8}
C = {0,1,5}      D = {0,3}      E = {0,6}

T = A ⊕ B = C ⊕ D ⊕ E.
```

For the first, $A$ supplies one representative of each residue modulo 4. For the second, $C$ supplies one representative of each residue modulo 3, and $D\oplus E=\{0,3,6,9\}$. Here are all the sums, grouped by a fixed value of $B$ or of $D+E$.

| $A+B$ | $C+(D+E)$ |
| --- | --- |
| 0, 1, 3, 6 | 0, 1, 5 |
| 4, 5, 7, 10 | 3, 4, 8 |
| 8, 9, 11, 14 | 6, 7, 11 |
| | 9, 10, 14 |

Four of the five factors have prime sizes. A four-element set that splits must look like $\{0,a,b,a+b\}$, with the two middle elements summing to the largest. But $1+3\ne6$, so $A$ is also an atom. The two lengths 2 and 3 are both final.

### Why no smaller set works

If there are two different lengths, the shorter one is at least 2. A split into three or more nontrivial boxes gives a size with at least three prime factors. Below 12 only size 8 needs attention.

Suppose the long decomposition at size 8 has steps $a,b,c$, so the boxes are $\{0,a\},\{0,b\},\{0,c\}$. A shorter complete decomposition would have a two-point box $\{0,d\}$ and a four-point atom. Encode a set $U$ by $P_U(X)=\sum_{u\in U}X^u$. Unique addition gives multiplication. Thus

$$
1+X^d \quad\text{divides}\quad (1+X^a)(1+X^b)(1+X^c).
$$

Put $X=\exp(\pi i/d)$. One step, say $c$, is an odd multiple of $d$. If $d$ equals any step, cancellation leaves the other two factors, contradicting atomicity. Otherwise $c\ge3d$. Since $d$ itself is a total and is no individual step, $d=a+b$. Now $a$ has no partner at distance $d$. The number $a-d$ is negative and $a+d$ lies strictly between $d$ and $c$, where there are no totals. This contradicts a split by $\{0,d\}$.

This short argument only excludes different lengths. [Van de Woestijne, Theorem 3.18](https://arxiv.org/pdf/1103.0709#page=9) proves a stronger uniqueness statement for eight monomials, allowing multiplicity. The same paper discusses examples with repeated coefficients in (3.2) and (3.21). Here every coefficient is zero or one, including in the product. We do not claim historical priority.

### A finite check of diameter and completeness

With 0 fixed, the diameter equals the largest total. At diameter at most 14, sizes 13 and 14 cannot have two lengths by the prime factor count. This leaves just $\binom{14}{11}=364$ sets to test. Run both Python blocks in order from `research/`, in the same interpreter. The first imports the [least missing sum solver](sum_boxes.py), which also works when totals have holes.

```python
from functools import cache
from itertools import combinations, product
from sum_boxes import by_residual

@cache
def factorizations(row):
    answers = set()
    for a, b in by_residual(row):
        if len(b) == 1:
            continue
        for u, v in product(factorizations(a), factorizations(b)):
            answers.add(tuple(sorted(u + v)))
    return answers or {(row,)}

def spectrum(t):
    return sorted(len(f) for f in factorizations(t))

T = (0, 1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 14)
assert factorizations(T) == {
    ((0, 1, 3, 6), (0, 4, 8)),
    ((0, 1, 5), (0, 3), (0, 6)),
}
hits = []
for mid in combinations(range(1, 15), 11):
    row = (0, *mid)
    if len(set(spectrum(row))) > 1:
        hits.append(row)
assert hits == [T, tuple(14-x for x in reversed(T))]
assert len(list(by_residual(T))) == 5
print(hits)
```

There are exactly two supports at this bound, related by reflection. Both have diameter 14. For the displayed one the first assertion checks **all** complete factorizations, excluding mere changes in the order of the boxes. The completeness argument for the solver uses nonnegativity. At each step, if the least missing sum came from two positive entries, both would be smaller and already assigned, so the sum would already be covered.

## The operators on the twelve totals

Use [Scott lists](partitions.py) and [division with remainder](number_division.py). In this section the symbol `B` names the second projection, and `Sub` is [natural subtraction](divisor_levels.py). `Right` takes the second argument. `Head` and `Tail` read a nonempty list. The default on an empty list is never needed for these lookup tables.

```text
Right  := S K
Head   := [l] l K 0
Tail   := [l] l Right Nil
Pick   := [d l x] Head (Div x d Right Tail l)
A      := Pick 4 [0,1,6,3]
B      := [x] Sub x (A x)
C      := Pick 3 [0,1,5]
D      := Pick 6 [0,0,3,3,3,0]
Low    := Pick 6 [0,1,8,3,4,5]
E      := [x] Sub x (Low x)
Read   := [x] [A x,B x,C x,D x,E x]
```

`Pick` uses the remainder as the number of times to drop a list entry. The first two boxes use residues modulo 4. For the other three, $C\oplus D$ contains one representative of each residue modulo 6. The value 8, for example, occupies position 2 counting from zero. It uses $C=5$ and $D=3$. The subtraction in `E` leaves either 0 or 6. These are projections on $T$. The terms can also run elsewhere, but the decomposition laws are asserted only on $T$.

```text
Read 4    ⇓ [0,4,1,3,0]
Read 8    ⇓ [0,8,5,3,0]
Read 14   ⇓ [6,8,5,3,6]
```

The example and the bounds come from a combination of finite search and the arguments above. We chose residue lookup by hand after finding the sets. The following check compiles the displayed definitions using the project's existing SK terms. It compares every result to independent sums under two reduction engines, with 500,000 contractions per observation.

```python
from sum_boxes import (K, RIGHT, DIV, NIL, abstract, app, encode, vector,
                       numeral, convert)
from divisor_levels import SUB
from number_steps import ZERO

head = abstract("l", app("l", K, ZERO))
tail = abstract("l", app("l", RIGHT, NIL))
pick = abstract("dlx", (head, app(DIV, "x", "d", RIGHT, tail, "l")))

def lookup(values):
    return app(pick, numeral(len(values)), encode(values))

A = lookup([0, 1, 6, 3])
B = abstract("x", app(SUB, "x", (A, "x")))
C = lookup([0, 1, 5])
D = lookup([0, 0, 3, 3, 3, 0])
low = lookup([0, 1, 8, 3, 4, 5])
E = abstract("x", app(SUB, "x", (low, "x")))
read = abstract("x", vector([(p, "x") for p in (A, B, C, D, E)]))
left = dict((a+b, (a, b)) for a, b in product((0,1,3,6), (0,4,8)))
right = dict((c+d+e, (c, d, e)) for c, d, e in product((0,1,5), (0,3), (0,6)))
assert tuple(sorted(left)) == tuple(sorted(right)) == T
costs = []
for x in T:
    parts, steps = convert((read, numeral(x)))
    assert parts == left[x] + right[x]
    costs.append(steps)
print(len(costs), max(costs))
```

All twelve readings finish. The largest uses 7,265 steps. For a concrete disagreement, $A(C(4))=1$ and $C(A(4))=0$. The following argument explains why changing decompositions can change even the size of a maximal collection of compatible projections.

## From atoms to maximal families

A **split** includes both complementary projections. Call two splits compatible when all four cross-pairs commute on $T$, as in the [four-intersection result](sum_boxes.md#why-two-commuting-pairs-force-all-four). Count each projection separately, including zero and identity. Maximal means no compatible split can be added.

A decomposition into $r$ atoms yields $2^r$ projections by keeping any subset of the components. They are distinct because a positive element from just one component detects whether that component was kept. Composition intersects the selections. Complement takes all remaining components.

Conversely, any family of pairwise compatible splits has a simultaneous refinement. Start with one split. To add the next split, with projections $P,P'$, divide each existing component into its intersections with the images of $P$ and $P'$. Indeed, the projection onto any existing component is a composition of earlier projections, so **both** $P$ and $P'$ commute with it. The two-equation theorem then gives this component split. If $U_i$ are the existing component projections,

$$
P(x)=\sum_i U_i(P(x))=\sum_i P(U_i(x)).
$$

Thus the pieces selected by $P$ give exactly its contribution. The same argument applies to $P'$. This proves the refinement step.

If any component can still split, doing so adds another compatible projection. If all components are atoms, any compatible split must keep or discard each entire atom. The maximal families are therefore exactly the families of all subsets of the atomic decompositions. The minimal nonzero images recover the atoms, so different decompositions give different families. On the twelve totals above there are two maximal families, with 4 and 8 projections. Their only common projections are zero and identity, as one can check by the five possible two-box splits including the trivial one.

## An arbitrarily large spread of lengths

Use $k$ independent copies of $T$ in separate places of weight $1,29,\ldots,29^{k-1}$. Call the resulting set $T_k$. It has $12^k$ elements. The choice of 29 keeps all sums of two possible digits at most 28. This is a construction for these witnesses and places no constraint on representations of other numbers.

Every decomposition of $T_k$ separates by place. To prove it, first split into two boxes. Each is a subset of $T_k$, so sums make no carries. Encode each element by the monomial with its digits as exponents of variables $X_1,\ldots,X_k$. The product of the two box polynomials is

$$
\prod_{i=1}^k P_T(X_i).
$$

Factor in the unique factorization domain $\mathbb Q[X_1,\ldots,X_k]$. Every irreducible factor belongs to one variable, since degrees in every other variable add to zero for a univariate product. Hence each box polynomial is the product of its one-variable restrictions obtained by setting all other variables to zero. Its constant term is 1, so there is no scalar ambiguity. Those restrictions still have coefficients zero or one. This proves the box is a direct sum of its individual places. Applying this to one box against the rest shows an atom must lie in a single place. Conversely a one-place atom stays irreducible because both factors in any split would be subsets of it.

It follows that the independent choices exhaust all possibilities. Each place has ten oriented two-box splits, counting the two trivial orientations. Hence there are exactly $10^k$ individual projections. Distinct choices can be told apart by testing an input supported in a single place. Choosing the length-three split at $j$ places gives $2k+j$ atoms. Exactly $\binom{k}{j}$ maximal families have $2^{2k+j}$ projections, for $0\le j\le k$. In particular, the largest maximal family has $2^k$ times as many projections as the smallest. For two places the 100 projections belong to four maximal families of sizes 16, 32, 32 and 64. These families overlap. This is a general counting argument. It does not require executing a search over all subsets of the large carrier.

[Research log](../研究日志.md#box-lengths) · [The interval construction](sum_boxes.md)

[English lesson](../book/en/natural-numbers.md#does-every-way-of-splitting-end-with-the-same-number-of-boxes) · [中文教材](../book/zh/natural-numbers.md#拆到底都剩一样多的盒子吗)
