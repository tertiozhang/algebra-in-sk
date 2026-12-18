# How far can fixed polynomial formulas take a prime-support search?

[Search code](prime_formula_search.py) · [Infinite versus finite](prime_orbits.md) · [Run the residue tests in SK](prime_rotations.md)

Write $R(x)$ for the primes dividing $x(x+1)$. Give two **distinct** nonconstant polynomials $X,Y$ over the rationals with positive leading coefficients. Take positive integer parameters $t$, requiring positive integral outputs and $R(X(t))=R(Y(t))$. A hit with equal outputs can be ignored, since it occurs only finitely often.

We address three questions about this restricted problem.

* Can a family that hits with positive density keep producing primes? **No.** Eventually all four entries are composite.
* Which pairs through degree three can hit with positive density? Up to interchanging the two cards and an affine substitution, only the quadratic and cubic of [Ruiyi Zhang, Theorem 2](https://ryzfsu.github.io/papers/equal-radicals-consecutive-products.pdf#page=6). The substitution must allow a legal residue class.
* Can a finite collection of fixed polynomial formulas improve the leading term supplied by that family? **No**, with the meaning of counting given below. No bound of this form for unrestricted pairs is implied.

These arguments are external mathematics. The [SK implication](prime_polynomials.md) transfers prime evidence to constants, and [SK programs](prime_rotations.md) execute some resulting predicates. We are not claiming the entire classification has been formally checked or establishing historical priority.

## A fork between prime entries and frequent hits

Consider the **sets** of complex roots of $X(X+1)$ and $Y(Y+1)$. The [root test](prime_polynomials.md) and [residue machine](prime_orbits.md) give three possibilities.

1. At least two roots occur on just one side. Then there are only finitely many hits.
2. Exactly one root occurs on just one side. Then a fixed linear factor $at+b$ must use only a fixed finite set of r primes. Through $t\le T$ there are $O((1+\log T)^r)$ possibilities since each exponent is $O(1+\log T)$. This includes r = 0.
3. The root sets agree. Then hits are eventually periodic. One allowed class gives positive density.

In case 3 **each of $X,X+1,Y,Y+1$ is reducible over the rationals**. Here is the proof.

A polynomial $W$ of degree e gives at least $e+1$ distinct roots of $W(W+s)$ for $s=\pm1$. The two factors have disjoint roots, and every repeat consumes a zero of $W'$ with the corresponding excess multiplicity. At most $e-1$ repetitions are available.

Suppose one of the four entries is irreducible. Swap cards as needed and take $U=X$ or $U=-X-1$ so that U is irreducible. Let $F=U+1$ and $n=\deg U$. The equality of root sets implies U divides one of $Y,Y+1$ over the rationals. Write that entry $W=KU$, the other $W+s$, and $d=\deg K$. Then

$$
n+d+1\ \le\ \#\operatorname{roots}(W(W+s))\ \le\ 2n .
$$

Thus $d<n$, and K is coprime to U. Every root of K and every root of $W+s$ belongs to F. If K is constant, evaluating at a root of $W+s$ gives $K=s$, making the two cards identical (use their positive leading coefficients). Otherwise put

$$
H=\gcd(F,K-s),\quad A=KF/H,\quad B=(K-s)/H,\quad C=(W+s)/H.
$$

These polynomials are pairwise coprime since $K$ is coprime to $K-s$ and $A-B=C$. Every root of A or C lies in F. The three together have at most $n+\deg B=\deg A$ distinct roots.

This contradicts the polynomial abc inequality. For completeness, $A'B-AB'$ is nonzero since $\deg A>\deg B$. At every root of A, B or C it vanishes to at least the excess multiplicity (substitute $A=B+C$ for the last case). If the total number of distinct roots is N, then

$$
\deg A+\deg B+\deg C-N\le\deg A+\deg B-1.
$$

Hence $N\ge\deg C+1=\deg A+1$. This is the derivative argument of the [Mason–Stothers theorem](https://devel.isa-afp.org/browser_info/current/AFP/Mason_Stothers/document.pdf#page=1).

Finally a reducible polynomial has the form $GJ/c$ for nonconstant integral polynomials G,J and a fixed positive integer c. Eventually both absolute values exceed c. A prime value p would divide one factor, leaving the other with absolute value at most c. So all four entries are eventually composite. In particular hits containing **any** prime entry are at most polylogarithmic in the parameter bound for any fixed pair of formulas. No assertion about how often primes themselves occur in a sparse family is needed.

### A sharper conclusion for a prime starting a card

For the stronger result without a degree bound, including primes in the second slot, see [the general proof](prime_rigidity.md). Here is a shorter argument with restrictions.

Suppose both degrees are at most three, and on infinitely many hits one **starting number** is prime. For all but finitely many such hits the prime p and the other start n must occur in the following list, for one of the two orientations of the cards.

| p | n | Additional test |
|---|---|---|
| $k$ | $k^2-1$ | $k-1$ a power of two |
| $k(k-1)-1$ | $kp$ | $k+1$ a power of two |
| $k(k+1)-1$ | $kp-1$ | $k-1$ a power of two |

To see this, keep one prime slot on an infinite subsequence and call it P. The prime divides one of the two entries on the other card. Keep that choice fixed on an infinite subsequence too, writing the entry as $KP$ and its neighbor as $KP+s$. The rational function K takes integral values infinitely often, so it is a polynomial by division with remainder. Constant K would leave the two nonconstant factors $P+1$ and $KP+s$ with disjoint roots, giving at least two marks, unless the two cards are identical. Thus K grows.

If $\deg K\ge2$, P must be linear and $KP$ cubic. Then the first product has just two roots and the second at least four, again impossible. So K is affine and P is a rational-coefficient polynomial **in K**. The [multiplier classification](prime_polynomials.md) applies, with the sign fixed. Of its four rows, $p=k-2$ with k a power of two is even and gives only the prime 2. This leaves the three displayed rows. The argument covers the finitely many choices of slots and signs separately.

These are necessary families with exact support tests. There is no assertion of infinitely many primes in any row. The result concerns primes in the starting positions. The stronger requirement of positive density was what allowed the preceding argument to cover all four positions in every degree.

## Through degree three

Suppose the root sets agree. Neither degree can be 1 by the preceding theorem. When the degrees are equal to d and there are $2d$ roots, the products are proportional. Completing both squares and factoring the difference of squares over the reals forces the functions to be identical. Indeed a nonzero constant product would make both linear combinations of $2X+1,2Y+1$ constant. In the zero case use positive leading coefficients.

A quadratic with only three roots in the product has one double root, at its axis of symmetry. This is the mean of the three roots and the other two have equal values. The positive leading coefficient fixes the assignment of levels 0 and −1, giving a unique quadratic.

### Cubics with four roots

Both critical multiplicities are used at the levels 0 or −1.

* A triple root at a gives the four points a and the three translates of cube roots of one nonzero real number. Their mean is a and the set is not centrally symmetric. The root set determines the cubic, since the real displacement from a and the positive leading coefficient determine which level is attained at a and the scale.
* Two double roots must be at different levels. They are rational, since a conjugate of either one must be a double root at the same level. Send the first to −1 and the second to 1 by an increasing rational affine coordinate u. The values there are 0 and −1. The values and vanishing first derivatives uniquely force

$$
Y=(u^3-3u-2)/4,\qquad Y(Y+1)=(u^2-4)(u^2-1)^2/16 .
$$

The four real roots are $-2,-1,1,2$ in this coordinate. Their ordering determines u. The two cubic types cannot have the same root set. A quadratic sharing all four roots must have its axis at their mean, which excludes the triple-root type. In the second type, it takes 0 on the outer two points and −1 on the inner two. Thus $X=(u^2-4)/3$.

### Cubics with five roots

There is one double root a. The third point at the same level is $a+b$, $b\ne0$. In coordinates $z=T-a$, the remaining three roots solve $z^2(z-b)+c=0$ with $c\ne0$. By Vieta, the unweighted mean of the five roots is $a+2b/5$, and the sum of their squared deviations (ordinary squares) is $6b^2/5$. A second cubic with the same root set therefore uses either b or $-b$.

For b the double root and the assignment are forced, since the leading coefficient is positive and the three other points determine c. For $-b$ the proposed double and simple points in the original z coordinate would be $4b/5$ and $-b/5$. Neither is 0 or b. But $z^2(z-b)$ takes the distinct values $-16b^3/125,-6b^3/125$ there. They cannot both be among the other three roots. This finishes the classification.

## What the counting conclusion covers

Count distinct unordered pairs $1\le x<y\le B$ supplied by **any fixed finite list** of such pairs of polynomials, evaluated at positive integers. Each formula of maximum degree at least 4 gives $O(B^{1/4})$ pairs, simply by growth. A sparse formula of smaller degree gives at most a power of $\log B$. The only remaining possibility is a substitution in the displayed quadratic and cubic. Rational u must be integral at a hit since $u^2=3x+4$ is integral. It is eventually positive. Multiple substitutions cannot add new pairs outside the same family except for finitely many small inputs.

By the [exact residue calculation](prime_rotations.md), twelve classes modulo 36 work. The cubic grows as $u^3/4+O(u)$ and the quadratic is increasing for positive u. Hence the upper bound for this finite list is

$$
\frac{\sqrt[3]{4}}{3}B^{1/3}+O_{\rm list}(B^{1/4}).
$$

Zhang's family attains the leading term. This identifies a limitation of fixed one-parameter polynomial searches. It allows no growing list, two free parameters or arbitrary Pell sequences. In particular it does **not** bound the number of all pairs in the original counting problem.

## How the program searches

The finite scan deliberately does not encode Zhang's formulas as a target. It indexes the primitive squarefree part of each product, in ascending coefficient order. The keys must coincide or one must reduce to the other after deleting a single rational linear factor. Use the rational root test only on the two entries, keeping a repeated root once. Index cards with repeated roots first. Two cards without repeated roots have even root counts, so a difference of one is impossible. Equal keys in that case would force identical formulas by the completed-square argument above. Thus the second pass can stream all remaining cards against the index. The two passes avoid storing every formula or comparing every pair.

The program tests the surviving pairs by the general [decision procedure](prime_orbits.md). Only afterwards it checks the identity $(4Y+2)^2=(3X+4)(3X+1)^2$ on hits with no marks. It gives the substitution $u=(4Y+2)/(3X+1)$ identically as a rational function, necessarily a polynomial since its square is $3X+4$.

Run `python3 -B research/prime_formula_search.py` for independent pairwise checking of all 108 formulas in a small box. The exact shortlist has 13 pairs. The optional arguments `--box H d D` take all nonconstant polynomials through degree d with numerator coefficients in $[-H,H]$, positive leading coefficient and a common denominator from 1 through D in lowest terms. A different input range might reveal other families above degree three.

| H, d, D | Formulas | Repeated-root cards | Shortlisted pairs | Periodic infinite | One mark infinite | One mark finite |
|---|---:|---:|---:|---:|---:|---:|
| 4, 4, 4 | 114,840 | 4,047 | 100 | 6 | 70 | 24 |
| 4, 6, 4 | 9,486,708 | 285,507 | 121 | 14 | 80 | 27 |
| 3, 7, 4 | 11,519,751 | 487,068 | 39 | 2 | 30 | 7 |

All periodic pairs in these boxes satisfy the substitution identity. These counts are of formulas, before identifying reparametrizations. The six periodic pairs in the smaller box were found by a first implementation that kept every key, before looking up the cubic construction. Those six include the displayed formulas in Zhang's notation. The second implementation recovered the counts with much less indexing. The root filter discards families only for the question of infinitely many hits. It would be unsound to use it to find every isolated hit.
