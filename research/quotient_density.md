# Every fixed pair separates, yet we can omit about 7.2% of the cards

[Two cards](../book/en/natural-numbers.md#quotient-density) · [Reproduce the bounds](quotient_density.py)

Keep all coprimality tests and allow multiplication with detectable overflow on
1 through n. Write C(n) for the minimum number of finite classes, excluding
the one overflow class. By the [classification](coprime_quotient.md), x and y
can share a class exactly when they have the same set of prime divisors and
the same integer quotient on dividing n by the card.

For any two fixed cards x < y the gap n/x − n/y eventually exceeds one,
so they eventually stay apart. Nevertheless we obtain

```text
0.92765773188506 ≤ lim C(n)/n ≤ 0.92844792501455.
                    n→∞
```

These are bounds on a limit. They give no threshold for finite n. The saving
counts how many cards we can omit if we store one per class. It does not
measure storage bits, reduction time or the proportion of matching pairs.

## Mark one card at a time

Mark every card except the largest in each class. There are n − C(n) marks,
even in classes with more than two members. Write each x uniquely as

```text
r = product of the distinct primes dividing x,    x = r t.
```

Thus r is square-free, and all primes of t divide r. The empty product is 1.
A larger card with exactly the same prime divisors must be y = r u, where
u > t and every prime of u divides r. Take the **first** such u. Quotients
decrease weakly as the card increases. If this y fails to share a positive
quotient with x, every later candidate fails too.

The common quotient is q ≥ 1 exactly when

```text
q y ≤ n < (q+1) x.
```

For 18 and 24 the possible limits are 24–35 and 48–53. In general the
interval is nonempty only for q(u−t) < t. We need only t < u < 2t. If
none qualify, give this pattern weight zero. Otherwise put z = x/n.
For the chosen u the disjoint ranges are

```text
1/(q+1) < z ≤ t/(q u),         1 ≤ q ≤ k = floor((t−1)/(u−t)).
```

Their total length is

```text
W(t,u) = ∑ [ t/(q u) − 1/(q+1) ] = k/(k+1) − (u−t)/u · H_k,
H_k = 1 + 1/2 + … + 1/k.
```

W decreases with u, since each interval can only shrink or disappear.

## From interval length to density

Write A = ∏ₚ(1−1/p²) = 1/∑ⱼ≥₁ 1/j², by unique prime factorization.
Square-free numbers have density A. Among them any **finite** set of
prime divisibility tests has independent answers, with probability
1/(p+1) of including p. This is the finite case of
[Ron Brown, Theorem 1.1](https://arxiv.org/pdf/2102.06127#page=1).

Here is the argument needed here. Exclude multiples of p² for each
prime up to a cutoff containing all tested primes. Of the p²−1 remaining
residues, p−1 contain p. The Chinese remainder theorem multiplies these
fractions. Among integers up to X the fraction lost to any square of a
prime above the cutoff is at most the sum of 1/j² beyond the cutoff,
which tends to zero.

For fixed t, the x of this form therefore have density

```text
d_t = A / b_t,       b_t = t ∏_{p dividing t} (p+1).
```

The factor 1/t comes from counting r up to n/t. Condition on all primes
of t being present. Draw the remaining prime answers with the above
weights and let U be the first admissible u in (t,2t). This uses only
finitely many primes. Set W = 0 if U is absent. For each pattern, counting
r in (a n/t, b n/t] takes the difference of two counts with the same
density. After division by n the contribution thus contains exactly the
factor (b−a)/t. Summing the intervals, the limiting fraction of **all**
cards marked at this t is d_t E[W(t,U)].

Example: t = 2 forces 2 into r. Only u = 3 can work, with probability
1/4. Its interval is (1/2, 2/3]. Thus the contribution is
(A/6)(1/4)(1/6) = A/144. For r = 6 this is the pair 12 and 18.

## Why the limit exists

The densities exhaust all the mass, since the series has nonnegative terms and

```text
∑ₜ 1/b_t = ∏ₚ (1 + ∑_{j≥1} 1/[pʲ(p+1)])
         = ∏ₚ (1 + 1/(p²−1)) = 1/A.
```

For any finite selection of t, the upper limit of the remaining marked
fraction is at most the limiting fraction of *all* unselected cards,
1 − ∑selected d_t. This bound tends to zero along increasing selections
covering all t. No uniform rate for the individual densities is required.
Consequently

```text
lim C(n)/n = 1 − ∑ₜ d_t E[W(t,U)].
```

Any fixed finite collection of cards eventually splits into singletons
within that collection. As n increases, new cards keep entering the
intervals above. This explains how the two conclusions coexist.

## Computing a rigorous interval

Run `python3 -B research/quotient_density.py`. The program uses integer
bounds throughout. It keeps t ≤ 24000 with b_t ≤ 6000000, prioritizing
large contributions. It proves lower bounds separately for the fractions
kept and marked. Subtracting the latter from one gives the upper bound
for the fraction kept. At most 0.00053122746362 of the total mass is
unassigned by the lower bounds on the selected d_t alone.

* Each u asks for the primes of u missing from t. Stop after the first
  empty request. If the next event needs just p, take its width with
  probability 1/(p+1). On failure discard every later event requiring p.
  For a request of several primes, condition on the smallest, removing
  it from requests on success and dropping dependent events on failure.
  This keeps shared prime choices consistent.
* For b_t up to 100000, up to 500000 and above, respectively, allow 5, 2
  and 0 levels of multi-prime splits. At the cutoff ignore remaining
  multi-prime requests for a lower bound. An earlier success only increases
  the width. For the upper bound add each skipped width times its event
  probability, even if the events overlap, and cap at 1. This bounds the
  possible increase pointwise before taking expectations.
* One unit is 10⁻¹⁴. Round each term of the first 100000 terms of the
  reciprocal-square sum up (one unit above its floor), bound its tail
  by 1/100000, and round the reciprocal down. The harmonic sum of k
  rounded-down terms misses by at most k units. The two floors in the
  width difference cost at most one further unit in either direction.
  Round weighted averages outwards and the final lower contributions down.

`audit` enumerates complete prime patterns with rational weights for
t = 1,…,15 and compares the marked cards with direct classification for
n = 1,…,300. `replay` reads both quotients and tests equality directly
on the SK terms for 12 and 18 at limits 17–60 and 18 and 24 at limits
23–60. Prime supports are checked separately in Python. The SK tests use
two reducers with a 500000-step budget per observation. An unresolved
test cannot count as a match. The limit proof is mathematical and the
bounds are computed in Python. No claim of priority is made.
