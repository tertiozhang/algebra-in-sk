# Exact product answers from coprimality alone

[Book](../book/en/natural-numbers.md#coprime-cards) · [Experiment](coprime_cards.py) · [Previous experiment with divisibility](divisor_arrows.md)

Take a shuffled deck numbered 1 through n. Join two distinct cards
when their numbers have gcd 1. A query gives a nonempty list of cards,
possibly with repetitions. Under **one common numbering** multiply
their numbers and return the card bearing the result, or overflow if
it exceeds n. Which answers occur under at least one compatible
numbering?

For any fixed choice of the unit card, remove all its occurrences.
Zero or one remaining occurrence gives the unit or that single card,
respectively. With at least two remaining occurrences:

1. **Overflow is always possible.**
2. One minimum-product test determines whether a card is possible.
3. If the test passes, **every unused card carrying exactly the union
   of the input prime supports** is possible, and no other card is.

Unused means absent from the input list after stripping units.
The conclusions quantify over numberings separately for each query
and answer. They do not combine witnesses for different equations.

## What the graph tells us

The automorphism group of the coprime graph on this vertex set has
been studied by [Pan and Guo, 2019](https://link.springer.com/article/10.1007/s00373-019-02014-5).
We derive the structure needed here directly, then use it to answer
product queries. We make no priority claim.

A universal card meets every other card. These are precisely 1 and
the primes above n/2. A composite meets neither its smallest prime
factor nor all other cards, and a smaller prime misses its double.
Any universal card can be the unit, since permuting universal cards
preserves the graph. If self-coprimality is visible, exactly the unit
passes that test. If it is hidden, take the union of answers over
the possible units.

### Recovering the sets of prime factors

Fix a unit. Take R(1) empty. For every other card x, take R(x) to be
the set of its non-neighbors, **including x itself**. It is the union
of the sets of multiples of the distinct primes dividing x.

The inclusion-minimal nonempty rows are precisely the individual prime
multiple sets. Each such row occurs on the card for that prime.
Two distinct prime rows are incomparable, witnessed by the primes
themselves. Every row involving at least two primes strictly contains a
prime row. Thus the minimal rows containing x give its **support**,
the set of primes dividing x without multiplicities.

A prime row has size floor(n/p). Assign prime names to the rows in
decreasing order of size and increasing order of prime. Break ties
arbitrarily. As [proved for the multiplication table](successor_clues.md),
permutations among equally sized prime rows extend to permutations of
the whole deck that preserve multiplication. Indeed, primes p < q with
common quotient k satisfy k(p+1) ≤ n < (k+1)p, hence k < p. The only
cards involving p are ip with i ≤ k, and the whole collection can
exchange with iq. In particular a support can contain at most one
prime from any nonsingleton group and that prime occurs only once.

We can therefore fix **one** alignment of prime names without losing
any possible product answer. For a support S let V(S) be the increasing
list of numbers through n with exactly that support, and C(S) the
corresponding cards. All assignments of V(S) bijectively to C(S) are
possible, independently across S. Coprimality only tests disjointness.

### How many different multiplication tables?

Writing m(S) = |C(S)|, the number of multiplication tables on the
actual cards, with overflow distinguished, is

```text
unit marked      ∏_S m(S)!
unit hidden      (number of universal cards) × ∏_S m(S)!
```

After fixing the alignment, no two different assignments give the
same table. Otherwise the permutation between them would preserve
products and each prime support, fixing every prime and hence every
number. Different units give different tables because the identity
is recoverable from multiplication. For n = 12 the supports of 2, 3
and 6 give classes of sizes 3, 2 and 2, with all other classes singletons.
There are 24 tables with the unit marked and 72 without it. There are
144 compatible numberings in total because interchanging 7 and 11
does not affect products.

## One minimum and one overflow witness

Assume at least two nonunit occurrences. In each support class sort the
**distinct input cards** by decreasing occurrence count. Assign them
the smallest available numbers in ascending order. First, an unused
smaller number could replace a used larger one and reduce the product.
Second, if a < b and exponents i ≥ j then

```text
a^i b^j ≤ a^j b^i.
```

Swapping inverted pairs therefore proves minimality. Multiply the
chosen numbers with their multiplicities to get L. This requires no
search over permutations. For a threshold test one can stop once the
running product exceeds n.

If L > n, overflow is the only answer. Otherwise L has exactly the
union of the input supports. It strictly exceeds every assigned
nonunit input, so the number L has not yet been assigned to any input.
Assign it to **any** unused card of its support and complete the
remaining bijections freely. This proves both the exclusion and
attainability statements.

Finally, pick the smallest prime p present anywhere in the nonunit
inputs, choose an occurrence containing it and assign its card the
largest value M of its support. Then pM > n, since pM would otherwise
be an even larger value of the same support. Every other occurrence
has value at least p, even if the very same card recurs. Hence a
numbering producing overflow always exists. This witness usually
differs from the minimizing one.

## A four-card failure of independent substitution

With 1 marked, let A and B be the two cards carrying just the prime 2.
A² may return B, and B² may return A. Composing these two possibilities
would suggest A⁴ can return A. But the first requires A = 2 and the
second requires A = 4. The minimum is 16, beyond the four-card deck.
On eight cards with A, B, C carrying just 2, A³ can return either B or C.
A²B must overflow because its minimum is 2² × 4.

Here is an independent check of both examples. The card identifiers
are their numbers in one reference assignment. A permutation gives
a new number to each card. Zero denotes overflow.

```python
from itertools import permutations
from math import gcd, prod

def solve(n, *words):
    outcomes = [set() for _ in words]
    for a in permutations(range(2,n+1)):
        f = (0,1) + a
        if any((gcd(i,j)==1) != (gcd(f[i],f[j])==1)
               for i in range(2,n+1) for j in range(2,i)):
            continue
        for word, out in zip(words, outcomes):
            z = prod(f[x] for x in word)
            out.add(f.index(z) if z <= n else 0)
    return [sorted(s) for s in outcomes]

assert solve(4, (2,2), (4,4), (2,2,2,2)) == [[0,4], [0,2], [0]]
assert solve(8, (2,2,2), (2,2,4)) == [[0,4,8], [0]]
```

## Reproduction and scope

Run `python3 -B research/coprime_cards.py`. Python builds each graph,
recovers the prime rows, groups repeated inputs, assigns the smallest
bases and supplies the possible target list. The SK replay takes the
unmultiplied factors, multiplies them with `B`, compares the product to
the limit, and returns the entire target list or the empty list. No host
integer is read between multiplication and selection. The overflow
witness is a separate proof and is omitted from both lists.

- Through n = 8 compare degree-filtered graph matching against all
  permutations. Through n = 12 enumerate all compatible numberings
  independently of the prime-row method. For every possible unit,
  compare the distinct product tables and every input multiset of
  lengths 1 through 4 with the predictions. The table check compares
  counts, and the query check compares exact answer sets.
- For n = 16, 20, 32, 64, 100, 128 check support reconstruction on
  shuffled decks against gcd. These tests do not enumerate numberings.
- For n = 4, 8, 12 with the unit marked, replay all nonunit input
  multisets of lengths 2 through 4 in SK. The 1,706 list readings
  use at most 675 contractions each. The readout folds the list onto
  fresh symbols and checks the natural-number normal forms and list
  order. The budget is 500,000 steps per reading. Exhaustion is unknown.

The observations are finite checks. The proofs apply to any finite
initial segment and any finite product, assuming the graph promise.
