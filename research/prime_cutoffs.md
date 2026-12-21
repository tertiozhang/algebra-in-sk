# One encoding for every prime cutoff

[First example](../book/en/primes.md#prime-cutoffs) · [SK and host checks](prime_cutoffs.py) · [Try 2, 3 and 5](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-lamps) · [Single-rule change](divisor_chains.md)

Keep a row indexed from 1 to N. For a prime p, let the entry at d
contribute to position dt for all positive t with no prime factor
below p, including t=1. Add contributions. At p=2 this is ordinary
divisor summation. At p=3 only odd multipliers survive. At p=5
multipliers must be coprime to 6.

The earlier coordinates simplify the first rule and undo themselves.
To handle **all** rules with the same coordinates, we can retain local
updates but in general must give up that two-step return.

## The simultaneous change

Use [Dirichlet convolution notation](divisor_chains.md).
The basis element $e_d$ has its only 1 at d. Products obey
$e_a e_b=e_{ab}$, truncated to zero past N. Write $1=e_1$,
$X_p=e_p$ and let $U_p$ have a 1 at every permitted multiplier.
Thus the original update multiplies by $U_p$. Define a local update
by multiplication by $1+X_p$. It adds the old entry at d to the
entry at pd whenever pd fits. In parity it toggles that entry if d is on.

Define the **decoder** D by substituting $U_p-1$ for every $X_p$
simultaneously, extending by multiplication and linearity.
Each image begins at p with coefficient one. Thus $D(e_j)$ begins
at j with coefficient one, truncation is respected, and the triangular
matrix is invertible over any commutative ring with identity. All
prefixes are compatible. The starting sign matters outside parity.

If q is the next prime, extracting all copies of p gives
$U_p(1-X_p)=U_q$. Consequently the **encoder** E is the substitution

$$E(X_p)=1-\frac{1+X_q}{1+X_p}=\frac{X_p-X_q}{1+X_p}.$$

Use $X_q=0$ past the boundary. Division here uses a finite geometric
series since repeated multiplication by $X_p$ eventually vanishes.
Applying D to the displayed formula gives $1-U_q/U_p=X_p$,
so E and D undo each other. In particular

$$U_p x=D\big((1+X_p)E(x)\big).$$

An arbitrary sequence of cutoffs needs only one initial E and one
final D. Changing the cutoff changes only the local step. This is
a statement about dependencies, not an execution-time measurement.

## The exact return time of the representation itself

Let $r=\pi(N)$ be the number of primes through N. For binary lamps,
the least positive number of applications of D restoring **every** row
is the smallest power of two at least r (take 1 for r=0).
E has the same order. Individual rows may return sooner.
For example the 16-lamp row with only position 2 lit goes through
the following states under D, listing only lit positions.

| Applications of D | Lit positions |
|---:|---|
| 0 | 2 |
| 2 | 2, 5, 9, 10, 11 |
| 4 | 2, 11 |
| 8 | 2 |

More generally for coefficients modulo m ≥ 2 and r ≥ 2 the order is

$$\prod_{\ell^a\parallel m}\ell^{a+\lfloor\log_\ell(r-1)\rfloor}$$

over distinct primes dividing m. For r below two the change is the
identity. The following proof concerns repeated coding, not repeated
divisor summation.

**Upper bound on depth.** Give prime number i in increasing order
weight i. Add weights over a product with repetitions. A composite j
has weight at most $\pi(j)$. Indeed for primes $p_i\le p_j$ we have
$p_{i+j}\le p_i p_j$. For i=1 use $\pi(2x)>\pi(x)$ at primes x.
For i ≥ 2 use $\pi(3x)\ge2\pi(x)$ at primes x ≥ 3.
Both inequalities for x ≥ 500 follow from
[Rosser and Schoenfeld, Corollary 1, (3.5)–(3.6)](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-6/issue-1/Approximate-formulas-for-some-functions-of-prime-numbers/10.1215/ijm/1255631807.pdf#page=6):
$\pi(x)<1.25506x/\log x$ and $\pi(x)>x/\log x$ in this range.
For c=2,3 the lower ratio $c\log x/(1.25506\log(cx))$ increases
with x and already exceeds 1,2 respectively at 500. For primes below 500, direct counting checks
the first inequality from 2 and the second from 3. Iterating the prime index bound gives
the weight claim.

In $D(X_p)$ every term beyond $X_p$ has strictly greater weight.
Thus $B=D-I$ raises weight by at least one and kills the constant.
All nonconstant weights lie between 1 and r, so $B^r=0$ when r ≥ 1.

**Sharpness.** Ignore the constant and composite positions. On the
remaining prime positions B sends prime i to the sum of all later
primes. Products of two nonconstant terms never create a prime.
Thus $B^j e_2$ first reaches prime j+1 there with coefficient 1
for $0\le j<r$. These vectors are linearly independent even modulo
a composite m. By the binomial theorem $D^t=I$ exactly when
$\binom tj$ vanishes modulo m for every $1\le j<r$. The single
input $e_2$ already witnesses the full period.

For modulus $\ell^a$ put $b=\lfloor\log_\ell(r-1)\rfloor$.
Taking $t=\ell^{a+b}$ works by
$j\binom tj=t\binom{t-1}{j-1}$. One factor of $\ell$ less fails
at $j=\ell^b$, since for $t=\ell^{a+b-1}$ each factor
$(t-i)/i$ for $1\le i<j$ has valuation zero. The order divides
the working power and cannot divide the preceding power. Combine
the orders by the Chinese remainder theorem.

**Can some other linear decoder return sooner?** Suppose an invertible
linear H also satisfies $H((1+X_p)x)=U_p H(x)$ for all p and x.
Subtract $H(x)$ and iterate over prime factors to obtain
$H(x)=D(x)H(1)$. Multiplication by $H(1)$ must be invertible.
For binary rows its constant coefficient is 1. On rows of zero
constant coefficient, ignoring composites, H and D now act identically.
The prime-position lower bound still applies. In particular for
N ≥ 5 no linear self-inverse decoder can realize all these local
updates simultaneously. This does not cover nonlinear codes or other
target updates.

## Checks and limits

Run `python3 -B research/prime_cutoffs.py`. On the host, for N from
1 through 30 and m from 2 through 12, all basis vectors return by the
predicted order, and the second witnesses it when present. The host
also checks inverse composition and every applicable cutoff against
direct summation on each basis vector.

For parity, the compiler expands the two substitutions column by
column and uses the [existing compiler](divisor_chains.py) to turn
their supports into closed SK terms. For each cutoff it supplies a
separate local term. Every binary row of lengths 3–6, all basis rows
and two mixed rows at 8 and 16 were tried at every prime cutoff
through the row length. Both reducers execute the nested encoder,
local step and decoder without reading an intermediate row. All 484
observations matched direct sums, peak 47,594 contractions within
500,000. The browser specializes to 16 lamps and cutoffs 2, 3 and 5.
The algebraic proof and order calculations are external. No claim
of priority is made.
