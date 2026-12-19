# What do two memory counts tell us about a prime?

[Experiment](digit_neighbors.py) · [Try the two digits](https://tertiozhang.github.io/algebra-in-sk/#numbers/digit-neighbors) · [First lesson](../book/en/primes.md#digit-neighbors)

Fix a positive integer $r$, put $M=4r$, and let $p$ be a prime at least
$M-1$. Which nonnegative integers $n$ satisfy

$$
p\nmid Q_r(n),\qquad Q_r(n)=\binom{4rn}{2rn}\binom{2n}{n}\ ?
$$

Take arbitrary finite base-$p$ strings, including leading zeros and the
empty string for zero. Let $L$ be the fewest states of a complete
deterministic recognizer reading **low digit first**, and $H$ the
corresponding number reading **high digit first**. Include the rejecting
sink. Write $a$ for the smallest positive integer satisfying
$pa\equiv 1$ or $-1\pmod M$. Then

$$
\boxed{4L-2H-3=a.}
$$

In particular, two memory measurements recover the residue of $p$ up
to sign modulo $M$. A second interpretation is that $(a-1)/2$ counts the
places where the number of possible next digits changes between adjacent
live carry values. Every live history has equally many extensions by
one more high digit **exactly when** $p\equiv\pm1\pmod M$.

| Prime for $r=3$ | $L$ | $H$ | $a$ | Number of next digits by carry |
|---:|---:|---:|---:|---|
| 11 | 2 | 2 | 1 | 3, 3, 3 |
| 13 | 4 | 6 | 1 | 4, 4, 4 |
| 17 | 4 | 4 | 5 | 6, 5, 4 |
| 19 | 4 | 4 | 5 | 4, 5, 6 |
| 23 | 2 | 2 | 1 | 6, 6, 6 |

For 13, both digits 1 and 3 pass alone. The two-digit string with
high digit 1 and low digit 3 represents 16 and fails. Swap them and
40 passes. We will construct SK terms in which applying one digit
directly to the other computes the relevant test.

## One digit can forget the entire past

The known starting point is [Kummer's rule for carries](https://www.cecm.sfu.ca/organics/papers/granville/paper/binomial/html/node2.html)
([original paper](https://doi.org/10.1515/crll.1852.44.93)).
Doubling $n$ and doubling $2rn$ must both be free of carries in base $p$.
Equivalently, at each power $p^h$ put $x=\{n/p^h\}$. Counting the
multiples of every prime power in the factorials gives the contribution

$$
\lfloor Mx\rfloor-2\lfloor 2rx\rfloor+\lfloor2x\rfloor.
$$

The first two terms give the parity of $\lfloor Mx\rfloor$. Thus the
sum is zero exactly on the $r$ intervals
$[2j/M,(2j+1)/M)$, $0\le j<r$. Each contribution is nonnegative.
For a prefix read from the units place, $x$ is the value of that
prefix divided by $p^h$. If it is live at the end, all further leading
zeros are safe because $x<1/2$ and $p\ge M-1$.

Use $j$ for a live state and begin at 0. Adding the next digit $d$
changes $x$ to $(d+x)/p$. Its new cell index is

$$
k=\left\lfloor\frac{Md+2j}{p}\right\rfloor.
$$

Indeed $Mx-2j\in[0,1)$ cannot push the integer numerator past another
multiple of $p$. Accept this step if $k$ is even and $k<2r$, then
move to $k/2$. On a failure enter the sink forever.

For fixed $d$, the numerator ranges over a span of $2r-2<p$.
There can be at most two consecutive cell indices, hence at most
one successful destination. **A digit either fails or determines the
new state all by itself.** This is why adjacent tests suffice. Every
live state $i$ is reachable with one digit, for instance
$\lceil 2ip/M\rceil$. When $p=M-1$ this is exactly $2i$ and the new
cell is $2i$. When $p>M$ the rounding error in the cell index is
less than one. The digit $p-1$ reaches the sink.

## Exact counts, including the reading direction

Arrange the live states from 0 to $r-1$. Each digit admits a set of
old states. It can be empty, full, a proper prefix or a proper suffix.
A boundary crossing from cell $k-1$ to cell $k$ affects the answer
only for $1\le k\le 2r-1$. Write

$$
kp=Md+t,\qquad 0<t<M.
$$

This digit $d$ crosses the boundary exactly when $1\le t\le2r-2$.
Then the cut is immediately before state $\lceil t/2\rceil$. An odd
$k$ allows the prefix, an even $k$ the suffix. As $p$ is odd, $k$
and $t$ have the same parity. Distinct $k$ give distinct $t$.

Let $C$ be the number of different cut positions, ignoring direction,
and $T$ the number counting both orientations when both occur.

* Low first. Two live states with a cut between them are distinguished
  by the corresponding digit. Without a cut between them they agree
  on every next digit, and success sends them to the very same state.
  Thus $L=C+2$, counting the initial live block and the sink.
* High first. Keep the set of live states from which the already read
  high part would pass. Initially it is full. Prepending a lower digit
  takes a preimage. This is empty if the digit has no destination or
  that destination is outside the set. Otherwise it is the digit's
  entire allowed set. All these sets are reached in at most one step,
  and we accept if the final set contains state 0. Any two distinct
  sets disagree on some $j$. Append a single low digit reaching $j$
  from 0 to distinguish them. Hence $H=T+2$.

These arguments prove minimality directly. They also give the complete
answer for every residue by computing $kp\bmod M$ for $1\le k<2r$.

## The inverse hidden in the two counts

Put $B=2r$. For $1\le t<B$ mark $t$ if it occurs as $kp\bmod M$
with $1\le k<B$. Each of the pairs $(1,2),(3,4),\ldots,(B-3,B-2)$
corresponds to one possible cut position. A pair with one mark gives
a cut of one orientation. Two marks give both. Thus $2C-T$ counts
singly marked pairs. Across the corresponding cut, one next digit
appears or disappears. Two opposite changes cancel when both marks
are present.

The mark at $t$ tests whether the least nonnegative residue of
$p^{-1}t$ modulo $2B$ is below $B$. Replace $p^{-1}$ by $a$.
This either preserves every mark or complements them all, since none of
these residues is 0 or $B$. Hence the changes are exactly the changes
of parity of $\lfloor at/B\rfloor$. As $t$ runs from 1 to $B-1$,
this floor starts at 0 and ends at $a-1$, increasing by zero or one.
There are $a-1$ changes. A change between $t$ and $t+1$ is paired
with the change between $B-1-t$ and $B-t$, since
$\lfloor a(B-t)/B\rfloor=a-1-\lfloor at/B\rfloor$.
The two starting positions have opposite parity. Precisely half the
changes occur inside the displayed odd-even pairs. Therefore

$$
2C-T=(a-1)/2,\qquad 4L-2H-3=a.
$$

This also proves the equal-extension criterion. For $p\equiv-1$
no pair is marked and $(L,H)=(2,2)$. For $p\equiv1$ every pair is
doubly marked and $(L,H)=(r+1,2r)$. For the other residues at least
one pair is singly marked.

## One label per digit, with an inverse

For $p=Mq\pm1$ there is a fixed relabeling that forgets enough to make
every label string admissible. On every passing word it is reversible,
even though different digits can have the same label.

For a step from $j$ to $i$, solve
$2ip\le Md+2j<(2i+1)p$. With $[P]$ equal to 1 when $P$ is true and
0 otherwise, the allowed integer ranges are

| Prime | Smallest $d$ | Largest $d$ |
|---|---:|---:|
| $Mq-1$ | $2iq$ | $(2i+1)q-1$ |
| $Mq+1$ | $2iq+[i>j]$ | $(2i+1)q-[i<j]$ |

For the minus case, $2i+2j$ and $2i+1+2j$ are smaller than $M$.
For the plus case, compare $2i$ and $2i+1$ separately with $2j$.
These inequalities give the rounded endpoints shown.

In either case $i=\lfloor d/(2q)\rfloor$. Use the label
$b=d-q\lfloor d/(2q)\rfloor$. For the minus sign the label ranges
are consecutive blocks of size $q$. For the plus sign adjacent blocks
share a possible endpoint $kq$ before the restrictions. That endpoint
belongs to block $k$ if $k\le j$ and to block $k-1$ otherwise.
Thus every label occurs once at each live state.

To decode, start with $j=0$ and read labels from the units place. Set
$i=\lfloor b/q\rfloor$. Only in the plus case, subtract one from $i$
if $q$ divides $b$ and $i>j$. Output $d=b+qi$, then set $j=i$.
The two counts for $0\le n<p^h$ are consequently

$$
\#\{n:p\nmid Q_r(n)\}=
\begin{cases}
(rq)^h & p=Mq-1,\\
(rq+1)^h & p=Mq+1.
\end{cases}
$$

Neither count tells
us directly how many states are necessary. For example, with $r=3$
and $p=13$, halving each digit and rounding up gives an arbitrary
string on four labels. Recovering the original digits uses the
neighbor information. The three choices of row are

| Previous state | Label 0 | Label 1 | Label 2 | Label 3 |
|---|---:|---:|---:|---:|
| 0 | 0 | 1 | 3 | 5 |
| 1 | 0 | 2 | 3 | 5 |
| 2 | 0 | 2 | 4 | 5 |

## A digit as its neighbor's operator

For 13 use $D_0,\ldots,D_5$ and one common $D_6$ for digits 6 to 12.
The right digit has four possible roles, corresponding to states
0, 1, 2 and failure. The left digit has six different questions.
The columns below are the right digit's roles. An x selects the
first answer and a y selects the second.

| Left | 0 or 1 | 2 or 3 | 4 or 5 | 6 to 12 | Argument list |
|---|---|---|---|---|---|
| 0 or 5 | x | x | x | y | `K K K K` |
| 1 | x | y | y | y | `S K (S K) K` |
| 2 | y | x | x | y | `(K S) K K K` |
| 3 | x | x | y | y | `K (K S) K K` |
| 4 | y | y | x | y | `K S (S K) K` |
| 6 to 12 | y | y | y | y | `K K (S K) K` |

The search picked the four tags in column order

```text
K       K (K K)       S K       K (K (K S))
```

Given the argument list $A_i$ above and the tag $V_i$ for the digit's
role, use the following manually chosen construction. `v A_i` means
applying the list one argument at a time. The brackets are SK abstraction.

```text
U_i  = [g v t] v A_i
D_i  = [f] f U_i V_i
Link = [d f e] d e (f d) (S K)
Done = K K

D_i D_j →* D_j U_i V_i →* U_i U_j V_j V_i →* V_j A_i
```

Thus $D_i$ tests $D_j$ by ordinary application. The tag comes from the
right and the question comes from the left. In `Link d f e` the test
`d e` either continues with `f d` or returns the rejecting selector
`S K`. With no digits left `Done e` returns `K`. Substituting arbitrary
continuations for the free atoms x and y in the checked reductions
proves correctness for all finite strings by induction. Start at $D_0$.
In base 11 reuse just $D_0$ for 0, 2, 4 and $D_6$ for all other digits.

## How the search and checks were separated

The arithmetic, the separation into two roles and the packing equation were
chosen by hand. An initial attempt to find six unstructured, directly
applicable terms among closed normal forms through nine leaves gave no
verified solution under a 64-step head budget. This observation is
inconclusive. The reproducible search instead solves for the tags and
the argument lists together.

Each of 58 closed normal forms up to four leaves can fill a tag slot.
Each test can have any list of closed normal forms totaling at most
five leaves, including the empty list. There are 1,015 lists. Assign
one tag at a time and intersect each question's options with the
matching outputs. Share cached reductions across the six questions.
An empty list of verified options leaves no verified completion on this
branch. Unresolved probes remain unknown. The search stops at the first
fully verified assignment, with 13,552 distinct probes and 40 unknown at
32 contractions. No shortest-term claim is made.

Run `python3 -B research/digit_neighbors.py`. The following are finite checks.

* For $1\le r\le20$ and $M-1\le p<200$ prime, 678 cases compare both
  formulas with reachable-state minimization of a separate base-$p$
  multiplication and doubling implementation. All 158 cases of the
  two special residues also check the label map and its inverse at
  every state. The implemented arithmetic is external to SK.
* The seven closed digit terms have 27, 28, 30, 30, 29, 28 and 31 leaves.
  Two reducers verify all 49 open selector equations. The 34-leaf
  `Link` combines the tests. Word assembly and base conversion are done
  by the host. For lengths zero through three, all 1,464 base-11 and
  2,380 base-13 words agree with prime-power counts. The largest costs
  are 160 and 169 contractions under a 5,000-step limit. Lengths through
  two are also compared with actual binomial products.
* `node research/check_symbols.js` computes all 290 two-digit cases with
  the browser reducer and checks them by independent integer products.

[Rowland and Yassawi](https://www.numdam.org/article/JTNB_2015__27_1_245_0.pdf)
give broader background on automatic congruences. Here the output is
one divisibility bit. The state counts refer to deterministic readers
over the specified digit alphabet, without a bound on string length.
They do not measure SK expression size. No historical priority is claimed.
