# Reading a hidden multiplicity by shuffling

[Experiment](shuffle_probe.py) · [Interactive example](https://tertiozhang.github.io/algebra-in-sk/#numbers/shuffle-probe)

A packet is a finite word in the actual terms K and S, ordered K < S. A deal
specifies at each step which labelled packet supplies its next letter. The
order within each packet stays fixed. Equal letters can come from different
packets, so several deals can have the same output. We ask for the greatest
output in dictionary order and the number of deals attaining it. All counts
are taken over the integers **before** reduction modulo a prime.

## The leading term

Use the [unique nonincreasing Lyndon factorization](lyndon.md) of each
packet. The greatest shuffle is the concatenation of **all** the factors in
nonincreasing order. For each Lyndon word L, let mᵢ be its multiplicity in
packet i and M their sum. The number of winning deals is

```text
product over L of   M! / (m₁! m₂! …).
```

Here is a reduction to a known theorem. For individually labelled Lyndon
words, the leading shuffle is their sorted concatenation with coefficient
the product of factorials of the multiplicities. This is the triangular
formula of Radford, proved by [Melançon and Reutenauer, section 4,
pp. 589–590](https://reutenauer.math.uqam.ca/wp-content/uploads/2024/04/LyndonWordsFreeAlgebras-Shuffles1989.pdf#page=13).
Every permutation of equal whole blocks realizes this word. These deals
already account for the entire coefficient, leaving no further winning
deals that split a block.

Now cut every packet into labelled factors. Every original deal gives a
unique deal of the cut packets, since the position within the original
packet determines the factor. Conversely, retain only the deals respecting
the original order of factors in each packet. A sorted merge can always
respect that order. Among equal factors, choose the positions of the copies
from each packet. Their internal order is forced. This gives the displayed
multinomial product for arbitrary packets, including empty ones.

For SK and KS, sorting whole packets would give SKKS. Splitting first
gives S | KS | K and the larger word SKSK. Four separate KS packets
give 24 winning deals. Two packets KSKS and KSKS give the same greatest
word but only six winning deals. In the second case the two copies from
each packet must retain their order.

A prime p occurs in the coefficient once for each unit carried when the
mᵢ are added in base p, summed over factors. Indeed, at place j ≥ 1 its
contribution is floor(M/pʲ) minus the sum of floor(mᵢ/pʲ), by counting
multiples of each prime power in the factorials. This is the outgoing
carry from the bottom j digits, possibly greater than one. Compare our
[earlier two-input carry calculation](kummer_blocks.md).

## Reversing the question

Fix a Lyndon word L and a hidden packet w. Its factorization contains m
copies of L. A query chooses a positive r. Shuffle w with **one** packet
consisting of r copies of L in sequence. The number of winning deals is

```text
C(r) = binomial(m + r, r).
```

Only L is shared, so all other factors drop out of this coefficient.
Separate packets for the r copies would multiply it by r! and could
erase the information modulo p. Counting substrings would also be wrong.
KKS contains KS as a substring but has only the single factor KKS.

Suppose a query returns only C(r) modulo a fixed prime p. The decoder
receives neither the hidden packet nor the greatest output nor the
unreduced coefficient. With an exact count, C(1) alone would suffice.

**Digit rule.** For every j ≥ 0, the base-p digit of m at place j is

```text
(C(pʲ) − 1) mod p.
```

Indeed, modulo p the polynomial (1+x) raised to a power N is a product
of (1+x^(pⁱ)) raised to the individual digits Nᵢ. This follows by iterating
(1+x)^p ≡ 1+x^p. The coefficient of x^(pʲ) is Nⱼ, since the lower places
supply degree at most pʲ−1. Take N = m + pʲ. Its digit at j is the old digit
plus one modulo p, including when a carry occurs. This is the relevant
case of [Lucas' congruence](https://www.cip.ifi.lmu.de/~grinberg/lucascong.pdf#page=5).

For p = 2 and m = 5 the counts at 1, 2, 4 are 6, 21, 126. Select the
even counts and add the associated sizes 1 + 4. With h queries this
recovers m modulo 2^h. For example zero and eight agree on all three
answers. The greatest output can have even coefficient despite another
output having odd coefficient. S shuffled with SK gives SSK twice and
SKS once.

## Optimal cost, even with adaptive queries

Assume 0 ≤ m < p^h, h ≥ 1. Each query costs r copies of L. The strategy
above simultaneously minimizes the worst number of queries (h), the
largest necessary probe (p^(h−1)), and the worst total number of copies

```text
1 + p + … + p^(h−1) = (p^h − 1)/(p − 1).
```

The same total is optimal on average for uniform m. The bounds concern
exact identification from residues of these probes alone. They do not
measure runtime or assert optimality when more observations are available.

For a proof, let Nⱼ count the queries with r ≥ pʲ along the path taken.
Fix the bottom j digits of m. Every smaller query is determined by these
digits. The coefficient of x^r in (1+x)^(m+r) modulo p only uses the bottom
j digits of the exponent when r < pʲ. Thus in a decision tree restricted
to this class we can skip smaller queries, even when chosen adaptively.

The remaining tree must distinguish p^(h−j) equally likely values, with at
most p branches at each question. Its average depth is at least h−j.
To see this, a leaf at depth d takes a fraction p^(−d) of a full tree.
These fractions sum to at most one. Their geometric mean cannot exceed
their arithmetic mean, giving the bound. Averaging over the fixed digits
gives E[Nⱼ] ≥ h−j for 0 ≤ j < h. In particular at least h questions can
be necessary. The two values 0 and p^(h−1) agree on all smaller probes.

For each path, charge one copy to every question, then charge the extra
distance whenever its size crosses a power of p. This gives

```text
sum of r ≥ N₀ + Σ (pʲ − p^(j−1)) Nⱼ       (1 ≤ j < h).
```

Taking averages gives at least the geometric sum above, hence the same
lower bound on the worst path. The fixed probes attain it on every path.
This argument is a deduction for the stated observation model. No priority
claim is made.

### Independent finite decision trees

For a check, r can be reduced modulo p^h since the symmetric formula
binomial(m+r,m) takes a coefficient of degree m < p^h. Residue zero
gives a constant answer and can be skipped. For each remaining set of
possibilities, try every informative first query and memoize its smaller
subproblems. The two objectives below are minimized independently.

```python
from math import comb
from functools import lru_cache
for p,h in [(2,3),(2,4),(3,2),(3,3),(5,2)]:
 n=p**h
 replies=[[comb(m+r,r)%p for m in range(n)] for r in range(n)]
 @lru_cache(None)
 def solve(M):
    if len(M)==1: return 0,0
    avg=worst=10**9
    for r in range(1,n):
        parts={}
        for m in M: parts.setdefault(replies[r][m],[]).append(m)
        if len(parts)==1:continue
        children=[solve(tuple(block)) for block in parts.values()]
        avg=min(avg,r*len(M)+sum(a for a,_ in children))
        worst=min(worst,r+max(b for _,b in children))
    return avg,worst
 a,b=solve(tuple(range(n)))
 assert a==b*n and b==(n-1)//(p-1)
 print(p,h,n,a,b,solve.cache_info().currsize)
```

| p | h | possibilities | best uniform mean | best worst cost |
|---|---|---:|---:|---:|
| 2 | 3 | 8 | 7 | 7 |
| 2 | 4 | 16 | 15 | 15 |
| 3 | 2 | 9 | 4 | 4 |
| 3 | 3 | 27 | 13 | 13 |
| 5 | 2 | 25 | 6 | 6 |

## Where the SK computation starts and ends

The host supplies Church words and numerals. [Act](lyndon.md) turns a word
into an operation on factor lists. Win merges two such lists. Power L r
makes a single word by iterating the fold for L exactly r times. Mult
counts equal blocks, stopping on a smaller one. Probe uses the existing
[Pascal row](pascal.py) and [column reader](colex_faces.py) to compute
the coefficient. No table of counts is passed in.

```text
Power   = [l r] B r l
Probe   = [l w r] Bin (Add (Mult l w) r) r
Not     = [b] b (K I) K
Odd     = [q r] q r Not (K I)
Double  = [n] B n 2
Digit   = [q g r] q r I Next (Double (g (Double r)))
Recover = [h q] h (Digit q) (K 0) 1
Fast    = [l w r] Div (Mult l w) r K Not K
```

B is composition. Recover takes a parity oracle q. At r = 1 it takes the
answer from the next size 2r, doubles that result and adds one on an even
count. A depth of zero returns zero. Induction gives precisely the low h
digits, with no intermediate host decoding. The generic theorem and
decision-tree bounds are external proofs. SK recovery here uses p = 2.

Fast replaces the oracle for powers of two using the parity of the quotient
floor(m/r). For m = 1 and r = 3 the coefficient 4 is even, while the
shortcut predicts odd. This failed extension is retained as a regression.
The shortcut has access to the source packet as does Probe. Recover sees
only the chosen oracle. The number 2 applied directly to a numeral n
would square n. Double instead composes n with 2 in the order shown.

### Reproduction

Run `python3 -B research/shuffle_probe.py`. The host checks all 29,791
ordered triples of words through length four per packet against a
memoized recurrence on letters. Each state tries the next available
source, retaining the greatest suffix and adding counts on ties. The
digit check uses 4,096 cases at p = 2, 3, 5, 7, j = 0 through 3 and
m = 0 through 255.

The 129 regular SK observations include the sorted merge, exact counts
and both decoding paths. They take at most 374,871 contractions each.
For m = 8 with w = S (KS)^8 K and L = KS, the exact three-query decoder
first exhausted 500,000 steps. Retrying with a million gave 0 after
571,756 contractions. Fast produced the same answer in 43,456 steps.
These are costs for these terms, including final observation, with the
initial inconclusive run excluded. They do not quantify the cost of
discovering or proving the identity.
