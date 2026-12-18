# Which polynomial partners can keep a prime entry?

[Previous low-degree result](prime_formula_search.md) · [Classification by the multiplier](prime_polynomials.md) · [Checks and SK proof](prime_rigidity.py)

Let $R(x)$ be the prime divisors of $x(x+1)$, pooled into one set. Take two **fixed, distinct, nonconstant** rational-coefficient polynomials with positive leading coefficients. At positive integer parameters where both starts are positive integers, ask when their lists agree and one of the four entries is prime. There is no degree limit.

## Claim

For any such pair of formulas, **all but finitely many hits containing a prime** have the following form. Write the card with the prime as $(p,p+\delta)$, $\delta=\pm1$, in either order. The other card is given by its smaller entry y.

| Prime slot | Prime p | Other start y | Required power of two |
|---|---|---|---|
| either $\delta$ | $p$ | $p^2-1$ | $p-\delta$ |
| $\delta=1$ | $k(k-1)-1$ | $kp$ | $k+1$ |
| $\delta=1$ | $k(k+1)-1$ | $kp-1$ | $k-1$ |

The last two rows use $k\ge2$. Every row has equal supports whenever its conditions hold. This is a necessary classification for infinite repetition. It gives no infinitude of primes, no effective list of exceptions here, and no classification of pairs from an unrestricted search. The exceptional set depends on the fixed formulas.

In particular, through a bound B on both starts a fixed finite list of these polynomial pairs supplies only $O_{\rm list}(1+\log B)$ distinct hits containing any prime. Each row has just one power of two to choose, bounded by $B+2$. If p is the smaller **entry on its own card**, only $\delta=1$ is relevant.

## Consequence for three cards

For a given prime $p>5$, all three rows together give **at most one** combination of the prime's slot and its other card. Indeed, the square row cannot apply to both slots since the two powers of two would differ by 2, forcing $p=3$. In either quadratic row write $p+1=a(a+1)$ with $a\ge2$. This determines a uniquely. The two tests on the last column now ask whether $a+2$ or $a-1$ is a power of two. Both are powers of two only for $a=2$ since they differ by 3. This gives $p=5$. For overlap with the square row, $p-1=(a-1)(a+2)$ could be a power of two only in that same case, and $p+1=a(a+1)$ cannot be a power of two because of its odd factor greater than 1. At 5 the three recipes do give three partners, 24, 15 and 9.

Consequently **three distinct fixed polynomials as above can give only finitely many triples of distinct cards with the same front and any prime entry**. Otherwise some slot would be prime infinitely often and eventually greater than 5. Apply the classification separately to its two partners. Outside their finite exceptional sets both partners would have to be the same. This also works for a fixed finite collection of pairs of formulas, even if different pairs take different parameter values, when asking for two distinct partners of the same prime card. It does not exclude further numerical partners from outside that collection. For instance, the start 11 has partners 32 and 242, with 242 outside the list.

## 1. A multiplier exists as a polynomial

It suffices to consider one choice of prime slot and one ordering of the other pair that occur infinitely often. Write P for the polynomial taking the prime values. It is irreducible over the rationals. Otherwise, after clearing a fixed denominator it would be a product of two growing integer factors, impossible at arbitrarily large prime values.

The prime divides a member of the other pair. Write this member $KP$ and its neighbor $KP+s$ with $s=\pm1$. The quotient K takes positive integral values on the chosen subsequence. Polynomial division leaves a proper fraction tending to zero, which vanishes identically because its values there have a bounded denominator. Thus K is a polynomial.

Use signed variables
$$
X=\delta P,\qquad F=X+1,\qquad L=s\delta K,\qquad M=LX+1.
$$
The two products are $XF$ and $LX M$. Write $n=\deg X$, $d=\deg L$. By the [two-mark theorem](prime_polynomials.md), their sets of complex roots differ by at most one point. Denominators can be cleared with a common scalar for this necessary condition. If L is constant and different from 1, F and M have disjoint nonempty sets of roots outside X, impossible. For $L=1$ the original two positive cards would be identical. Hence $d>0$.

The product $LX M$ has at least $n+d+1$ distinct roots, since all excess multiplicities use zeros of $(LX)'$, which has degree $n+d-1$. On the other hand $XF$ has at most $2n$. Thus $d\le n$.

If X and L share a root, irreducibility and the degree bound force $L=cX$ for a rational constant $c\ne0$. Here $d=n$, so the root counts force every root of F to occur on the right. Evaluating at $X=-1$ gives $c=-1$. Back in positive numbers $K=P,s=-1$. The other card has entries $p^2-1,p^2$. The extra factor $p-\delta$ shares no primes with p and can share only 2 with $p+\delta$. Conversely a power of two here is covered. This is the first row.

## 2. When X and L are coprime, one extra root forces an identity

The roots of $LM$ are disjoint from those of X. At most one is outside F. Consider the rational function
$$
Q=\frac{M}{LF}=1-\frac{L-1}{LF}.
$$
If the leading coefficient of F is c, then at infinity $Q=1-c^{-1}T^{-n}+O(T^{-n-1})$. Its logarithmic derivative $Q'/Q$ has leading term $(n/c)T^{-n-1}$. All its finite poles are simple and lie among the roots of F and at most one further point. A nonzero rational function decaying to order $n+1$ needs at least $n+1$ poles counted with multiplicity. Hence F has n distinct roots, and there is exactly one extra point r, a root of $LM$ outside F. The only mark has been used, so every root of F belongs to $LM$. In particular r is rational by conjugacy.

Put $z=T-r$ and $\dot A=zA'/n$. Comparing leading terms gives the exact identity
$$
\frac{Q'}{Q}=\frac{n}{z F},\qquad
\frac{\dot Q}{Q}=\frac1F. \tag{2}
$$

At a root of F either $L=0$ or $L=1$. Thus $V=L(L-1)/F$ is a nonzero polynomial of degree $e=2d-n$. In particular $n\le2d$. Direct differentiation of (2) gives
$$
V(\dot X-X)=L+\dot L. \tag{3}
$$
Indeed the numerator of $\dot Q/Q$ over $MLF$ is $L(L-1)\dot X-F\dot L$, and $LM/F=L^2-V$.

Two different ways of reading (2) and (3) leave almost no room for degrees.

## 3. First bound from a sum of squares

Set $H=\dot F-F$ and $b=n-d$. By (3), $H+1=(L+\dot L)/V$ has degree $d-e=b$, since the leading coefficient of $L+\dot L$ cannot vanish. For $b>0$, H has degree exactly b. In the shifted coordinate, F consists of its leading term $cz^n$ and terms of degree at most b, since the operator $A\mapsto\dot A-A$ kills just the term of degree n.

Let $\alpha$ run over the n roots of F in the z coordinate. At such a root, $Q'/Q$ has residue a nonzero integer $m_\alpha$, the multiplicity of a zero of Q or the negative multiplicity of a pole. Equation (2) gives
$$
H(\alpha)=\frac{\alpha F'(\alpha)}{n}=\frac1{m_\alpha}.
$$
This value is real **even when the root is not**. So is $H(0)$ since the shift was rational.

The first $d-1$ coefficients below the leading term of F vanish. Newton's identities therefore give $\sum_\alpha\alpha^j=0$ for $1\le j<d$. If $0<2b<d$, expand
$$
\sum_\alpha (H(\alpha)-H(0))^2=0.
$$
Every monomial used has degree between 1 and $2b$. Every summand is a nonnegative real number. Thus H takes the same value at all n roots, impossible for degree $0<b<n$. For $n>d$ this proves $2(n-d)\ge d$.

## 4. Second bound from divisibility

Substitute $F=L(L-1)/V$ in (3) and collect terms to get
$$
(L-1)\big(2V\dot L-L\dot V-(L+1)V\big)=V(1-V). \tag{4}
$$

If $V\ne1$, this gives $d\le2e=4d-2n$, or $2n\le3d$. For $n>d$ the first bound gives the opposite inequality. Equality would require
$$
L=1+cV(V-1)
$$
for a constant $c\ne0$, with V nonconstant. But
$$
\frac{LM}{F}=L^2-V=(V-1)\left(c^2V^2(V-1)+2cV-1\right).
$$

The cubic in parentheses has at least two distinct roots other than 1. For $c=1/2$ it is $(V-1)(V^2/4+1)$. Otherwise 1 is not a root. A triple root would have to be $1/3$ by the quadratic coefficient, then $c=6$ by the linear coefficient, giving constant term $-4/3$ instead of $-1$. Each of the two values has a preimage under the nonconstant V. At those points $L^2=V\notin\{0,1\}$, so $F=L(L-1)/V\ne0$, yet $LM=0$. This gives two extra roots, impossible.

Thus for $n>d$ the only possibility is $V=1$, $X=L(L-1)-1$. Its leading coefficient is positive, forcing $\delta=1$. Returning to K gives $p=k(k-s)-1$ at $k=K(t)$. Since $kp+s=(k-s)^2(k+s)$, the prime sets agree exactly when $k+s$ is a power of two, as in the [multiplier theorem](prime_polynomials.md). This gives the last two rows.

## 5. The equal-degree case

For $n=d$, H is constant, so the signed orders $m_\alpha$ at all roots of F are equal. They cannot vanish. At a root of F the only possible values of L are 0 and 1.

* If the orders are negative, L vanishes at every root of F. In fact any root with $L=1$ would have M vanishing and could not give a pole. Thus $L=cF$. Now $M=cX(X+1)+1$ vanishes only outside F and must have just one distinct root. The quadratic $cu(u+1)+1$ must itself have a double root (each complex value has a preimage under X), so $c=4$. Then $M=(2X+1)^2$, coprime at every integral input to $X(X+1)$ and eventually greater than 1 in absolute value. No infinite hits.
* If the orders are positive, L can have no root in F. All its roots coincide at $z=0$, giving order $-n$ there for Q. The sum of the orders is zero since $Q$ tends to 1. Thus the order at every root of F is 1. We have $Q=F/(cz^n)$ with c the leading coefficient of F, and $H=1$ forces $F=cz^n-1$. Using $Q=1-(L-1)/(LF)$ now gives $L=cz^n$, $X=L-2$. Thus $p=k-2\delta$ and $s=1$. Every prime of k must occur in $(k-2\delta)(k-\delta)$, so k is a power of two. Then p is even, excluding all but finitely many prime values.

This exhausts the coprime case and proves the claim.


## An exact algebraic byproduct

Sections 2–5 did not require primality until interpreting the results. For **any** nonconstant coprime $X,L\in\mathbb Q[T]$, the distinct root sets of $X+1$ and $L(LX+1)$ differ by at most one point if and only if a row below holds. In this table “one root” means one distinct complex root, so its polynomial is a constant times a positive power of a rational linear polynomial.

| Relation | Must have one root |
|---|---|
| $X=L(L-1)-1$ | $L+1$ |
| $X=L-2$ | $L$ |
| $L=4(X+1)$ | $2X+1$ |

Indeed adjoining the roots of X to both sets preserves the difference because of coprimality. This recovers the degree bound $d\le n$. The arguments give the three relations. For each one, factoring $LM$ gives the listed extra factor, with no shared root with F, and the remaining roots agree with F. This is a classification of the **root condition**. Integral matches still need their own prime tests. The last row illustrates the difference especially well. [Independent counterexample search](prime_root_audit.md).

## Which parts run as SK proofs?

Use $D(u)$ to mean that a polynomial vanishes identically. Write $x,l,v$ for $X,L,V$ with $f=x+1$ and $m=lx+1$. Put
$$
\begin{aligned}
A&=l(l-1)-vf,\\
B&=\dot v f+v\dot x-(2l-1)\dot l,\\
T_0&=(\dot l x+l\dot x)lf-m(\dot l f+l\dot x)-ml,\\
C&=v(\dot x-x)-l-\dot l,\\
G&=(l-1)(2v\dot l-l\dot v-(l+1)v)-v(1-v).
\end{aligned}
$$

The premises $A=B=T_0=0$ express the definition of V, its differentiated version with reversed sign, and (2) after clearing denominators. The [formal polynomial program](sk_polynomial.md) checks these two identities, with the six letters and derivatives treated as independent formal inputs.

$$
T_0-(\dot x-x)A=fC,\qquad
G=v(C-B)-(v+\dot v)A.
$$

The checks use 655,319 and 813,778 SK contractions, respectively. Four more checks cover the factorization in the degree boundary, its $c=1/2$ special case after clearing 4, the shared-quadratic factorization and the square in the equal-degree argument. Adding 1 to the right side is rejected separately for all six. These are formal coefficient checks, not evaluations at selected values.

A separate [typed certificate](prime_rigidity.py) uses a 319-leaf SK term. It accepts the following evidence.

* Left multiplication preserves zero, subtraction preserves zero, and $f$ can be cancelled from a zero product.
* A, B and $T_0$ vanish.
* A zero proof for $T_0-uA$ can be rewritten as a zero proof for $fC$.

It derives that $v(C-B)-wA$ vanishes. The first identity supplies the mathematical justification of the rewrite with $u=\dot x-x$. The second identifies the conclusion with $G=0$ when $w=v+\dot v$. The erased term takes 311 contractions on symbolic inputs. Removing any premise changes the claim and the submitted certificate no longer checks. Cancellation here uses $f\ne0$ **as a polynomial**, without assuming $f(t)$ is nonzero for every input.

The connection between the Boolean identity tests and the hypotheses of the typed derivation is made explicitly in this text, not by adding an unchecked rule to the type checker. The logarithmic derivative, the passage from poles to integer residues, Newton's identities, the nonnegative sum and the number theory of the two-mark test remain external reasoning.

Can we find (4) without giving the program the target? The [elimination search](prime_elimination.md) recovers it up to sign. The same note proves a uniqueness result for the factor cancelled in this derivation.

## Reproduction and scope

Run `python3 -B research/prime_rigidity.py`. The three forms describe 17 of the [22 prime-start pairs through ten million](prime_census.md), with counts 5, 6, 6 in table order. The pairs outside are $(2,8),(5,80),(11,242),(4409,551124),(116189,149999999)$. They remain valid. No single fixed polynomial pair can produce infinitely many hits **outside** the list with a prime slot. These five examples do not count how many exceptional pairs there are globally.

The earlier constructions appear in [the partner note](prime_partners.md#a-useful-source-of-examples). The question here is their necessity for fixed polynomial families. [Zhang's quadratic and cubic](https://ryzfsu.github.io/papers/equal-radicals-consecutive-products.pdf#page=6) concern frequent pooled matches without a prime requirement. For the external finite-prime theorem used at the start see [Bugeaud, Evertse and Győry, Theorem A](https://irma.math.unistra.fr/~bugeaud/travaux/BuEvGy-AAdef.pdf#page=2). Our literature check was targeted. No priority or independent peer review is claimed.
