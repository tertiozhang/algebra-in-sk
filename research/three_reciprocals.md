# Three unit fractions near the smallest possible largest denominator

[Lesson 58](../book/en/primes.md#three-reciprocals) · [Try the construction](https://tertiozhang.github.io/algebra-in-sk/#numbers/three-reciprocals) · [Reproduce](three_reciprocals.py)

Consider positive integers $x\le y\le z$ with

$$
\frac4p=\frac1x+\frac1y+\frac1z
$$

for a prime $p$. Repetitions are allowed. How small can $z$ be? We classify **all** representations in a range near a lower bound. We leave existence outside that range open. This does not resolve the Erdős–Straus conjecture. For the classical split by how many denominators are divisible by the prime, see [Elsholtz and Tao, Section 2](https://terrytao.wordpress.com/wp-content/uploads/2011/07/egyptian-count13.pdf#page=12). We give a self-contained argument for our size window and make no priority claim.

## The first few sizes

Write $L(m)=4m^2-6m+1$. Choose $m\ge4$ with $L(m-1)<p\le L(m)$. Then $z\ge mp$.

Choose any integer $r\ge0$ such that $B=m+r$ satisfies

$$
\max(4B-1,\,2B^2-5B+1)\le L(m-1),\qquad 4r(r-1)<8m-2.
$$

Then all solutions with $z\le Bp$ are given by the following rule. There is at most one.

$$
\boxed{p=L(m)-4j(j+1),\qquad 0\le j\le r}
$$

For an integer $j$ passing this test, take $a=m-1-j$, $b=m+j$. The unique triple in the window is

$$
(x,y,z)=(ab,ap,bp).
$$

Thus $z$ is the global minimum for that prime. Only candidates in the specified band that are prime count. The first offsets below $L(m)$ are **0, 8, 24, 48, 80**. The inequalities always allow $r=0$ and allow $r=1$ for $m\ge6$. There is no claim that infinitely many entries at any fixed offset are prime.

| $m$ | $r$ | Candidates in order | Primes among them |
|---:|---:|---|---|
| 6 | 1 | 109, 101 | 109, 101 |
| 8 | 2 | 209, 201, 185 | none |
| 10 | 2 | 341, 333, 317 | 317 |
| 12 | 3 | 505, 497, 481, 457 | 457 |

For example, $4/101=1/28+1/404+1/707$. No smaller maximum works. At $m=8$ every prime in the band requires $z>10p$ if a solution exists.

## Reverse the search

First use any integer cap $B\ge1$ with $4B-1<p$. Assume $z\le Bp$. Multiplying through by $pxyz$ gives $p\mid xyz$ since $p$ is odd. All three cannot be multiples of $p$ because the sum would be at most $3/p$.

If the only multiple is $bp$, the other two denominators $u,v$ obey

$$
(4b-1)uv=pb(u+v).
$$

This would force $p\mid4b-1$, impossible for $1\le b\le B$. Hence exactly two are multiples, say $ap,bp$ with $1\le a\le b\le B$. Write $D=4ab-a-b$. The remaining denominator is $pab/D\le p/2$ because $D\ge2ab$. It is therefore the smallest. If $a=b$, this denominator is $pa/(4a-2)$, impossible since $p$ divides neither $a$ nor $4a-2$ and $4a-2>a$. Thus $a<b$.

Let $h=\gcd(D,ab)$. The reduced denominator $D/h$ is at least 2 and must divide $p$. This proves the exact rule

$$
p=D/h,\qquad x=ab/h,\qquad y=ap,\qquad z=bp .
$$

Conversely each pair giving a prime under this rule yields the displayed identity. For the cap also check $b\le B$ and $4B-1<p$. In particular $p\le D\le L(b)$ since $a\le b-1$. Two different $a$ at a fixed $b$ cannot give the same prime in this range. The congruence $(4b-1)a\equiv b\bmod p$ has at most one such $a$.

**A failed shortcut.** Requiring $D=p$ too early loses solutions. Take $a=4,b=6$. Then $D=86$, $ab=24$, $h=2$. The resulting triple $(12,172,258)$ represents $4/43$. The next step explains exactly why cancellation can be omitted in our smaller window.

## Why the offsets are forced

Apply the preceding argument with $B=m+r$. Since $p>L(m-1)$ and $p\le L(b)$, we have $b\ge m$. Using $r=0$ already excludes every $z<mp$, even without assuming that $z$ was a multiple of $p$ at the outset.

For consecutive $a,b$, the number $a+b$ is coprime to $ab$, so $h=1$. If $h>1$ then $a\le b-2$ and

$$
p\le D/2\le 2b^2-5b+1\le L(m-1).
$$

This is impossible. Thus $D=p$. Since $p$ is odd, the sum $a+b$ is odd. Write it as $2c-1$ and set $a=c-1-j$, $b=c+j$ for an integer $j\ge0$. Then

$$
D=4(c-1-j)(c+j)-(2c-1)=L(c)-4j(j+1).
$$

We have $c\ge m$ by the lower edge of the band. If $c\ge m+1$ then $j\le r-1$, so $D\ge L(m+1)-4r(r-1)>L(m)$, also impossible. Hence $c=m$. For the converse, the width condition forces $r\le m-2$ (already $4(m-1)(m-2)\ge8m-2$ for $m\ge5$, and $m=4$ has $r=0$). Thus $a$ is positive. Substitution proves the formula, and the offsets increase strictly.

## How many primes can be this close?

The permitted number of sizes grows. For all sufficiently large $m$, $r=\lfloor\sqrt m\rfloor$ satisfies both inequalities, since $2(m+r)^2/m^2\to2$ while $L(m-1)/m^2\to4$. Yet the primes admitting $z\le (m+\lfloor\sqrt m\rfloor)p$ have relative density zero among primes. Up to $X$ there are $O(\sqrt X)$ bands, each giving at most $O(X^{1/4})$ candidates. In total this is $O(X^{3/4})$.

For completeness, the central binomial coefficient $\binom{2n}n$ is at least $4^n/(2n+1)$. The exponent of each prime $q$ is a sum of contributions $\lfloor 2n/q^k\rfloor-2\lfloor n/q^k\rfloor$, each 0 or 1. Thus each prime contributes a factor at most $2n$. Taking logarithms gives $\pi(X)\gg X/\log X$ with $n=\lfloor X/2\rfloor$, enough for the density claim. This counts primes with a small representation, regardless of whether the others have any representation.

## What is executed?

The [SK constructor](../book/en/primes.md#three-reciprocals) takes Church numerals $u=a-1$ and $v=b-1$. It computes both raw numbers $D=4uv+3(u+v)+2$ and $ab=(u+1)(v+1)$ and passes them to a continuation. This expansion needs only addition, multiplication and successor. It eliminates subtraction. The host chooses pairs, cancels the common factor, checks primality and assembles the remaining denominators. In the browser the proven window already guarantees no cancellation. The identities and complete classification are external proofs. The program did not infer the theorem.

Run `python3 -B research/three_reciprocals.py`.

* Two SK reducers check the raw pair for all 120 choices $1\le a<b\le16$.
* Independently, for primes from 11 through 500, try $p/4<x\le3p/4$. For $m'/n'=4/p-1/x$ use $n'/m'<y\le2n'/m'$ with $y\ge x$ and solve for $z$. Of 3,071 triples, precisely 131 satisfy $z\le p\lfloor p/4\rfloor$. They agree as sets with the reversed search.
* Enumerating the 499,500 pairs through $b=1000$ and keeping primes $p>4b-1$ gives 92,271 triples for 57,738 distinct primes. Among them 5,434 triples lie in the theorem's window for $m\ge4$, using the largest permitted $r$ and truncating at $b=1000$. The converse check also scans primes absent from the table. These counts are bounded computations.
