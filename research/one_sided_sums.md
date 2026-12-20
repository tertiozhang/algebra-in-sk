# Reading addition from the losses along one orbit

[Code](one_sided_sums.py) · [First example](../book/en/primes.md#one-sided-sums) · [Try the orbit](https://tertiozhang.github.io/algebra-in-sk/#numbers/ordered-sum)

Keep ordinary multiplication on positive integers. Suppose ⊕ is total,
associative and commutative, and multiplication distributes over it.
Write $h(n)$ for n copies of 1 joined by ⊕. Require $1\oplus1\ne1$,
without specifying its value. Use ordinary numerical sizes **only in
the observation** below. No monotonicity axiom is imposed.

Define the loss through N labels by

$$D(N)=\sum_{1\le i<N}\max(0,\log h(i)-\log h(i+1)).$$

**Claim.** Ordinary addition is equivalent under these assumptions to
$D(N)/N\to0$. In particular even eventual absence of falls suffices.
The maximum operation explains why the condition at 1 matters.

Why introduce a numerical observation? Any collection of first-order
sentences in equality, multiplication, ⊕ and finitely many fixed constants
that holds for ordinary addition also holds after transporting addition
by a swap of two primes outside those constants. The swap is an isomorphism
fixing the constants, even for sentences with arbitrary quantifiers.
This rules out the proposed shortcut of a single identity in that language.
The observation here explicitly goes beyond it.

## A quantitative obstruction

Regrouping and expansion give $h(a+b)=h(a)\oplus h(b)$ and
$h(ab)=h(a)h(b)$. Thus $f=\log h$ is nonnegative and completely additive
in the number-theoretic sense. Put $L=\limsup D(N)/N$ and
$\alpha=f(2)/\log 2$. For each integer $b\ge2$,

$$|f(b)-\alpha\log b|\le (b-1+\log_2 b)L.$$

Here is a direct proof. Assume L finite, and let $F(N)$ be the average of
f on 1 through N. Replace the b entries of each consecutive block by the
last entry. The new mean is $F(N)+f(b)$ on bN points. Each internal
jump contributes at most b−1 times. Total upward change is
$D(bN)+f(bN)$ because $f(1)=0$. Hence

$$|F(bN)-F(N)-f(b)|\le (b-1)(D(bN)+f(bN))/(bN).$$

Sum along $N=1,b,\ldots,b^{j-1}$ and divide by j. The endpoint terms
have vanishing average since $f(b^i)=i f(b)$. Every limit point of
$F(b^j)/j$ therefore lies within $(b-1)L$ of $f(b)$, and the sequence
is bounded. For powers of two the radius is L.

To compare the scales use that $N F(N)$ is nondecreasing. If b is not a
power of two, $\log_2 b$ is irrational by unique factorization. Choose
arbitrarily large j with $b^j$ just below $2^m$ and their ratio tending
to 1. Then $F(b^j)\le (2^m/b^j) F(2^m)$. Dividing by j and using
$m/j\to\log_2 b$ gives
$f(b)-(b-1)L\le(\log_2 b)(f(2)+L)$.
Approximating from above gives the reverse bound with opposite errors.
Both approximations follow by pigeonholing fractional parts of multiples
of the irrational number. A nonzero step within ε of an integer has
multiples approaching both endpoints within ε. For b a power of two
the claimed left side vanishes identically.

For example the [5 and 7 swap](forced_sums.md) has h equal to that
multiplicative swap. Taking b = 5 gives $L\ge\log(7/5)/(4+\log_2 5)$,
about 0.05322. This lower bound concerns a limsup, not every prefix.

## Why a power law cannot give a second addition

When L is zero, $h(n)=n^\alpha$ for every n, with $\alpha>0$.
The exponent must be an integer k. Otherwise the forward difference of
order $\lceil\alpha\rceil$ of $n^\alpha$ is strictly positive and tends
to zero, impossible for integer values. Indeed that difference integrates
the corresponding derivative over a unit cube of shifts.

Here it is essential that **every positive integer** is available as an
operand. We show k = 1 without assuming additive cancellation.

Adjoin a new additive zero, absorbing for multiplication. Map the resulting
semiring to its ring of formal differences. Recall the construction:
pairs (a,b) represent a−b, with (a,b) equivalent to (c,d) when
$a\oplus d\oplus t=c\oplus b\oplus t$ for some t. Use componentwise
addition and expand products by signs. Distributivity makes these operations
well defined. The image of $h(n)$ is the ring integer n.

No positive ring integer vanishes. Otherwise some t absorbs $h(n)$ for
positive n. We can add 1 to t to make it a positive label. If u absorbs v
then $u^k$ absorbs $v^k$: each $u^{k-i}v^i$ absorbs the next by
distribution, and absorption is transitive. But for positive labels
$u^k=h(u)$ and $v^k=h(v)$, so absorption would say $h(u+v)=h(u)$,
contrary to strict increase. Thus integer constants embed in this ring.

Let X be the image of the **label** 2 and put $m=1\oplus2$.
We have $X^k=2$ and $(1+X)^k=m$ in the ring, since each label raised
to k gives its h-value. If k > 1, the polynomial $z^k-2$ is irreducible
over the rationals by Eisenstein at 2. It cannot divide $(1+z)^k-m$,
a monic polynomial of the same degree with a different next coefficient.
Bézout's identity over the rationals, with denominators cleared, expresses
a nonzero integer as an integer polynomial combination of these two
polynomials. Evaluating at X contradicts the embedding. This argument
requires no field assumption on the difference ring.

Thus h is the identity. Regrouping now gives ordinary addition everywhere.
Conversely ordinary addition has no loss.

## Measurement, scope and related results

The loss weights the *size* of each drop. Counting drops without weights
is a different hypothesis. For context see [Mangerel on almost everywhere
increasing additive functions](https://doi.org/10.1007/s11139-022-00623-y)
and [Gu's manuscript on the density-zero condition](https://hexagonmath.org/pdf/2612.00417v1).
The proof above uses neither result. We make no priority claim.
The earlier [ordered classification](ordered_sum.md) assumed monotonicity
in both arguments and a zero identity.

Run `python3 -B research/one_sided_sums.py`. The host supplies a finite
list of positive labels starting at 1. A pure SK continuation carries
the previous label and two products. For each fall it multiplies the
numerator by the previous label and the denominator by the new one.
Their ratio is $\exp D(N)$. Two reducers check 256 short lists (an
initial 1 is implicit), plus the swap example. The largest cost is 2,026
contractions under a 100,000-step budget. The host also verifies 480
block inequalities by integer products on the identity, swap and square
sequences. Squares test the averaging lemma only. The browser computes
the logarithm after SK returns both products. No finite run decides the
limit: a swap beyond any displayed prefix can leave it unchanged.
The general proofs are external.
