# How many different primes does an abundance test need?

[Experiment](power_marks.py) · [First example](../book/en/primes.md#power-marks) · [Squarefree case](abundant_marks.md)

Keep divisibility on the unlabeled positive integers. A point n is marked
when the sum of its positive divisors exceeds 2n. Supply this bit for every
point with at most k distinct prime divisors. This time exponents are unrestricted.

* With k = 3 even perfect data cannot distinguish 857 from 859.
* With k = 4 every ordered pair of primes p < q with sufficiently large p
  can be distinguished, even after finitely many arbitrary bit flips.
  Exact certificates also cover every p up to 100,000 and every larger q.
* Some fixed finite k works for **all** primes with finitely many errors.
  The proof does not give its value. Whether four always suffice is left open.
  In the squarefree-only model no finite k works.

## A comparison that survives different exponents

Write $A(n)=\sigma(n)/n$. It multiplies on coprime arguments by expanding
the divisor sum. For any prime r and positive exponent e,

$$1+1/r\ \le A(r^e)=1+1/r+\cdots+1/r^e < 1+1/(r-1).$$

Consequently for distinct primes p and q, seeing a mark on $mp^i$ and
none on $mq^j$ implies p < q whenever m contains neither. Indeed if p > q
the upper bound for p is at most the lower bound for q. No equality of
exponents is required. These products are joins in the divisibility order.

For $A(m)<2$ put $T(m)=A(m)/(2-A(m))$. If

$$p<T(m)\le q-1,$$

every positive i and j gives this vote. For odd p it suffices to hit
$(p,p+1]$ and avoid q in m. A base with at most k−1 prime divisors is allowed.

To tolerate unknown finite errors, require a single admissible m with
votes arbitrarily far up **both** prime-power chains. Formally, for any
given powers of p and q choose strictly higher powers on the respective
chains giving a vote. This only uses divisibility, atoms and the supplied
bits. True witnesses persist above the last errors. For a false comparison
take both starting powers above every corrupted point on their respective
queries. This is a definability argument, not a finite stopping rule.

## Three axes fail even if every exponent is visible

Swap p = 857 and q = 859 in every factorization. This preserves divisibility.
A changed answer would have to involve at least one of them. Odd products
in question have ratio below $(3/2)(5/4)(857/856)<2$.
For even products let $2^a$ be the exact power of two and $d=2^{a+1}-1$.
Then $A(2^a)=2d/(d+1)$. If d > q, either tested prime already forces a mark.
Otherwise d ≤ 511, so one odd prime alone cannot suffice even at its limit.

The remaining shape is $2^a x^i r^j$ with x one of p and q. The other odd
prime r may itself be the other member of the pair. In that case r stands
for its value **before** the swap and we must also consider the changed
value. For a fixed r, a mixed outcome requires

$$(1+1/q)(1+1/r)\le (d+1)/d < (p/(p-1))(r/(r-1)).$$

Also r ≤ d forces a mark in both cases if r is fixed. Thus the only
possible integer windows for a fixed r are

$$\max(d+2,\lceil d(q+1)/(q-d)\rceil)\le r <
(d+1)(p-1)/(p-d-1).$$

| d | possible integers |
|---|---|
| 3, 7, 15 | none |
| 31, 63, 127, 255 | 33, 69, 150, 364 respectively |
| 511 | 1263 through 1270 |

None is prime. If both p and q occur, the ratio of the odd part lies
between $(1+1/q)^2$ and $(p/(p-1))^2$ before and after the swap. For
d ≤ 255 the upper endpoint is below 256/255. For d = 511 the lower
endpoint exceeds 512/511. This handles swaps of unequal exponents too.

## Four axes and two successive approximations

The base $2^5\cdot73\cdot1021$ has cutoff 16317/19. It distinguishes
the single primes but already fails for $859^2$. Instead take
$m=2^6\cdot151\cdot12889$. Its cutoff 15551785/18127 lies strictly between
857 and 858. This separates all powers. The experiment feeds exponents
1, 2 and 3 to the [existing SK majority term](abundant_marks.md) and checks
all six possible single errors as well as the clean case.

For the general bound set $b=1+1/(p+1/2)$. We want $A(m)$ very close
to $2/b$. Choose a power of two with $p/8\le d\le p/3$ as above, possible
for sufficiently large p since successive d's satisfy $d'=2d+1$.
The remaining multiplicative factor needed is
$1+u=(1+1/d)/b$, with $u$ bounded above and below by positive constants
times $1/p$.

Use the [Baker–Harman–Pintz prime interval theorem](https://doi.org/10.1112/plms/83.3.532).
For sufficiently small positive u choose a prime r between
$x+x^{0.53}$ and $x+2x^{0.53}$, where $x=1/u$. The cited exponent 0.525
suffices by applying the theorem at the left endpoint. The interval
also contains enough primes to avoid any fixed number of exclusions,
by using disjoint subintervals. Then

$$u'=\frac{1+u}{1+1/r}-1=\frac{r-x}{x(r+1)}=\Theta(u^{1.47}).$$

Repeat with $u'$ to choose s. Avoid p, q and earlier primes. The remaining
relative shortfall is $O(p^{-1.47^2})=o(p^{-2})$. For $m=2^a r s$ this
means $2/A(m)-1=1/(p+1/2)+o(p^{-2})$. Taking reciprocals gives
$T(m)=p+1/2+o(1)$, in the desired interval eventually. The threshold
is uniform in q because at most a fixed number of primes were excluded.

**Why some finite k suffices.** Only finitely many smaller odd p remain.
For each, take two disjoint squarefree bases with cutoffs strictly between
p and p+1 avoiding p. The [finite avoidance argument](abundant_marks.md)
applies to the nonempty open interval of ratios between
$2p/(p+1)$ and $2(p+1)/(p+2)$. One base avoids any specified q.
For p = 2 take m = 5 or 7 avoiding q. Then $A(2^3)A(m)>2$ and
$A(q^j)A(m)<(3/2)(6/5)<2$. Taking the maximum of finitely many required
support sizes, including the tested prime, proves the assertion.

## Reproduction and limits

Run `python3 -B research/power_marks.py`. The finite search uses a sieve
through two million. For d < p, choose r just above $d(p+1)/(p-d)$ so
$T(2^a r)=u/v=d(r+1)/(r-d)<p$. The next prime s must satisfy
$s\ge u(p+2)/((p+1)v-u)$ to bring the cutoff down to at most p+1
from the high side. The code conservatively tries strictly larger primes,
then checks both endpoints exactly. It tries up to 32 choices of r and
five of s per d, with a separate one-prime extension when d = p.
Failure of these budgets would be inconclusive. All 9,591 odd primes
through 100,000 have two verified bases disjoint in their odd factors.
Both may share 2 since q is odd. The proof for large p supplies no
numerical overlap with that range.

The host chooses bases and computes the marks. SK only checks the votes.
The all-exponent inequalities and asymptotic argument are external proofs.
No claim of priority is made.
