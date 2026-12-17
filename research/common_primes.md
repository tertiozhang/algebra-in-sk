# What pairwise divisor counts miss

Let r ≥ 2 positive **squarefree** integers be hidden. We may choose nonnegative
integer weights w₁,…,wᵣ and learn the exact divisor count of the product of
the inputs raised to those powers. The target is the number of distinct primes
dividing every input. We cannot inspect the inputs or obtain prime names.

* Even all questions that omit at least one input can be insufficient.
* Starting with no prior answers, **one** question suffices. Its least possible
  total weight is p−1, where p is the first prime strictly greater than r.
* For three inputs the weights (1,1,2) attain the minimum. If the pair
  profiles are already known, (1,1,1) suffices as an additional question.

These are statements about access to information. Total weight counts copies
of the hidden integers, not SK contractions, bit complexity or elapsed time.

## The first collision in a small search

For a pair, [two well-chosen questions](shared_primes.md) recover its full
exponent profile up to prime renaming. Can the renamings for three pairs
be made consistent? Consider these possibilities.

| Box | x | y | z | Shared by xy, xz, yz respectively | In all three |
|---|---|---|---|---|---|
| A | 2·3 | 2·5 | 3·5 | 2, 3, 5 | none |
| B | 2·3 | 2·5 | 2·7 | 2, 2, 2 | 2 |

Every pair has exactly one prime of each type (1,0), (0,1), (1,1).
Any powers i,j of that pair give (1+i)(1+j)(1+i+j) divisors. The answers
agree even if each next question depends on earlier ones. Knowing the
actual names of the primes in every pair would remove this ambiguity.

The program grouped triples 1 ≤ x ≤ y ≤ z ≤ 50 by the three ordered pair
profiles, ignoring prime names separately in each pair. It found the first
conflict in increasing z at (6,10,14) and (6,10,15). The bounds, ordering,
profile representation and grouping criterion were chosen by hand.

## Why all proper projections can fail for any r

Make one model with a different prime for each **nonempty even-sized**
subset of positions and another with one for each **odd-sized** subset.
Place each prime in precisely those positions. An empty product is 1.

Drop a position. For each nonempty subset of the remaining positions, its
two extensions (include the dropped position or omit it) have opposite
parities. Exactly one prime of each model projects onto that subset.
Primes disappearing from the projection contribute a factor of 1.
So omitting even one input yields identical answers for all weights. Only
one model contains a prime for the full set. The triangle and star above
are the two constructions at r = 3.

## A question with a built-in prime marker

For each prime, let S be the positions containing it. It contributes
`1 + sum(wᵢ for i in S)` choices of exponent to a divisor. Take r−1 weights
equal to 1 and the last equal to p−r, so all are positive and sum to p−1.
A full-set prime contributes p. Any other prime contributes a positive
integer less than p. Therefore the number of times we can divide the
answer by p exactly is the desired count.

For r = 3 use x y z². Box A gives 3·4·4 = 48, box B gives 5·2·2·3 = 60.
Only the second number is divisible by 5, and only once. A repeated
example (6,6,6) gives 25 and returns 2.

## Why a lighter single question cannot work

We assume no previous observations. A zero weight misses an input, so
consider only positive weights. Suppose their sum W is below p−1.
By [Bertrand's postulate, with a proof following Erdős](https://math.stanford.edu/~ksound/Math155W10/Bertrand.pdf),
p < 2r. Thus W < 2r. Also W+1 lies strictly between r and p and
is composite, say W+1 = ab with a,b ≥ 2.

Every integer from 0 through W is a subset sum of these weights. To see
this, sort them. If the first k weights cover 0 through their sum s,
the next extends the interval unless it is at least s+2. In that case

```text
W ≥ s + (r−k)(s+2) ≥ k + (r−k)(k+2) = 2r + k(r−1−k) ≥ 2r,
```

a contradiction. Start at k = 0. This is the same interval argument as
in [the first missing divisor sum](practical_numbers.md).

Now put one prime in every input. The answer is W+1. Alternatively, put
two different primes on proper subsets with sums a−1 and b−1. The answer
is also ab, but neither prime is common. The subsets may coincide or
overlap. The inputs are still squarefree. This disproves every smaller
one-question budget.

## Two limits worth keeping

**Prior pair profiles change the question.** For three inputs let A be
the sum of the three individual prime counts, P the sum of the three
pairwise intersection sizes and t the triple intersection size. Then
A−2P+3t primes occur once, P−3t twice, and t three times. Consequently

```text
D(1,1,1) = 2^(A−2P+3t) · 3^(P−3t) · 4^t.
```

With P known, count the factors of 3 in this answer and subtract that
count from P, then divide by 3. This recovers t. Without prior answers,
(2,2,2) and (2,3,1) both give 4 divisors at (1,1,1) but have different
triple intersections.

**Repeated prime factors break the marker.** For (4,1,2) the product
x y z² is 16. The answer 5 is also obtained on (2,2,2), which has one
common prime. The first input triple has none. It is a rejected control.
A single count cannot certify the squarefree promise.

## Replaying the terms

Run `python3 -B research/common_primes.py` or [compare the two boxes](https://tertiozhang.github.io/algebra-in-sk/#numbers/common-primes).
The host constructs closed SK divisor-count oracles from prime exponents.
The solvers receive the oracles, not the tables. The proof is external.
The following are hand-built terms using bracket abstraction, with
`DivMod` returning a quotient and remainder to a continuation. `Prime` is
the existing [trial division test](factorial_marks.py) for candidates ≥ 2.

```text
Strip  := [g p n] DivMod n p ([q r] r (K 0) (N (g g p q)))
Order  := Strip Strip
Seek   := [g n] Prime n n (g g (N n))
After  := [r] Seek Seek (N r)
Ask    := [r d p] Order p (d (Sub p r))
Common := [r d] Ask r d (After r)
Triple := [d] Order 5 (d 1 1 2)
```

`Order` requires a positive dividend and a divisor at least 2.
`Common r d` expects d(h) = D(1,…,1,h). `Triple` takes a three-argument
oracle. A tree reducer may recompute repeated subterms. Both interfaces
specify a single distinct oracle question. Neither tests the input promise.

The two reducers compare numeral actions on fresh f and x. The 5,456
sorted squarefree triples give 132 different anonymous profiles. Each is
replayed once, with the raw count checked against the factorization of
x y z² and the result against the prime count of the gcd. The general term
also runs on both boxes, on (6,6,6), and for r = 2 through 10 on a single
prime repeated r times. Host checks compare both parity projections through
r = 10. Through r = 100, 321 shorter positive weight lists remain after
sorting. For each the program checks that the two required proper subset
sums exist. These finite tests complement the proofs. No priority claim is made.
