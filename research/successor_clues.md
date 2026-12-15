# How many successor facts recover a finite multiplication table?

[Worked examples](../book/en/natural-numbers.md#successor-clues) · [Program](successor_clues.py)

A deck contains one card for each of 1 through n, with the numbers hidden.
The entire ternary relation x·y = z is given, restricted to those cards.
A teacher can reveal a **positive directed fact** saying that one card
immediately follows another. Only those two cards and the direction
are disclosed. Unrevealed pairs impose no condition. The teacher knows
the numbering and chooses the facts to minimize their count, with no
information encoded in their order. A competing numbering must satisfy
every revealed fact, even if it sends a clue to a different consecutive
pair. The teacher chooses all evidence in advance.

**At n = 82, eight facts suffice to refute every single swap of
interchangeable primes. Every set of eight still admits a wrong numbering.
Nine suffice for uniqueness.** This is the first difference between
the two minimum counts. It does not say that every set eliminating
single swaps works for smaller n.

The infinite positive integers admit arbitrary prime permutations
preserving multiplication. See [Julia Robinson, *Definability and
decision problems in arithmetic*, Section 1](https://www.math.umd.edu/~laskow/713/Spring17/juliarobinson.pdf#page=3)
for the classical argument and the result with the full successor
operation. Below we derive a finite classification and give a bounded
computation for sparse clues. We make no priority claim.

## All changes of name, for every n

Compare two numberings by the permutation taking the first to the
second. The multiplicative identity is fixed. Primes are the remaining
cards that cannot be written as a product of two nonidentity cards.
The number of possible right factors of p is floor(n/p), including 1.
Thus primes can move only within blocks having a common quotient k.

Conversely, every permutation within these blocks works. If p < q
are in the same block, then k(p+1) ≤ kq ≤ n < (k+1)p, so k < p.
Consequently n < p². Applying this to the smallest two members shows
that every prime in a nonsingleton block exceeds √n. A card has at most
one such prime factor, counting multiplicity. The possible cards with
that factor are ip, with 1 ≤ i ≤ k and i fixed. Sending ip to iq
for a block permutation p ↦ q is bijective and preserves every product
in the table. Factorization forces the images of all composites. Hence
the number of numberings is the product of the factorials of block sizes.

Unique numbering is equivalent here to unique recovery of the truncated
addition table. Every permutation preserving addition fixes 1, the
only number that is never a sum of two cards, and successively fixes
each x+1. This argument includes the one-card deck.

## A lower bound from single swaps

A fact on x and x+1 **touches** a movable prime if it divides an endpoint.
A swap of two primes in the same block violates a fact exactly when
the fact touches one or both of them. Moving just one endpoint destroys
adjacency. If both are moved, their displacements have opposite signs
since consecutive numbers cannot share a prime.

Every block of size r must therefore have at least r−1 different primes
touched. Let D sum these requirements. Credit each of the required
primes to one fact touching it. A fact can earn at most two credits.
Let L be the maximum number of two-prime facts with disjoint prime
supports that collectively leave at least one prime unused per block.
At most L facts can get double credit. Thus at least **D−L** facts
are needed. This bound for eliminating single swaps is tight in
general. Take a maximum packing and add one incident fact for each
remaining required prime. Any such prime has a neighboring card.

## Why eight fail at 82

The nonsingleton blocks are

| Possible right factors | Primes |
|---|---|
| 1, 2, 3, 4 | 17, 19 |
| 1, 2 | 29, 31, 37, 41 |
| 1 | 43, 47, 53, 59, 61, 67, 71, 73, 79 |

This gives 2! × 4! × 9! = 17,418,240 numberings. Eight facts must
each touch a different prime in the last row, since no consecutive
pair touches two of these odd primes. To touch three middle primes
at the same time, all three of the following pairs are compulsory.
They exhaust the possibilities with one endpoint in the last row
and the other a multiple of a middle prime.

```text
58 → 59       58 = 2 × 29
61 → 62       62 = 2 × 31
73 → 74       74 = 2 × 37
```

Now swap 31 with 37 and 61 with 73 simultaneously. The last two
arrows exchange places. Every other chosen pair is unchanged. In
particular 60 → 61 and 72 → 73 cannot be included because they would
reuse a last-row prime. The only other moved cards are 31 and 37
themselves, neither adjacent to a last-row prime. This proves the
obstruction for **every** set of eight passing the single-swap test.

Here is a matching upper certificate. Each entry x means x → x+1.

```text
eight     47  53  58  61  67  71  73  79
extra     72
```

The eight touch every required prime except one per row. Adding the
last fact fixes 73 because 72 is fixed. Then 74 fixes 37. The pair
61 → 62 can only stay or move to 73 → 74, now occupied. This fixes
31. For 58 → 59 the only candidate among twice a middle prime followed
by a last-row prime is 58 → 59 itself. Similarly 67 → 68 is forced
since 4 × 19 = 76 has predecessor 75 outside the last row. The
other arrows have fixed right endpoints. The remaining one prime
in each row is forced by bijectivity.

In fact there are exactly **80** eight-fact sets eliminating all single
swaps. Besides the three compulsory pairs, 67 → 68 is needed to touch
the first block while also touching the last. Choose four of the five
remaining last-row primes (43, 47, 53, 71, 79) and take either incident
arrow for each. Both neighbors of each are fixed by multiplication.
This gives 5 × 2⁴ possibilities. The same double swap survives them all,
and the same ninth fact 72 → 73 completes them all.

## Verifying the first difference

For n from 1 through 81 the program finds D−L facts forcing the full
numbering. It starts with disjoint pairs, fills remaining positions
with one-prime facts and propagates fixed images. If no alternative
adjacent pair can receive a clue, both endpoints are fixed. If a block
has only one unsettled prime it is fixed too. This is a sufficient
test. Failure to propagate is never used to prove impossibility.
For n = 82 the extra lower bound above is essential. The search for
upper certificates is not guaranteed to succeed at arbitrary n.

The following second checker takes only the witness lists from
`certify`. It computes the lower bound by covering actual violating
permutations. At 82 it adds the double swap. At each step it chooses
one remaining permutation and tries every fact excluding it. It checks
the upper bound by shrinking sets of numerical images using successor,
multiplication and injectivity. Single swaps already give every possible
image of an individual card, by the one-movable-factor property.
Run in `research/`.

```python
from functools import cache
from itertools import combinations
from successor_clues import certify

def verify(n):
    primes = [p for p in range(2,n+1) if all(p%d for d in range(2,p))]
    swaps = [{p:q, q:p} for p,q in combinations(primes,2) if n//p == n//q]
    if n == 82:
        swaps.append({31:37, 37:31, 61:73, 73:61})

    def image(x, d):
        return next((x//p*q for p,q in d.items() if x%p == 0), x)

    masks = {sum(1 << i for i,d in enumerate(swaps) if image(x,d)+1 != image(x+1,d))
             for x in range(1,n)}

    @cache
    def cost(left):
        if not left:
            return 0
        return 1 + min(cost(left & ~m) for m in masks if m & (left & -left))

    clues = certify(n)[1]
    assert cost((1 << len(swaps))-1) == len(clues)
    # Candidate images of each card, using only multiplication and adjacency.
    possible = {x: {image(x,d) for d in swaps} | {x} for x in range(1,n+1)}
    while True:
        before = sum(map(len, possible.values()))
        for x in clues:
            possible[x] &= {y-1 for y in possible[x+1]}
            possible[x+1] &= {y+1 for y in possible[x]}
        for p in primes:
            for i in range(1,n//p+1):
                if len(possible[i]) == 1:
                    possible[p] = {v for v in possible[p] if i*v in possible[i*p]}
                    possible[i*p] &= {i*v for v in possible[p]}
        fixed = {x for x,v in possible.items() if v == {x}}
        for x in possible:
            possible[x] -= fixed-{x}
        if before == sum(map(len, possible.values())):
            assert len(fixed) == n
            return len(clues)

print([verify(n) for n in range(1,83)])
```

## SK and the finite checks

The host computes the blocks, searches for clues and proves uniqueness
by propagation. For n ≤ 8 all raw bijections are independently checked,
and for n ≤ 12 all clue counts below the optimum are excluded by
enumerating sets of facts. In `python3 -B research/successor_clues.py`,
SK evaluates the successor and equality tests, using multiplication
for cards containing a movable prime with a cofactor. At n = 26 the
two clues are tested against all 12 numberings. At 82 the nine clues
are tested against the identity, all 43 single swaps and the specified
double swap. Each closed comparison selects one of two fresh atoms.
The 429 observations use at most 1,955 contractions each, with a
500,000-step budget and exhaustion treated as unknown. The proof
covers the full group without replaying millions of numberings.
