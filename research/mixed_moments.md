# Saving whole power sums can force a much higher power

[Lesson 74](../book/en/primes.md#mixed-moments) · [Experiment](mixed_moments.py) · [Hide three inputs](https://tertiozhang.github.io/algebra-in-sk/#numbers/mixed-moments) · [Uniform precision](moment_gate.md)

For a prime $p$, count the multiples of $p^2$ in any finite list of
nonnegative integers, with repetition. Return the count modulo $p$.
Choose in advance any finite set of orders. Save each power sum $P_j$
modulo $p^{e_j}$, charging $e_j$ base-$p$ digits. Zero precision omits
that order. $P_0$ is the length, also charged. The decoder may be any
function of the saved data.

**Theorem.** The minimum sum of the precisions is $2p+1$. At this
cost the only possible orders and precisions are

| Order | Digits |
|---|---:|
| $0$ | 1 |
| $p-1$ | $p$ |
| $(p-1)(1+m p^{p-1})$ for any integer $m\ge1$ | $p$ |

Every choice of $m$ works. Hence the smallest maximum order at minimum
cost is $(p-1)(1+p^{p-1})$. With unrestricted precision the smallest
maximum order is just $p^2-1$ by the [preceding theorem](moment_gate.md).
For $p=5$ the two orders are 2,504 and 24. This compares fixed-width
storage of separate residues. It excludes the expense of computing them,
the size of their exponents and schemes that store arbitrary derived
statistics. No priority claim is made.

## Why even a nonlinear decoder has to pass a linear test

Treat the saved residues as elements of the finite product $G$ of
their additive cyclic groups. Concatenating lists adds the observations
and adds the answer. The reachable states form a subgroup $H$ since
sufficiently many repetitions of any state give zero. A correct decoder
is therefore additive on $H$. Divide its output by $p$ and regard the
result modulo 1.

Any such map extends to $G$ with values in the rationals modulo 1.
Indeed, to adjoin $g$ take the least positive $m$ with $mg\in H$.
Choose an $m$-th part of the value on $mg$ for the value on $g$.
The relation $mg\in H$ makes the extension well defined, and the
procedure terminates because $G$ is finite. This is the elementary
character extension argument in [Keith Conrad, Characters of Finite
Abelian Groups, Theorem 3.1](https://kconrad.math.uconn.edu/blurbs/grouptheory/charthyshort.pdf#page=5).
The extension may take values of order greater than $p$ outside $H$.

Now apply the extended map to individual entries. The exact criterion
for recovery is the existence of coefficients satisfying

$$
\frac{[p^2\mid x]}p \equiv \sum_j \frac{a_j}{p^{e_j}}x^j \pmod 1
\qquad(x\ge0).
$$

Indeed the image of each coordinate generator has denominator dividing
its order. Conversely we can sum the identity over a list. Cancel
common factors from each fraction and omit integral terms. This only
reduces cost. At zero the constant term must be $1/p$ modulo 1.

## Why two expensive terms are unavoidable

Let $L$ be the largest remaining precision. Uniform precision $L$
would also work. By the [uniform lower bound](moment_gate.md),
$L\ge1+v_p((p^2-1)!)=p$. Equivalently split row $p^2-1$ of the signed
binomial coefficients into two lists. Their powers all agree modulo
$p^{p-1}$, but only one list contains zero and no other entry is
divisible by $p^2$.

At $x=1$, a single term of precision $L$ cannot cancel. Multiply the
identity by $p^L$ and reduce modulo $p$ to see this. Hence at least
two terms need that precision and the length needs one digit. Equality
forces exactly two positive orders $j<k$ with precision $p$ each.
No other term or wasted digit fits.

Put $w=p^{p-1}$. Multiplying by $p^p$ now gives, for units $A,B$
modulo $p^p$,

$$
w[p^2\mid x]\equiv w+A x^j+B x^k\pmod{p^p}.
$$

At $x=p$ the two positive terms together have valuation $j$ because
$A+B p^{k-j}$ is a unit. Thus $j=p-1$. At $x=1$ we have
$A+B\equiv-w$. Substitute into the equation for any $x$ prime to $p$.
Since $w(1-x^{p-1})$ vanishes modulo $p^p$, we need
$x^{k-j}\equiv1\pmod{p^p}$ for every such $x$.

Reducing modulo $p$ forces $p-1$ to divide $k-j$. Indeed after reducing
the exponent modulo $p-1$, a positive remainder gives a polynomial
of degree less than $p-1$ with $p-1$ distinct roots. For odd $p$,
take $x=1+p$. The first nonconstant binomial term shows that raising
$1+p$ to an exponent prime to $p$ leaves the difference from 1 of
valuation 1. Each further raising to power $p$ increases that valuation
by exactly one. Thus $p^{p-1}$ divides $k-j$. For $p=2$, use $-1$
modulo 4 instead. Conversely, multiplication by a unit permutes all
$(p-1)p^{p-1}$ units modulo $p^p$. Taking the product and cancelling
shows their common exponent divides that number.

## Construction

For any allowed $k$, use

$$
w[p^2\mid x]\equiv w-(1+w)x^{p-1}+x^k\pmod{p^p}.
$$

On units the last term cancels $-x^{p-1}$ and the rest vanishes.
For $x=pz$ the last term vanishes and the remainder is
$w(1-z^{p-1})$, giving exactly the claimed indicator. Sum over the
list and divide the least nonnegative residue by $w$.

## A sharp storage jump at twenty

For $p=3$, an order cap below eight is impossible. At caps 8 through
19 the minimum cost is **nine** digits. From 20 onward it is **seven**.

Here is the nine-digit construction. Save the length modulo 3,
$P_2,P_8$ modulo 27 and $P_4$ modulo 9. For each entry,

$$
9[9\mid x]\equiv9-7x^2-3x^4+x^8\pmod{27}.
$$

For $x=3z$ this reduces to $9(1-z^2)$. Otherwise put $y=x^2=1+3t$.
In $9-7y-3y^2+y^4$ the constant vanishes and the coefficients of
$t,t^2$ are $-27,27$. Higher terms vanish modulo 27.

Why can't eight digits suffice below order 20? The lower bound still
forces two terms of precision three. At most one extra term $9Cx^e$
fits after scaling by 27. At $x=3$ it vanishes, so $j=2$ as before.
At $x=-1$ modulo 27, reduction modulo 3 forces $k$ even. At $x=4$
the extra term agrees with its value at 1 since $4\equiv1\pmod3$.
Subtract the equation at 1 multiplied by $4^2$. The constant and
extra term disappear, forcing $4^{k-2}\equiv1\pmod{27}$. Thus
$9\mid k-2$ and $k\ge20$. At twenty the seven-digit construction
above applies.

## Reading four digits for every prime

There is a second cost once the full residues have been saved. Let
$n=P_0\bmod p$, $r=P_{p-1}\bmod p^p$, $t=P_k\bmod p^p$, and write
$r_i,t_i$ for their base-$p$ digits, starting at position zero. For
every list $r\equiv t\pmod w$ by the construction. Its answer is

$$
n-r_0-r_{p-1}+t_{p-1}\pmod p.
$$

Indeed $(t-r)/w=t_{p-1}-r_{p-1}$ as the lower digits agree.
Only four positions matter even as $2p+1$ grows. The units digit
$t_0$ may replace $r_0$.

Conversely, take any residues satisfying this agreement. Start with
$t$ copies of 1, then add $(r-t)/w\bmod p$ copies of $p$, then enough
copies of $p^2$ to set the length residue to $n$. This realizes every
allowed state. In particular $n$, the common units digit, and the two
highest digits can vary independently while all other independent
digits stay fixed. Each changes the answer. Even an adaptive reader
of individual saved digits must consult all four groups on every
valid input, since otherwise changing just one group leaves the
entire observed path unchanged. For the common units digit, change
both copies together. This is a read bound for the stated layout,
not a lower bound for arbitrary encodings.

## Search and SK execution for nine

The proof and the choice of powers are external. We supplied a dial
and seven input positions. A program searches for a linear combination
of the digits modulo three. It uses all reachable states as simultaneous
constraints. A row with just one nonzero unassigned contribution forces
its weight. Disagreement prunes the branch. A separate enumeration of
all $3^7$ assignments checks the result. The nine solutions come from
splitting the weight on each of the two common digits between its two
copies. The chosen solution minimizes nonzero weights, breaking ties
in favour of larger weights at earlier positions.

```text
HomeThree = [x y z] x
TickThree = [u x y z] u y z x
BackThree = [u x y z] u z x y
ReadNine  = [n a b c d e f] n TickThree (a BackThree (c BackThree (f TickThree HomeThree)))
```

Here $a,b,c$ are the digits of $r$ and $d,e,f$ those of $t$ in order
of increasing place value. Brackets compile into S and K. Each digit
iterates one rotation. For the list $(3,9,10)$ the stored values are
$0,1,19$ and the open application
`ReadNine 0 1 b 0 d e 2 zero one two` reduces to `one`. The host
computes the residues and splits them into digits. The SK term reads
the answer and makes no test of the input promise.

Run `python3 -B research/mixed_moments.py`. For primes 2, 3, 5, 7 and
11 the construction is checked at $0\le x<p^3$. The order-eight
identity is tested on all 27 residues. Under the proved restrictions
at cost at most eight, the search through order twenty also checks
the two full terms with a possible extra mod-three term. Its positive
exponent can be replaced by 1 or 2 according to parity. All 243
valid states of the order-twenty layout are replayed with complete
inputs and again with three free names, covering all 81 patterns
read by the selected term. No reduction exceeded 20,000 steps.
