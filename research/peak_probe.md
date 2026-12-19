# Which one-rule tests determine all future full-LCM coefficients?

[Lesson 82](../book/en/primes.md#peak-probe) · [Switch tests off](https://tertiozhang.github.io/algebra-in-sk/#numbers/peak-probe) · [Experiment](peak_probe.py)

A list accepts the positive integers divisible by any of its rules.
Start with an unknown nonempty list of divisors greater than one.
Assume the list is irredundant (no member divides another), with
**known** LCM $M$ and known [coefficient](overlap_weight.md) $c_M$
of the multiples of $M$ after inclusion and exclusion.

An experiment adds one divisor of $M$ to the original list and reads
the new $c_M$. Each experiment starts over. We choose tests in advance.
The goal is to predict $c_M$ after **any** future additions of divisors
of $M$. This is weaker than recovering the original list. Throughout,
$M$ stays fixed, even when a new rule makes an old one redundant.

## The result

Let $P$ be the set of primes in $M$, with $n=|P|\ge2$. Let $R$ be
the primes occurring at exponent at least two, with $r=|R|$.
Index a test by the set $A$ of primes at which its divisor falls
short of the exponent in $M$. A representative is

$$d_A=M/\prod_{p\in A}p.$$

Only the $2^n-2$ nonempty proper subsets are informative beyond the
baseline. The following are exact criteria for a family of tests to
work for **every** original list.

| Repeated primes | Which tests can be omitted together? | Minimum tests |
|---|---|---:|
| $r=0$ or $1$ | The omitted sets must be pairwise disjoint | $2^n-2-n$ |
| $r=2$ | Only singleton sets belonging to the two repeated primes | $2^n-4$ |
| $r\ge3$ | None | $2^n-2$ |

Thus $30,60,180,900$ each give six possible tests but require
respectively 3, 3, 4 and 6. The third repeated prime removes the
last two savings. For one distinct prime the only irredundant
original list is the singleton containing $M$.

## Why the top powers suffice

Write $q_p$ for the full power of $p$ in $M$. Replace each rule $x$
by the set $E_x=\{p:q_p\mid x\}$. A selection reaches $M$ precisely
when its sets cover $P$. Let $f(A)$ be one if $A$ intersects every
$E_x$ and zero otherwise. Equivalently $d_A$ misses every old list.
This equivalence uses the representative that lowers each selected
exponent by just one. The change in coefficient is the same even
for deeper reductions with the same missing set.

Define $g(A)$ as the change from adding $d_A$. The newly appearing
terms are selections of old rules whose sets cover $A$, with sign
$(-1)$ to the power of the number of old rules selected. For each
selection impose coverage by inclusion and exclusion over the
uncovered subset $B\subseteq A$. Summing over old selections that
avoid $B$ cancels unless no old rule avoids it. Therefore

$$g(A)=Tf(A)=\sum_{B\subseteq A}(-1)^{|B|}f(B).$$

Here $g(\varnothing)=0$ because the old list is nonempty.
Since $d_P$ supplies no full powers, every old selection reaching $M$
cancels with the same selection plus $d_P$. Thus $g(P)=-c_M$.
This remains a mathematical identity when $d_P=1$.

**The same operator recovers the input.** On each subset coordinate
replace a pair $(u,v)$ by $(u,u-v)$, ordering absence before presence.
These operations on different coordinates commute. Each squares to
the identity. Expanding the product gives $T$, so $T^2=I$. This is
the standard subset Möbius transform times the output sign
$(-1)^{|A|}$. See Björklund, Husfeldt, Kaski and Koivisto,
[Trimmed Moebius Inversion and Graphs of Bounded Degree, Eq. 2.2](https://arxiv.org/pdf/0802.2834#page=4).
The test classification below is derived directly. We make no
priority claim.

The minimal sets among the $E_x$ can be recovered as the minimal
complements of sets where $f$ is zero. Indeed $f(P\setminus U)=0$
exactly when $U$ contains an old row. Future additions simply append
new rows and remove supersets and duplicates. Consequently **the
minimal rows are a complete invariant** for all future coefficients.
An empty row dominates all others and forces zero forever. Removing
a larger row here only simplifies this invariant. It need not preserve
the original union or lower coefficients.

For example, 6, 15, 20 at $M=60$ give rows $\{3\},\{3,5\},\{2,5\}$.
Retain the first and third. In contrast 10, 12, 15 give minimal rows
$\{5\},\{2,3\}$. Both start at $-1$. Adding 10, which misses the
full powers of 2 and 3, gives 0 on the left and $-1$ on the right.

## Proof of the omission criteria

### Intersecting omissions always fail

Let two different omitted sets $A,B$ have a nonempty intersection.
Set $D=P\setminus(A\cap B)$ and write $[U]$ for the function of $X$
that tests $U\subseteq X$. Compare

$$f_1=[A]\lor[D],\qquad f_2=[B]\lor[D].$$

Both are realizable. Each function depends on every prime, since
its two generating sets are incomparable and cover $P$. For any
such increasing Boolean function vanishing at the empty set and
equal to one at $P$, take the complements of its maximal zero sets.
These rows form an antichain, represent exactly the function, and
cover every essential prime. Realize a row by multiplying its $q_p$.
This gives irredundant rules with LCM $M$.

Since $A\cup D=B\cup D=P$, subtraction gives $f_1-f_2=[A]-[B]$.
Now $T[U]$ is supported at $U$ alone with value $(-1)^{|U|}$.
The two lists therefore agree on the baseline and on every retained
test, but disagree on the omissions.

### What a collision among disjoint omissions would require

Suppose that the hidden sets are disjoint. If two lists agree on
the visible observations, applying $T$ again gives

$$f_1-f_2=\sum_{U\text{ hidden}} e_U[U].$$

At $U$ the difference is $e_U$, so each coefficient is $0$ or
$\pm1$. Two of the same nonzero sign would give magnitude two on
their union. Thus at most one positive and one negative term occur.

With one term $[A]$ (exchange the lists if necessary), monotonicity
forces $f_2=0$ everywhere because $f_2(P)=0$. The pair must be
$[A]$ and zero. With two terms $[A]-[B]$, the pair must be $[A]$
and $[B]$. Indeed $f_1(A)=f_2(B)=1$. If $X$ does not contain $A$,
then $X\cup B$ still misses part of $A$ by disjointness, forcing
$f_1(X\cup B)=0$ and hence $f_1(X)=0$. Exchange the roles for $f_2$.

### Which of those exceptional functions can occur?

The zero function needs an empty row. With no repeated primes it
would require a divisor 1. With just one repeated prime it would
require a power strictly below its maximum, dividing the rule that
supplies that maximum. Both are forbidden. For two or more repeated
primes $s,t$, use $st$ and the individual full powers $q_p$ for all
$p\in P$. This is irredundant and has an empty row.

For nonempty proper $A$, the function $[A]$ requires precisely the
singleton rows $\{a\}$ for $a\in A$ as minimal rows. Each other row
must contain one of them. The following necessity is useful.
To supply a prime $h$ outside $A$, a rule $y$ reaching $q_h$ must
also reach some $q_a$ with $a\in A$. Choose a rule $x$ whose row
is exactly $\{a\}$. Since $x$ cannot divide $y$, some prime $s$
has a higher exponent in $x$ than in $y$. Necessarily $s$ is
repeated, distinct from both $a$ and $h$.

* With zero repeated primes no such $A$ works. With one repeated
  prime every realizable $A$ must contain that prime (take $h$
  equal to it otherwise). Thus no two disjoint omissions can collide.
* With exactly two repeated primes neither of their singleton sets
  works. Take the other repeated prime as $h$. These are safe omissions.
* All remaining $A$ with at least two repeated primes work, by the
  constructions below. Each can be confused with zero if its test is
  omitted. This also handles every $A$ with three or more repeated primes.

For the constructions write $L(U)=\prod_{p\in U}q_p$ and $O=P\setminus A$.
If $A$ contains a repeated prime $s$ and another prime $a$, use
$q_a s$, $q_a L(O)$ and the individual $q_b$ for $b\in A\setminus\{a\}$.
Otherwise there are two distinct repeated primes $s,t$ outside $A$
in every remaining case. Take any $a\in A$ and use

$$q_a st,\qquad q_a L(O\setminus\{s\}),\qquad q_a L(O\setminus\{t\})$$

together with the individual $q_b$ for $b\in A\setminus\{a\}$.
The first rule misses both maxima at $s,t$. The next two reach
one each and omit the other prime entirely. In both constructions
the rules are incomparable, cover all of $P$ and have exactly the
required minimal rows. This completes the proof. The minimum counts
follow by omitting all permitted singletons.

## Can choosing the next test after each answer help?

For $r\ge2$ the same minimum holds in the worst case even for
adaptive exact testing. Follow the valid list with an empty row.
Its baseline is zero and every answer is zero. For every essential
test $A$ constructed above, the list realizing $[A]$ also starts
at zero and differs **only** at $A$. Until that test has been asked
the two possibilities remain indistinguishable. Thus even on one
particular input an adaptive strategy must ask all essential tests.
The fixed designs attain this bound. This argument depends on a
realizable empty row and leaves the adaptive case $r\le1$ open here.

## Computation and limits

Run `python3 -B research/peak_probe.py`. The host enumerates
antichains of divisors, removing multiples as soon as a rule is
chosen. It computes every change by merging integer LCMs, checks
the forward and reverse transforms and recovers the minimal rows.
For each pair of classes sharing a baseline, the tests on which
they disagree form a forbidden set of omissions. Propagating these
collisions to supersets checks every test design independently of
the criterion.

| LCM | Original lists | Distinct classes | Sufficient designs / total |
|---:|---:|---:|---:|
| 6 | 2 | 2 | 4 / 4 |
| 36 | 6 | 3 | 4 / 4 |
| 30 | 9 | 9 | 14 / 64 |
| 60 | 23 | 11 | 14 / 64 |
| 180 | 89 | 14 | 4 / 64 |
| 900 | 585 | 16 | 1 / 64 |
| 210 | 114 | 114 | 51 / 16384 |
| 420 | 640 | 138 | 51 / 16384 |
| 1260 | 7000 | 154 | 4 / 16384 |

The host compiles the initial table as a curried SK selector.
`AXIS` applies the pair operation with pointwise subtraction lifted
over the trailing inputs. The same closed term runs both ways,
without decoding the intermediate result. Equality here is equality
of signed integer values. The nine-position reader is unambiguous
for these tests. With up to four primes the signed sum of an
increasing Boolean function on a subset has magnitude at most three
by the [prefix argument](overlap_weight.md) applied to its zero sets
(the constant cases are immediate). Across 13832 SK observations
the peak was 36096 contractions under a 100000-step limit. No case
was unknown. The unrestricted theorem is an external proof. The results concern
this observable only. Changing $M$ is outside their scope.
