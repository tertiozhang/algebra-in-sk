# One permutation indexes all the partitions for three primes

[Previous construction](mirror_chains.md) · [Lesson 67](../book/en/primes.md#chain-tickets) · [Interactive example](https://tertiozhang.github.io/algebra-in-sk/#numbers/chain-tickets) · [Reproduction](chain_tickets.py)

Let $N=pq^b s^b$ for three distinct, named primes and $b=2h$ with $h\ge1$.
Write each divisor as $(x,y,z)$ in that prime order, with rank $x+y+z$.
Put $H=2b+1$ and $C(x,y,z)=(1-x,b-y,b-z)$.

Count unordered partitions into chains that step up by one prime at a time,
whose endpoint ranks sum to $H$, and for which reversing a chain and applying
$C$ to each vertex produces a chain in the same partition. The last condition
allows two chains to exchange places. The [classical construction of symmetric
chains](https://pure.tue.nl/ws/files/4373475/597494.pdf) gives context for the
first two conditions.

**Theorem.** Exactly $b!$ partitions meet these requirements. They are in
bijection with permutations of $1,\ldots,b$. There are $\binom{2h}{h}$
possible chains through 1, each in $(h!)^2$ partitions. Identifying partitions
that exchange the names of $q$ and $s$ gives $b!/2$ classes.

## Why the middle is forced

At rank $k\le b$ the two rows, read from left to right, are

$$
U_i^k=(0,i,k-i)\quad(0\le i\le k),\qquad
V_j^k=(1,j,k-1-j)\quad(0\le j<k).
$$

Every chain crosses the middle. Pair the rank-$b$ vertex $u$ with $v$ when
the middle edge is $u\to C(v)$. Complementation gives $v\to C(u)$, so this
pairing is an involution. The chain through 1 ends at $N$, hence maps to
itself. Its middle vertex is fixed. The edge from a fixed vertex to its
complement must increase $x$, the only coordinate with odd maximum.
Thus the only fixed vertex is $U_h^b=(0,h,h)$.

Two V vertices cannot pair since $x$ would decrease. This leaves $b$ vertices
of each row and all pairs must cross rows. Dropping superscripts, the edge
$U_i\to C(V_j)$ exists exactly when $i+j=b-1$ or $b$. From the left, $U_0$
forces $V_{b-1}$, then $U_1$ forces $V_{b-2}$ if $1<h$, and so on.
From the right, $U_b$ forces $V_0$. The two runs end on either side of $U_h$.
The partner indices are $b-1-i$ for $i<h$ and $b-i$ for $i>h$.
The V row therefore reads the U row backwards with the fixed vertex omitted.

## Why every choice below the middle succeeds

Work down from rank $k=b$ to 1. Track pairs by which chains correspond
under reversal and complementation. A pair has equal starting ranks by
symmetry. Exactly two chains start at rank $k$, since ranks $k$ and $k-1$
have $2k+1$ and $2k-1$ vertices and every lower chain reaches the middle.
The fixed chain must reach rank 0. So precisely one pair must stop in the
downward construction.

Assume all paired arms still cross rows, as they do at the middle. Choose
**any** pair to stop. This removes one U and one V. The $k-1$ lower V vertices
can ascend only to V vertices and use all remaining V positions. All $k$
lower U vertices therefore ascend to U positions. In either row, a lower
index $j$ can go only to $j$ or $j+1$, so distinct images must preserve order.
If position $t$ was removed, the unique matching sends $j$ to $j$ for
$j<t$ and to $j+1$ otherwise. All these edges are legal. This preserves the
cross-row property for the next step.

At rank 0 only the fixed arm remains. Complete every arm by adjoining its
partner's reversed complement, using the arm itself for the fixed chain.
This uses exactly the forced middle edges, covers the upper half once and
gives symmetric endpoints. Thus no downward choice leads to a dead end.

## Encoding and recovering a partition

Write 0 at the fixed position in the middle U row. Give each pair the
rank $k$ at which it stops going down. These are precisely the starting
ranks going up. The U row is an arbitrary permutation of $1,\ldots,b$ with
0 inserted after the first $h$ entries. Reverse it and omit 0 for the V row.
At rank $k$ keep just the entries at most $k$, preserving order.

Reading the starting ranks across the middle U row recovers the permutation
from the partition. Conversely the two rows and successive deletions recover
every edge by the preceding proof. This proves the factorial count. The
[previous example](mirror_chains.md) uses $h+1,\ldots,2h,0,1,\ldots,h$.

The index of the surviving 0 is the number of remaining labels to its left.
Going down one rank it moves left exactly when the deleted label lay on its
left. Thus the set of $h$ labels to the left specifies the entire chain
through 1, and the chain recovers this set from its steps. Either side can
be ordered independently. Finally exchanging $q$ and $s$ reverses the U row.
Distinct positive labels rule out a fixed permutation for $h\ge1$.

For $450=2\cdot3^2\cdot5^2$, the middle U row is $25,15,9$. The labels
$2,0,1$ put 9 in the chain starting at 3. The labels $1,0,2$ start a chain
at 9 itself. At $h=2$ there are six possible long chains, each admitting
four completions.

## What SK computes and what was checked

The host inserts 0 and encodes the row as a Church list. [Lesson 67](../book/en/primes.md#chain-tickets)
gives the definitions in bracket notation. `LABEL` (called `ChainId` there)
takes this list, $h$, a selector (`K` for $x=0$, `K I` for $x=1$) and Church
numerals $y,z$. `VROW` reverses the list while skipping zero. `LOOK` retains
labels at most the queried rank and reads the entry at zero-based index $y$
using a Scott numeral. Above the middle `FOLD` switches rows and uses rank
$H-(x+y+z)$ and index $b-y$. The output is the starting rank $r$. For $r>0$
the original $x$ distinguishes the two chains because the two lower arms
have opposite first coordinates and complementation switches them. For $r=0$
ignore $x$. Grouping and sorting are host operations. Inputs are assumed valid.

Run `python3 -B research/chain_tickets.py` from the repository root.

| $h$ | Partitions constructed and audited | Independent full path covers | Orders replayed in SK | Divisor queries |
|---:|---:|---:|---:|---:|
| 1 | 2 | 2 | 2 | 36 |
| 2 | 24 | 24 | 24 | 1,200 |
| 3 | 720 | not run | 24 | 2,352 |

The independent check generates full symmetric paths, groups them into
complement orbits and solves exact cover without assuming the middle pairing.
It compares sets of partitions, not just their counts. At $h=3$ the SK sample
uses all orders beginning with 1, 2. The earlier construction is compared for
$1\le h\le20$. These finite tests check the implementation. The general
bijection is a mathematical proof outside SK. No priority claim is made.
The two-row argument leaves the higher-dimensional cases open.
