# Recovering the start of a consecutive gcd table

[Lesson](../book/en/natural-numbers.md#gcd-windows) · [Code](gcd_windows.py) · [Unrestricted labels](gcd_recovery.md)

Hide the $n+1$ positive integers $x,x+1,\ldots,x+n$ in this order.
Read only the off-diagonal gcds at all pairs of **labelled positions**.
Call this table $T(x)$. Can we recover every starting value? Can we
predict the next table if the window moves one step?

## Which phases can we see?

For $0\le i<j\le n$,

$$
T(x)_{ij}=\gcd(x+i,j-i).
$$

Consequently $L=\operatorname{lcm}(1,\ldots,n)$ is a period.
It is the least one. At positions $0,d$ the answer equals $d$
exactly at multiples of $d$, so every period must be a multiple of
each $d\le n$. Take the empty lcm to be 1.

For each prime $p\le n$ let $q$ be its largest power at most $n$
and put $r=q/p$. A phase is the offset $a=(-x)\bmod q$ of the first
multiple of $q$, in $0,\ldots,q-1$. We see $a$ directly
when a pair at distance $q$ has gcd $q$. The first such pair starts at
$a$. This happens precisely when $a\le n-q$. Otherwise no pair shares
a factor $q$, even if we look at other distances.

The smaller power $r$ is always visible since $2r\le n$. When $r=1$
its phase is just 0. All lower powers are determined by this reading.
Thus phases not directly seen are indistinguishable precisely within
each residue class modulo $r$. For clarity, an unseen class of size
one still determines the phase by elimination.

## Inversion without scanning a period

Read one row of alternatives per prime.

1. If a pair at distance $q$ reads $q$, take the first starting
   offset as the only proposed phase modulo $q$.
2. Otherwise read the first hit at distance $r$. Keep offsets in
   $[n+1-q,q-1]$ congruent to this hit modulo $r$. A missing required
   hit or an empty list rules out the table.
3. Negate the offsets modulo $q$ to obtain possible starts. Choose
   one per prime and combine by the [Chinese remainder theorem](https://math.umd.edu/~immortal/MATH406/lecturenotes/ch4-3.pdf).
   Check the **entire** supplied table at this one representative.
   If it disagrees, reject the table. Otherwise all combinations and
   only those combinations work, with period $L$. Phase zero represents
   positive multiples of $L$.

The final check matters for inconsistent input. Necessity follows from
the readings of the first hits. Sufficiency follows because all choices
in a row agree on every prime-power divisibility observation at every
pair. They therefore yield identical gcds. The host code retains the
lists and expands the Cartesian product only on demand.

## What the next table can tell us

Observe $T(x),\ldots,T(x+w)$ in order, with $w\ge0$. At distance $q$
the start offsets we can test now cover $0,\ldots,n-q+w$ relative
to the original start. The unchanged width still limits prime powers
to $q$. There are $h=\min(q,n+1-q+w)$ directly visible phases.
The other $q-h$ consecutive offsets fall in $\min(r,q-h)$ classes.
Independent choices across primes give exactly

$$
N(n,w)=\prod_{p\le n}\min(q,n+1-q+w+r).
$$

In the product $q,r$ depend on $p$. The least number of shifts that
always identifies $x\bmod L$ is the maximum of 0 and all
$2q-r-(n+1)$. This concerns the entire sequence of tables, not just
the last one. A deterministic generator with no further input that
must output the current table and the whole future needs exactly $L$
states across all starts. Waiting that many shifts to distinguish
phases is unnecessary. The bound on shifts already distinguishes
every pair, and storing the phase is sufficient.

For seven cards the moduli are 4, 3, 5. The table starting at 1
leaves $x=1\bmod12$ and $x\bmod5$ in $\{1,2,3\}$. Within one period
the starts are 1, 13 and 37. At the first shift, 14 is followed by
two multiples of 5 in the window, at offsets 1 and 6. The windows
starting at 2 and 38 still agree. At the second shift 39 separates
from 3. The counts of distinguishable histories are 36, 48 and 60.

## Why no fixed number of positions detects every failure

Take a prime $p$ and $2p$ positions. Start from $T(1)$ and replace
its sole entry equal to $p$ at distance $p$ by 1. This is impossible.
Every run of $2p$ consecutive integers has exactly two multiples of
$p$, and their gcd is $p$.

Yet any one of the $p$ entries at distance $p$ can be the only
disagreement with the proposed table. To put it at $i,i+p$, choose
$x\equiv-i\pmod p$ and $x\equiv1\pmod{L/p}$. The moduli are coprime
since $p^2>2p-1$. Every other distance divides $L/p$, and at distance
$p$ all the other entries are 1. Removing any single position hides
one of these possible disagreements. The remaining positions keep
their original offsets. This gives arbitrarily large minimal
obstructions even with the exact gcds specified. The extra requirement
here is consecutive labels. Four positions suffice without it.

## Scope and replay

The proof and reconstruction are mathematical reasoning and host
code. The experiment uses the existing [clock intersection](clock_meet.py)
and [gcd](strong_divisibility.py) terms on the actual numerals. The host
extracts the congruences. SK combines the first two clocks, then the
host feeds their observed output into the three alternatives modulo 5.
SK checks every pair of each resulting seven-card window. This is
staged replay, with no new primitive. For related work on the period
of the product divided by the lcm, a different observable, see
[Farhi and Kane](https://arxiv.org/abs/0808.1507). No priority claim
is made here.

Run `python3 -B research/gcd_windows.py`. For one through eleven
cards the independent period scans cover 6,442 starting phases in
total and 1,753 distinct tables counted by width. They check inverse
lists and history counts through $w=n$. For six cards, only 24 of the
2,304 tables with every entry dividing its distance are possible.
The deletion witnesses are checked for six primes up to 13.
The four SK clock readings and 63 gcd readings finish within budget.
The largest gcd reading takes 6,702 steps. A budget stop remains unknown.
