# Two divisor sums can identify the integer itself

[Interactive examples](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-moments) ·
[Code](divisor_moments.py) · [Inverting a single sum](inverse_sigma.md) ·
[What divisor counts forget](prime_scan.md)

## Change what the reader does

A hidden positive integer n supplies a function. For a positive integer k,
we distinguish two possible functions.

$$
M_n(k)=\sum_{d\mid n}d^k, \qquad
P_n(k)=\sum_{d\mid n^k}d.
$$

Both return the ordinary sum of divisors b = σ(n) at 1. At 2 they need
not agree. For n = 6 the first returns 1+4+9+36 = 50 and the second
returns 1+2+3+4+6+9+12+18+36 = 91. The decoder gets access to **one**
of these functions with its convention known, and cannot inspect n.

For either function two adaptive queries suffice to recover n exactly.
Once n is known, ordinary integer factorization can name the primes.
The SK output here is n. We do not include the cost of factoring it.
The guarantee concerns the number of distinct queries, with unrestricted
answer size. We do not claim that every single fixed k fails to identify
n by every possible method.

## How to choose the second moment

For M, ask for b and choose k as follows.

* If b ≤ 11, take k = 2.
* Otherwise take the first k ≥ 3 with $b\le 3k2^{k-1}$.

Read q = Mₙ(k) and return the unique integer a with
$a^k\le q < (a+1)^k$. For example, 6 and 11 both have b = 12.
The rule chooses cubes, giving 252 and 1,332. Their integer cube roots
are 6 and 11. Squares alone give 50 both for 6 and for 7.

### Why the factor 3 works

Pair every divisor with n divided by it. Put

$$
A=\frac{b}{n}=\sum_{d\mid n}\frac1d,\qquad
T_k=\frac{M_n(k)}{n^k}-1=\sum_{d\mid n,\ d>1}d^{-k}.
$$

We first prove $12T_3\le A$. Reserve the contribution 1 from d = 1
on the right. For d > 1 the excess on the left is $12/d^3-1/d$.
It is 1 at 2, 1/9 at 3, −1/9 at 6 and negative at every d ≥ 4.
When both 2 and 3 occur, **6 must occur too**, canceling the extra
1/9. With either missing, the reserve of 1 suffices on its own.
Equality occurs for n = 2 and 6.

For k ≥ 3 each summand is at most $2^{3-k}$ times its value at 3.
It follows that

$$
T_k\le \frac{A}{3\cdot 2^{k-1}},\qquad
n^k\le M_n(k)\le n^k+\frac{b\, n^{k-1}}{3\cdot 2^{k-1}}.
$$

Under the chosen threshold the upper bound is at most
$n^k+kn^{k-1}<(n+1)^k$. For b ≤ 11, n ≤ b leaves only
1, 2, 3, 4, 5 and 7 after checking the first sum. Their sums of
squares are 1, 5, 10, 21, 26 and 50. All give the right integer root.

### How close is this threshold to the best one for this readout?

Let F(k) be the least b = σ(n) of an input on which the integer k-th
root of Mₙ(k) fails. The safe initial interval ends at F(k)−1. Individual
larger b can still work. At k = 3, n = 26 gives 19,782 ≥ 27³.
This defeats rounding down at that k. It does not show that every
decoder using the first sum and the cube sum would fail.

| k | Guaranteed through | F(k) | Witness n |
|---:|---:|---:|---:|
| 2 | 11 | 12 | 6 |
| 3 | 36 | 42 | 26 |
| 4 | 96 | 114 | 74 |
| 5 | 240 | 252 | 166 |
| 6 | 576 | 594 | 394 |
| 7 | 1,344 | 1,374 | 914 |
| 8 | 3,072 | 3,096 | 2,062 |
| 9 | 6,912 | 6,930 | 4,618 |
| 10 | 15,360 | 15,444 | 10,294 |
| 11 | 33,792 | 33,822 | 22,546 |
| 12 | 73,728 | 73,782 | 49,186 |

The program adds divisor powers directly through n = 75,000, minimizing
the **first answer** over failures. Each displayed minimum is at most
75,000. A larger untested n has b ≥ n, so cannot improve any minimum.

**Asymptotic bound.** In fact $F(k)/(3k2^{k-1})\to 1$.
The lower bound was proved above. For the other direction fix ε > 0.
By the [prime number theorem, as proved in Zagier's exposition of
Newman's proof](https://www.ms.uky.edu/~sohum/ma330/files/manuscripts/newman_prime_no_thm.pdf),
for all sufficiently large k there is a prime p between
$(1+\varepsilon)k2^{k-1}$ and $(1+2\varepsilon)k2^{k-1}$.
This uses just the existence of primes in fixed relative intervals.
Take n = 2p. Its first sum is 3(p+1). Since n/2 is a divisor,

$$
\frac{M_n(k)}{n^k}\ge 1+2^{-k},\qquad
(1+1/n)^k\le \exp\left(\frac{2^{-k}}{1+\varepsilon}\right)<1+2^{-k}
$$

for sufficiently large k. The strict inequality follows from
$(e^t-1)/t\to 1$. Thus n fails. Divide 3(p+1) by the guaranteed
threshold, take the upper limit and let ε decrease to zero.
The same divisor n/2 gives failures for any fixed k ≥ 2 by taking
a sufficiently large even n. The proof does not require the smallest
witness always to be twice a prime.

## If the power is taken before listing divisors

For P the first answer itself can be the next exponent. Return the
integer b-th root of Pₙ(b). The case n = 1 is immediate. For n ≥ 2,
each prime p dividing n contributes at least 1+1/p to b/n and less
than the infinite geometric sum $1/(1-1/p)$ to $P_n(b)/n^b$.
Consequently

$$
\frac{P_n(b)}{n^b}<\frac bn\prod_{p\mid n}\frac{p^2}{p^2-1}
\le \frac bn\prod_{j=2}^n\frac{j^2}{j^2-1}
=\frac bn\frac{2n}{n+1}<\frac{2b}{n}.
$$

Write x = b/n. The first three terms of the binomial expansion of
$(1+1/n)^b$ give at least $1+x+x^2/2-x/(2n)>2x$, because
$1-5x/4+x^2/2$ is positive. Together with the divisor nᵇ itself,
this proves $n^b\le P_n(b)<(n+1)^b$. This version can force
much larger answers. For n = 4 it uses 32,767 while M uses 21.

## Realization in pure SK

Let r be a [factorization record](prime_readings.py) applying a reader
to each prime and exponent, then multiplying the results. The earlier
[Block](inverse_sigma.md) computes $1+p+\cdots+p^e$. Church application
`v p` represents p to the power v for positive v, and `B v e`
represents v times e. `LE` uses [cancellation](number_order.py) with
boolean results. `N` is successor. Brackets indicate abstraction at
build time. All definitions expand to S, K and application.

```text
Moment := [r v] r ([p e] Block (v p) e)
Power  := [r v] r ([p e] Block p (B v e))

Seek   := [g b v u] LE b (B v u) v (g g b (N v) (B 2 u))
Pick   := [b] LE b 11 2 (Seek Seek b 3 12)
Walk   := [g v q a] LE (v (N a)) q (g g v q (N a)) a
Root   := [v q] Walk Walk v q 1
Use    := [d v] Root v (d v)
Solve  := [c d] Use d (c (d 1))

Solve Pick (Moment r)
Solve I    (Power r)
```

The same `Solve` takes the choice of power as an argument. In the
second line I passes the first answer through unchanged. Positive
inputs guarantee that the root scan starts at a valid lower bound.
Both loops terminate mathematically because their thresholds increase
without bound. A finite evaluator can still run out of resources.

## What remains if the divisors are just a bag of numbers?

Replace the divisors by any nonempty finite multiset of positive
integers, with repetitions. Let m be its maximum, b its sum and
$Q(k)=\sum_i a_i^k$. The **same** `Solve` finds m. For example, take

```text
Bag222 := [v] Add (Add (v 2) (v 2)) (v 2)
Half   := [b] N (Div b 2 K)
```

Here `Div b 2 K` selects the quotient. `Half` returns one more
than that quotient. For the bag (2, 2, 2), b = 6. The divisor-specific
`Pick` chooses squares, so Q = 12 and the integer root gives 3.
That is a counterexample to extending the fast rule to arbitrary bags.
`Half` chooses fourth powers, so Q = 48 and the result is 2.
`I` also works, using sixth powers and Q = 192.

**Proof for every bag.** For positive k,
$m^k\le Q(k)\le b m^{k-1}$. If k = 1 and b = 1 the result is
immediate. For k ≥ 2, the minimum of $(x+1)^k/x^{k-1}$ over
positive real x occurs at x = k−1, by differentiation. Its value
$k(1+1/(k-1))^{k-1}$ is at least 2k by the binomial theorem.
Both `Half` and `I` give 2k > b. Thus $Q(k)<(m+1)^k$.

### Why the range falls from exponential to linear

Let G(k) be the least sum of an arbitrary bag for which the integer
root fails. Then $G(k)/k\to 3/\log 3$, with natural logarithms.

* For the upper bound take three equal entries of size
  $m=\lceil 1/(3^{1/k}-1)\rceil$. Now $(m+1)^k\le 3m^k$.
  This gives the claimed upper limit.
* Take a least failing bag for each k. Its sum b is O(k) by the first
  part. Write x = k/m. The inequalities
  $e^{x/2}\le (1+1/m)^k\le b/m=O(x)$ show that x stays bounded,
  and m ≤ b keeps x away from zero. The first inequality uses
  $\log(1+1/m)\ge 1/(m+1)$. Count the h entries at least
  $(1-1/\sqrt{k})m$. Their number is bounded since b/m is bounded.
  After division by $m^k$, all other entries together contribute at
  most $(b/m)(1-1/\sqrt{k})^{k-1}=o(1)$. Thus
  $\exp(x+o(1))\le h+o(1)$, so h ≥ 2 for large k and
  $x\le\log h+o(1)$. Hence $b/k\ge h/\log h-o(1)$.
  The minimum over integers h ≥ 2 occurs at 3, by differentiation
  and comparing 2 and 3. This gives the matching lower limit.

At k = 12 the first failure among bags has total 33, compared with
73,782 for divisor lists. To check the finite bag minimum, fix m
and a sum. Moving a unit from a smaller positive entry to a larger
one below m increases the power sum for k > 1. Drop empty entries.
The maximum is attained by as many copies of m as possible and at
most one smaller remainder. Divide $(m+1)^k$ by $m^k$ to get the
number of full copies and a gap. The smallest last entry is the
ceiling k-th root of the gap, possibly zero or m. It suffices to
scan m up to 6k since three copies of 2k already fail by
$(1+1/(2k))^k<e^{1/2}<3$.

```sh
python3 -B - <<'PY'
def first_bad(k):
    best = 3*(2*k)  # a loose initial cap, tightened below
    winner = None
    for m in range(1, best+1):
        copies, gap = divmod((m+1)**k, m**k)
        lo, hi = 0, m
        while lo < hi:
            mid = (lo+hi)//2
            if mid**k < gap:
                lo = mid+1
            else:
                hi = mid
        b = copies*m + lo
        if b <= best:
            best, winner = b, (m,copies,lo)
    assert winner
    return best,winner

for k in range(2,13):
    print(k,*first_bad(k))
PY
```

The following separate replay checks all 44 bags of total at most
seven. `Half` succeeds in at most 286,744 contractions. Five `I`
replays exceed the same 2,500,000-step budget. The comparison counts
the full term each time and includes the cost of computing `Half`.

```sh
PYTHONPATH=research python3 -B - <<'PY'
from itertools import combinations_with_replacement
from divisor_moments import I, PICK, SOLVE, abstract, app, numeral, read
from natural_numbers import K, NEXT, PLUS, TWO
from number_division import DIV
HALF = abstract('b', (NEXT, app(DIV, 'b', TWO, K)))
from sk_engine import BudgetExhausted

def bag(xs):
    body = ("v", numeral(xs[0]))
    for x in xs[1:]:
        body = app(PLUS, body, ("v", numeral(x)))
    return abstract("v", body)

tested = peak = 0
for size in range(1, 8):
    for xs in combinations_with_replacement(range(1, 8), size):
        if sum(xs) > 7:
            continue
        fast, cost = read(app(SOLVE, HALF, bag(xs)), 2500000)
        assert fast == max(xs)
        peak = max(peak, cost)
        tested += 1
        try:
            value, steps = read(app(SOLVE, I, bag(xs)), 2500000)
        except BudgetExhausted:
            print("unknown", xs)
            continue
        assert value == max(xs)
print(tested, peak)
xs = (2, 2, 2)
for rule in (PICK, I, HALF):
    print(read(app(SOLVE, rule, bag(xs))))
PY
```

## Reproduction and limits

Run `python3 -B research/divisor_moments.py`. The host provides the
factorization record. SK evaluates the reader, chooses the second power
and performs all comparisons in the root scan. The test reads the
result on fresh symbols f and x. Separate observations of intermediate
values serve as checks. The decoder was written by hand. The proofs
are external mathematical reasoning, with no claim of novelty.

* The host checks M through 75,000 and P through 120 by integer arithmetic.
  The threshold table uses a separate divisor sieve.
* Two SK traversals check the combined terms at n = 1 through 15 for M
  and 1 through 5 for P, plus `Pick` at and next to every threshold
  from 2 through 9. `Moment`, `Power`, `Pick`, `Root` and `Solve` have
  39, 53, 542, 331 and 349 leaves respectively before inputs.
* For n = 6 and 11 the M decoder takes 65,897 and 202,789 contractions
  including readout. The P decoder at n = 4 takes 2,155,174. Counting
  distinct queries does not count repeated evaluation of the same term.
  Preliminary runs of M at n = 16, 18, 20 and 22 through 27 and P at
  n = 6 were unknown at 2,500,000 contractions. These are not
  counterexamples to the arithmetic bounds.
