# Which formulas keep producing prime-support partners?

[Exact arithmetic and SK certificate](prime_polynomials.py) · [Previous census](prime_reverse.md) · [Shared-base theorem](power_support.md)

Let $S(n)$ be the set of primes dividing a nonzero integer $n$, ignoring sign and multiplicity. Fix $s=1$ or $-1$. At integers $k,x\ge2$, compare

$$
S(x(x+1))=S(kx(kx+s)). \tag{1}
$$

Can one fixed formula $x=f(k)$ produce infinitely many hits? Here “formula” means **any rational function over the rationals**, evaluated away from its poles and required to give an integer at a hit. Neither primality of $x$ nor coprimality with $k$ is assumed.

## Classification

These are all the formulas with infinitely many hits. The last column describes **every** hit for that row, subject to $k,x\ge2$. A power of two includes 1.

| $s$ | $x=f(k)$ | Must be a power of two |
|---:|---|---|
| $+1$ | $k-2$ | $k$ |
| $-1$ | $k$ | $k-1$ |
| $+1$ | $k(k-1)-1$ | $k+1$ |
| $-1$ | $k(k+1)-1$ | $k-1$ |

In particular **above the diagonal** $x>k$ there is just one formula per sign, $x=k(k-s)-1$. It accounts for 40 of the 46 rows in the previous bounded search. This says nothing about how often its values are prime. A different formula can have finitely many hits, possibly many more than six. The six other rows are not ruled out and we do not prove that all exceptional pairs form a finite set.

As an application, the ratios $(x+1)/(k(k-s))$ on those six rows, in order of increasing $k$, are $1/6,1/6,1/11,7/25,1/273,3/43$. Fixing **any** positive rational ratio other than 1 allows only finitely many hits. Allowing the ratio to vary is a different question.

## The test behind the proof

Given nonzero integer polynomials $P,Q$, mark every complex root that occurs in exactly one of them. Count each such root once. This is a test of polynomial identities over characteristic zero. No numerical root approximations are needed.

**Two marked roots suffice for finiteness.** If at least two roots are marked, only finitely many integers $t$ with $P(t)Q(t)\ne0$ can have $S(P(t))=S(Q(t))$.

Take the product $u$ of the distinct primitive irreducible factors unique to $P$, and $v$ for $Q$, using positive leading coefficients. Empty products are 1. We can write $P=ui,Q=vj$ over the integers. Euclid's algorithm over the rationals followed by clearing denominators gives integer polynomials $a,b,c,d$ and positive integers $L,R$ with

$$
ua-Qb=L,\qquad vc-Pd=R.
$$

At a hit, each prime of $u(t)$ divides $P(t)$, hence $Q(t)$, hence $L$. Each prime of $v(t)$ likewise divides $R$. All prime divisors of $(uv)(t)$ therefore belong to the **fixed** finite set $S(LR)$.

Here is the external number theory. For an integer polynomial $H$ with at least two distinct roots and a fixed nonempty finite prime set, the part of $|H(t)|$ supported on that set is at most $C|H(t)|^{1-\epsilon}$ for some $C,\epsilon>0$, away from zero inputs and zero values. See Gross and Vincent's result as stated in [Bugeaud, Evertse and Győry, Theorem A](https://irma.math.unistra.fr/~bugeaud/travaux/BuEvGy-AAdef.pdf#page=2). Use $H=uv$, adjoining 2 to the set if needed. At a hit this bounds $|H(t)|^\epsilon$ by $C$, which cannot hold for arbitrarily large $|t|$. We have not computed the size bound.

An important subtlety is to remove a factor **entirely from the comparison** if it occurs on both sides. Comparing $T^3$ with $T$ by cancelling only their gcd would leave $T^2$ against 1 and change the question. Instead the program first takes the squarefree parts, then divides both by their common part. A pair of nonreal conjugate roots already counts as two.

## What the SK proof establishes

For a fixed prime, interpret $D(w)$ as divisibility of $w$ by this prime. Given splitting of products at a prime, lifting divisibility into either side of a product, and closure under subtraction, the [proof checker](sk_evidence.py) checks the following implication for arbitrary $u,v,i,j,a,b,c,d$.

$$
(D(ui)\to D(vj))\to (D(vj)\to D(ui))\to D(uv)
\to D\big((ua-(vj)b)(vc-(ui)d)\big).
$$

The same 262-leaf SK term works for every pair of polynomial identities. On the left branch it uses the forward implication and on the right it uses the reverse. The two open replays with symbolic evidence take 153 and 167 contractions. Tests reject dropping subtraction, removing the forward direction, repeating that direction instead of reversing it, and claiming the left factor alone.

The checker sees products and differences. Python constructs the polynomials and checks both identities coefficient by coefficient. The root count, the theorem on prime divisors of polynomial values and the classification below are outside this SK proof. The underlying prime splitting rule has its own [conditional proof](prime_euclid.md).

## Proof of the classification

A rational function is a polynomial plus a proper fraction tending to zero. Clear the fixed denominator of the polynomial's coefficients. At integral hits the scaled proper fraction is integral and hence eventually zero. Infinitely many hits force it to vanish identically. A constant $x\ge2$ is impossible by the two roots of $T(Tx+s)$ against a constant. Write $X=f(T)$ of degree $n\ge1$ with positive leading coefficient, and put

$$
F=X+1,\qquad M=TX+s=TF-(T-s),\qquad P=XF,\quad Q=TXM.
$$

Clear a common scalar denominator in $P,Q$. Equal supports remain equal after multiplying both integers by the same positive integer. We need only this implication.

A root of $M$ is never a root of $X$, and it meets $F$ only at $s$. A root of $F$ can meet $Q$ only at 0 or $s$. Thus each root of $M$ outside $s$, and each root of $F$ outside $0,s$, is marked. These two collections are disjoint. Also 0 is marked if $X(0)F(0)\ne0$. Together there may be at most one mark.

### Case 1. All roots of M are at s

Write $M=c(T-s)^{n+1}$. Since $M(0)=s$ and $c>0$, we must have $s=1$, $c=1$, and $n$ odd. Then $X(0)=M'(0)=-(n+1)$, so 0 is already marked. But

$$
F=(T-1)\frac{(T-1)^n+1}{T}.
$$

The quotient has $n-1$ distinct roots away from 0 and 1. They must be absent, forcing $n=1$ and $X=T-2$.

### Case 2. M has a root outside s

That root uses the only mark. Thus $F=cT^a(T-s)^b$ with $a+b=n$, $c>0$. Also $X(0)F(0)=0$.

* If $b=0$, then $M=cT^{n+1}-T+s$ has no root at $s$. It must be a power of one linear polynomial. Its derivative has $n$ simple roots, forcing $n=1$. Zero discriminant gives $s=1,c=1/4$. At any integral input write $k=4u$. Then $x=u-1$, $M(k)=(2u-1)^2$. Every prime of $M(k)$ has to divide $x+1=u$, impossible for $u\ge3$. This candidate passes the root test but yields no hits.
* If $b\ge2$, divide $M$ by $T-s$. The quotient $J=cT^{a+1}(T-s)^{b-1}-1$ has no root at 0 or $s$. Outside those points its derivative can vanish only at $(a+1)s/n$, with multiplicity one. A single root of multiplicity $n$ would require $n=2$, so $J=cT(T-s)-1$, whose discriminant $c^2+4c$ is positive. Impossible.
* If $b=1$, then $M=(T-s)(cT^n-1)$. The second factor has $n$ simple roots, at most one away from $s$. For $n=2$ it must vanish at $s$, giving $c=1$ and $X=T(T-s)-1$. For $n=1$, $F(0)\ne0$ forces $X(0)=0$, giving $s=-1,c=1,X=T$.

### Checking exactly when the survivors work

For $x=k-2,s=1$, the second product is $kx(k-1)^2$. The extra primes of $k$ must divide $k-2$, hence only 2 can occur. Conversely every admissible power of two works. For $x=k,s=-1$, the extra factor is $k-1$ against $k(k+1)$, giving the same test on $k-1$. For $x=k(k-s)-1$ we have $x+1=k(k-s)$ and $kx+s=(k-s)^2(k+s)$. Every prime of $k+s$ must divide $k-s$ since $kx+s$ is coprime to $kx$. Their gcd divides 2, and when $k+s$ is even so is $k-s$. All four rows therefore have infinitely many hits.

The first row is the classical construction described by [Hercher, `1](https://cs.uwaterloo.ca/journals/JIS/VOL28/Hercher3/hercher15.pdf#page=2) for the stricter componentwise comparison. The pooled question allows a prime to switch components. For the pooled problem, [Ruiyi Zhang, Theorem 2](https://ryzfsu.github.io/papers/equal-radicals-consecutive-products.pdf#page=6) exhibits a quadratic and a cubic in a separate parameter. Our restriction to rational functions of the multiplier matters. We make no priority claim for the classification.

## Reproduction

Run `python3 -B research/prime_polynomials.py --full`. The program tests polynomial arithmetic on repeated, nonmonic, constant and irreducible examples with known roots. Of 9,493 nonzero evaluations, 2,575 have matching supports. All pass the fixed-prime restriction. Across the four families and the false lead there are 628 admissible tests through $k=150$ with 28 hits. The scan uses both signs, degree 1 through 4, integral numerator coefficients from −4 through 4 with positive leading coefficient, and a common denominator 1 through 4 in lowest terms. The full run tests 229,680 signed formulas. The short run stops at degree 2 with 2,616 formulas. Both leave exactly the four rows and the false lead. The finite scan checks the proof and does not supply its degree bound.
