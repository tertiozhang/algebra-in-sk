# When do two coprime split counts first agree modulo m?

[Example](../book/en/primes.md#split-residues) · [Experiment](split_residues.py) · [Try five pairs](https://tertiozhang.github.io/algebra-in-sk/#numbers/split-counts)

Write a positive integer as a product of powers of distinct primes. Its
shape is the multiset of their positive exponents. Write r for the number
of parts and n for their sum. We do not try to recover prime names.

Consider ordered factorizations $N=LR$ with $\gcd(L,R)=1$, allowing 1.
A prime power must go wholly to one side. Thus the total count $2^r$
alone forgets every exponent. Group the splits by the number of prime
factors on the left, counting repeats. For a shape with $a_j$ copies
of j, the row of group sizes, starting at zero, has generating polynomial

$$F_a(t)=\prod_{j\ge1}(1+t^j)^{a_j}.$$

Each block contributes a choice of 0 or j. Exact counts determine the
shape. After removing factors of smaller index the coefficient at j
is $a_j$. We ask what is lost by retaining all entries modulo $m\ge2$.
Row length still gives n. Both endpoints are 1.

## Two exact thresholds

Let s be the number of **distinct** primes dividing m. Over all pairs
of different shapes with identical residue rows, the smallest n is

$$B=m\,2^{s-1}.$$

If the observer also knows r exactly, the smallest n is **3B**.
Equivalently the extra observation can be the exact total number of
ordered coprime splits. The sizes refer to n, not the numerical value of N.

| Modulus | First n | One pair of shapes | First n with equal r |
|---:|---:|---|---:|
| 2 | 2 | (1,1) vs (2) | 6 |
| 3 | 3 | (1,1,1) vs (3) | 9 |
| 4 | 4 | (1,1,1,1) vs (2,2) | 12 |
| 6 | 12 | (1,1,1,1,1,1,6) vs (2,2,2,3,3) | 36 |

In particular a larger modulus need not postpone the first ambiguity.
Mod 6 survives through n = 11, while mod 7 fails at n = 7.

## All collisions as a divisibility test

Use a separate formal variable $X_p$ for each prime. Write $[j]$ for
the monomial obtained by replacing the prime factors of j by these
variables, so $[1]=1$ and $[ij]=[i][j]$. Put
$D=\sum_j(a_j-b_j)[j]$. This polynomial records signed differences
of multiplicities. The X variables have no connection to t.

**Criterion.** The two rows agree modulo m exactly when the following
polynomial divides D over the integers:

$$G_m=\prod_{p^e\parallel m}p^{e-1}(p-X_p).$$

To prove it send $[j]$ to $1+t^j$, extending sums of monomials to
products of series. Negative exponents use formal inverses with constant
term 1. This is a homomorphism from addition to multiplication.
Multiplying D by $[d]$ substitutes $t^d$ in its series.

First work modulo p. Replace p copies of j by one copy of pj. This leaves
the row unchanged by the binomial theorem. The number of parts decreases
so both shapes reduce to multiplicities below p. Distinct reduced shapes
cannot agree: at their first differing index the coefficient difference
is the nonzero multiplicity difference modulo p. Hence agreement is
equivalent to $D=(p-X_p)Q$ with Q integral. For the classical partition
operation underlying binary carries see [Andrews on Glaisher's map](https://georgeandrews1.github.io/pdf/317.pdf#page=2).

For a prime power, the series of $(p-X_p)[j]$ is
$(1+t^j)^p/(1+t^{pj})$. It is 1 modulo p. Raising to $p^{e-1}$
makes it 1 modulo $p^e$ by repeated binomial expansion, including p = 2.
Conversely, if the rows agree modulo $p^e$, take Q above. At its first
nonzero index j, the coefficient at degree j of the series for D is
$p Q_j$, so $p^{e-1}$ divides $Q_j$. Remove this monomial from Q and
repeat. This proves the criterion at each prime power. The factors
for distinct primes share no irreducible factors in the integer
polynomial ring, so divisibility by each is equivalent to divisibility
by their product. Only finitely many variables occur.

This gives a second way to compare two very large shapes. For each
$p^e$ exactly dividing m, carry $p^e$ copies of j to $p^{e-1}$ copies
of pj until no count reaches $p^e$. Every carry preserves the row
modulo that prime power and reduces the part count. As before, a first
different multiplicity below the modulus forces different coefficients.
Compare the reduced shapes separately for every prime power. No expansion
of the split polynomial is required.

## Why a shorter collision is impossible

For nonzero $P=\sum c_j[j]$ set $\|P\|=\sum j|c_j|$.
If $D=G_m R$, then

$$2n\ \ge\ \|D\|\ \ge\ m\,2^s\max_j j|R_j|.$$

The first inequality discards parts common to both shapes. To see the
second, replace every coefficient by its index times that coefficient.
This substitution sends $X_p$ to $pX_p$. The weighted coefficients of D
are those of

$$m\prod_{p\mid m}(1-X_p)\sum_j jR_j[j].$$

Each factor takes a first difference along a prime exponent coordinate.
Choose an index j where $j|R_j|$ is largest and fix all coordinates outside
the s selected primes to their values at j. In each selected coordinate
split the nonnegative integers into those at most its value at j and
those strictly larger. Sum the mixed difference on each of the resulting
$2^s$ disjoint regions. Telescoping gives $jR_j$ up to sign on each:
lower ranges sum to the boundary value, upper ranges to its negative
because the array has finite support. Each region therefore contributes
at least $j|R_j|$ to the absolute sum before multiplying by m.

Taking R = 1 attains equality. The positive and negative coefficients
of $G_m$ give the two shapes. Every subset of the s primes contributes
one distinct monomial with weighted magnitude m. Exactly half have each
sign, so both shapes have size B. Up to exchanging sides the first
collision is unique since $\max j|R_j|=1$ forces $R=\pm1$.

For equal part counts, evaluate at all X equal to 1. We need $R(1)=0$
since $G_m(1)\ne0$. A collision below 3B would force $j|R_j|<3$ everywhere.
Only indices 1 and 2 remain, so $R=\pm(1-X_2)$. But this costs exactly
3B. Indeed $G_m$ and $-X_2 G_m$ have disjoint monomials if m is odd,
and matching signs at every overlap if m is even. Their weighted absolute
sums add in the ratio 1 to 2. Taking the two signs as shapes realizes
equal part counts and proves sharpness.

## What ran

The hand-built SK operation `Block d t = Zip t (d Pad t)` adds a stream
to a copy shifted by d. Starting from the coefficient stream of 1,
each update multiplies by $1+t^d$. The host builds the stream expression
and asks for a finite coefficient at a time. The browser and Python code
take residues after reading the exact SK counts. The general proof,
construction of signed witnesses and partition enumeration are external.

Run `python3 -B research/split_residues.py`. Independent integer partition
enumeration visits 99,132 shapes of sizes 1 through 36. For m from 2 to 12,
it checks first collisions in both models up to that limit. It does not
decide larger thresholds by enumeration. Two reducers check all 64 entries
of the five displayed pairs with a 500,000-step budget and a peak of
86,352 contractions. The browser tests separately enumerate assignments
of whole blocks. No priority claim is made.
