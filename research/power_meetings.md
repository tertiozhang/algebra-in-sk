# Equal arrival times can hide different mergers

[Experiment](power_meetings.py) · [Book](../book/en/natural-numbers.md#power-meetings) · [Try the diagrams](https://tertiozhang.github.io/algebra-in-sk/#numbers/power-meetings)

Modulo 2048, the two rules $x\mapsto x^6$ and $x\mapsto x^{10}$
take **every starting residue** to the same fixed point at the same
time. But their one-step images have 261 and 258 members. Even
forgetting all the labels, their arrows cannot agree.

| Start | Power 6 | Power 10 |
|---|---|---|
| 2 | 2 → 64 → 0 | 2 → 1024 → 0 |
| 6 | 6 → 1600 → 0 | 6 → 1024 → 0 |

Watching the two paths separately tells us how long each lasts.
Watching them together tells us when they meet.

## From one orbit to the entire map

For a general modulus, the Chinese remainder theorem lets us run the
prime-power components in parallel. The entry time of a tuple is the
maximum of the local entry times, since every coordinate must be on
its cycle. The period is the least common multiple of the local periods.
Two starting tuples merge at the same time step if and only if all
coordinates do. Once equal they stay equal, so the first simultaneous
merger is the maximum of their first merger times, allowing infinity.

The [earlier experiment](power_arrivals.md) already computes the entry
time and period of an individual orbit. We now ask how much of the
whole graph survives if we keep this information for **every** start.
For background on the graph with arrows from each residue to a power,
see [Somer and Křížek, section 1](https://www.fq.math.ca/Papers1/50-3/SomerKrizek.pdf).
The results below are derived directly. No priority claim is intended.

## Which powers have the same clocks?

Fix $a\ge3$, work modulo $2^a$ and allow any positive even exponent d.
Write $F_d(x)=x^d\bmod 2^a$. A clock records a starting residue's final
fixed point and the **first** time it reaches that point, with the
starting state at time zero. Compare clocks with labels fixed. Compare
graphs up to any permutation intertwining their arrows.

Put

$$
h=\lceil a/d\rceil,\qquad s=\min(v_2(d),a-2).
$$

Here $v_2$ counts the factors of two. Two exponents give the same
clocks exactly when their pairs $(h,s)$ agree. Just counting the
one-step preimages of 0 and 1 determines this pair.

* Every even residue goes to 0 eventually. For a nonzero even start
  with j factors of two, time t suffices exactly if $j d^t\ge a$.
  Thus the one-step preimages of 0 are the multiples of $2^h$,
  numbering $2^{a-h}$, including 0.
* Every odd residue goes to 1 eventually. For distinct positive odd
  integers u,v and any even exponent D,

$$
v_2(u^D-v^D)=v_2(u-v)+v_2(u+v)+v_2(D)-1.
$$

  Indeed an odd power preserves the valuation of the difference
  and of the sum by factoring out $u-v$ and $u+v$, respectively.
  The first squaring adds the two valuations. Every subsequent
  squaring adds exactly one because odd squares are 1 modulo 8.
  Apply this with $v=1$ and $D=d^t$ for $t\ge1$, handling 1 itself
  separately. The one-step preimages of 1 are precisely the two
  classes $\pm1$ modulo $2^{a-s}$, giving $2^{s+1}$ residues. All
  odd clocks depend only on s.

It remains to check that h suffices for even starts **when s is known**.
At $h=1$ all evens already map to zero. If two distinct candidates
$d<e$ share a pair with $h\ge2$, then $e<a$. Neither valuation was
truncated, since $2^{a-1}\ge a$. Their gap is at least $2^{s+1}$.
Now $(h-1)e<a\le hd$ implies $(h-1)(e-d)<d$, hence $h\le d$ and
$a\le d^2$. Every even start is at 0 after two steps. The first
step was already determined by h. In a singleton class the conclusion
is immediate.

## Where can the graphs differ?

On the odd states, write $d=2^r c$ with c odd. On the layer of arrival
time t rename x by $x^{c^t}$. This is a permutation on that layer:
raising to an odd power preserves arrival times and is injective by
the odd-power difference argument. The new name of the next point
is the current name raised to $2^r$, because the height decreases by
one. The fixed point 1 obeys the same rule. If $r\ge a-2$, every odd
point goes to 1, so the common rule can always use $2^s$.

Leave even states in place. For $h=1$ this proves the whole class has
one graph shape. For any class with more than one exponent and
$h\ge2$, every even state reaches zero by step two. In these common
coordinates **all maps in the class agree at every time from two on**.
They may still disagree at the first step.

Consider the yes/no question $F_d(x)=F_d(y)$ for two named starting
residues. Within a class ordered by d, every answer is monotone.

* Odd pairs are independent of d within the class by the valuation
  formula. Different parities cannot meet.
* Even inputs with different valuations can meet only if both images
  are zero. This is fixed by h, also covering a zero input.
* For distinct even inputs $2^j u,2^j v$ with u,v odd and $h\ge2$,
  equality holds precisely when

$$
jd+v_2(u-v)+v_2(u+v)+s-1\ge a.
$$

Thus as d increases the partition into equal images can only coarsen.
For a strict change between **each** consecutive pair $d<e$ in a
class with $h\ge2$, ask about

$$
2,\quad 2(2^b-1),\qquad b=\max(2,a-e-s).
$$

These are valid representatives since $2\le b<a-1$ in a nonsingleton
class. At exponent f the criterion becomes $f+b+s\ge a$.
It holds at e and fails at d. When the maximum clips b to 2,
use $a-d\ge1+2^{s+1}>s+2$. Each change strictly reduces the number
of distinct images, an isomorphism invariant. Consequently **every
exponent in such a class has a different graph shape**.

## First example and exact question cost

A nonsingleton class below a needs $e<2d$ by the preceding inequalities.
At d equal to 2 or 4 the minimum gap already rules this out. Thus
$d\ge6$, $e\ge10$ and $a\ge11$. The pair 6 and 10 works at 11,
with $h=2,s=1$. Both have 512 preimages of 0 and four preimages of 1.
Odd inputs give 256 different images for either map, as two odds
have the same image just when they agree up to sign modulo 1024.
Multiples of 4 give zero. For twice an odd number, power 6 gives four
images (the odd parts agree up to sign modulo 16), while power 10 gives
one. This yields the stated image sizes. Moduli 2 and 4 have only one
map each for positive even exponents.

Let M be the number of possible **graph shapes** after the clocks are
given. Only one-step equality questions on a pair of starts are allowed.
A fixed list of q questions cuts the ordered possibilities at most q
times by monotonicity. Asking every adjacent cut attains the minimum
$M-1$. With adaptive questions take the middle cut in the remaining
interval each time. This attains $\lceil\log_2 M\rceil$, also necessary
by the number of binary transcripts. Both costs are zero if $M=1$.

Arbitrarily large examples occur at $a=8k+3$ for $k\ge1$. The class
$h=2,s=1$ consists of $4k+2,4k+6,\ldots,8k+2$, giving $k+1$ different
shapes. At $a=59$ the SK example has eight shapes, with three adaptive
questions instead of seven fixed ones. The comparison counts binary
replies, not SK contractions. In the [previous divisor experiment](prime_split.md)
unrestricted count vectors admitted a common hard input. Here the
candidate list is finite and each question cuts it once.

## What runs in SK

[Land, Meet and the decision tree](power_meetings.py) are hand-designed
or compiled by the host with bracket abstraction. Equality of outputs
means the same Church numeral read with free f,x or the same Boolean
branch. For $2\le d<a$ even, u odd, set $m=a-d$. Land computes

$$
(2u)^d\bmod 2^a=2^d\,(u^d\bmod 2^m).
$$

If $m\le v_2(d)+2$ the odd factor is 1 by the square argument, saving
a potentially expensive remainder. For the two examples the expanded
Church result is read exactly. Meet implements the proved test on
symbolic pairs, using the actual valuation. The host supplies the
clock class and compiles a balanced tree before a particular oracle
is applied. The tree receives only the closed Meet function. It
returns its b values and a one-based rank as a Scott list. Its branches
run inside SK, without host decisions between questions.

Run `python3 -B research/power_meetings.py`. Direct modular arithmetic
checks 619,432 starts across selected maps for $3\le a\le14$, with
every even $d<a$, one representative of each larger class and extra
large powers near a. The audit checks the clocks, nesting, image sizes
and two-step conjugacy after the explicit relabeling. Through $a=96$
it checks 922 adjacent cuts against 5,556 exponent choices. Two SK
reducers check four landings and the adaptive paths for classes of
sizes 2, 3, 4, 5 and 8. These are finite checks. The bounds and
classification above come from the mathematical arguments.
