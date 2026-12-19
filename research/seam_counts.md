# Can the average stay bounded while individual counts grow without bound?

Yes, even for **two disjoint sets of primes**, each representing every
integer from 37 onward by sums of distinct cards. Both sets can retain the
[sharp uniform card-count bounds](thin_palettes.md) from the earlier
construction. We slightly change how later primes are selected. For the
original greedy choice we obtain an exact criterion, but do not settle
whether the criterion holds.

For one increasing sequence of distinct positive integers $a_1,a_2,\ldots$,
let $R(t)$ count finite subsets with sum $t$, including the empty subset
at zero. Write $R_i$ for the counts using only the first $i$ cards, with
counts outside the possible range set to zero. Use

$$
S_i=a_1+\cdots+a_i,\quad S_0=0,\qquad d_i=S_{i-1}-a_i.
$$

## The mirror identity

After adding $a_i$, a subset either takes it or skips it. Complementation
in the old deck gives $R_{i-1}(u)=R_{i-1}(S_{i-1}-u)$. At $0\le t\le d_i$
these two facts give

$$
R_i(a_i+t)=R_{i-1}(t)+R_{i-1}(d_i-t).
$$

Only these $d_i+1$ positions can increase the old maximum. If $d_i<0$
there is no overlap. Elsewhere at most one summand is nonzero.
Thus the [SK program](seam_counts.py) needs only the short initial
row of old counts to compute all entries that can raise the record.
The term `Mirror` reverses that row and adds it to itself entrywise.
The host supplies the row and reads the maximum. See [Lesson 65](../book/en/primes.md#seam-counts)
for an example with seven entries.

## A criterion for every sequence covering a tail

Suppose $R(n)>0$ for every $n\ge N$, with $N\ge1$. The following are
equivalent.

1. The representation counts $R(n)$ are uniformly bounded.
2. The overlaps $d_i$ are bounded above.
3. Some constant $\beta>0$ satisfies $S_i=\beta 2^i+O(1)$.

The third statement requires bounded **absolute** error. It concerns the running total, even if the individual cards already
lie within a fixed distance of a geometric progression.

**Proof.** Necessarily $a_i\le S_{i-1}+N$. Otherwise the target
$\max(N,S_{i-1}+1)$ is impossible. Put $b_i=N+d_i\ge0$.
The recurrence $S_i+N=2(S_{i-1}+N)-b_i$ gives

$$
\frac{S_i+N}{2^i}=N-\sum_{j=1}^i\frac{b_j}{2^j}\longrightarrow\beta\ge0.
$$

If (1) holds with bound $L$, then $2^i\le L(S_i+1)$ by counting subsets.
Hence $\beta>0$, $a_i/2^i\to\beta/2$ and $d_i/2^i\to0$. In particular
$d_i<a_i$ eventually. Pick a target $t$ attaining the largest count
and take $i$ so large that $a_i>t$. If $d_i$ were unbounded, one could
also require $d_i\ge t+N$. Then $N\le d_i-t<a_i$, so $d_i-t$ has a
representation using old cards alone. The mirror identity at $a_i+t$
adds at least one to the largest count, a contradiction.

If (2) holds, the $b_i$ are bounded. The remaining tail in the displayed
series gives $S_i+N=\beta 2^i+O(1)$. Here $\beta>0$ since $S_i$ grows
without bound. This proves (3). Also,
the mirror identity directly gives (1) since only finitely many old
small counts can ever enter an overlap.

Finally (3) implies (2) by substituting into $d_i=2S_{i-1}-S_i$.

**A tempting replacement fails.** Take $1,2,3,5,9,17,\ldots$, with
$a_i=2^{i-2}+1$ for $i\ge3$. Every prefix covers the interval from
zero to its total by induction. The individual errors are exactly one,
but $d_i=i-3$ for $i\ge3$. The representation counts are unbounded.

## A construction with unbounded counts on both sides

Use the [two starter sets and guaranteed widths](thin_palettes.md#the-rule-for-adding-a-card).
Write $w_j$ for the width before extension $j$, starting at $j=0$.
The total before adding a card is $w_j+c$, with $c=73$ on A and
$c=52$ on B. For the old greedy rule the criterion is precisely whether
$w_j$ minus the largest prime at most $w_j$ is bounded. Large gaps
somewhere among the primes do not resolve what happens along this
specific sequence of widths.

Keep extensions 0 through 12. For $j\ge13$ choose the largest prime

$$
p_j\le\left(1-\frac1{16j^2}\right)w_j,\qquad w_{j+1}=w_j+p_j.
$$

The old disjointness argument survives with a little room to spare.
At $j=13$ the normalized widths $w_j/2^j$ exceed 262 and 125.
Assume this ratio is at least 120. Apply
[Dusart, Proposition 6.8](https://arxiv.org/pdf/1002.0442#page=8)
at $y=(1-1/(4j^2))w_j$. We have $y>396738$ and $\ln y>2j/3$.
The guaranteed prime is at most $y(1+9/(100j^2))$, below the new
cutoff. Hence $p_j\ge y$, and the normalized width loses at most a
fraction $1/(8j^2)$ in this step. The total fractional losses from
step 13 on sum to at most $1/96$ by integral comparison. Their
retained product is at least $95/96$. Since $125(95/96)>120$ the
induction closes. Even after multiplying by $1-1/(4\cdot13^2)$, the
two starting lower bounds times $95/96$ exceed 257 and 118.

Thus the same bands $[257,266]2^j$ and $[118,128]2^j$ hold. They
stay disjoint across all rounds, so every added prime is fresh.
Coverage from 37 and both sharp card-count constants carry over.
Now $d=w_j+c-p_j\ge w_j/(16j^2)$ tends to infinity. The criterion
proves unbounded representation counts in **each** set.

For any set with $2^{C(x)}\le Kx$, where $C(x)$ counts cards at most
$x$, we have $\sum_{n=0}^x R(n)\le2^{C(x)}$ for integer $x\ge1$.
Thus the average stays bounded by $K$ for these sets, even as the
records grow without bound.

## How fast can the records grow?

Let $H(x)=\max_{0\le t\le x}R(t)$ and use natural logs in asymptotic
expressions. For the modified prime sequences,

$$
H(x)=\Omega\left(\frac{\log x}{\log\log x}\right).
$$

To see this, let $L_j$ be the maximum count before extension $j$, and
put $k=\lfloor j-2\log_2 j-8\rfloor$ for $j\ge16$. A maximizing target
$t$ before extension $k$ is at most $339\cdot 2^k$. At extension $j$
we have $d\ge 120\cdot 2^j/(16j^2)$. Thus $d-t\ge37$ and
$d-t\le w_j+36$ since $p_j\ge37$ and $c\le73$. The old deck therefore
represents $d-t$. The mirror identity gives $L_{j+1}\ge L_k+1$.
Iterating this inequality from a large index $J$ back to a fixed
one requires at least a constant times $J/\log J$ jumps, because no
jump exceeds $2\log_2 J+10$. Choose $J=\lfloor\log_2(x/339)\rfloor$
so that all those prefix sums are at most $x$.

There is also a **general upper bound** for any increasing sequence
covering a tail with $2^{C(x)}\le Kx$ for all integers $x\ge1$.

$$
H(x)\le \exp\left((\log 2+o(1))\frac{\log x}{\log\log x}\right).
$$

Indeed let $M_i=\max_t R_i(t)$, with $M_0=1$. At any increase the
mirror identity gives $M_i\le 2M_k$ for
$k=\min(i-1,C(d_i))$. Follow these jumps backwards, moving past
unchanged records for free. At a jump, $d_i\ge0$ and
$2^k\le K(N+d_i)=K b_i$ (increase $K$ to at least 1).
Writing $g=i-k$ gives $2^{-g}\le Kb_i/2^i$.
From a starting index $m$ the $h$ jumps have total length at most
$m$. By the arithmetic-geometric mean inequality and the telescoping
series above,

$$
h\,2^{-m/h}\le \sum_{\rm jumps}2^{-g}\le KN
$$

when $h>0$. Hence $h\log_2(h/(KN))\le m$, so
$h\le(1+o(1))m/\log_2 m$. Since $M_m\le2^h$, taking $m=C(x)$ and
$m\le\log_2(Kx)$ gives the stated bound. The two rates leave a gap.

## Finite checks and scope

Run `python3 -B research/seam_counts.py`. After 21 extensions the
prefix maxima and example targets are as follows.

| Side | Choice | Record | Target |
|---|---|---:|---:|
| A | greedy | 9 | 164 |
| A | extra overlap | 18 | 17,177,072 |
| B | greedy | 5 | 257,770 |
| B | extra overlap | 8 | 131,832,680 |

For example, extension 13 on A uses 2,147,881 in the modified sequence.
The old total is 2,148,760. For target 2,148,056 the two smaller
questions are 175 and 704, giving 9 and 8 choices. The record rises
from 9 to 17. [Compare the two rules](https://tertiozhang.github.io/algebra-in-sk/#numbers/seam-counts).

The host prepares the small old counts by descending subset updates.
Both SK reducers compute entire overlap rows for $d<2500$.
The host handles wider rows, compares against full distributions for
the first nine extensions and independently recounts selected targets
by splitting the deck in half. The finite records alone say nothing
about boundedness of the original greedy rule. The general arguments
above are external proofs. No priority claim is made.
