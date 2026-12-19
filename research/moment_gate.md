# How much of a list survives in its power sums?

[Lesson 73](../book/en/primes.md#moment-gate) · [Experiment](moment_gate.py) · [Interactive example](https://tertiozhang.github.io/algebra-in-sk/#numbers/moment-gate)

Take any finite list of nonnegative integers, allowing repetitions. Write
$P_0$ for its length and $P_j=\sum_x x^j$ for $j>0$. Can we recover
the number of entries divisible by $q$, modulo $M$, from the first
few power sums? Include the length in every prefix. Fix $q,M\ge2$.

**Answer.** A finite prefix of exact sums suffices precisely when
$q=p^a$ and $M=p^b$ for the same prime $p$. In that case set

$$
\phi=q-q/p,\qquad D=q-1+(b-1)\phi,\qquad L_*=\max\{b,1+v_p(D!)\}.
$$

Here $v_p$ counts factors of $p$. Given $P_0,\ldots,P_d$ each modulo
$p^L$, recovery for all lists is possible **if and only if** $d\ge D$
and $L\ge L_*$. With exact sums the least order is still $D$. The
bounds cover arbitrary decoding methods. Extra powers cannot compensate
for insufficient uniform precision, even if one receives every power.
The same bounds hold for positive entries by shifting the examples by $q$.

| Divisor | Count modulo | Last necessary order | Least common input modulus among powers of p |
|---:|---:|---:|---:|
| 4 | 2 | 3 | 4 |
| 4 | 4 | 5 | 16 |
| 8 | 2 | 7 | 32 |

The degree formula for the cyclic indicator is known. See Uwe Schauz,
[The Largest Possible Finite Degree of Functions between Commutative Groups, Section 5.1](https://arxiv.org/pdf/2103.16467#page=14).
Below we derive the list interpretation, degree and uniform precision
bound together. No claim of priority is made.

## Why the first difference has a factorial in it

If two lists agree through $P_{h-1}$, the difference at $P_h$ is
divisible by $h!$. Replace $x^h$ by $x(x-1)\cdots(x-h+1)$.
Only lower powers change, and the new expression is $h!\binom{x}{h}$.

This shortens the [known-degree grid proof](known_degree.md). There
the first difference is $\pm h\lambda$, with
$1\le\lambda\le(h+3)/4$. Hence $(h-1)!$ divides $\lambda$. Already
at $h=3$ the factorial exceeds the bound, and then grows faster.
This replaces the prime interval step. The small cases still need
the geometric arguments in that proof.

The bound is sharp. Give entry $i$ signed multiplicity
$w_i=(-1)^{j-i}\binom ji$ for $0\le i\le j$. Positive multiplicities
form one list, negative ones the other. The difference of their sums
of any function $g$ is the forward difference $\Delta^j g(0)$,
where $\Delta g(x)=g(x+1)-g(x)$. For $g(x)=x^k$ this counts onto
maps from $k$ objects to $j$ labels by inclusion and exclusion.
It is zero for $k<j$, exactly $j!$ at $k=j$, and divisible by $j!$
for every $k$ since permuting the labels acts freely on onto maps.
Take $x^0=1$ here, including at zero.

## Which order works?

Let $f(x)$ be 1 if $q$ divides $x$ and 0 otherwise, and let
$c_j=\Delta^j f(0)$. Binomial inversion gives the exact identity

$$
f(x)=\sum_{j=0}^x c_j\binom{x}{j}.
$$

If some $c_j$ above order $d$ survives modulo $M$, its two signed-row
lists agree through $P_d$ and give different answers. Conversely if
all such coefficients vanish, the first $d+1$ exact sums give the
sums of the binomial polynomials by exact division and so determine
the count modulo $M$.

Suppose such a $d$ exists. Reduce modulo any prime $p$ dividing $M$.
Taking a difference lowers the binomial index by one, so
$\Delta^{d+1}f=0$ modulo $p$ everywhere on the nonnegative integers.
For $p^u>d$, the shift $E=1+\Delta$ satisfies
$E^{p^u}f=(1+\Delta^{p^u})f=f$ modulo $p$. At zero this forces
$q\mid p^u$. This applies to every prime dividing $M$, proving the
common-prime condition.

For $q=p^a$, sum the signed rows as a formal series. The contribution
at a fixed multiple $i$ of $q$ is $T^i/(1+T)^{i+1}$, giving

$$
\sum_{j\ge0} c_jT^j
=\frac{(1+T)^{q-1}}{(1+T)^q-T^q}
=\frac{(1+T)^{q-1}}{1+U},\qquad
U=\sum_{i=1}^{q-1}\binom qi T^i.
$$

For $0<i<q$ the coefficient has valuation $v=a-v_p(i)$ since
$\binom qi=(q/i)\binom{q-1}{i-1}$ and the coefficients of
$(1+T)^{q-1}$ alternate between $1$ and $-1$ modulo $p$.
Thus $i\le v\phi$. For $v=1$, $i$ is a multiple of $q/p$ at
most $\phi$. For $v\ge2$, $v\phi\ge q$. Equality occurs only at
$i=\phi$.

Modulo $p^b$ expand the inverse as $\sum_{k=0}^{b-1}(-U)^k$.
Every surviving product has total valuation at most $b-1$ and hence
degree at most $D$ after including the numerator. At $D$ only the
top numerator term times $b-1$ copies of the term at $\phi$ survives.
Consequently $c_D\equiv(-\binom q\phi)^{b-1}\pmod{p^b}$, of valuation
$b-1$. This proves sharpness, including $b=1$.

## Why precision has a separate lower bound

First compare $p^{b-1}$ copies of 0 with as many copies of 1. This
forces $L\ge b$. Next take the signed row at $D$. **All** power sums
agree modulo $p^{v_p(D!)}$ by the onto-map argument, while the two
counts differ by $c_D$. Thus $L\ge L_*$. Translating by $q$ preserves
all the required equalities by the binomial theorem and preserves
divisibility by $q$.

For sufficiency take $L=L_*$. Multiply the desired answer by $p^{L-b}$.
For each surviving $c_j$ let $r=v_p(c_j)<b$. Applying the degree bound
at output precision $r+1$ gives $j\le q-1+r\phi$. We claim

$$
v_p(j!)\le L-b+r.
$$

* If $a=1$, then $j\le(r+1)(p-1)$. For positive $j$ the sum of
  $\lfloor j/p^i\rfloor$ over $i\ge1$ is strictly below $j/(p-1)$,
  so $v_p(j!)\le r$. The case $j=0$ is immediate.
* If $a\ge2$, then $\phi\ge p$. The gap $D-j$ is at least
  $(b-1-r)\phi$. Between $j+1$ and $D$ there are at least $b-1-r$
  multiples of $p$, proving the claim.

Therefore in $p^{L-b}c_j\binom xj$ the numerator coefficient absorbs
the entire power of $p$ dividing $j!$. The remaining denominator is
invertible modulo $p^L$. Expand the falling powers. This gives an
ordinary integer polynomial modulo $p^L$ in $x$ whose sum is computed
from the stored power sums. Take the least nonnegative residue and
divide it exactly by $p^{L-b}$ to read the answer modulo $p^b$.
This construction is implemented in `polynomial`.

## A synthesized four-slot test

For $q=4,M=2$, search for a cubic with coefficients modulo four
whose residue equals twice the indicator. For each incomplete prefix
of coefficients the program computes the possible residual values
from the unused coefficients at each input. An unreachable target
prunes every completion of that prefix. A full coefficient vector
must pass all four tests together. A separate scan of all 256 vectors
checks the four survivors. The first under the stated cost order
(number of nonzero coefficients, sum of representatives, tuple) gives

$$
2\,\#\{x:4\mid x\}\equiv 2P_0+P_1+P_3\pmod 4.
$$

The lists $(5,5,5,7)$ and $(4,6,6,6)$ agree through order two.
Their cubes sum to 718 and 712, giving scores 748 and 742 and answers
even and odd. Their powers also agree modulo two at **every** order.
Even with length known, one positive order modulo four never suffices.
For order one compare $(4,6)$ with $(5,5)$. For any fixed higher
order compare $(4)$ with $(6)$. This proves optimality in the number
of positive orders for this interface.

The host supplies the residues $n,r,t$ of length, sum and cube sum
as iterators. A human chose the rotation representation and the
polynomial search space. The program found the coefficients and
compiled the selected expression. Brackets denote SK abstraction.

```text
StartFour = [a b c d] a
TurnFour  = [u a b c d] u b c d a
TwoTurns  = [u] TurnFour (TurnFour u)
MoveFour  = [n r t u] n TwoTurns (r TurnFour (t TurnFour u))
GateFour  = [n r t] MoveFour n r t StartFour
```

The four one-entry reductions with open $u,a,b,c,d$ exchange the
two pairs of slots for residue zero and preserve all slots for the
other residues. Rotations add under concatenation, giving the list
rule by induction. The output markers at positions 1 and 3 (counting
from zero) indicate inconsistent summaries. The general proof above
and the induction are external mathematical arguments. The SK
reductions certify the action of the synthesized test.

Run `python3 -B research/moment_gate.py`. The finite checks cover 40
triples with $p$ in 2, 3, 5, 7, $1\le a\le3$, $1\le b\le4$ and
$b p^a\le160$. They test the polynomial and differences through
$D+q$, the witness through power $D+2$, the four symbolic actions,
all 64 input states and 4,096 pairs of states for composition. The
last check compares outputs in the four-position table. Each SK
call has 20,000 steps available. No call exhausted its budget.
