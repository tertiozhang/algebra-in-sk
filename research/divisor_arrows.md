# Erasing the arrows of divisibility loses at most one binary choice

[Book example](../book/en/natural-numbers.md#divisor-arrows) · [Reconstruction](divisor_arrows.py) · [Previous naming problem](successor_clues.md)

We are promised the undirected graph on the cards 1 through n, shuffled.
Two **distinct** cards are joined exactly when one divides the other.
We seek all directions of the form “divisor → multiple” compatible with
a numbering by 1 through n. An arbitrary transitive orientation need
not meet this promise. Count directions on the actual cards, even when
two answers are isomorphic.

**For n ≥ 8 let b be the largest power of two at most n and put a = b/2.**

- If n < 3a, exactly two directed tables work. They disagree only on
  the edge between a and b.
- If n ≥ 3a, all directions are determined.

Every direction table determines exactly one multiplication table on
the cards, with a special answer for a product outside the deck. The
names of the primes can still be ambiguous. For example, on 12 cards
one can swap 7 with 11 without changing any multiplication fact.

## Finding 1 and 2 without the labels

For n ≥ 8 the degree of a card x is floor(n/x) + τ(x) − 2, where τ
counts all positive divisors. Count its proper divisors and its larger
multiples. Card 1 meets every other card. Card 2 has degree floor(n/2).
Every x ≥ 3 has smaller degree than 2.

For 3 ≤ x ≤ n/2 the degree is at most n/x + x/2 − 1, since all proper
divisors are at most x/2. This convex function takes its maximum at
an endpoint. Both n/3 + 1/2 and 1 + n/4 are below floor(n/2) for n ≥ 8.
For x > n/2 there are no larger multiples. For x ≥ 7 at least one
number from 1 to floor(x/2) fails to divide x. Take floor(x/2) for odd
x and x/2 − 1 for even x. This leaves at most floor(n/2) − 1 neighbors.
The remaining cases x = 5,6 have degrees 1,3 in this range.

Thus the two highest degrees identify 1 and 2. The even cards are 2
and its neighbors other than 1. Direct all edges from 1 and all
remaining incident edges from 2 outward. Direct every mixed-parity
edge from odd to even.

## Two simultaneous rounds

If u and v are both adjacent to w but not to each other, their two
arrows must both enter w or both leave it. A directed path through w
would force the missing edge by transitivity. This local rule is
standard in comparability graphs. See [Kozen, U. Vazirani and V. Vazirani
on implication classes](https://www.cs.cornell.edu/~kozen/Papers/comp.pdf#page=5).

The proof uses the hidden numbers to show that the needed witnesses
exist. The algorithm only tests adjacency and known directions.
Consider a true divisibility edge x → y with x < y.

**Round one.**

- If both are odd, 2x is in the deck since y ≥ 3x. The edge x → 2x
  is known and 2x is incomparable with y. Both arrows leave x.
- Suppose both are even with different odd parts. Write u for the odd
  part of y. It strictly multiplies the odd part of x by an odd factor
  greater than one. Hence u does not divide x, and x is even so cannot
  divide u. The known arrow u → y forces both arrows into y.

**Round two.**

- Suppose x and y have the same odd part u > 1. Write y = 2^t u.
  The card 2^t has too many twos to divide x and lacks u. It is
  incomparable with x. Round one gave 2^t → y, forcing x → y.
- If both are powers of two and 3x ≤ n, the card 3x is incomparable
  with y. Round one gave x → 3x, forcing x → y.

This leaves only powers of two with 2x ≤ n < 3x. Then y = 2x is
the largest power of two present. The two cards x and 2x have exactly
the same neighbors outside their pair. Those neighbors are the smaller
powers of two, including 1. Exchanging the two cards gives a second
valid numbering, reversing exactly the edge between them. This proves
both necessity and sufficiency. Both rounds can matter. At n = 12,
4 → 12 is forced using 3 → 12 in round one, then 4 → 8 using 4 → 12
in round two.

## Small decks

| n | Number of directed tables | Explanation |
|---|---:|---|
| 1 | 1 | No edges |
| 2 | 2 | Either endpoint can be 1 |
| 3 | 1 | The center is 1 |
| 4, 5 | 2 | After removing 1, only the edge 2–4 remains |
| 6, 7 | 2 | After removing 1, reverse the path 4–2–6–3. All other vertices are isolated |

In the last case a path reversal exchanges 2 with 6 and 3 with 4.
Here several edges change together. For n ≥ 8 a single edge is the
most that can change.

## From arrows to products

The primes are exactly the cards with two divisors including themselves.
Above each prime p the cards with p as their sole prime divisor form
a chain p, p², … . The number of cards of that chain dividing x is
its exponent of p. Sum these coordinates for two cards. Look for a
card with the exact vector. A missing vector means the product exceeds n.
This uses [the divisor axes](divisibility_product.py) on the whole deck,
without capping exponents. Conversely the product relation recovers
each divisor by an existential test for a factor. Thus directions and
multiplication determine one another.

**How many entries can one reversed arrow affect?** Let b = 2^k,
k ≥ 3, and b ≤ n < 3b/2. In the second table transport multiplication
through the swap of a and b. Products with 1 are unchanged. With a
or b as input only the four ordered pairs with the other input 2
change, switching between a card and overflow. Of pairs with neither
input moved, k−2 give a and k−3 give b after excluding the unit and
the pairs using a. These outputs exchange. Exactly **2k−1 ordered
entries** change, counting overflow as an answer.

## A formula for the order of the automorphism group

[Nils Gaute Voll's OEIS A356831](https://oeis.org/A356831) records the
number of graph automorphisms. Its linked table by Kevin Ryde gives
1,000 values. The following formula follows from the proof above
and the [classification for directed multiplication](successor_clues.md).
We make no claim of priority.

Group primes p ≤ n by the value j = floor(n/p). Write r(j) for the size
of each group. If there are h possible directed tables as classified
above, then

```text
|Aut(G_n)| = h × ∏_j r(j)!
```

Indeed, every graph symmetry preserving the directions preserves the
product table. Its freedom consists of independent permutations in the
prime groups. The graph symmetries act transitively on possible directed
tables since each comes from a numbering of the same graph. Each
direction table therefore accounts for the same number of symmetries.

To compare with the [published table](https://oeis.org/A356831/b356831.txt),
run the following beside a local copy of that file. All 1,000 entries
agree. This external check is separate from the offline test suite.

```python
from collections import Counter
from math import factorial, isqrt, prod
from pathlib import Path
primes = [p for p in range(2,1001) if all(p%d for d in range(2,isqrt(p)+1))]
def size(n):
    blocks = Counter(n//p for p in primes if p<=n)
    m = 1 << (n.bit_length()-1)
    extra = n in (2,6,7) or (m >= 4 and 2*n < 3*m)
    return (1 + extra) * prod(factorial(r) for r in blocks.values())

data = [tuple(map(int, line.split())) for line in Path("b356831.txt").read_text().splitlines()
        if line.strip() and not line.startswith("#")]
assert data == [(n, size(n)) for n in range(1,1001)]
print("Matched", len(data), "orders")
```

## Replay and limits

Run `python3 -B research/divisor_arrows.py`. Python builds shuffled
graphs, reconstructs directions and extracts the exponent vectors.
For decks through 8 it independently checks every permutation. It
checks directions through 128 and at selected boundaries through 1,024,
and checks the resulting multiplication tables through 64. These are
finite tests of the proof.

For each of the two 8-card directions and the unique 12-card direction,
Python compiles candidate matches to nested SK choices. Existing `Plus`
and `Eq` terms add exponents and select the matching card, with an
unreachable card identifier 0 as the default. No intermediate exponent
sum or equality result is read by Python. The terms are observed on
fresh f and x, requiring the expected normal form f applied repeatedly
to x. All 272 ordered inputs finish within 2,283 contractions each.
The budget is 500,000 per reading. Exhaustion is unknown. The graph
reconstruction and the all-n argument are external to these SK readings.
