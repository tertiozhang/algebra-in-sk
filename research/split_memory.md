# How much of a split row does a reversible edit need?

[First example](../book/en/primes.md#split-memory) · [Collision criterion](split_residues.md) · [Exact SK term](split_switch.py) · [Edit law](split_switch.md)

A finite shape has $a_d$ blocks of positive size $d$. The observation is
the full coefficient row of $F=\prod_d(1+t^d)^{a_d}$ modulo $m\ge2$.
It includes the degree since the leading coefficient is 1. The empty
shape has row (1). Forget prime names throughout.

For positive c, Flip at d adds c blocks when $a_d\bmod 2c<c$ and
removes c otherwise. We ask for the **residue row of the result**.
The previous exact SK implementation expects exact counts. Its warning
about residue inputs does not settle this question.

## A single edit

Put $L=2c$ and

$$h_d=m/\prod_{p\mid\gcd(m,d)}p,$$

where the product is over distinct primes. The edit is well defined
on all observed rows **exactly when** $L\mid h_d$.

By the [collision criterion](split_residues.md), two shapes yield
the same observation precisely when their signed count difference,
written using prime monomials $[j]$, is a multiple of

$$G=\prod_{p^e\parallel m}p^{e-1}(p-X_p).$$

At coordinate d, possible differences are all integer combinations
of the coefficients of G at divisors of d. Indeed, multiplying G by
$[d/j]$ brings its coefficient at j to d. Their gcd is exactly $h_d$,
attained up to sign by taking j to be the product in the denominator.
Every signed multiple is realized by splitting into positive and negative
parts. Common blocks may be added freely.

Thus the row fixes $a_d$ modulo $h_d$. The sign pattern has least period
L since a run of c pluses alternates with c minuses, with a minus-to-plus
boundary exactly at multiples of L. If L does not divide $h_d$, take a
pair differing by $h_d$ at d and add the same number of d-blocks to
both until the signs differ. The output degrees then differ by $2cd$.
If L divides $h_d$, both signs agree. Multiply by $(1+t^d)^c$ or divide
by it according to that sign. Division is unique even for composite m.
For one removal use $u_j=f_j-u_{j-d}\pmod m$ in increasing order,
with negative positions zero. Valid inputs guarantee exact division.

**Direct reading.** For each $p^e\parallel m$, reduce the row modulo
$p^e$. Read its coefficient at 1 as an integer in $[0,p^e)$ and divide
out that many size-1 factors. Continue in order up to d. These are the
canonical counts obtained by carrying $p^e$ copies of i to $p^{e-1}$
copies of pi. At d the canonical count agrees with the original modulo
$p^e$ if p does not divide d, and modulo $p^{e-1}$ otherwise, because
only the latter case admits incoming carries. Combine these residues
by the Chinese remainder theorem. Only the prefix through d is needed.
When L divides $h_d$, even this prefix bound is sharp for deciding
the sign from coefficients alone. The empty shape and c copies of d
agree through d−1. This last observation excludes separate length data.

## Keeping a machine running

Fix a nonempty finite set D of editable sizes and one common step c.
Allow arbitrary single-block insertions as well as Flips at sizes in D.
The observed row must be correct after every instruction. An encoder
sees the initial shape once. How many distinct **extra labels** must
it have available alongside the current row? No history or external
state is retained. This counts persistent labels, not work space or time.

Let H consist of the vectors of coefficients of GQ at D, reduced modulo
L, as Q runs over integer polynomials. **The minimum is exactly $|H|$.**

* For each fixed row, all possible phase vectors $(a_d\bmod L)_{d\in D}$
  lie in a translate of H. Encode the rank among the distinct vectors
  for that row. A finite decoder can enumerate partitions of its degree.
  Update the vector by the signed change, update the row as above and
  encode the new rank. This establishes sufficiency without an efficiency
  claim.
* Choose one signed GQ for each element of H. Add a common finite vector
  large enough to make every shape nonnegative. These shapes now all
  have one row and distinct phases. For any two, pick a differing
  coordinate. Repeated insertions there can expose opposite signs
  because the sign pattern has least period L. A Flip then gives distinct
  degrees. Equal labels would force identical responses to that entire
  instruction sequence. This also explains why insertions matter to
  the lower bound.

Even supplying the exact **total block count** for free changes neither
the single-edit criterion nor the label minimum. Replace every Q above
by $Q-Q(1)[J]$ with $J>\max D$ and Q(1) its value at all variables 1.
This preserves all targeted coordinates and makes the sum of signed
coefficients zero. The common starting shapes now have equal block counts,
which stay equal through the distinguishing insertions. For one edit take
$D=\{d\}$. In particular one size alone needs $L/\gcd(L,h_d)$ labels.

## Counting labels without enumerating shapes

For each prime $p\mid L$ put $r=v_p(L)$, $e=v_p(m)$ and
$b=\max(0,r-\max(0,e-1))$. The exponent of p in $|H|$ is

$$b|D|-\begin{cases}
\sum_{u\in D,\ p\nmid u}\min(b,k_u),&e>0,\\
0,&e=0,
\end{cases}$$

where $k_u$ counts consecutive members $u,pu,p^2u,\ldots$ of D up to
the first gap. Multiply the prime powers to get the label count.

To see this, work separately modulo each $p^r$. Coefficients of Q can
be chosen independently at those moduli and combined coordinatewise.
Restrict the inputs to all divisors of elements of D. No other inputs
can affect D. For each prime q of m different from p, multiplication by
$q^{v_q(m)-1}(q-X_q)$ on this finite list is triangular in increasing
order with invertible diagonal. Absorb these factors into a free input.
If e is zero the projection is unrestricted. Otherwise the scalar
$p^{e-1}$ leaves b digits, and the map before projection is

$$y_i=p x_i-x_{i/p}\pmod{p^b},$$

with missing nonintegral indices zero. For b zero the image is trivial.
Split D into consecutive runs along multiplication by p. A run starting
after a gap has a free predecessor. Solve backwards from the last
position with any desired outputs. Distinct runs use disjoint inputs.
An initial run starting at u coprime to p has no free predecessor.
For its length k, the zero-output equations determine all its inputs
from the last one, subject only to $p^k x_{last}=0$. The kernel has
$p^{\min(k,b)}$ elements, giving the claimed loss in the image size.

**Example.** Take m=2, c=2 and D={1,2}. Separate labels would use
2 times 4 possibilities. Jointly four suffice. The parity row fixes
$a_1+2a_2$ modulo 4 by binary carries, so keeping just $a_2$ modulo 4
recovers both phases. The four shapes (4,4), (2,2,4), (1,1,2,4) and
(1,1,2,2,2) all give $1+t^8$ modulo 2 and realize all four phases of
$a_2$. The equal-block-count lower bound above uses a different family.

## Checks and scope

From research/ run this fragment with Python. Both SK reducers operate
on the exact input, then Python takes parity. The compressed algorithm
and general proofs above are external. No new primitive is assumed.

```python
from split_switch import stream, FLIP, app, numeral, read
for d in (1, 2):
    for shape in [(1, 1), (2,)]:
        t = app(FLIP, numeral(d), numeral(1), stream(shape))
        print([read(t, j)[0] % 2 for j in range(6)])
```

The first pair both give 111100, the second gives 100010 and 100000.
The largest of 24 observations took 6,901 contractions with budget
500,000. These are zero-padded prefixes.

An independent finite check of the image count used m in
{2,3,4,6,8,9,12,18,24}, c from 1 through 4, and every nonempty subset
of {1,2,3,4,6,8} of size at most three. For each of 1,476 cases start
with the zero vector. For each i from 1 to max D, replace the set by
the union of its translates by 0 through L−1 times the projection of
G[i] (multiplication by the monomial [i]). All sizes matched the formula.
This checks the counting step conditional on the collision criterion.
