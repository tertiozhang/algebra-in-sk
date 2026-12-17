# Two divisor counts recover the prime exponents up to renaming

Two positive integers x and y are hidden. A question consists of nonnegative
integers i and j. The answer D(i,j) is the **exact number of positive divisors**
of xⁱyʲ. We can compute with answers and adapt the next question. We cannot
inspect the hidden numbers or test them for equality. The cost here counts
distinct oracle questions, with unrestricted exponent sizes. If x and y
are directly readable integers, this lower bound does not apply.

**Result.** Two questions suffice to recover the multiset of paired prime
exponents, including multiplicities. Even counting the distinct primes shared
by x and y requires two questions in the worst case. The SK implementation
takes a shortcut for this last task. It never needs to factor a polynomial.

## Why three obvious questions can lose to two chosen ones

| x, y | D(1,0) | D(0,1) | D(1,1) | Shared primes |
|---|---:|---:|---:|---|
| 6, 12 | 4 | 6 | 12 | 2 and 3 |
| 8, 12 | 4 | 6 | 12 | 2 |

For a lower bound we need to defeat **any** single question. Fix i,j > 0.
For a prime p take (pʲ,pⁱ) and (p^(2j),1). Both queried products are p^(2ij).
One pair shares p and the other shares nothing. If either exponent is zero,
compare (p,p) with (p,q) for a different prime q. The counts still agree.
This also covers (0,0).

## How to ask the second question

For each prime in the union of the supports, let (a,b) be its exponents in
x and y. The divisor can use this prime between 0 and ai+bj times, independently.
Therefore D(i,j) evaluates a polynomial

```text
P(u,v) = ∏ (1 + a u + b v).
```

1. Ask for B = D(1,1). If B = 1, both numbers are 1. Return the empty profile.
2. Let L be the number of binary digits of B, so 2^(L−1) ≤ B < 2^L.
   Ask for Q = D(B, B^L). Write Q in base B, units first, in blocks of
   L digits. Pad the high end of the final block with zeros if needed.

The sum of all coefficients is B. The constant is 1 and some other coefficient
is positive, so every coefficient lies between 0 and B−1. Every prime at least
doubles B. Hence the total degree is at most L−1. A monomial uⁱvʲ goes to
position i+Lj, with no overlap or carry. All the coefficients can be read off.
This is an application of Kronecker substitution. For background on the
packing technique see David Harvey, [Faster polynomial multiplication via
multipoint Kronecker substitution](https://arxiv.org/abs/0712.4046).
No claim of priority is intended.

## The two ends suffice for the count

The first block represents P(u,0). Its degree is the number of primes of x.
In the highest power of v we must choose bv from every factor with b > 0.
Only the factors with b = 0 can still contribute u. The last block therefore
has degree equal to the number of primes exclusive to x. Both polynomials
have strictly positive coefficients up to their degrees, since they are
positive multiples of products of factors 1+au with a > 0. Thus both
initial nonzero runs have length degree plus one. Subtract the last length
from the first. If there is only one row the difference is zero.

For both pairs above, B = 12, L = 4, B^L = 20736.

```text
 x, y         Q        first       middle       last        shared
 6,12     860772265    1 2 1 0     3 3 0 0      2 0 0 0     3 − 1 = 2
 8,12     860772133    1 3 0 0     3 3 0 0      2 0 0 0     2 − 1 = 1
```

There are at most L² digits in base B, hence at most L³ bits in Q. The
queried **product** can be vastly larger. In particular neither query
optimality nor the digit bound implies a wall-clock speedup for factoring.

## SK and host boundaries

Run `python3 -B research/shared_primes.py`. All terms in
[the experiment](shared_primes.py) are hand-built using bracket abstraction.
Numerals are compared by iteration on fresh f and x. Reductions use both
project reducers with no shortcut rules.

* `SHARED` takes a closed SK oracle on Church numerals. It computes the first
  question, checks the unit case, computes L by repeated division by two,
  and builds the second question. For positive B, applying Church L to B
  computes B^L. It obtains the first block by remainder, the last by repeated
  quotient, and counts their base-B widths. The host supplies the oracle
  from the exponents. Five small cases replay end to end. A plain tree
  evaluator can reevaluate the same question. The proof counts the queries
  in the mathematical procedure, not the number of copies of a subterm.
* For the disjoint primes 2 and 3, the direct Church computation exceeded
  two million contractions. A larger attempt exhausted the native workspace.
  Both are unknown results on that path.
* `PACKED` receives all rows of Q as Scott lists of Church digits. The host
  simulates the oracle using exponents, chooses the questions, and formats
  the answer by repeated integer division. SK selects both rows, finds the
  two runs, and subtracts. The two examples above take 877 and 746 contractions
  respectively, excluding host work. The [interactive version](https://tertiozhang.github.io/algebra-in-sk/#numbers/shared-primes)
  uses this interface. The audit compares all 10,000 ordered pairs from 1 to
  100 with an independent sieve and a gcd test. The unit pair stops early.
  Identical packed inputs share one replay, leaving 614 distinct SK inputs.

## Recovering the complete profile

The recovered grid gives P(z,Bz) = ∏(1 + (a+Bb)z). Its roots, counted with
multiplicity, determine the positive integers a+Bb. Since a < B, remainder
and quotient recover each ordered pair (a,b). Conversely, renaming the primes
preserves every possible answer. Even unlimited questions cannot tell those
names apart. This proves the precise information boundary.

Here is a separate host check, **not** part of the SK decoder. Try dividing
by each possible linear factor, retaining repetitions. The coefficient of z
is the sum of the slopes and bounds every candidate.

```sh
PYTHONPATH=research python3 -B - <<'PY'
from shared_primes import blocks, query, factors
from functools import cache

@cache
def profile(base, answer):
    if base == 1:
        return ()
    cols = [0] * base.bit_length()
    for j, row in enumerate(blocks(base, answer)):
        for i, val in enumerate(row):
            if val:
                cols[i+j] += val * base**j
    while not cols[-1]:
        cols.pop()
    result = []
    for slope in range(1, cols[1]+1):
        while len(cols) > 1:
            quotient = [1]
            for v in cols[1:]:
                quotient.append(v - slope * quotient[-1])
            if quotient.pop():
                break
            cols = quotient
            result.append((slope % base, slope // base))
    assert cols == [1]
    return tuple(sorted(result))

tables = [dict(factors(n)) for n in range(1,101)]
for x in tables:
    for y in tables:
        pairs = sorted((x.get(p,0),y.get(p,0)) for p in x.keys() | y.keys())
        assert profile(*query(pairs)) == tuple(pairs)
print(profile(12,860772265), profile(12,860772133), profile.cache_info())
PY
```
