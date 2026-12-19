# How long can a run of unique sums be?

Choose $k$ distinct numbers. For each target $A+iD$ with $0\le i<m$ and
$D>0$, require exactly one unordered pair from the chosen set with that
sum. A pair may use the same number twice. Sums outside the run are free.
Both the starting point and the step may vary.

The maximum $m$ is the same for real numbers, integers and odd primes.
Here are sharp values through $k=8$. The witnesses give the lower bounds.
A finite exclusion over real coordinates gives the upper bounds.

| $k$ | $m$ | $A$ | $D$ | Chosen primes |
|---:|---:|---:|---:|---|
|1|1|6|2|3|
|2|3|6|2|3, 5|
|3|5|10|2|5, 7, 11|
|4|7|14|4|7, 11, 17, 19|
|5|9|62|4|23, 31, 41, 43, 47|
|6|12|38|4|19, 23, 29, 31, 37, 41|
|7|15|190|6|59, 71, 83, 131, 137, 167, 173|
|8|20|178|60|89, 149, 239, 269, 479, 509, 599, 659|

For the last row write each prime as $89+30z$. Its coordinates split
into two groups, even $\{0,2,6,14\}$ and odd $\{5,13,17,19\}$.
A target is reached exactly when the mean of the two coordinates is
its integer index. Mixed pairs miss. The ten means in the even group
are $0,1,2,3,4,6,7,8,10,14$. The odd group supplies exactly the missing
$5,9,11,12,13,15,16,17,18,19$.

Uniqueness depends on the chosen set. Adding 179 changes the answer
at 418 from the single pair $149+269$ to two pairs including $179+239$.
[Try the extra prime](https://tertiozhang.github.io/algebra-in-sk/#numbers/unique-sums).

## Transfer of a finite pattern

Fix the entire incidence pattern specifying which pairs hit which
targets, including every miss. For real witnesses, the prescribed hits
are homogeneous linear equations over the rationals in the marks,
$A$ and $D$. Their common kernel has a rational basis. In that basis,
approximate the coefficients by rationals closely enough to preserve
the signs of all nonzero differences between pair sums and targets,
the order of the marks and $D>0$. There are only finitely many signs
to preserve. Clear denominators by a positive factor, then subtract the
least mark from every mark and twice that amount from the start.

The resulting marks $h$ lie in some integer interval $[0,L]$. By
[Green and Tao, *The primes contain arbitrarily long arithmetic progressions*](https://arxiv.org/abs/math/0404188),
choose odd primes $P+Qj$ for all $0\le j\le L$, with $Q>0$.
One can discard the first term of a longer progression to avoid 2.
Replace each $h$ by $P+Qh$ and each integer target $u$ by $2P+Qu$.
Every sum difference scales by $Q$, preserving hits and misses in both
directions. Conversely prime witnesses are real witnesses. This proves
the transfer for any finite pattern, even with multiple hits. It does
not fix the final step or bound the prime sizes. The displayed examples
are checked directly and only need primes at the selected marks.

## Excluding longer runs

Normalize a mark $x$ to $z=(2x-A)/D$. In the graph on the marks draw
one edge for each hit $z+w=2i$, including loops. A solution has one
edge per target and no second edge at the same target.

1. Traversing an edge replaces $z$ by $2i-z$. An odd cycle forces
   $z=2b-z$ for an integer $b$, so the entire connected component
   has integer coordinates of the same parity.
2. Every component without a loop is bipartite. Otherwise it has an
   odd cycle, so its coordinates are integers. None could lie in
   $[0,m-1]$, since such a vertex has a loop. Every edge would then
   cross from below 0 to above $m-1$, a bipartition. Thus $t$ vertices
   in all loopless components together give at most $\lfloor t^2/4\rfloor$
   edges by multiplying the two part sizes.
3. Call the integer coordinates in $[0,m-1]$ centers. Centers of equal
   parity necessarily share an edge, since their mean is a target index.
   Hence there are at most two components containing loops, one per parity.

The function `masks` enumerates possible components containing loops for
a given parity. The empty choice covers absence of that component.
Choose the entire center set first. All $T(c)=c(c+1)/2$ pairs of its
$c$ centers must have distinct means. Starting there, grow by one edge
to a new vertex. From an existing $x$ and an unused target $i$ the only
choice is $y=2i-x$. Skip centers and existing marks. Include **every**
edge from $y$ to the current set whose mean is in the window. Reject
overlap with occupied targets. New means are distinct from one another
because the existing coordinates are distinct. Connectivity guarantees
an order of additions for every actual component. Thus no arbitrary
cutoff on the size of real numbers is needed.

For clarity, the pruning bounds in [the program](unique_sums.py) are as follows.

- With $n$ vertices and $H$ hits, a finished component is worth recording
  only if $H+T(k-n)\ge m$. This condition alone never prevents further growth.
- Suppose the current component has $c$ centers, $l$ vertices on the
  left and $r$ on the right. Adding $a$ left and $b$ right vertices can
  give at most $(a+b)c+ar+bl+ab$ extra edges. Two marks on the same
  exterior side cannot contribute. Other components give at most
  $T(k-n-a-b)$ edges. The function `tail` maximizes their combined
  allowance over $a,b\ge0$ with $a+b\le k-n$.
- For a proposed next vertex, subtract $H$ and the allowance **after**
  that addition from $m$. The vertex must supply at least this many fresh
  edges immediately. The respective degree limits are $c+r$ and $c+l$.
  During growth the deduplication key retains all coordinates. Only
  finished candidates are compressed to their size and target set.

Combine disjoint target sets of the two parities, allowing all remaining
vertices the loopless bound from step 2. `possible` returning true is
only a necessary test. Returning false excludes a solution. A longer
run would have the forbidden prefix, so one exclusion per row suffices.

For instance, at $k=8,m=21$ the counts of retained distinct target sets
by size $0,\ldots,8$ are `1 11 145 140 0 0 0 0 0` and
`1 10 138 100 0 0 0 0 0`. This leaves only $i,j\le3$ for the two
component sizes. Even $T(i)+T(j)+\lfloor(8-i-j)^2/4\rfloor$ is then
at most 16, ruling out 21. These counts are specific to the required
length 21. Shorter runs have different centers and pruning thresholds.

## A construction for every large size

For integers $s,t\ge2$ put $h=2t(s-1)$. Use the following two sets of
marks, $2s+t$ in total.

$$
U=\{2ti,2ti+1:0\le i<s\},\qquad
V=\{2h+3+2j:0\le j<t\}.
$$

The last two marks of $U$ cover $2h,2h+1,2h+2$ uniquely. All other
sums within $U$ are at most $2h-2t+2$. For each $i$, the corresponding
two marks paired with $V$ fill a block of $2t$ consecutive sums starting
at $2h+3+2ti$, once each. These blocks abut. The least sum within $V$
is $4h+6$, exceeding the final target $2h+2+2st$ by $2t(s-2)+4$.
This proves a run of $2st+3$ unique sums. Transfer it to primes.

For $k\ge6$, choose $s$ nearest to $k/4$ (round ties up), and
$t=k-2s$. Both are at least 2. The length is
$(k^2-(k-4s)^2)/4+3\ge k^2/4+2$. Sharpness for general $k$ is open
in this experiment.

## Replay and scope

Run `python3 -B research/unique_sums.py` from the repository root.
The host supplies the witness sets and builds the list of unordered
pairs. It translates the coordinates by $-\min z$ and gives the SK
term the nonnegative target $2(i-\min z)$. [Lesson 61](../book/en/primes.md#unique-sums)
defines the three outcomes. The SK fold adds and compares each pair,
retains the first match, and switches to “many” on a second match.
Two reducers replay the computation and the host maps the reported
coordinates back to primes for comparison with direct enumeration.

The tests cover the 72 witnessed targets, 704 small inputs including
ambiguous and absent cases, the eight upper exclusions, and 361 finite
examples of the general construction. The graph argument, finite
exclusion program, transfer and construction proofs are external to SK.
The problem and methods were chosen by hand. No priority claim is made.
