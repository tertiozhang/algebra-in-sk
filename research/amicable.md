# How a pair of reciprocals leads to a pair of numbers

[Try the SK calculation](https://tertiozhang.github.io/algebra-in-sk/#numbers/amicable) · [Start with the symbols](../book/en/natural-numbers.md#why-do-220-and-284-lead-back-to-each-other) · [Reproduce the experiment](amicable.py) · [Research log](../研究日志.md#amicable)

Write $\sigma(n)$ for the sum of all positive divisors of a positive integer $n$.
Remove $n$ itself to get $s(n)=\sigma(n)-n$. The same map gives two different
kinds of return.

* $28\to28$ is a fixed point, called a perfect number.
* $220\to284\to220$ is a cycle of length two. Its two members are amicable.

We can run the map forwards in pure SK. We can also ask what forces a return
and use the answer to generate candidates. These are separate computations.

## Feeding a numeral back to the same operator

The book spells out the definitions. Here is the recursion with short names.
`Case` distinguishes zero, one and larger inputs. `DivMod` passes a quotient
and a remainder to its last argument. `Cmp` selects the less, equal or greater
branch. A Church numeral `r` used as `r (K a) b` selects `b` at zero and
`a` otherwise.

```text
Visit := [g n d q r] Cmp d q (r (K (g g n (N d))) (Plus (Plus d q) (g g n (N d)))) (r (K 0) d) 0
Walk := [g n d] DivMod n d (Visit g n d)
Sum := [n] Case n 0 0 (N (Walk Walk n 2))

Sum 220 ⇓ 284
Sum (Sum 220) ⇓ 220
```

For $n>1$ count 1 once and start at $d=2$. Every other divisor belongs
to a unique unordered pair with product $n$. While $d<q=\lfloor n/d\rfloor$,
both partners contribute if the remainder is zero. At $d=q$ a zero remainder
contributes just $d$ (36 at 6), a nonzero remainder contributes nothing
(28 at 5). At $d>q$ nothing remains. In either stopping case every later trial
has a larger $d$ and a quotient no larger than $q$, so it cannot be the smaller
partner. This proves termination and the sum formula on positive numerals,
using the arithmetic operations in the book. The empty sum for 1 is zero.
We extend the map by $s(0)=0$ only to keep iteration defined.

The hand-written recursion is compiled by bracket abstraction. `PROPER` in
the script inlines the comparison and has 1,108 S/K leaves. Equality here
means that applying a term to fresh `f` and `x` normalizes to the same
`f`-iteration on `x`. Only the outer observation is read in the nested run.
The inner term receives no list of factors and passes no decoded integer
through Python or JavaScript. Spelling out `Cmp` and abbreviating the inputs
as products in the book changes the reduction costs.

## Working backwards from a fraction

Two distinct positive numbers $u,v$ are amicable exactly when
$\sigma(u)=\sigma(v)=u+v$. Reconstruct the special case in
[Euler, *On Amicable Numbers*, §27](https://arxiv.org/pdf/2409.08783#page=17).
Choose a positive common factor $M$ and require

$$
u=Mpq,\qquad v=Mr,
$$

where $p<q$ and $r$ are three distinct primes, none dividing $M$.
Call this the regular $(2,1)$ case. Each divisor of a product of coprime
numbers splits uniquely into a divisor of each, so their divisor sums multiply.
Set $x=p+1,\ y=q+1$. Equality of the two sums forces $r=xy-1$.
Their common value must also be $u+v$, giving

$$
\sigma(M)xy=M(2xy-x-y)
\quad\Longleftrightarrow\quad
\frac{2M-\sigma(M)}{M}=\frac1x+\frac1y.
$$

Conversely, each strict split $x<y$ satisfying all the prime and coprimality
conditions gives the two required sums. In particular $2M>\sigma(M)$.
Both denominators must be even. Otherwise $p=2$, hence $M$ is odd, $x=3$
and $y$ is even. Then the left side of the first equality is even and the
right side is odd.

For $M=4$ the fraction is $1/4$. The split $(5,20)$ fails the parity test,
and $(8,8)$ would repeat a prime, invalidating the product formula.
The split $(6,12)$ gives $p=5,\ q=11,\ r=71$, hence $220$ and $284$.

**Enumerating the strict splits.** Reduce the fraction to $a/b$.
Multiply out to obtain

$$
(ax-b)(ay-b)=b^2.
$$

The smaller factor $d=ax-b$ is positive and below $b$. For each divisor
$d$ of $b^2$ in that interval with $d\equiv-b\pmod a$, take

$$
x=(b+d)/a,\qquad y=(b+b^2/d)/a.
$$

The second quotient is integral because $d$ is coprime to $a$ and
$d(b+b^2/d)=b(d+b)$. This gives each strict split exactly once. An
independent check tries $b/a<x<2b/a$ and solves $y=bx/(ax-b)$ directly.

## What a failed return measures

Keep the even denominators, the two distinct primes $p,q$ and
$\gcd(M,pqr)=1$, but postpone the primality test for $r=xy-1$.
The fraction equation already proves $s(u)=v$. In the other direction,

$$
s(v)-u=\sigma(M)\bigl(\sigma(r)-r-1\bigr).
$$

The bracket sums exactly the divisors of $r$ strictly between 1 and $r$.
It vanishes precisely for a prime $r$. If $r$ is composite, then
$r\equiv3\pmod4$ excludes a square, so a pair of distinct interior factors
already contributes more than $2\sqrt r$. The return overshoots by more
than $2\sigma(M)\sqrt r$.

For $M=8$, $1/8=1/12+1/24$. The first two primes are 11 and 23, but
$287=7\cdot41$. The path is $2024\to2296\to2744$. The excess is
$2744-2024=15(7+41)=720$. This is a rejected candidate.

## A compression that depends on the question

The [previous experiment](opposite_divisors.md) retained one divisor per
residue and could stop as soon as opposite residues were guaranteed.
That suffices for the existence of a split. The prime tests also depend on
which representatives supplied it.

* For $M=5733$ the fraction is $4/21$. Keeping 1 and 3 gives $(7,21)$.
  The discarded divisor 7 is congruent to 3 modulo 4. Pairing 7 with 1
  instead gives $(6,42)$, so $5,41,251$ yield $(1175265,1438983)$.
* For $M=6710$ the fraction is $14/3355$. The retained divisors
  $1,5,11,55$ have just one opposite pair modulo 14. Its split
  $(244,13420)$ passes parity, but $243$ is composite. The other split
  $(240,161040)$ yields $(258256633910,259338809290)$.

In each case even trying every opposite pair in the retained list loses the
solution. The new search therefore regenerates all strict splits from $b^2$.

## Reproduction and limits

Run `python3 -B research/amicable.py` and `node research/check_symbols.js`
from the repository root.

* **Direct SK.** For every start from 0 through 300, check both `Sum n`
  and `Sum (Sum n)` against independent arithmetic. The Python test uses
  a divisor sieve and the browser test uses trial division. Caps are
  500,000 and 4,000,000 contractions respectively. Observed maxima in
  the Python test were 132,488 and 3,440,059. With the native workspace
  exhausted at the nested 300, the script restarts the original query in
  both iterative Python reducers under the same step cap. They agree on
  $300\to568\to512$. No input remains unresolved after replay.
* **Host search with $1\le M\le100000$.** Among 75,201 positive deficits,
  1,074 strict splits occur. In order, 466 fail parity, 137 fail coprimality,
  399 fail the first two prime checks and 50 fail the return. The remaining
  22 give distinct pairs. The largest member is 40,394,660,551,808.
  The direct split check covers every positive deficit. Full factorizations
  check the divisor sums for all 22 successes and 50 one-way cases.
* **Host sieve with both members at most 100,000.** There are 13 pairs in
  this different range. Exactly four have the required shape, matching the
  construction restricted to this range. They are $(220,284)$,
  $(17296,18416)$, $(63020,76084)$ and $(69615,87633)$.

The shape and algorithm were chosen using known mathematics. The equivalence
and error formula are mathematical arguments. Neither the factor search nor
the sieve is an SK search, and the shape restriction excludes other amicable
pairs.
