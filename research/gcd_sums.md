# When does a multiple count determine an exact sum?

[Experiment](gcd_sums.py) · [Try the SK counts](https://tertiozhang.github.io/algebra-in-sk/#numbers/gcd-sums) · [First example](../book/en/primes.md#gcd-sums) · [中文入门](../book/zh/primes.md#gcd-sums)

Fix a target $n\ge2$ and a list of $k\ge2$ positive proper divisors $d_i$ of $n$. In position $i$ choose $0<x_i<n$ with $\gcd(x_i,n)=d_i$. Positions are labelled. Write $T_j$ for the number of choices with total $jn$ and define

$$
M=\sum_{j=1}^{k-1} T_j,\qquad H=\sum_{j=1}^{k-1}(2j-k)^2 T_j.
$$

**Claim.** Given $n,k,M,H$ alone, the number $T_1$ is recoverable for all inputs through five positions. For every fixed $k\ge6$ there are two lists at the same target with identical $M,H$ and different **positive** values of $T_1$. A second construction gives counts **zero and one** at every such length. These data alone therefore cannot always determine existence.

Replacing each $x_i$ by $n-x_i$ preserves its gcd and interchanges $T_j,T_{k-j}$. This gives the following complete calculation.

| Positions | Counts at successive multiples | $T_1$ |
|---|---|---|
| 2 | $a$ | $M$ |
| 3 | $a,a$ | $M/2$ |
| 4 | $a,b,a$ | $H/8$ |
| 5 | $a,b,b,a$ | $(H-M)/16$ |

For instance, at five positions the weights are 9, 1, 1, 9. Subtracting $M$ cancels the two inner terms and leaves $16a$. The table becomes a computational shortcut only if one can obtain the two statistics without first counting at every multiple. We give that calculation below.

## Why six is a real boundary

Three unknown counts and two equations suggest a problem at six positions. One must still exhibit counts that actually come from gcd conditions. Searching sorted divisor lists gives this example at $n=6$.

| Required gcds | 6 | 12 | 18 | 24 | 30 | $M$ | $H$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2,2,2,2,1,1 | 0 | 4 | 14 | 4 | 0 | 22 | 32 |
| 1,1,1,1,1,1 | 1 | 0 | 20 | 0 | 1 | 22 | 32 |

These rows can be checked directly. Expand $(z^2+z^4)^4(z+z^5)^2$ and $(z+z^5)^6$ and keep powers divisible by six. Let $w=z^6$. The second row minus the first gives

$$
w-4w^2+6w^3-4w^4+w^5=w(1-w)^4.
$$

The fourth power is the useful part. A polynomial divisible by $(1-w)^4$ has coefficients whose sums against any polynomial of degree at most three vanish, by applying $(w\,d/dw)^i$ for $0\le i\le3$ at 1.

### Extending the example to every length

Write $k=6+r$. Take $B$ a power of 3 with $B\ge r+2$, put $n=6B$, and append $r$ copies of gcd 6 to each of the two lists. For gcd 1 or 2 the old choices lift to exactly $x+6t$ for $0\le t<B$. The only extra prime power in $n$ is a power of 3, and the old choices avoid 3. Each new position contributes $6u$ with $1\le u<B$ and $3\nmid u$.

Let $U=1+w+\cdots+w^{B-1}$ and $R=\sum_{1\le u<B,\ 3\nmid u}w^u$. At multiples of six the difference polynomial is now

$$
w(1-w)^4 U^6 R^r=(1-w^B)^4 w U^2 R^r.
$$

To keep only multiples of the new target, discard exponents not divisible by $B$ and replace $w^{Bj}$ by $v^j$. The factor $(1-w^B)^4$ comes straight through as $(1-v)^4$, since multiplying by a power of $w^B$ never changes which exponents survive. Hence the new rows still agree on $M,H$.

Their first entries differ by

$$
[w^{B-1}] U^2 R^r>0.
$$

Indeed the factor $w U^2 R^r$ has no constant term. Take the smallest power $w^r$ in $R^r$ and supply $B-1-r$ from $U^2$. The lower count is positive too. In the first list choose $4,2,2,2,1,1$ and $r$ copies of 6, then add $6(B-r-2)$ to the initial 4. This reaches $6B$ and keeps all gcds.

For $r=1,B=3$, the counts at multiples of 18 are $(4,690,4652,4652,690,4)$ and $(7,681,4658,4658,681,7)$. Both have $M=10692,H=21924$. The gap is $[w^2]U^2(w+w^2)=3$. The function `gap` uses $U=1/(1-w)$ and $R=(w+w^2)/(1-w^3)$ through degree $B-1$ only.

### Even the yes/no question can be lost

Can the two statistics at least distinguish zero from a positive count? To make the lifting work with powers of **two**, search at target 30 with all reduced denominators even. Take the following two rows.

| Required gcds | 30 | 60 | 90 | 120 | 150 | $M$ | $H$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1,1,1,5,15,15 | 0 | 18 | 36 | 18 | 0 | 72 | 144 |
| 1,1,3,5,5,15 | 1 | 14 | 42 | 14 | 1 | 72 | 144 |

The entries follow by multiplying the choice polynomials and retaining exponents divisible by 30. For gcds 1, 3, 5 and 15 the exponent lists are respectively $(1,7,11,13,17,19,23,29)$, $(3,9,21,27)$, $(5,25)$ and $(15)$. Once again, with $w$ now representing a block of 30, the difference is exactly $w(1-w)^4$.

For $r=k-6$ choose $B$ as the smallest power of two **strictly greater** than $r$. Set $n=30B$. Both lists lift by adding $30t$ independently to each of their six choices, $0\le t<B$. All choices are odd and no odd prime exponent of the target changes. For $r=0$ use the rows as printed. For $r>0$, append to both lists

- $r-s$ positions of gcd 30,
- $s=B-1-r$ positions of gcd 60.

Indeed $r<B\le 2r$, so $0\le s<r$, and 60 is used only when $B\ge4$. All new choices are multiples of 30. If $E(w)$ is the product of their choice polynomials in units of 30, the row difference before keeping multiples of $B$ is

$$
w(1-w)^4 U^6 E(w)=(1-w^B)^4 w U^2 E(w).
$$

The same projection argument gives equal $M,H$. Meanwhile the minimum contribution of the new positions is $30(r+s)=30(B-1)$. The two original minima are 38 and 30. Thus the new minima are $n+8$ and $n$. The second row reaches its minimum in exactly one way, by taking the least allowed value at every position. This proves the zero-versus-one claim for all $k\ge6$, with $n\le60(k-6)$ for $k>6$.

This obstruction concerns these two statistics. For six positions, a fourth moment $J=\sum_j(2j-6)^4T_j$ would give $T_1=(J-4H)/384$. Computing it cheaply is a separate question.

## Computing M and H without enumerating summands

Put $q_i=n/d_i$. The fractions $x_i/n$ range over the reduced fractions in $(0,1)$ of denominator $q_i$. The condition on the sum is integrality. The modular count $M$ is a special case of [Bibak et al., Restricted linear congruences](https://arxiv.org/abs/1503.01806). Here is a direct way to retain the correlations needed for $H$ as well.

**Collapse the unmarked positions.** Write $C_a$ for counting measure on $0,1/a,\ldots,(a-1)/a$ modulo 1. By inclusion and exclusion, the measure for one position of denominator $q$ is $\sum_{a\mid q}\mu(q/a) C_a$, where $\mu$ is the Möbius function. Adding two independent positions gives

$$
C_a*C_b=\gcd(a,b)\, C_{\operatorname{lcm}(a,b)}.
$$

The addition map onto the indicated subgroup has equal fibers of size $ab/\operatorname{lcm}(a,b)$. Combine like orders after every step. If the resulting measure is $\sum_m w_m C_m$, its mass at zero is $\sum_m w_m$. This gives $M$ using all positions. For pair terms use the same procedure on all positions except that pair. The number of live orders is at most the number of divisors of the common denominator. Factoring the denominators and generating divisor lists still cost work.

**Diagonal terms.** Write $S(x)=\{x\}-1/2$ off the integers and $S(x)=0$ at integers. On the original integral-sum tuples the weight is $4(\sum_i S(x_i/n))^2$. Each coordinate is uniform among its reduced fractions when $M>0$. Multiplication by a common unit modulo $n$ permutes these tuples transitively on each coordinate, since every unit modulo $q_i$ lifts to a unit modulo $n$ by the Chinese remainder theorem. Summing squares on $C_a$ gives $\sum 4 S(x)^2=(a-1)(a-2)/(3a)$. Thus position $i$ contributes

$$
\frac{M}{\varphi(q_i)}\sum_{a\mid q_i}\mu(q_i/a)\frac{(a-1)(a-2)}{3a}.
$$

**Pair terms.** Expand the two marked positions by inclusion and exclusion into $C_a,C_b$. For a remaining layer $w_m C_m$, the pair $x,y$ contributes only when $mx=-my$ modulo 1. Put

$$
h_a=\gcd(a,m),\quad h_b=\gcd(b,m),\quad
g=\gcd(a/h_a,b/h_b),\quad c=(m/h_a)(m/h_b)^{-1}\pmod g.
$$

The common value $mx=-my$ ranges over $t/g$. In the first fiber, $h_a x=(m/h_a)^{-1}t/g$ modulo 1, with inverse taken modulo $g$. Indeed $h_a x$ lies in the group of order $a/h_a$, on which $m/h_a$ is invertible. Summing $S(x)$ over all $h_a$ preimages gives $S((m/h_a)^{-1}t/g)$ by $\sum_{j=0}^{h-1}S((z+j)/h)=S(z)$, including integral $z$. The second fiber has the opposite sign. Reindexing $t$ now gives

$$
\sum_{mx=-my} S(x)S(y)=-s(c,g),\qquad
s(c,g)=\sum_{t=0}^{g-1} S(t/g)S(ct/g).
$$

Hence multiply by $-8w_m$ and both Möbius signs when adding $s(c,g)$ to $H$ for each unordered pair. For $g\le2$ this sum is zero. Otherwise use the Euclidean algorithm with [Dedekind reciprocity, Theorem 1 in Beck](https://arxiv.org/pdf/math/0112077#page=2), $s(a,b)+s(b,a)=(a^2+b^2+1-3ab)/(12ab)$ for coprime positive arguments.

**A failed shortcut.** Replacing every $c$ by 1 ignores how the two fibers are ordered. Already for denominators $2,3,6$, the layer $a=3,b=6,m=2$ has $g=3,c=2$. The erroneous shortcut gives $H=10/9$ for the full example. The true value is 2, from $1/2+1/3+1/6$ and its complement.

## What runs in SK

The calculation of the two statistics uses exact rational arithmetic in Python and an external mathematical proof. The independent SK program takes actual lists of allowed values prepared by the host. Its count stream starts at $(1,0,0,\ldots)$. Each `PICK` adds shifted copies of the previous stream, one per allowed choice. Induction on positions identifies the entry at index $t$ with the coefficient of $z^t$ in the product of the choice polynomials. See the [definitions and worked example](../book/en/primes.md#gcd-sums). The browser computes each displayed count by S and K and then calculates the two summaries in JavaScript.

### Two algebraic steps with SK proof search

In `check_lemmas` the host re-encodes the two observed six-position rows as polynomial expressions, dropping their common initial factor $w$. For example the second row becomes $1+20w^2+w^4$ with 20 copies written separately. The [SK proof producer and checker](sk_matching.py) expand the expressions, find a pairing of equal monomials on opposite sides and replay that pairing. They check both the fourth-power identity above and

$$
(x-2y)^2+6x^2+(x+2y)^2=4((x-y)^2+(x+y)^2).
$$

To see why the second identity matters, take one term $v^j(1-v)^4$ from the lifted difference. Its five coefficients contribute to $H$ with center $x=2(j+2)-k$ and spacing $y=2$. The identity cancels their contribution for **any** center. Setting $x=1,y=0$ gives cancellation for $M$. The SK calculations use formal variables throughout, with 114,428 and 114,907 contractions respectively. Adding 1 to either left side in separate negative controls leads to rejection. The choice of identities, the passage between representations and the lifting argument remain external.

### Reproduction

To rediscover the small example run this in `research/`. The search groups inputs by the two statistics and checks whether the first count varies within a group.

```python
from itertools import combinations_with_replacement
from gcd_sums import direct, moments

seen = {}
for q in combinations_with_replacement((2, 3, 6), 6):
    a = direct(q)[0]
    previous, first = seen.setdefault(moments(q), (q, a))
    if first != a:
        print(previous, q)
        break
```

From the project root run

```sh
python3 -B research/gcd_sums.py --full
SK_ENGINE=python python3 -B research/gcd_sums.py
```

The extended run compares both statistics against independent integer convolution on 7,567 sorted denominator lists of length 2 through 6 and least common multiple at most 36. It checks the full reconstructed rows through five positions and the positive collision construction through 30 positions. It verifies minima and moment agreement for the zero-versus-one family through 30 positions and compares with direct convolution through 13. SK also checks the first counts at target 30 in 7,126 and 17,546 contractions. The SK tests read 26 entries at target 6 and the two first counts at 18 in both input orders. Reversing the input lists changes the SK terms. Under the same leftmost outermost strategy the two 18-counts take 142,373 and 160,239 contractions in the displayed order, then 535,158 and 703,407 in reverse. A cap of 500,000 leaves both reversed observations unknown. The test uses 800,000 for these four readings.

The problem, operators and proof were chosen by hand. The small collision came from a bounded search. These tests do not establish priority or formalize the general argument as a typed SK proof.
