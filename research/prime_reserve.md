# Different prime divisors with one spare and at most two changes

**Bounded result.** Take a nonempty interval of at most 32 consecutive
positive integers ending at or below $10^{12}$. Require every integer to
have at least two **distinct** prime divisors. We can preselect two
prime divisors per number and give each number one of its two choices,
all different. Then an arbitrary single prime may become unavailable.
At most two numbers need to switch to their other choice. This is sharp.

The quantifiers matter. The pairs and initial assignment are fixed before
the prime is named. The guarantee covers one deletion from the initial
state. No conclusion about repeated deletions or unrestricted intervals
follows. The upper bound is a computer-assisted finite proof. The reduction
and lower bound below are mathematical arguments.

## Why one change cannot always suffice

Consider 320 through 325. In particular, four of these numbers force
the following path. Each edge is labelled with the number it serves.

```text
107 --321-- 3 --324-- 2 --320-- 5 --325-- 13
```

These four numbers have **only** the displayed choices. In any allocation
they occupy four of the five vertices, leaving one unused by these
four edges. On a path with one vertex left out the assignments are
forced. The edges on either side must use vertices pointing away
from the omitted vertex. If an endpoint prime is forbidden, that
endpoint must now be left out. Moving the omission changes exactly the
edges between the old and new omissions. One of the two endpoints is
at least two edges from the original omission.

Even allowing the other two rows to move cannot remove that cost.
The remaining numbers 322 and 323 have choices including 7 and 17,
respectively. The whole interval satisfies the premise. If we omit 2
on this path and lose 13, reassign 320 from 5 to 2 and 325 from 13 to 5.

## Why a shallow tree is a certificate

Use prime labels as vertices. Choose an edge joining two divisors
for each number. We require a forest, ruling out cycles and parallel
edges. Root each tree at a center and give every edge the endpoint
farther from that root. Each nonroot vertex is used exactly once.
If a prime in the tree becomes unavailable, make it the new root.
Only the edges on the old-root to new-root path change. They can
be switched in order starting at the old root, using a free label
at every step. An absent or already unused prime costs zero changes.

A tree of diameter at most four has a center within two edges of every
vertex. One can take a midpoint of a longest path, or check all vertices
as the program does. Every subforest retains the diameter bound and
can have its centers chosen afresh before the deletion.

## Reducing a trillion possible positions

The key observation is that a prime at least 32 can divide at most one
number in an interval of length at most 32. Otherwise it would divide
a positive difference of at most 31. Call a number *smooth* here when
all its prime divisors are below 32.

First handle the smooth numbers alone. For intervals starting above
4000, we certify that the eligible smooth rows can be represented by a
forest of **stars** (diameter at most two). A singleton row can always
pick two primes. Then insert each remaining row using a private large
prime and any other prime divisor. Its private prime is new. If the other
prime is small, the row adds one leaf to a star, or to a small vertex
outside the forest. If both are large, the row makes an isolated
edge. Thus no cycle arises and the diameter is at most four. This
also handles the case in which the unavailable prime is itself private.

Consecutive positions matter. For example 6 and 12 both offer only
2 and 3. Treated as an arbitrary pair they would defeat the guarantee.
They cannot occur together in an eligible interval since it would
contain 7.

### Finite coverage and search

Run `python3 -B research/prime_reserve.py`. The following counts are
recomputed, with no external data files.

1. If the interval starts at or below 4000, its last entry is at
   most 4031. In 2 through 4031 there are 587 maximal eligible runs
   (3,434 eligible entries, longest run 29). Each full run admits a
   forest of diameter at most four. Restrict to the desired interval.
2. Generate the products through $10^{12}$ of powers of the eleven
   primes below 32, using at least two distinct primes. Recursion picks
   each successive prime in increasing order and its entire positive
   exponent. Unique prime expansion gives precisely 2,309,553 distinct
   numbers. Keep entries above 4000 for this branch.
3. In this sorted list take each maximal block with last minus first
   at most 31 and at least two entries. There are 9,523 such windows.
   Any two or more smooth entries of a qualifying interval lie in one
   of them. A separate binary search checks for each possible left
   endpoint that some generated window covers through its farthest
   eligible neighbor.
4. Seek a star forest on each window. If unsuccessful, split only at
   an integer **strictly inside** that is certified to be a prime power,
   including a prime itself. No eligible interval can cross it. Recurse
   on both sides. The run used 16 cuts at 14 distinct barriers, the
   largest 9721. There were 9,530 successful nonsingleton star forests.
   A failure without a certified barrier would stop verification.

The search visits the rows with fewest choices first. Reject a pair
whose endpoints are already connected, or a partial forest with a
path longer than the bound. Neither defect can be repaired by adding
edges. Only positive witnesses or independent prime-power barriers are
used in the proof. For each forest an independent leaf-stripping pass
checks acyclicity, each pair is checked for prime divisibility, and
each possible unavailable vertex is tested against its center.
Trying to construct full forests for much longer runs directly was slow.
Allowing an extra layer of leaves around arbitrary diameter-four cores
would also give a weaker bound. Separating the star condition from
the private leaves avoids both problems.

## The SK operation

The host selects pairs and roots and marks the unavailable vertex.
The SK term acts on an ordered tree with a list of children at each
vertex. A label is an operator prepending itself to an output word.
Every list returns a flag and a word builder to a continuation.

* The empty list returns false and the identity builder.
* For a child $x$ with parent $p$, combine its mark with the flag
  returned by its own children. If true, emit $p$, otherwise emit $x$.
  Compose this operation with the child and sibling builders in that
  order. Return the branch flag OR the sibling flag to the caller.
  A sibling flag cannot change the choice on the current edge.

Induction on the tree shows that the flag propagated to a parent
is exactly membership of the marked vertex in the branch. Thus
precisely the edges on the path to the mark reverse their assignment.
If the original root is unavailable there is no marked descendant,
and no change is required. A deletion outside this tree has the same
effect. The single-deletion promise is essential.

`Node96` uses 449 S/K leaves. Two reducers check the complete output
against the path rule on the 52 ordered rooted shapes encountered by
the finite checks, trying every vertex (655 runs, peak 11,805
contractions). The argument for unseen attachments of private leaves
uses the induction above. The operator was designed by hand. The finite bound combines host
certificates with the external arguments above.

## Context

[Laishram and Shorey](https://www.isid.ac.in/~shanta/PAPERS/Grimm-IJNT.pdf#page=1)
study ordinary distinct prime representatives for consecutive composites.
Our [earlier two-pass problem](prime_run.md) also allowed prime powers.
Here the stronger input condition is necessary for surviving an arbitrary
deletion. For background on shrinking candidate sets to forest edges
see the [hyperforest characterization on page 3](https://cgi.cse.unsw.edu.au/~sergeg/papers/Isaac2009.pdf#page=3).
We check the diameter directly and make no claim of novelty or proof
of the unrestricted Grimm conjecture.

[Program](prime_reserve.py) · [Beginner lesson](../book/en/primes.md#prime-reserve) · [Try a deletion](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-reserve)
