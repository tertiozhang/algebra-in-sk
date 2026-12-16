# How many divisors can a few starting cards generate?

[Interactive deck](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-generators) · [First example](../book/en/natural-numbers.md#divisor-generators) · [Code](divisor_generators.py)

Choose a nonempty subset of the positive divisors of N. Use binary gcd
and lcm with arbitrary reuse. Neither 1 nor N is free. A card is a value,
so repeating it gives no advantage. In particular, N = 1 requires one card.

For **360**, four cards can generate at most **22 of 24** divisors.
Exactly two unordered hands attain this, and either missing divisor
completes its hand.

| Start | Missing | Implication preserved by both operations |
|---|---|---|
| 8, 15, 18, 20 | 9, 45 | Every multiple of 9 is even |
| 18, 20, 24, 45 | 8, 40 | Every multiple of 8 is divisible by 3 |

We give a general coverage test, exact minimum sizes for some families,
and a count of all best hands with one card too few in a mixed family.

## The tests a formula can never separate

For every prime p with exponent a in N, ask the a questions
“does pʲ divide the card?”, for j = 1,…,a. Write S(i) for the set of
starting cards divisible by the prime power i. Gcd takes the AND of two
answers, lcm their OR. Thus **S(i) ⊆ S(j) forces every generated multiple
of i to be a multiple of j**. Indeed both AND and OR preserve implication.
For lcm this uses a single prime power as the test. Two cards can supply
different prime factors of a composite test such as 6.

A hand generates every divisor exactly when both rules hold.

1. For each p, all exponents 0,…,a occur on starting cards. The two
   operations take minimum and maximum of exponents, so neither invents
   a missing level.
2. For every ordered pair of different primes p,q there is a starting
   multiple of pᵃ with no q. Otherwise pᵃ itself cannot be generated.

To prove sufficiency, take the gcd of all starters divisible by pʲ.
Its p exponent is exactly j by rule 1. Rule 2 removes every other prime.
Combine the pure powers by lcm. The gcd of the whole hand produces 1.

### The least reachable multiple

Even without rule 2, assume the gcd and lcm of the hand are 1 and N.
Write B(i) for the gcd of the starters divisible by i. Every generated
multiple of i must contain B(i), by the implication above. Therefore

```text
Close(x) = lcm of B(i) over prime powers i dividing x,   Close(1) = 1
```

is reachable, is divisible by x and divides every reachable multiple of x.
Using only the highest requested power of each prime suffices. In
particular Close is idempotent and x is reachable exactly when Close(x) = x.
If the hand does not span 1 and N, the construction can instead be used
inside its own interval after dividing all cards by their gcd.

For the first hand B(9) = 18 and B(5) = gcd(15,20) = 5.
Thus Close(45) = lcm(18,5) = 90. The two elementary operations alone can
never remove the unwanted factor of two from a multiple of nine.

## How many starters?

For r ≥ 2 primes all with the same exponent e, the minimum is the least
k ≥ e+1 satisfying

```text
r ≤ binomial(k−e+1, floor((k−e+1)/2)).
```

For each prime label the positions with exponent e by A and those with
exponent zero by B. The other e−1 levels need at least e−1 positions.
In a uniformly random ordering of the positions, the event that all of
A precedes all of B has probability 1/binomial(|A|+|B|, |A|). The events
for two primes are disjoint: rule 2 gives two positions that would have
to precede each other. Each probability is at least the reciprocal of
the displayed binomial coefficient, proving necessity. Conversely give
every prime a different middle-sized subset of k−e+1 positions as A,
and the complement in those positions as B. Use the remaining positions
for levels 1 through e−1 simultaneously. Both rules hold. For a single
prime the answer is simply e+1.

This recovers the square-free case of Sperner's theorem and the
equal-length chain result of [Griggs, Stahl and Trotter, Theorem 2](https://trotter.math.gatech.edu/papers/40.pdf#page=2).
For the link between independent chains of tests and generating a power
of a distributive lattice see [Czédli, Theorem 2.4](https://arxiv.org/pdf/2308.15625#page=4).
With mixed exponents the probability sum is still a necessary bound.
It need not suffice. For 360 and k = 4 the lower bounds sum to
1/2 + 1/3 + 1/6 = 1, yet four starters cannot work.

### Three different primes, arbitrary exponents

Let N = pᵃ qᵇ rᶜ with a ≥ b ≥ c ≥ 1. The minimum is

* **a+1** if a ≥ b+2,
* **a+2** otherwise.

At least a+1 cards are needed. With exactly that many there is one
card per p level. By rule 2 the level a card must be pᵃ and the level
zero card must be qᵇ rᶜ. To separate q from r in both directions,
two further positions need q levels b and 0 respectively. The b−1
intermediate q levels need their own positions. Thus a+1 ≥ 4+(b−1).

Conversely, when a ≥ b+2 use the two forced cards, p qᵇ and p² rᶜ.
In the remaining a−3 positions place p levels 3 through a−1,
and fill in the intermediate levels of q and r independently, padding
with zeros. For the general a+2 upper bound start with the three pure
top powers and use a−1 extra cards for all intermediate levels.

## One card short, with an exact count of the winners

Take b = a−1 and 1 ≤ c ≤ a−2. With a+1 starters the **minimum number
of missing divisors is c+1**, out of (a+1)a(c+1). The fraction missing
is 1/[a(a+1)] and can be arbitrarily small without ever reaching zero.

If any level is missing, the entire slice at that level is missing, costing
more than c+1. Otherwise at least one ordered separation must fail. Failure
for primes u,v excludes every divisor with the top u level and zero v
level. The remaining prime ranges freely, costing at least c+1. Equality
is possible only for the pair p,q. In one orientation precisely

```text
qᵇ, qᵇ r, …, qᵇ rᶜ
```

are missing. The other orientation follows by replacing every card d
by N/d, which exchanges gcd and lcm.

Here are **all** hands for the first orientation. Index positions by
their p exponent, which must run once through 0,…,a.

| Position | Starting divisor |
|---|---|
| 0 | qᵇ⁻¹ rᶜ |
| 1 | p qᵇ |
| a | pᵃ |
| one chosen i in 2,…,a−1 | pⁱ rᶜ |
| remaining a−3 | use q exponents 1,…,b−2 once each, and any r levels covering 1,…,c−1 |

To see why these choices are forced, every qᵇ card has a factor p.
The unique p-free card must therefore supply qᵇ⁻¹ and rᶜ to generate
both pure powers. The unique top p card must be pure. The pure rᶜ
requires another q-free card at top r level. This uses two zeros in
the q column. Since all b+1 = a levels must occur in a+1 positions,
each positive q level occurs once. The sole top q card must be p qᵇ
to produce that reachable value. The remaining choices follow.

Conversely, in the displayed hands a gcd of the two top r cards
gives pure rᶜ. All p and r levels can now be isolated by taking gcd
with a pure top power. The gcd of positions 0 and 1 gives pure qᵇ⁻¹,
which isolates the other lower q levels. Position 1 supplies every
needed occurrence of top q by lcm with the remaining factors. Only the
listed c+1 divisors are excluded. Adding **any one** gives pure qᵇ
by gcd with position 1 and restores full coverage.

The choice of i and the permutation of the positive intermediate
q levels give (a−2)! possibilities. Inclusion-exclusion on the required
r levels and the two orientations give the total

```text
2 (a−2)! ∑_{j=0}^{c−1} (−1)ʲ binomial(c−1,j) (c+1−j)^(a−3).
```

The empty assignment counts once. This gives 2, 8 and 4 hands for
(a,b,c) equal to (3,2,1), (4,3,1) and (4,3,2). The mixed-case
derivations here make no claim of publication priority.

## SK realization

The host factors N and provides the divisibility entries. A divisor is
a closed function `[h] h b₁ … bₘ`. Each entry is Yes or No and the
question Qᵢ selects the entry for a particular prime power i. Equality
means agreement on these questions, which uniquely determine a divisor.
The hand G and the list T of all questions use a right fold. Names and
brackets expand into S and K by [abstraction](clock_bit.py).

```text
I := S K K                Yes := K          No := K I
Nil := No                 Cons := [xtfz] f x (t f z)
Meet := [xyi] x i (y i) No
Join := [xyi] x i Yes (y i)

Force := [gij] g ([db] d i (d j b No) b) Yes
Close := [gtxj] t ([ia] x i (Force g i j Yes a) a) No
```

`Force G Qᵢ Qⱼ` asks whether every starting multiple of i contains j.
Thus `Force G Qᵢ` itself represents B(i). The outer fold in Close
asks whether any positive test of the target forces the output test.
It returns another divisor in the same representation. The assumptions
on G ensure all the nontrivial meets exist and the empty join can be
realized. This is a way to compute with ordinary gcd and lcm closure,
without adding new cards to that closure.

## Checks

Run `python3 -B research/divisor_generators.py`. Python independently
closes 10,626 four-card hands for 360 by repeated gcd and lcm. The
pruned search needs only 504 profiles before testing cross-prime
separations. It fixes p levels in order and demands every level of q and
r. Both searches return exactly the two hands above. The coverage
criterion is also checked on 19,009 hands of sizes one through four for
N in {1,8,12,30,60,120,210,360}.

The SK replay tests the six pairs in each of three starting hands, the
forced factors and every target with and without each missing card.
The hand for 120 is (6,8,15,20). Both four-card hands for 360 are used.
The 1,389 readings use two reducers with a 500,000-step cap per reading.
A budget overrun leaves the answer unknown. The browser test in
[check_symbols.js](check_symbols.js) compares every target for the first
hand and each possible fifth card against independent arithmetic closure.
For a larger optional check, run this from `research/`.

```sh
python3 -B -c 'from divisor_generators import search; print([len(search(5,c)[1]) for c in (1,2,3)])'
```

This gives 48, 60 and 24 optimal hands respectively. These are finite
checks of the construction. The general proofs are external.
