# A legal triple that cannot be changed a bounded number of cards at a time

Allow distances 11 and all distances at least 13. Write $a_i$ for the least missing positive sum as in the [two recurrence proofs](gap_recurrences.md). Set

$$
V_n=a_n+a_{n-11}+a_{n-22}.
$$

**Claim.** For all sufficiently large $n$ there is another legal representation of $V_n$. Every other one uses at least $c\log n$ cards, for some fixed $c>0$. Here $n$ is the **position**, not the represented integer. In particular, even allowing arbitrary distances, no fixed bound on the number of cards inserted in one move can connect all equal representations while preserving legality and value after each move.

For example the only representations of 97093 have positions $(48,59,70)$ and $(6,19,35,51,71)$. The largest tested position 180 gives lengths 3 and 11. These finite examples motivate the proof. There is no monotonicity assertion.

## Force the first two positions

Let $P(X)=X^{13}-X^{12}-1$ and let $\lambda>1$ be its positive real root. The recurrence $a_{j+1}=a_j+a_{j-12}$ for $j\ge13$ gives

$$
a_j=b\lambda^j+O(\rho^j),\qquad b>0,\quad 1<\rho<\lambda.
$$

Indeed its nonnegative companion matrix is primitive, with a cycle through all coordinates and a loop at the leading coordinate. Use the [primitive matrix theorem](https://motion.me.ucsb.edu/pdf/phd-wm-mar18.pdf#page=19) and choose $\rho$ strictly above the moduli of the other roots and above 1. The estimate also follows by expanding in the distinct characteristic roots and using positivity of the initial vector for the leading coefficient.

After dividing by $b\lambda^n$, replacing any set of weights through $n+1$ by corresponding powers of $\lambda$ costs at most $O((\rho/\lambda)^n)$ **uniformly**. Sum the individual error bounds as a geometric series. Put

$$
T=1+\lambda^{-11}+\lambda^{-22},\qquad H=\frac1{1-\lambda^{-11}}.
$$

A selection starting at or below $n-j$ has normalized sum at most $H\lambda^{-j}+o(1)$ by spacing. The following strict comparisons are checked with rational endpoints in the [script](gap_obstructions.py).

$$
H/\lambda<T<\lambda^2,\qquad H\lambda^{-13}<T-1,\qquad
H\lambda^{-20}<T-\lambda<\lambda^{-18}.
$$

Thus for large $n$ the top position is either $n$ or $n+1$. In the first case the next must be $n-11$ because a start at $n-13$ or below is too small. The remaining value $a_{n-22}$ has only its singleton representation by the least-missing rule. This recovers the given triple.

For the second case the last comparison forces the next position to be $n-19$. In particular $V_n>a_{n+1}$. A representation with top $n+1$ exists because $V_n<a_{n+2}$ and hence $0<V_n-a_{n+1}<a_{n-11}$. This remainder can be made below position $n-11$, with all distances from $n+1$ at least 13.

## An obstruction to finite equalities of powers

The polynomial $P$ is irreducible over the rationals. Modulo 19 it has no root and $X^{19^{13}}\equiv X\bmod P$. Both checks are short integer computations in [irreducible()](gap_obstructions.py). The latter polynomial difference is square-free and all its irreducible factors over the finite field have degrees dividing 13, by the Frobenius orbit of a root. Since 13 is prime and there is no linear factor, $P$ is irreducible modulo 19, hence over the rationals by monicity.

There is a complex root $z$ of $P$ such that

$$
1.07<|z|<1.08,\qquad
|Q(z)|>3.5,\qquad Q(X)=X^{30}+X^{19}+X^8-X^{31}-X^{11}.
$$

For clarity, here are details of the rational enclosure. Take center $w=0.9953+0.4112\,\mathrm i$ and radius $h=0.0001$. On that disk the modulus lies between 1.07 and 1.08. At the center $|P(w)|<6h$ and $|P'(w)|>12$. The Taylor remainder after the linear term is bounded by $\sum_{j=12,13}\binom j2 1.08^{j-2}h^2<h$. On the circle the linear term therefore dominates the other terms combined, so Rouché's theorem gives a root inside. Also $|Q(w)|>3.7$ and the maximum change is bounded by $h\sum_{j\in\{30,19,8,31,11\}} j\,1.08^{j-1}<0.2$. All claimed bounds use rational arithmetic with squared moduli. The real comparisons above use $1.163119<\lambda<1.163120$.

No **finite** legal tail with offsets $30\le h_1<h_2<\cdots$ can satisfy

$$
T=\lambda+\lambda^{-19}+\sum_i \lambda^{-h_i}.
$$

Indeed, clearing denominators and using irreducibility transfers any such equality to $z$. Multiplication by $z^{30}$ gives $Q(z)=\sum_i z^{30-h_i}$, whose right side has modulus at most $1/(1-1.07^{-11})<2$. This contradicts the enclosure. The empty tail is included.

Already this proves unbounded size. If alternatives of bounded size existed for infinitely many $n$, pass to a subsequence of constant size along which each offset from the top reference position $n$ is constant or goes to infinity. The uniform estimate would give exactly the forbidden finite equality, since diverging offsets disappear.

## A quantitative lower bound

Consider an alternative with $m$ terms beyond its two forced positions. For each prefix of that tail, write $L$ for its last offset, starting with $L=22$ for the empty prefix. Let $E$ be $T$ minus the powers corresponding to the two forced positions and this prefix. Then $E\ne0$ by the obstruction. Multiplying by $\lambda^L$ gives an integer polynomial in $\lambda$ of degree at most $L+1$ with coefficients in $\{-1,0,1\}$. Every root of $P$ has modulus below 2 since $|z|^{12}|z-1|=1$. The product of the evaluations over all 13 roots is a nonzero integer (the resultant). Each other evaluation has modulus at most $2^{L+2}$. Consequently

$$
|E|\ge 2^{-13(L+2)}.
$$

For a next offset $J$, the uniform error bound gives $|E|\le H\lambda^{-J}+O((\rho/\lambda)^n)$. If the prefix is complete, use $J=n$ as a sentinel, since the unrepresented tail is zero. Always $J\le n$, so the upper bound is at most $C\theta^J$ with $\theta=\max(\lambda^{-1},\rho/\lambda)<1$ and a constant independent of the prefix. Comparing bounds gives $J+2\le A(L+2)$ for some fixed $A>1$. Iterating through $m$ offsets and the sentinel yields $n+2\le24 A^{m+1}$, as claimed.

Any first nontrivial move out of the triple inserting at most $r$ cards would leave at most $3+r$ cards. Take $n$ large enough that even the shortest alternative is longer. This rules out a uniform bound even if a move may discard all three cards. It does **not** rule out SK evaluation with temporary expressions outside the legal representations, or one schematic instruction that constructs arbitrarily many cards.

## Checks and scope

`python3 -B research/gap_obstructions.py` uses the recurrence proved in the [companion note](gap_recurrences.md), prunes the search by the maximum possible remaining sum and checks every pair of selected positions via consecutive gaps (two gaps already sum to at least 22). It checks the root and irreducibility certificates with integers and fractions. The proof and the search are external to SK. The same file replays addition witnesses in SK for the companion recurrence. This note makes no claim of literature priority.

[Previous two-pair switch](gap_sums.md) · [Chinese lesson](../book/zh/natural-numbers.md#gap-limits) · [English lesson](../book/en/natural-numbers.md#gap-limits)
