# Leaving out the excess

[Interactive examples](https://tertiozhang.github.io/algebra-in-sk/#numbers/weird-numbers) · [Code](weird_numbers.py) · [Introductory lesson](../book/en/natural-numbers.md#weird-numbers)

The proper divisors of 70 sum to 74. Removing a subset of sum 4 would
leave exactly 70. But the only available divisors below 5 are 1 and 2.

This note gives a decision rule and a **proof draft for inequality (6)**
in [D. E. Iannucci, section 3](https://arxiv.org/pdf/1504.02761#page=3).
The argument below is mathematical reasoning. The SK terms execute the
decision rule on individual inputs. The computations check examples and
counts. They do not establish the universal inequality.

## Scope and sources

A proper divisor is a positive divisor smaller than the number. We call
a number weird if the sum of all proper divisors strictly exceeds the
number, yet no subset of distinct proper divisors sums to it. See
[Benkoski and Erdős (1974)](https://www.renyi.hu/~p_erdos/1974-24.pdf).
Here we consider only

$$
n=2^k p q,\qquad k\ge1,\qquad p<q\ \text{distinct odd primes}.
$$

Use $M=2^{k+1}-1$ and let $\Delta=\sigma(n)-2n$ be the excess of
the proper-divisor sum over $n$. Iannucci uses $a$ for this quantity.
The claim to check for every weird number in this family is

$$
M<\Delta<\frac{(M+1)(M+2)}3.
$$

The complement reduction, factor identities and initial constraints
are in [Iannucci, sections 2–3](https://arxiv.org/pdf/1504.02761#page=2).
The observation that consecutive failing remainders form an ordinary
arithmetic progression also appears in [Yi Yu, pp. 1–2, preprint](https://doi.org/10.5281/zenodo.24721868).
That paper bounds $J=\lfloor\Delta/q\rfloor$ by $(J+1)(2J+3)\le M$.
Below we derive the bound on $\Delta$ directly by restricting the nearest
multiple of $p$ to $q$. We do not assume the preprint's bound. This is
a draft for independent review, with no claim about priority or the
present status of the conjecture.

## A decision without trying every subset

Assume $n$ is weird. The proper divisors sum to $n+\Delta$, so no
subset may sum to $\Delta$. Subsets of the powers
$\{2^i:0\le i\le k\}$ make every integer from 0 through $M$. Thus
$\Delta>M$. Also $p>M$, since otherwise we could take the distinct
divisors $2^i p q$ for $0\le i<k$ and supply the remaining $pq$
with a subset of $q,2q,\ldots,2^k q$.

Put $x=p-M$. It is positive and even. Factoring the divisor sum gives

$$
\Delta=M(p+1)-xq=M(M+1)-x(q-M).
$$

Since $q-M>x$ and $\Delta>0$, we have $x<M$ (if $x\ge M$ then
$q-M\ge M+1$). In particular $p<2M$ and
$\Delta<M(M+1)<Mp<pq$.

Now take any input in this family satisfying $p>M$ and $\Delta>0$.
Every divisor involving both primes is too large to omit. The other
three disjoint lists of powers of two times $1,p,q$ supply exactly

$$
c+bp+jq,\qquad 0\le c,b,j\le M.
$$

Fix $0\le j\le J=\lfloor\Delta/q\rfloor$. The quotient and remainder
of $\Delta-jq$ by $p$ give the largest possible $b$ and smallest
possible $c$. This $b$ and $j$ are already below $M$. Therefore an
omission exists exactly when some

$$
r_j=(\Delta-jq)\bmod p\quad\text{satisfies}\quad r_j\le M.
$$

Each successful triple gives the actual divisors to omit by expanding
its three coefficients in powers of two.

### First exit

Take $r=r_0$ and $a=q\bmod p$. If $r\le M$, take $j=0$.
Otherwise use the least absolute step congruent to $-a$ modulo $p$.
The first successful index, before imposing the budget $J$, is

$$
j_*=
\begin{cases}
\lceil(r-M)/a\rceil & 2a\le p,\\
\lceil(p-r)/(p-a)\rceil & 2a>p .
\end{cases}
$$

Indeed, the failing interval $[M+1,p-1]$ is shorter than half a turn.
A downward step of size at most $p/2$ cannot cross zero from this
interval. An upward step of size at most $p/2$ that crosses $p$ lands
below $M$. Hence moving in a straight line up to the first exit never
misses a hit. The decision is $j_*\le J$. This uses a bounded number of
integer arithmetic operations once $M,p,q$ are supplied. The bit cost
of those operations and SK reduction cost depend on input size.

For $7144=2^3\cdot19\cdot47$, the excess is 112, $M=15$, $J=2$.
The remainders are 17, 8, 18. Testing only the first and last fails.
The first exit gives $112=8+3\cdot19+47$, so omit $8,19,38,47$.

## Proof draft for the upper bound

Suppose $n$ is weird and

$$
\Delta\ge H=\frac{(M+1)(M+2)}3 .
$$

Then

$$
x(q-M)\le\frac{2(M^2-1)}3,\qquad x<\frac{5M}{6}. \tag{1}
$$

The second inequality uses $q-M>x$ and $2/3<25/36$.
If $J=0$, then $q>\Delta$, and $\Delta=M(p+1)-xq$ gives

$$
\Delta < \frac{M(p+1)}{x+1}= M+\frac{M^2}{x+1}
\le \frac{M(M+3)}3 < H.
$$

So $J\ge1$. By (1), $q<M+2M^2/(3x)$, whence

$$
J+1 > \frac{\Delta}{q} \ge \frac{H}{q}
> \frac{x}{2+3x/M}. \tag{2}
$$

### A run of failed tests forces a short step

For $0\le j\le J$ let $u_j$ be the least nonnegative residue of
$(x+j)q$ modulo $p$. Since $r_j\equiv M-u_j\pmod p$, failure of every
test is equivalent to

$$
M+1\le u_j\le p-1 \qquad(0\le j\le J).
$$

Write $q=tp+\varepsilon s$, using the nearest multiple of $p$, where
$t\ge1$, $\varepsilon\in\{-1,1\}$ and $0<s<p/2$. The prime $p$ is odd
and does not divide $q$. Each ordinary difference $u_{j+1}-u_j$ has
absolute value at most $x-2<p/2$ and is congruent to $q$ modulo $p$.
Thus each difference equals $\varepsilon s$ **as an integer**, so

$$
Js\le x-2,\qquad xs>M. \tag{3}
$$

For the second inequality, if $xs\le M$ then $u_0$ would be either
$xs\le M$ or $p-xs\le p-x=M$. In particular $s>1$.
For later use put

$$
D=x+J=\left\lfloor\frac{M(p+1)}q\right\rfloor .
$$

When the sign is positive, $u_J=u_0+Js<p$. Thus if $sx<cp$ for a
positive integer $c$, then $sD<cp$ as well. Indeed, $sx$ and $sD$
stay in the same interval between consecutive multiples of $p$.

### Excluding the nearest multiples

**If $t\ge3$**, (3) gives $q\ge3p-s\ge3M+2x+2$.
By (1), $x<M/3$, so $s\ge4$ by (3). Now (2) and (3) give

$$
\frac{x}{3}<J+1\le 1+\frac{x-2}{4}=\frac{x+2}{4}.
$$

This forces $x<6$, whereas $x\ge Js+2\ge6$.

**If $t=2$**, then $q\ge2p-s\ge2M+x+2$, forcing $x<M/2$
by (1). The step is odd and at least 3. If $s\ge5$, then

$$
\frac{2x}{7}<J+1\le\frac{x+3}{5},
$$

giving $x<7$, contrary to $x\ge s+2$. Hence $s=3$.
Since $3x<p$, the negative sign gives $u_0=p-3x\le M$.
For the positive sign we have $3D<p$, yet

$$
D=\left\lfloor\frac M2-\frac{M}{4p+6}\right\rfloor
=\frac{M-1}{2}.
$$

Thus $x=p-M>3D-M=(M-3)/2$, giving $x\ge D$ despite $J\ge1$.

**If $t=1$**, then $q=p+s$ and $s$ is even.

- If $s\ge6$, then $2x/9<J+1\le(x+4)/6$, so $8\le x<12$.
  Consequently $J\le1$. Since $M=2^{k+1}-1>x$, we have $M\ge15$.
  But $q\le M+2x-2<8M/3$ and $H>6M$, giving $J+1>H/q>2$.
- If $s=2$, we have $2x<p$ and hence $2D<p$.
  Yet $D=\lfloor M-M/(p+2)\rfloor=M-1$, which forces
  $x>M-2$ and $x\ge D$.
- If $s=4$, we have $4x<2p$, so $4D<2p$. Now
  $D=\lfloor M-3M/(p+4)\rfloor\ge M-3$, giving $x>M-6$.
  Hence $p+4\ge2M-1$, which improves the estimate to $D\ge M-2$.
  It follows that $x>M-4$, or $x\ge M-3$. Substituting into (1) yields
  $(M-3)(M+1)\le x(x+4)\le 2(M^2-1)/3$, so $M\le7$.
  This contradicts $6\le x<5M/6$.

These cases exhaust the possible nearest multiples. Thus
$\Delta<(M+1)(M+2)/3$. No numerical search or growth assumption on
the primes is needed for this argument.

## Independent arithmetic check

The optional [SMT-LIB file](weird_bound.smt2) checks eight branches
of the argument. From the repository root, `z3 research/weird_bound.smt2`
with Z3 5.5.0 gave eight `unsat` answers. Z3 is not required by `verify.py`.

The file relaxes the unknowns to reals, keeping only selected gaps between
integers, the gap between 7 and 15 for $M$, and the necessary inequalities
above. It checks $J=0$, $t\ge3$, three branches for $t=2$ and three for
$t=1$. For example, $4D<2p$ in the final branch is supplied by the
no-wrap argument. The solver checks that it is incompatible with the other
constraints there. It does not establish the translation from divisor sums,
the no-wrap argument, the derivation of (3), or the case split. This is
an arithmetic cross-check, not an end-to-end formalization.

## SK execution and reproducibility

The [program](weird_numbers.py) uses the project's iteration numerals.
Write `Le` for the Boolean order test, `A` for addition and `B` for
multiplication. The first-exit decision can be written without subtraction.

```text
Exit m p r a j =
  Le r m Yes
    (Le (B 2 a) p
      (Le r (A m (B j a)))
      (Le (A p (B j a)) (A r (B j p))))

Test m p q e = Exit m p (Rem e p) (Rem q p) (Div e q K)
```

Here `j` is the available budget $J$ of $q$ units. The rightward case
tests $p\le r+J(p-a)$ by moving $Ja$ to the left. The full `Run` term
also computes $M$ from $k$ and the excess from the factors. The input
contract requires odd primes $M<p<q$ and positive excess, checked outside
SK. True means **a suitable subset exists**. The SK decision returns a
Boolean, and the host reconstructs the omitted divisors.

Run `python3 -B research/weird_numbers.py`. The host enumerates every
eligible triple for $1\le k\le10$ via $M<p<2M$ and
$q<M(p+1)/(p-M)$. It never uses the proposed upper bound as a filter.
Of 438,677 triples, 450 are weird. The counts by exponent are
1, 1, 5, 3, 10, 23, 29, 53, 115 and 210, in agreement with
[Iannucci's table](https://arxiv.org/pdf/1504.02761#page=3).

- For $k\le4$ all 129 decisions agree with subset sums on the full proper
  divisor list, targeting $n$ itself. For $k\le8$ a scan from zero to
  the first hit or exhaustion agrees on all 29,582 inputs.
- For $2\le m\le20$, $m<p<2m$, $0\le r<p$, $0<a<p$, a direct walk
  agrees on all 91,770 first exits, including composite moduli.
- Two reducers check `Exit` and `Test` on those 129 inputs and three larger
  examples. `Run` is checked on the four eligible inputs with $k\le2$.
  The three terms contain 509, 924 and 1,131 leaves. The peak costs in
  their respective suites are 15,574, 179,858 and 225,482 contractions,
  with no unresolved cases at 500,000 per call.
- In a separate attempt, `Full M p q` including subtraction exceeded
  500,000 steps on $(15,19,47)$ and $(15,23,37)$. Those paths remain
  unresolved at that budget. The larger web examples explicitly supply
  the excess to `Test`. Their decisions do not certify a cost for `Full`.

The argument concerns the stated family only. It gives no conclusion
about the infinitude of primitive weird numbers or odd weird numbers.
