# Finding the next common number in two bases

[Code](prefix_meet.py) · [Walk through the choices](https://tertiozhang.github.io/algebra-in-sk/#numbers/prefix-meet) · [First lesson](../book/en/primes.md#prefix-meet)

Call a number **good in base $b$** if every digit is below $b/2$.
For an odd prime $p$ this says exactly that $p$ does not divide
$\binom{2n}{n}$, by the [carry criterion](https://www.cecm.sfu.ca/organics/papers/granville/paper/binomial/html/node2.html)
applied to $n+n$. No primality is needed to work with the digits themselves.

For example, the smallest $n\ge10^6$ good in both bases 3 and 5 is

$$
2\,125\,776=(11000000000110)_3=(1021011101)_5.
$$

Four intervals suffice to check that no earlier candidate works.
The main idea is to merge the two lists of unfinished digit places.
This also gives a constructive version of the two-base existence result
with prescribed leading words and a fixed additive offset.

## When an interval test is exact

Allow the digits $0,\dots,A$ in base $p$ and $0,\dots,B$ in base $q$,
where $1\le A<p$ and $1\le B<q$. Put
$\alpha=A/(p-1)$ and $\beta=B/(q-1)$. Leave $i,j$ places open and write
$P=p^i$, $Q=q^j$. The first set of possible values is

$$
x+\sum_{u=0}^{i-1} a_u p^u,\qquad 0\le a_u\le A.
$$

The second starts at $y$ with the analogous base-$q$ suffix. The
starts may be arbitrary integers. For example, to require a prefix
$a$ for $n$ and a prefix $b$ for $n+k$, use $x=aP$ and $y=bQ-k$.

**Completion theorem.** Assume

$$
\alpha+\beta\ge1,\qquad P/p\le Q,\qquad Q/q\le P.
$$

Then the two sets have a common value exactly when the intervals

$$
[x,x+\alpha(P-1)]\quad\text{and}\quad[y,y+\beta(Q-1)]
$$

overlap. Each side separately may have many holes. This remains true
at every step when places are processed in decreasing order.

**Proof.** Write each power of $p$ as $A$ identical optional increments
and each power of $q$ as $B$. Merge the lists in decreasing order, keeping
equal copies from one base together. Take a current increment $w$ on
the first side. Let $t$ be its side's remaining capacity after this
copy and $s$ the other side's capacity. Every smaller power is still
available. The first side supplies at least $\alpha(w-1)$. On the
other side, the first power of $q$ at least $w$ is at most $Q$, since
$w\le P/p\le Q$. Hence the smaller powers supply at least
$\beta(w-1)$. Thus $t+s\ge w-1$. The same reasoning holds on the
other side.

Let the current intervals be $[x,x+w+t]$ and $[y,y+s]$. If
$x+t\ge y$, skip this copy and the intervals still overlap.
Otherwise take it. Now $x+t\le y-1$ implies
$x+w\le y+w-1-t\le y+s$, so overlap is again preserved.
At the end both intervals are singletons and agree.

This rule gives the **least** common value. In a run of identical
copies with $c$ copies left, skipping one keeps the options of using
0 through $c-1$ copies. The only new option from taking it uses all
$c$. That block lies above the others since the total of strictly
smaller places on this side is at most $w-1$. If skipping is impossible,
every solution uses the copy. This proves the minimum claim by induction.

The capacity inequality is related to [Brown's complete sequence
criterion](https://doi.org/10.2307/2311150). Complementing the second
side's digits turns the difference of the two suffixes into a sum of
optional increments minus the second capacity.

### Why the threshold matters

For multiplicatively independent bases, $\alpha+\beta\ge1$ is necessary
for the overlap test to work for **all** integer offsets and balanced
scales. If the sum is less than one, take arbitrarily large $p^u,q^v$
with ratio as close to 1 as desired. Put $w=\min(p^u,q^v)$ and take
$P=p^{u+1},Q=q^{v+1}$. These scales satisfy both inequalities. For
sufficiently close ratios and large powers, all increments below $w$
together sum to at most $w-2$. The target $w-1$ is missing from the
complemented sum, although it is in its interval. Concretely choose
$y-x=w-1-\beta(Q-1)$. This refutes a universal interval test below the
threshold. It does not imply that an individual intersection is finite.

## Prescribed beginnings, prescribed offset

[Erdős, Graham, Ruzsa and Straus, Theorem 1 (1975)](https://static.renyi.hu/~p_erdos/1975-27.pdf#page=2)
give the classical simultaneous small-digit result. Here is the form
obtained from the completion argument. Take multiplicatively independent
bases with $\alpha+\beta\ge1$, any two nonempty legal leading words
with nonzero initial digits, and **any fixed integer** $k$. Infinitely
many positive $n$ begin with the first word in base $p$, while $n+k$
begins with the second in base $q$, and all digits on both sides are
legal.

Regard the words as positive integers $a,b$. Append zeros to the
smaller when necessary to obtain $1/q<b/a<p$. This preserves the
desired beginnings. Choose $P/Q$ in a small open interval around
$b/a$, strictly inside $(1/q,p)$. At the central ratio,
$aP=bQ$. By continuity the interval can be chosen so that
$|aP-bQ|<\min(\alpha P,\beta Q)/2$. For large enough powers this
absorbs the fixed offset and the constant endpoints in the capacities.
The completion theorem now applies to $aP$ and $bQ-k$.

For clarity, the power-ratio step uses only irrational rotation.
The fractional parts of $i\log_q p$ visit every open arc with bounded
gaps. Indeed, pigeonholing produces a positive step whose rotation is
within any prescribed distance of zero in one direction or the other.
Finitely many multiples of that step form a mesh finer than the arc,
and every translate of that mesh hits it. Choosing the integer $j$
then puts $p^i/q^j$ in the target interval. The same argument supplies
the near-equal powers used above.

`align` implements the half-digit case for coprime odd bases by integer
comparison. If one power is too small for the scale inequalities or its
interval ends before the other starts, increase that power. Keeping it
and increasing the other power could never repair that failure. Thus
the search cannot jump past a feasible pair in both coordinates.
For instance, with starting bound one million, leading words 1 and 2,
and $k=2026$, it constructs

$$
4\,782\,979=(100000000000101)_3,\qquad
4\,785\,005=(2211110010)_5.
$$

This is a witness for the prescribed beginnings, with no assertion
of minimality over the possible scales.

## The exact successor

From here take distinct coprime odd bases with half digits. To find
the first common number at or above an integer $X\ge1$, use `align`
with $a=b=1,k=0$ to obtain $P,Q\ge X$ whose prefix intervals overlap.
Use **zero** starts with full scales $pP,qQ$. They still meet the scale
inequalities since $P/Q$ lies between $2/3$ and $3/2$. These full sets
contain a common answer at least $X$ and cover all shorter candidates.
This avoids greedily committing to an unnecessarily large prefix.

At each step split the side with the largest remaining place $w$
into children of starts $x+dw$, with upper bounds $x+dw+(w-1)/2$.
The other side has interval $[y,z]$. Viable children before enforcing
the exact cutoff are found by intersecting the allowed digit range with

$$
\left\lceil\frac{\max(X,y)-x-(w-1)/2}{w}\right\rceil
\le d\le \left\lfloor\frac{z-x}{w}\right\rfloor,
\qquad X\le z.
$$

The intersection with the cutoff can hide a hole. Only the first
child in this range can straddle $X$. A child wholly to its right is
guaranteed to have an answer by the completion theorem. Keep the first
such backup and continue down the straddling child. A later backup is
smaller than every earlier backup, so only one needs to be stored.
If a branch has no child, take the backup. As soon as a child starts
at or above $X$ after intersection, complete it by `first`.

This visits at most twice the combined number of places. For fixed
bases the power-ratio argument gives comparable powers within a fixed
multiplicative factor of $X$. Hence the procedure uses
$O_{p,q}(\log(2+X))$ integer arithmetic operations on numbers with
$O_{p,q}(\log(2+X))$ bits. This counts operations, not bit complexity
or SK contractions.

## Checking a large gap with short evidence

A power $W=b^j$ certifies a forbidden interval ending just before
a multiple $E$ of $W$. Its integer points are

$$
[E-(W-1)/2,E).
$$

Their low $j$ digits have value greater than $(W-1)/2$. No good
integer of that base is in the interval. Conversely a forbidden digit
produces such an interval by taking the power just above its place.

Here are four certificates for the million example. Each row below
lists the portion still needed. The right endpoint is excluded.

| Start | End | Base | Power |
|---:|---:|---:|---:|
| 1,000,000 | 1,953,125 | 5 | 1,953,125 |
| 1,953,125 | 2,125,764 | 3 | 531,441 |
| 2,125,764 | 2,125,775 | 5 | 25 |
| 2,125,775 | 2,125,776 | 3 | 3 |

These certificates can be generated independently of the merged tree.
At the first uncovered point take the covering interval extending
farthest right. This gives a shortest cover by such single-base
intervals. Replacing the first interval of any optimal cover by that
greedy choice cannot uncover a later point. Iterate the argument.
For one base, the largest power whose low block exceeds half gives a
farthest endpoint, since the powers divide one another. Only powers
at most twice the point can qualify.

**A structural bound.** In the two-base greedy cover, the powers
strictly increase to one peak and then strictly decrease. To prove it,
first note that a farthest endpoint for one base is good in that base.
If that endpoint were bad, its offending power would have to be larger
than the chosen power since the endpoint is a multiple of the latter.
The bad interval for this larger power would also cover the previous
point. Indeed, at the endpoint its remainder exceeds half and is a
multiple of the chosen power. Subtracting at most half the chosen
power, rounded down, leaves a remainder still above the larger half.
This contradicts maximality. The bases therefore alternate.

Consider three successive powers $U,V,W$. The first and third have
the same base. The start of the third forbidden interval lies strictly
after the first endpoint $E$, since $E$ is good in that base. Modulo
$D=\min(U,W)$ this start differs from $E$ by $(D+1)/2$. Thus the
middle interval must cover at least $(D+1)/2$ integers. Its length
$(V-1)/2$ forces $V>D$. There is no internal local minimum, and
neighboring powers are unequal by coprimality. This proves the claim.
Each power occurs at most twice. A gap ending at $N$ has a certificate
with $O(\log N)$ intervals.

The first prototype incorrectly extended a carry through intervening
smaller digits. For example, starting at 38 it skipped the legal 252.
The corrected rule tests the complete low remainder at each power.
At 38 the powers are 25, 81, 125, 243, 125, 9.

## Why the same interval test stops at two bases

Leave the following suffixes open. The common interval is 810 through
812. None of these is good in base 7, since all three are in the
forbidden interval ending at 833 for $W=49$.

| Base | Start | Suffix scale | Upper bound |
|---|---:|---:|---:|
| 3 | 810 | 81 | 850 |
| 5 | 750 | 125 | 812 |
| 7 | 686 | 343 | 857 |

Each pair meets the scale inequalities and has an explicit witness.
Use 810 for bases 3 and 5, 840 for 3 and 7, and 750 for 5 and 7.
This refutes only the proposed three-way interval test for these
prefixes. It says nothing about finiteness of the unrestricted
three-base intersection.

## SK realization and verification

The host merges the places and computes the capacities. The choice
of each copy in the minimum construction is made by the same pure
SK term after abstraction.

```text
Move = [w t f x y] Le y (Add x t) (f x y) (f (Add x w) y)
C    = [f x y] f y x
```

Here `Le` and `Add` are the earlier comparison and addition on Church
numerals. To process the other side use `C (Move w t (C f))`.
The continuation starts at `K`, which returns the first of the two
equal values at the end. Induction on the merged list proves the
compiled program implements the copy rule. This program assumes
the initial overlap and the scale inequalities. The host handles
alignment, cutoff search and exclusion certificates.

Run `python3 -B research/prefix_meet.py`.

* Exact finite sets check 1,159 offsets for pairs of bases from
  3, 5, 7, 9, including the offsets immediately outside the reachable
  range. Two SK reducers check 108 small cases and four larger
  examples. The 146-leaf `Move` and 10-leaf `C` give the displayed
  results 10, 108, 120, 150 in 1,345, 27,040, 15,546, 44,968 steps
  under a 300,000-step budget. No timeout occurred.
* For ten prime pairs from 3, 5, 7, 11, 13, an exhaustive list through
  20,000 checks 152,128 starting points up to the last hit for each
  pair. An independent exclusion cover checks those and three larger
  starts per pair, up to $10^{50}$. There are 450 further examples of
  leading words and offsets.
* `node research/check_symbols.js` replays the four interactive terms,
  compares with direct enumeration and checks each displayed range.

The two-base existence theorem and the complete-sequence method are
established mathematics. This treatment connects the prefix, offset,
successor and certificate questions without claiming historical priority.
