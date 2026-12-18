# Products with a fixed sum and gcd

[Experiment](product_stride.py) · [Choose products](https://tertiozhang.github.io/algebra-in-sk/#numbers/product-stride) · [English lesson](../book/en/primes.md#product-stride) · [中文入门](../book/zh/primes.md#product-stride)

Let two positive integers have sum $N$ and greatest common divisor $g$. Require $g\mid N$ and $m=N/g\ge2$. Divide both entries by $g$. In increasing order every possible pair now has the form $(a,m-a)$ with $1\le a\le m/2$ and $\gcd(a,m)=1$. Its original product is $g^2 P(a)$ where $P(a)=a(m-a)$.

## Recovering a pair

For a proposed product $Q>0$, require $g^2\mid Q$ and put $p=Q/g^2$. The exact test is

$$
m-1\le p\le \lfloor m^2/4\rfloor,\qquad
\gcd(p,m)=1,\qquad m^2-4p=h^2\quad(h\ge0).
$$

Necessity follows from $p=a(m-a)$ and $h=m-2a$. Conversely $h$ and $m$ have the same parity by reduction modulo 4. The roots $(m-h)/2,(m+h)/2$ are positive, have product $p$ and are coprime since any common prime divides both $m$ and $p$. Multiply them by $g$ to recover the unique unordered answer. For $(N,g,Q)=(28,2,132)$ this gives $(6,22)$.

## Which congruence is shared by all the products?

Let $D$ be the gcd of all differences $P(b)-P(a)$. Set $D=0$ for a singleton. For $D>0$ all normalized products equal $m-1$ modulo $D$, and a positive modulus has this property exactly when it divides $D$. In the original units the step is $g^2 D$. The congruence alone does not suffice for recovery. For $m=14$, the number 17 passes the range, congruence and coprimality tests but $196-68=128$ is not a square.

A certificate is a nonempty subset of products whose differences already have gcd $D$. It gives an **upper bound** on the gcd of all differences. A separate divisibility argument supplies the matching lower bound. Here are both the step and the minimum size of such a subset.

| Normalized sum | $D$ | Minimum size |
|---|---:|---:|
| 2, 3, 4, 6 | 0 | 1 |
| 10 | 12 | 2 |
| All others | $\gcd(2m,24)$ | 3 if $D=4$ or if $15\mid m$ and $D\ne12$, otherwise 2 |

For the lower bound, when $3\mid m$ all products are $-a^2\equiv-1\bmod 3$. For odd $m$ each product is even. For even $m=2s$ write $a=s-r$ so $P(a)=s^2-r^2$. Allowed $a$ are odd. If $s$ is odd then $r$ is even and all differences are divisible by 4. If $s$ is even then $r$ is odd and $r^2\equiv1\bmod 8$. Combining the two primes gives $\gcd(2m,24)$. Direct inspection settles the singletons and $m=10$, where the only products are 9 and 21.

### Shortest certificates

The constructions below also show that there are no more singletons. For any two products to be a certificate they must differ by exactly $D$.

**Odd sums.** Write $m=2s+1$ and $a=s-r$. The product is $s(s+1)-r(r+1)$ and admissibility is $\gcd(2r+1,m)=1$. If $3\nmid m$, take offsets 0 and 1 for a gap of 2. If $3\mid m$ and $5\nmid m$, take 0 and 2 for a gap of 6. For $15\mid m$ a gap of 6 would require offsets $(0,2)$ or $(2,3)$, by factoring $(r'-r)(r'+r+1)=6$. Both require the forbidden offset 2. Instead use **summands** $a=1,2,4$. Relative to the first product the gaps are $m-3$ and $3(m-5)$, with gcd $\gcd(m-3,6)=6$.

**Even sums with odd half.** For $m=2s$ and odd $s$, the offsets are even and coprime to $s$. Beyond the exceptions $s\ge7$. If $3\mid s$, offsets 2 and 4 work and give 12. Otherwise use 2, 4 and 6. The two differences from offset 2 have magnitudes 12 and 32 with gcd 4. Two distinct positive even squares cannot differ by 4. Offset 0 would give a non-coprime pair. This case includes $m=30$, where $15\mid m$ but two products suffice.

**Even sums with even half.** The offsets are odd and coprime to $s$. When $3\nmid s$ use 1 and 3 for a gap of 8. When $3\mid s$ and $5\nmid s$ use 1 and 5 for 24. If $60\mid m$, the only possible positive odd square gaps of 24 come from $(1,5)$ or $(5,7)$ by factoring the difference of squares. Both fail because $5\mid s$.

In this last case take $v$ to be the odd part of $s$. It is a multiple of 15. Use offsets $1,v-2,v+2$, all smaller than $s$ and coprime to it. From the largest product the two gaps are $A=(v-2)^2-1$ and $B=(v+2)^2-1$. Then

$$
(v+4)A+(4-v)B=24.
$$

Thus any common divisor divides 24. For $m=60$ the three products are $899,731,611$. Their gaps 168 and 288 give $19\cdot168-11\cdot288=24$.

The related characterization of moduli where every unit squares to one is [Chebolu, Theorem 1.1](https://arxiv.org/pdf/1104.5052#page=2). Here the factors come from a restricted interval and the modulus need not divide $m$. The proof above also addresses minimality of the subset. No priority claim is made.

## A factor of two in the language of a proof

Replace the offset 2 by a fixed integer $t\ge2$. Write

$$
A(v)=(v-t)^2-1,\qquad B(v)=(v+t)^2-1,\qquad C=4t(t^2-1).
$$

For this section $v$ runs over **all integers**, independently of the sum problem. There are three different minima.

| Question | Least positive answer |
|---|---:|
| Which constant can be written as $UA+WB$ with $U,W\in\mathbb Z[v]$? | $C$ |
| What if the coefficients of $U,W$ may be rational but both functions must take integer values on every integer? | $C/\gcd(2,t-1)$ |
| Which constant is divisible by every $\gcd(A(v),B(v))$? | $C/\gcd(2,t-1)$ |

For background on the difference between a resultant, the least positive constant in a polynomial Bézout identity and gcds of values, see [Bodin and Drouin, section 6](https://arxiv.org/pdf/2409.01224#page=9). In this family the two roots of each polynomial are two apart. They stay distinct modulo every odd prime, so Proposition 6.1 there already explains why a discrepancy between the first and third rows could only involve the prime 2. At 2 the roots merge. The following direct proof determines the discrepancy, including its exponent, and constructs the middle row.

**Integer coefficients.** Direct multiplication gives

$$
(v+2t)A+(2t-v)B=C.
$$

Suppose $UA+WB=c$ with integer coefficients. At $v=t-1,t+1$ we have $A=0$ and $B=4t(t-1),4t(t+1)$ respectively. Therefore

$$
W(t-1)-W(t+1)=\frac{2c}{C}.
$$

Every polynomial with integer coefficients takes values of the same parity at arguments two apart. Thus $2c/C$ must be an even integer, giving $C\mid c$ regardless of degree.

**Numerical necessity.** The same two substitutions imply that the universal multiple of the gcds must be divisible by

$$
\operatorname{lcm}(4t(t-1),4t(t+1))=C/\gcd(2,t-1).
$$

This also bounds every integer-valued certificate from below. For even $t$ we are done. For odd $t$ the two evaluations alone have lost a factor of two.

**An integer-valued certificate that attains the bound.** Add the cancelling pair $BA-AB$ to obtain

$$
(v+2t+B)A+(2t-v-A)B=C.
$$

When $t$ is odd, $A(v)\equiv B(v)\equiv v\bmod 2$ since $v^2\equiv v\bmod 2$. Both multipliers are even at every integer. Divide the identity by 2. The two resulting polynomials are integer-valued, even though their leading coefficients are $1/2$ and $-1/2$. This proves equality in both remaining rows. The adjusted identity uses exactly the same $A,B$ and the cancelling pair changes which divisions are legal.

The numerical bound occurs as an actual gcd. For each prime power in the lcm above choose whichever of $t-1,t+1$ gives a gcd containing that prime power. Combine those congruences on $v$ by the Chinese remainder theorem. No larger gcd is possible by the identity. For example $t=3$ gives $C=96$. The two substitutions give gcds 24 and 48. At $v=4$ the values are 0 and 48. Every numerical gcd divides 48, while the parity of $W(2)-W(4)$ rules out a certificate for 48 with integer coefficients.

## Reproduction and boundaries

```sh
python3 -B research/product_stride.py --full
SK_ENGINE=python python3 -B research/product_stride.py
```

The host implements the discriminant test, the explicit certificate construction and independent enumeration. For each normalized sum through 4,096 the extended run computes all primitive products and tests whether consecutive products can realize the gcd. The products increase strictly up to the midpoint, so a gap of $D$ would be consecutive. There are 4 singleton cases, 3,205 requiring two products and 886 requiring three. The inverse check compares 2,770,750 triples with direct construction for $2\le N\le96$, $1\le g\le\lfloor N/2\rfloor+1$ and $0\le Q\le\lfloor N^2/4\rfloor+1$. For $2\le t\le36$ it checks all $0\le v<C$. This suffices at each fixed $t$ because the numerical gcd equals $\gcd(A(v),B(v),C)$ and therefore has period $C$.

The hand-written closed SK terms `STRIDE` and `NEED` take only the Church numeral $m$. They use [Euclid's algorithm](euclid.py) and equality tests. The extended run checks the two outputs through 512, with at most 84,078 contractions per observation. The [browser](https://tertiozhang.github.io/algebra-in-sk/#numbers/product-stride) runs the terms and separately builds a selectable list in JavaScript for $2\le m\le120$. Its first shortest subset can differ from the explicit construction. At 60 it picks 59, 371 and 539 instead.

The two symbolic identities for $C$ are checked without substituting numerical values for $v,t$. The host supplies the syntax. An [SK proof producer and checker](sk_matching.py) finds and verifies a pairing of the expanded monomials in 81,288 and 338,405 contractions respectively. Adding 1 to the right side causes both checks to reject. The choice of the identities, the divisibility and minimality arguments, and the proof of integrality after dividing by two are external mathematics. The finite checks alone would not prove them.
