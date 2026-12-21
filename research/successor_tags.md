# Two unordered neighbor pairs can pin any finite set of primes

[First example](../book/en/primes.md#successor-tags) · [Construction and checks](successor_tags.py)

Let F be a multiplicative bijection of the positive integers. It fixes 1
and permutes the primes, since these are exactly the nonunits admitting
no split into two nonunits. Its inverse is multiplicative as well.
Unique factorization then determines F everywhere.

Pick any finite set of primes. There are two pairs (n,n+1) such that

    |F(n+1) − F(n)| = 1

on both pairs forces F to fix every chosen prime. We do not assume
that F preserves order, that the smaller image equals n, or that names
outside the chosen set stay put.

## A small example

Take (15,16) and (63,64). Write a,b,c,d for the distinct prime images
of 2,3,5,7. The two tests read

    |a⁴ − bc| = 1       |a⁶ − b²d| = 1.

If a is odd, both products are even. Their only common prime is b,
so b = 2. But b²d is then 4 modulo 8, and a⁶ is 1 modulo 8.
They cannot be neighbors. Thus a = 2. The number 17 is prime, so bc
must be 15. The number 65 = 5 times 13 has no repeated prime, so b²d
must be 63. Reading the repeated factor gives b = 3, then c = 5 and
d = 7. Either test alone leaves one of these four primes unmentioned.

This fixes every number built from 2,3,5,7, including arbitrarily
large products. Swapping 11 and 13 is still allowed.

## General construction

Include at least two odd primes in the target, adding 3 and 5 if
needed. Write these distinct odd primes in decreasing order as
p₂, p₃, …, pᵣ. Set

    k = lcm(2, p₂−1, p₃−1, …, pᵣ−1)
    t = 2 · p₂² · p₃³ · … · pᵣʳ
    A = 2^k − 1             B = 2^(kt) − 1.

Use (A,A+1) and (B,B+1). The descending order merely keeps t smaller
by assigning larger powers to smaller primes. Every pⱼ divides A.
Indeed multiplying all nonzero residues modulo pⱼ by 2 permutes them,
so cancellation gives 2^(pⱼ−1) = 1 modulo pⱼ. The same reasoning
works for any base not divisible by pⱼ.

**The label carried by a prime.** Write v_q for the number of copies
of prime q in a factorization. For every prime q dividing A,

    v_q(B) − v_q(A) = v_q(t).

Thus the selected odd primes carry distinct labels 2 through r. All
other divisors of A that are prime carry zero. No label equals 1.
A permutation of primes moves each label with its prime.

Here is the arithmetic behind the formula. For odd prime q and integer
x congruent to 1 modulo q, with |x| > 1, passing from x−1 to x^t−1
adds exactly v_q(t) copies of q. For a factor of t prime to q, the
geometric sum is that factor modulo q. For a factor q write x = 1+h.
In the expansion of (1+h)^q−1 the first term qh has valuation
1+v_q(h), and every other term has strictly larger valuation, including
h^q since q ≥ 3. Apply these steps to the factors of t. This proves
the formula for x = 2^k and also covers a negative x below.

**Recovering the orientation.** Let a = F(2). Then F(A) = a^k ± 1.
Since A divides B, F(A) divides F(B). Modulo F(A), a^(kt) is 1
because t is even. Since F(A) > 2, only F(B) = a^(kt) − 1 works.

For each odd prime q dividing F(A), apply the formula with x = a^k
when F(A) = a^k − 1, and x = −a^k otherwise. In both cases x^t is
a^(kt). Therefore q in the image carries label v_q(t). At least one
of our selected odd primes has odd image, since only one can go to 2.
Its positive label forces its image to be itself by uniqueness among
odd primes. But that prime divides a^k − 1 by the residue argument
above (a is a different prime). It cannot divide a^k + 1 as well.
This recovers the missing sign.

**Recovering 2.** If a were odd, a^k would be 1 modulo 8 as k is even.
Then 2 divides F(A). Squaring a^k adds exactly one factor 2 to
a^k − 1 because a^k + 1 is 2 modulo 8. Raising the square to the
odd power t/2 adds none. So the image prime 2 would carry label 1.
There was no such label in A. This contradiction forces a = 2.
All selected odd primes now have odd images, so the same unique-label
argument fixes each of them.

## Cost and limits

For 3 and 5 the uniform recipe gives k = 4, t = 1350 and kt = 5400.
The small example also pins 7 with exponents just 4 and 6. Two tests
are an upper bound on the number of observations, with no uniform
bound on their size. No global minimality or historical priority is
claimed. No finite set of observed pairs fixes all primes, since two
primes absent from every endpoint can be exchanged.

Conversely, the tests that fix the whole infinite system can be
arbitrarily far apart. Apply the construction to growing finite prefixes,
multiplying k by a sufficiently large positive integer at each stage.
All divisibility requirements persist. Both the gap from the preceding
stage and the gap inside this stage can exceed any prescribed finite
bound for that stage.

## What ran

Run `python3 -B research/successor_tags.py`. The host checks 163 target
sets of up to four odd primes among 3 through 23, including smaller sets
useful for the directed version. For unordered observations pad to two
odd primes as above. It checks 2,814 valuation increments on positive
bases and directly checks the actual endpoints of four small constructions.
The search tries powers of 2 in order of increasing maximum exponent.
It first tests a sufficient **directed** anchor. If a were odd and k even,
a^k − 1 would contain at least 2 + v₂(k) copies of 2 by repeated
squaring. A smaller maximum multiplicity in 2^k − 1 rules this out.
Unique columns of multiplicities then fix the requested primes. This
search found (4,6) for 3,5,7. The proof above removes the directional
assumption separately.

Closed SK terms build t from supplied prime and exponent arguments and
test divisibility by prime powers. The two reducers ran 29 queries including
the first failing power for each tested prime. The largest used 61,007
contractions within 500,000. The SK calculation reads the labels using
t. It does not factor the enormous endpoints or prove the general theorem.

An independent finite check of the small unordered example follows.
The proof does not restrict images to this list.

```python
from itertools import permutations
pool = (2,3,5,7,11,13,17,19,23,29)
assert [(a,b,c,d) for a,b,c,d in permutations(pool,4)
        if abs(a**4-b*c)==1 and abs(a**6-b*b*d)==1] == [(2,3,5,7)]
```

## The smallest endpoint for fixing 2, 3, 5 and 7 with two pairs

Dropping the restriction to powers of 2 gives a much smaller example.
The least possible largest endpoint is **15**. Use (9,10) and (14,15).
With the same a,b,c,d as above, we need

    |b² − ac| = 1        |ad − bc| = 1.

If b = 2, ac is at least 15, impossible. Thus b is odd and one of
a,c equals 2. Since b² − 1 is divisible by 8 it cannot be a product
of distinct primes. Hence ac = b² + 1. If c = 2 then
ad ≥ 3(b² + 1)/2 > 2b + 1, impossible. So a = 2 and c = (b² + 1)/2.

The second pair now gives one of two factorizations:

    4d = b³ + b + 2 = (b+1)(b²−b+2)
    4d = b³ + b − 2 = (b−1)(b²+b+2).

For b ≥ 7 both factors exceed 4, impossible because the prime d must
divide one factor, leaving the other at most 4. For b = 5 the two
candidates for d are 33 and 32. Thus b = 3, c = 5 and d = 7 since
the other candidate 8 is composite.

For the lower bound, if a target prime divides none of the four endpoints,
swap it with a fresh prime. This also defeats any single pair through 14.
Only eight choices of two pairs through 14 mention all four primes.
Here is a complete check with counterexamples. Each tuple gives images
of the primes in the endpoints in ascending order. Distinct images
extend to a permutation by matching unused primes in order. The finite
search needed only one witness per row. No upper bound on possible
prime images is used in the proof.

```python
from itertools import combinations
from math import prod
from successor_tags import factors

witness = {
    (4,6): (2,5,3,11),      (5,6): (2,3,7,5),
    (5,7): (2,5,11,7),      (5,13): (2,3,5,11,23),
    (6,9): (2,5,13,11),     (6,10): (2,3,7,5,13),
    (7,9): (2,5,13,7),      (9,13): (2,3,5,11,23)
}
for i,j in combinations(range(1,14),2):
    rows = [factors(x) for x in (i,i+1,j,j+1)]
    support = sorted(set().union(*rows))
    if not {2,3,5,7} <= set(support):
        continue
    values = witness.pop((i,j))
    assert len(set(values)) == len(values) == len(support)
    assert all(factors(x)=={x:1} for x in values)
    assert values[:4] != (2,3,5,7)
    h = dict(zip(support,values))
    u,v,w,z = [prod(h[p]**r for p,r in row.items()) for row in rows]
    assert abs(u-v)==abs(w-z)==1
assert not witness
```

Run the snippets from the research directory. The general construction
above optimizes neither endpoint size nor the number of digits.
