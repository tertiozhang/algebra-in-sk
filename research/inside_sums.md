# When must a longest run use an exterior mark?

Select $k$ distinct numbers and a progression $A+iD$, $0\le i<m$, $D>0$.
Each target must have exactly one unordered representation as the sum of
two selected numbers, with repetition allowed. Start and step are free.
Write $M(k)$ for the longest run. Write $B(k)$ for the longest run with
the extra requirement

$$
A\le 2x\le A+(m-1)D \quad\text{for every selected }x.
$$

A doubled mark may fall **between** two targets. We also allow a selected
number to go unused. Both maxima exist since there are at most
$k(k+1)/2$ pairs. One mark gives a singleton run. For $k>1$, choose
any $k$ distinct marks and use twice the minimum and twice the maximum
as a two-term run. The [transfer argument](unique_sums.md#transfer-of-a-finite-pattern)
uses [Green and Tao's theorem](https://arxiv.org/abs/math/0404188) to
realize any finite pattern in the primes. For
the extra requirement preserve the signs, including zeros, of the
differences of each doubled mark from the two endpoints. The proof
below bounds real sets from above and supplies prime sets from below.

**Result.** For real numbers, integers or odd primes,

$$
B(k)=M(k)\quad\Longleftrightarrow\quad k\in\{1,2,4,6,8\}.
$$

For every $k\ge10$, the loss $M(k)-B(k)$ is at least $\lceil k/2\rceil$.
This is a lower bound on the loss. We do not determine both maxima in general.

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $B(k)$ | 1 | 3 | 4 | 7 | 7 | 12 | 12 | 20 | 20 |
| $M(k)$ | 1 | 3 | 5 | 7 | 9 | 12 | 15 | 20 | $\ge23$ |

The unrestricted row uses [the earlier bounds and construction](unique_sums.md).
For nine marks take $s=2,t=5$ in that construction.

## 1. All marks on the grid

Use coordinates $z=(2x-A)/D$. In the bounded problem every mark is
in $[0,m-1]$ and a hit at $i$ is a pair with mean $i$. Both endpoints
must be present because the only way to attain an extreme is to double
that endpoint. For now suppose all positions are integers. Each mark
then occupies its own index by self-pairing. Every integer mean must
be unique, even far ahead of the current gap.

Start at $\{0\}$. Find the first nonnegative integer $i$ without a pair.
If it exceeds the largest mark, record a complete arrangement **and
continue**. In every longer completion there is a pair $x\le y$ for $i$.
Any new integer $x<i$ would give a second pair at $x$ by self-pairing.
Hence $x$ is already present or $x=i$. In both cases the sole new mark
is $y=2i-x$. Reject precisely when one of its integer means, including
its loop, was occupied. The new means themselves are distinct since
the partners are distinct.

This is a finite certificate by exhaustive traversal. There is no
input bound on the length, mark size or depth. [The program](inside_sums.py)
finishes with the following counts of valid partial sets by size
$1,\ldots,12$. The last set has no surviving child.

```text
1 2 4 7 13 17 18 15 15 9 1 1
```

A short standalone check tries even those pairs whose smaller end
would already cause a collision. The next recursive call rejects them.

```python
from collections import Counter
from itertools import combinations_with_replacement

def tree(X):
    H=[(x+y)//2 for x,y in combinations_with_replacement(X,2) if (x+y)%2==0]
    if len(H)!=len(set(H)):
        return
    i=min(set(range(max(X)+2))-set(H))
    yield len(X),i>max(X)
    for x in range(i+1):
        yield from tree(X|{x,2*i-x})

rows=list(tree({0}))
print(len(rows),sum(ok for n,ok in rows),sorted(Counter(n for n,_ in rows).items()))
```

The 103 sets include 15 complete arrangements. The rows below count
reflections separately if the coordinate sets differ.

| Number of marks | Length (number of arrangements) |
|---|---|
|1|1 (1)|
|2|2 (1), 3 (1)|
|3|4 (2)|
|4|6 (2), 7 (2)|
|6|12 (3)|
|8|20 (3)|

For example, $\{0,2\}$ covers indices 0 through 2. The gap at 3
allows only 3, 4 or 6 as the next mark. Adding 4 gives two pairs for
index 2. Adding 6 leaves a gap at 5, filled by 5 itself. This recovers
$\{0,2,5,6\}$ and all seven indices from 0 to 6.

## 2. Marks between grid points

Let $a\ge b$ count the two parity classes of integer marks, with
$c=a+b$. Let $r=k-c$ count noninteger marks. For $k>1$ the endpoints
give $c\ge2$. One noninteger mark alone cannot take part in any hit.
If $r=1$, deleting it therefore gives a complete arrangement from
section 1. In particular $k\le9$ when $r\le1$.

For $r\ge2$, an integer and a noninteger never have integer mean.
Two nonintegers can pair only when their residues modulo 2 are
opposites. The classes with residues in $(0,1)$ and $(1,2)$ thus form
the two sides of a bipartite graph. They contribute at most
$\lfloor r^2/4\rfloor$ pairs. With $T(n)=n(n+1)/2$ this gives

$$
a(a-1)+1 \ \le\ m\ \le\ T(a)+T(b)+\lfloor r^2/4\rfloor. \tag{1}
$$

For the left inequality, all positive differences within the larger
parity class must be distinct. Equal differences $u-v=w-z$ from
distinct ordered pairs would give distinct unordered pairs with the
same integer mean via $u+z=w+v$. All those means lie inside the run.
The $\binom a2$ differences are positive even integers at most $m-1$.

For $k=4,\ldots,9$ the largest right sides compatible with the left
side in (1) are respectively $4,7,8,10,14,17$. These tiny checks use
$r=2,\ldots,k-2$ and $\lceil(k-r)/2\rceil\le a\le k-r$.
Combining with section 1 and the case $r=1$ gives the bounded upper
row. The following prime witnesses supplement the earlier examples
for $k=1,2,4,6,8$.

| $k$ | $A$ | $D$ | Chosen primes |
|---:|---:|---:|---|
|3|14|4|7, 11, 13|
|5|14|24|7, 31, 61, 73, 79|
|7|62|40|31, 41, 71, 131, 151, 211, 251|
|9|178|60|89, 97, 149, 239, 269, 479, 509, 599, 659|

The five-mark row shows why the distinction matters. Its positions
are $0,2,4.5,5.5,6$. The integer marks miss index 5. The two
half-integers supply exactly that index. In the last two rows one
mark goes unused.

## 3. A loss growing at least linearly

Suppose $k\ge10$. Then $r\ge2$ by section 1. Write $d=a-b$. Comparing
the two ends of (1) and discarding the floor gives

$$
2(c-1)(d-2)\le r^2,\qquad
4m\le c^2+d^2+2c+r^2.
$$

We claim $d^2\le 4+2(c-1)(r-2)$.

- If $c\le r$ and $c\ge4$, use $d\le c$ and
  $4+2(c-1)(c-2)-c^2=(c-2)(c-4)\ge0$.
  For $c=2,3$ the bound follows directly from $r\ge10-c$.
- If $c>r$, then $d\le 2+r/2$. For $r\ge4$ this gives $d\le r$.
  For $r=3$ integrality gives $d\le3$. In either case use
  $4+2(c-1)(r-2)\ge4+2r(r-2)\ge r^2$.
  For $r=2$, $c\ge8$ gives $d\le2+2/(c-1)<3$.

Substituting into the bound on $4m$ gives $4B(k)\le k^2-2k+8$.
The [two-block construction](unique_sums.md#a-construction-for-every-large-size)
gives $4M(k)\ge k^2+8$. Subtract and round up the integer loss.
This also completes the classification.

## Replay and scope

Run `python3 -B research/inside_sums.py`. The host chooses the question,
builds pair lists, proposes new coordinates and drives the branching.
The [SK fold from Lesson 61](../book/en/primes.md#unique-sums) determines
the first gap and tests collisions **during** the search. Both reducers
must agree. A local cache reuses answers for the same set and index.
There are 639 proposed extensions and 1,206 uncached SK calls.
The independent host audit tries every pair at each gap, even two
new endpoints, and recomputes all means. It compares the exact sets of
partial and complete states. [Lesson 62](../book/en/primes.md#inside-sums)
replays the first nontrivial choice.

The finite classification relies on this traversal. The inequalities
and transfer are mathematical arguments outside SK. The script checks
small prime witnesses and the sizes of the unrestricted construction
through 200. For $r\ge 2$ through $k=200$ it also checks that (1) allows
$m>k^2/4$ only at $(a,b,r)=(3,0,2)$. To cross-check the stronger
inequality from section 3, run the following in the `research` directory.
The largest feasible $d$ under the two upper bounds and the parity of $c$
maximizes the capacity at fixed $c,r$.

```python
from inside_sums import tri
for k in range(10,1001):
    for r in range(2,k-1):
        c=k-r
        d=min(c,2+r*r//(2*(c-1)))
        d-=(c-d)%2
        assert d*d<=4+2*(c-1)*(r-2)
        cap=tri((c+d)//2)+tri((c-d)//2)+r*r//4
        assert 4*cap<=k*k-2*k+8
        s=(k+2)//4
        assert 2*s*(k-2*s)+3-cap>=(k+1)//2
print("verified k=10..1000")
```

No claim of priority is made.
