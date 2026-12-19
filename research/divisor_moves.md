# One carry can force an exchange of every divisor

For 20 the subsets of its positive divisors make every integer from
0 to 42. Yet the only representations of 21 are

$$
1+20=2+4+5+10.
$$

A change preserving 21 must switch the membership of all six divisors.
The following family shows why there is no constant limit on how many
cards an exchange rule may need to touch. The very same obstruction
takes just one step in a different description.

## The layers

Take an odd prime $p$ and $n=2^{m-1}p^b$, with $b\ge1$ and
$M=2^m-1\ge p$. Group divisors by their power of $p$. In layer $i$
each choice has sum $x_i p^i$ for a unique $0\le x_i\le M$ and
conversely each $x_i$ specifies a unique subset of that layer. This
follows by successively adjoining $1,2,4,\ldots,2^{m-1}$, doubling the
covered interval with no overlap. Hence choices giving a target $T$
are exactly the bounded records

$$
T=\sum_{i=0}^b x_i p^i.
$$

All sums up to the full total occur. Before layer $i$ the earlier layers
cover from zero through $M(1+\cdots+p^{i-1})\ge p^i-1$, so successive
translations by $p^i$ meet or touch. See also the [gap criterion](divisor_gaps.md).

## A forced exchange of unbounded size

Choose $m$ by $2^{m-1}<p<2^m$. Then $p\le M\le2p-3$. Put
$T=M(p+1)/2$. We have $T<p^2$, so no higher layer is usable.
The second digit $y$ satisfies

$$
\frac{M}{2}-\frac{M}{2p}\le y\le\frac{M}{2}+\frac{M}{2p}.
$$

The center is a half-integer and the radius is at least half but less
than one. Exactly two choices remain. Their records in the first two
layers are

$$
\left(\frac{M-p}{2},\frac{M+1}{2}\right),\qquad
\left(\frac{M+p}{2},\frac{M-1}{2}\right).
$$

In each layer the digits add to $M$, so the selected cards are
complementary. No third representation is available as a stepping
stone. Thus every path of equal-sum subsets between these two choices
must change $2m$ membership decisions in one step. For $b=1$ that is
the entire deck. Primes are unbounded, so even on decks with full
coverage no fixed bound on changed cards works universally.

## An exact shortest path for all capacities at least p

Now allow any integer radix $p\ge2$ and capacity $M\ge p$. A move
changes adjacent entries $(u,v)$ to $(u-p,v+1)$ or the reverse,
keeping both in $[0,M]$. For equal totals $x,y$, define

$$
q_0=0,\qquad q_{i+1}=(x_i-y_i+q_i)/p.
$$

All these are integers. Indeed $p^{i+1}q_{i+1}$ is the difference of the
two partial sums through layer $i$, divisible by $p^{i+1}$ since the
total difference vanishes. In particular $q_{b+1}=0$. The minimum
number of moves is

$$
d(x,y)=\sum_{j=1}^b |q_j|.
$$

Each move changes exactly one partial-sum coordinate by one unit of its
scale. This proves the lower bound. Here is how to attain it.

1. Find the lowest index $i$ at which $x_i\ne y_i$. The difference is
   a nonzero multiple of $p$, and $i<b$.
2. If $x_i>y_i$, the digit can give up $p$. If its upper neighbor
   is full, move up along the full run to the first boundary with
   space above it. The carry stays positive throughout this run since
   $M-y_j+q_j>0$ when $q_j>0$. The run must end because the final
   carry is zero. Transfer $p$ upward at the resulting boundary.
3. If $x_i<y_i$, this digit has space for $p$. Skip a run of empty
   upper neighbors until one can give up a unit. The carry stays
   negative through empty layers. Transfer one unit downward, adding
   $p$ below.

In each case exactly one absolute carry drops by 1 and the others stay
fixed. Repeat until all are zero. The argument proves connectivity as
well as optimality. For divisor decks one adjacent move touches at most
$2m$ cards, matching the forced example above for every $b\ge1$ with
the chosen $m$. This is a sharp worst-case width over targets, allowing
any equal-sum exchange on individual cards.

## Three representations have a unique median

Fix one reference representation $r$ of $T$ and use $q(x,r)$ as
coordinates. These recover the digits by
$x_i=r_i+p q_{i+1}-q_i$. Thus legal coordinates have fixed zero
endpoints and satisfy

$$
q_i-r_i\le p q_{i+1}\le q_i+M-r_i.
$$

Take three legal coordinate lists and form their coordinatewise median.
Both inequalities survive because median is monotone, commutes with
translation and commutes with positive scaling. Hence the result
decodes to a legal representation. The distance formula is the sum of
absolute coordinate differences, so this representation lies on a
shortest path between each pair. It is the only such representation because
each coordinate must lie in all three pairwise intervals. This gives
a median graph without constructing its edges.

For example take the divisors of 500 and total 130. Three choices
give a fourth as their common median.

| Choice | Layers at radix 5 | Coordinates relative to the median |
| --- | --- | --- |
| 5 + 125 | (0, 1, 0, 1) | (0, 0, −1) |
| 10 + 20 + 100 | (0, 6, 4, 0) | (0, 1, 0) |
| 1 + 4 + 25 + 100 | (5, 0, 5, 0) | (1, 0, 0) |
| **5 + 25 + 100** | **(0, 1, 5, 0)** | **(0, 0, 0)** |

Each of the first three is one move from the last and two moves
from each other. The forced zero endpoints are omitted in the table.

## When the radix disappears from the SK term

If $p\le M\le2p-2$, every carry is 0, 1 or $-1$. Inductively the
numerator has absolute value at most $M+1<2p$ and is divisible by $p$.
So just its sign suffices. Each boundary is used at most once along a
shortest path. Distance is at most $b$ and is attained by representing
$p^b$ as either $(0,\ldots,0,1)$ or $(p,p-1,\ldots,p-1,0)$, with
$b-1$ intermediate entries. All $b$ partial-sum coordinates differ by 1.

The [SK definitions](../book/en/primes.md#divisor-moves) use `Hop95`
on the two digits and the remaining program. Encode incoming carries
as $(0,0),(1,0),(0,1)$ respectively. Comparing $x_i+a$ and $y_i+b'$
for that pair $(a,b')$ selects the sign of the next carry. The result
is a fold over three callbacks. Applied to free labels it reports
directions, including a final neutral check. Applied to successor,
identity, successor and zero it returns the exact distance as a Church
numeral. Neither application needs the radix as an argument. The host
checks the promise, supplies the digits and orders the moves. The
direction list is indexed by position. An upper boundary may have to
move before a lower one.

**Failed extension.** With $p=3$, $M=7$, the records $(0,0,1)$ and
$(6,1,0)$ both represent 9. The exact carries are $(-2,-1,0)$. The
sign-only program reports two moves, even ending with a neutral check.
Three moves are necessary. The Python entry point rejects this range
for the short reader. The general distance proof still applies.

## Checks and context

Run `python3 -B research/divisor_moves.py`. Four small decks give 27,536
ordered pairs within equal-total classes. Independent breadth-first
search checks the distances and a constructive path is replayed. The
test checks closure on 152,736 ordered triples of coordinate lists.
Two SK reducers verify both readings on 24,184 eligible pairs. The
264-leaf step was constructed by hand using the project's synthesized
three-way comparison. The graph and exchange proofs are external
mathematical arguments.

For related representations see [hyper-b-ary expansions](https://arxiv.org/abs/1810.11096)
and [Brunetti and D'Aniello on hyperbinary expansion graphs](https://arxiv.org/abs/1610.00903).
Here we fix a finite top layer and allow general bounded digits in
the distance proof. The [earlier equal partition](divisor_halves.md)
used a split of $2^k p$ to construct a larger one. We ask how many
positions must change along equal-sum paths. No priority claim is made.

[Replay both directions](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-moves)
