# Adding one number can reduce the number of states

[Book example](../book/en/natural-numbers.md#coprime-quotient) · [Offline experiment](coprime_quotient.py)

Work in 1 through n with one extra absorbing value for overflow.
A product is ordinary multiplication when the result is at most n
and overflow otherwise. We observe whether a result is overflow and,
for a finite result x, whether gcd(x,t) = 1 for each t from 1 through n.
Inputs and probes can repeat. We want the fewest classes that preserve
all these observations and permit multiplication directly on classes.

**Two finite inputs can be merged exactly when they have the same
distinct prime factors and the same integer quotient floor(n/x).**
At 299 there are 283 finite classes. At 300 there are only 282.
Such drops occur for infinitely many limits.

## One multiplication test per possible multiplier suffices

Write S(x) for the set of distinct prime factors, with S(1) empty,
and q(x) for floor(n/x). A prime in the symmetric difference of two
supports distinguishes the inputs by a coprimality test. Conversely
equal supports give identical answers for every test.

For each x, the multipliers that keep it in range are precisely
1 through q(x). If q(x) < q(y), multiplying both by q(x)+1 separates
them. This proves that every admissible partition must keep all
distinct pairs (S,q) apart.

For sufficiency fix a multiplier z. Whenever xz remains in range,

```text
S(xz) = S(x) ∪ S(z)
q(xz) = floor(q(x)/z).
```

The quotient formula holds even for an oversized product if we read
the quotient as zero. The second identity follows by division with
remainder, or by counting the positive integers k with kzx ≤ n.
Thus replacing x by an equivalent input preserves the output class.
Commutativity allows the other replacement too. By induction no
longer multiplication context can split a class. Overflow has its own
class, regardless of any factors accumulated before it.

The quotient component is the multiplicative congruence of
[Jean-Paul Cardinal, Proposition 7](https://arxiv.org/pdf/0811.3701#page=3).
Here we intersect it with the prime-support condition on finite inputs
and ask how the number of classes varies. No priority claim is made.

## Each number acts on the available quotients

Use the set Q consisting of 0 and every floor(n/z) for 1 ≤ z ≤ n.
Represent x by a function on this set, D_x(t) = floor(t/x). The set
is closed because D_x(q(z)) = floor(n/(xz)). We have

```text
D_x(D_y(t)) = D_(xy)(t)
D_x restricted to Q = D_y restricted to Q   ⇔   q(x) = q(y).
```

For the equivalence, use t = n in one direction. In the other, write
t = q(z) and use floor(q(x)/z), handling t = 0 separately.
One can choose a representative directly from q > 0 by taking
floor(n/q), the largest integer with that quotient. Indeed a witness
x with q(x) = q satisfies x ≤ floor(n/q) ≤ n/q.

At n = 48, the inputs 18 and 24 both have support {2,3} and
quotient 2. They act identically throughout Q. At t = 18 they give
1 and 0, but 18 is **outside** Q. This is equality for a specified
set of observations, not equality of SK normal forms. At n = 54,
multiplication by 3 separates them.

## The first drop

Let C(n) count finite classes, with C(0) = 0. In going from n−1 to n,
only divisors d of n move. For d < n change the quotient of d from
n/d−1 to n/d. Insert n at quotient 1. Keep a count per (support,
quotient) and count nonempty cells **after all moves**. This visits
only the divisors over all limits, using a sieve in the experiment.

The first merger of any two numbers is at 18, for 12 and 18.
The first strict drop in C is later. The complete changes at 300 are

| At 299 | At 300 |
|---|---|
| {80}, {100} | {80,100} |
| {120}, {150,180,240,270} | {120,150}, {180,240,270,300} |

For example, 80 × 3 still fits at 299 while 100 × 3 does not.
At 300 both fit and multiplying either by 4 overflows. The new
number 300 joins a class that already contains other numbers.

Here is a standalone check of minimality using the raw observations,
without factoring, computing quotients or maintaining cells.

```python
from math import gcd

def classes(n):
    groups = {}
    for x in range(1,n+1):
        row = bytes((gcd(x,t) == 1) + 2*(x*t <= n) for t in range(1,n+1))
        groups.setdefault(row, []).append(x)
    return {tuple(c) for c in groups.values()}

prev = set()
for n in range(1,301):
    now = classes(n)
    if len(now) < len(prev):
        break
    prev = now
assert (n,len(prev),len(now)) == (300,283,282)
print(sorted(prev-now))
print(sorted(now-prev))
```

## Every jump repeats at arbitrarily large limits

For **any** positive m and prime p > m,

```text
C(mp) − C(mp−1) = C(m) − C(m−1).
```

Partition both decks according to whether p divides the input. The two
parts cannot share a class because their supports differ.

On multiples px the quotient is exactly floor(m/x) at mp, and
floor((m−1)/x) at mp−1. The support adds the same new prime p to
every x since x ≤ m < p. These parts therefore have C(m) and C(m−1)
classes, respectively.

Outside the multiples of p only divisors d of m can change quotient.
Every d ≤ m is a singleton at both limits. For either limit N, the gap
N/d − N/(d+1) is at least one if d < m, since N ≥ m(m+1)−1.
At d = m the quotients of m and m+1 are strictly separated too.
At mp they are p and at most p−1. At mp−1 they are p−1 and at most
p−2 since mp−1 < (p−1)(m+1). For m = 1 there is no smaller neighbor
to consider. Thus none of the changing cards can merge or split and
the number of classes in this part is constant.

This proves the identity. In particular every prime p > 300 gives
a drop of one at 300p. The first calculation with p = 307 gives
85,516 → 85,515. At 2,268 the drop is two, from 2,116 to 2,114, so
drops of at least two also occur infinitely often.

## SK replay

The existing composition combinator B and the integer division term
suffice. For each prime p, also keep a filter that passes its input
when p does not divide x and returns false otherwise. Then B composes
both kinds of operations. In the following definitions brackets use
[SK abstraction](clock_bit.py) and [DivMod](number_division.py)
passes the quotient to K when K selects the first component.

```text
B   := S (K S) K
D_x := [t] DivMod t x K
F_(x,p) := I         if p does not divide x
F_(x,p) := K (K I)   otherwise
```

For an in-range product the first component is read by applying
B D_x D_y to a member of Q and then to fresh f and u, requiring the
expected nesting of f about u. The second component uses
B F_(x,p) F_(y,p) on each of true and false. Once the first component
returns 0 at n the product is overflow and filters are ignored.

Run `python3 -B research/coprime_quotient.py`. Python supplies the
prime flags, computes the partitions, and checks the proof's predictions.
An independent refinement starting from raw gcd rows stabilizes in
at most one step through 64 and at 299 and 300. The program compares
the quotient counts with direct grouping through 300, and checks the
jump identity for selected primes and smaller m. The proof, not these
tests, supplies the unrestricted conclusion.

SK checks all 324 ordered pairs at n = 18 and selected pairs at
48, 299 and 300. Each pair is tested on **all** members of its Q.
The 6,142 readings finish within 26,877 contractions each. Exhausting
the budget of 500,000 would be unknown.

### An alternative encoding and a cost trap

Storing only q(x) and q(y) suggests computing
`Quot q(x) (Quot n q(y))`, using the largest representative for y.
Here `Quot u v` abbreviates `DivMod u v K`. The formula is valid for
positive quotients, but substituting the inner quotient directly as
the next divisor can repeat its computation many times.

At n = 300 the nested term for x = y = 1 exceeded the native workspace
in a separate trial with a five-million-step budget. The two iterative
Python traversals in `sk_engine._deep_reference` completed it in
3,663,248 contractions. With the representative divisors already
embedded in D₁, `B D₁ D₁ 300` took 26,877 contractions. Both observations
return 300. For (2,1) the corresponding costs were 1,843,748 and
22,549. These are normal-order tree costs for two particular inputs,
excluding the cost of constructing the functions. The comparison
does not establish a general speed ratio.
