# Which unit can help a product rewrite?

[First calculation](../book/en/primes.md#common-paths) · [Cuts and cycles](step_threshold.md) · [Fixed labels](product_space.md)

Take the undirected prime-step graph of a finite divisor-closed deck.
Allow every valid divisor-closed numbering, including repeated prime
powers. A list is an unordered multiset of vertices. A **common move**
replaces at most w cards by as many cards, preserving the product in
every numbering. The same intermediate vertices must work throughout.
Padding means adding the same multiset to both endpoints. Its cards
may change en route. Width w counts cards touched on one side per move.

Choose one valid reference numbering. Call its unit O. On the same
graph another vertex R can be the unit in a different numbering. O
and R need not be interchangeable as padding.

## A certificate on four axes

Digits are exponents of four distinct primes in the reference numbering.
Take every vector with digits 0 through 2. Also allow a single high
digit (3 or 4) if its cyclic predecessor is zero, leaving the other two
digits between 0 and 2. This gives 153 cards. The possible units are
O = 0000 and R = 2222, up to renaming primes.

Start with 0040, 0103, 0301, 4000. The target is 0004, 0400, 1030,
3010. Their products agree in both readings. **No amount of O permits
a path of width three. One R alone permits this path:**

```text
0040  0103  0301  2222  4000
0042  0103  0301  3010  3210
0103  0420  1030  2103  3010
0004  0400  1030  2222  3010
```

Consecutive rows share two cards. Multiplying both sides by R changes
the common product in the reference numbering. It preserves equality
and the card is returned. It is a unit only in the other numbering.

## Why O cannot work, in every even dimension d ≥ 4

Use the same deck rule on d cyclic axes. In addition to the box allow
at most one high digit, with zero predecessor. The second numbering is

$$y_i=(2-x_i)_+ + (x_{i+1}-2)_+,\qquad z_+=\max(z,0).$$

An ordinary box point is reflected within its box. A high digit j
produces a high digit at j−1 with zero **successor**. The inverse uses
the reversed cycle, so the image is divisor closed. Each unit step
changes one digit by one in both directions (at the transition from
2 to 3 the changed axis shifts to the predecessor). Thus this is a
valid reading. By the [forced arrow rule](step_threshold.md), if a
valid unit is positive at i then its successor must equal 2, since
the greatest successor possible with i positive is 2. Going around
the cycle proves that only O and R work.

Write $H_i=\sum(x_i-2)_+$ over a list. With length and digit totals
fixed, the y totals fix all $H_i+H_{i+1}$. Use endpoints with digit
total four everywhere. For each even i use a single 4 and for each
odd i use a 3 and a separate 1. Reverse parities at the target.
One card per high suffices by placing each extra 1 on the card high
two places farther round. These lists have the same y totals, since
neighboring excesses sum to three.

Even with arbitrary O padding each $H_i$ is at most two. The neighboring
sums force the entire vector to alternate 1 and 2, in one of two phases.
For excess 2 only a single 4 is possible. For excess 1 a 3 and a 1
are forced. Any phase change must therefore touch a high digit on
**every** axis. No card carries two highs. Width d is necessary and
the direct replacement achieves it. In four dimensions this proves
the impossibility asserted above. The obstruction does not apply after
adding R because R changes the digit totals.

## General bounds with actual nonnegative inventories

Use the notation and structural results of [the earlier proof, §§1–4](step_threshold.md).
For clarity, in reference coordinates let $h_i$ be the maximal exponent.
Mark 0, $h_i$ and each value attained at i by a valid unit. For a list
keep its length, coordinate totals and the excesses
$H_i(t)=\sum(x_i-t)_+$ at marked interior heights.

Two lists meet the following conclusions whenever their products agree
in every reading. Arbitrarily many but finitely many O cards are allowed.
These bounds are uniform over decks with the stated cycle lengths,
not minimum widths claimed for every individual deck.

* With no active even cycle, pairs suffice.
* For each active even cycle of length d allow width max(3,d).
  The maximum of these bounds and 2 suffices using only O padding.
* If one extra copy of each cycle's box corner is also allowed,
  max(3,d/2) suffices on that cycle. These corners have the active
  heights on that cycle and zeros elsewhere. They exist by divisor
  closure. They need not themselves be units when other axes are present.

Here is the construction. In any reading each exponent is a sum of
one-coordinate functions, affine between consecutive marks. Thus a
mixed card and O may split into two disjoint coordinate parts. Reverse
such splits to pack the parts of any allowed card. On a single axis
redistribute two heights within one closed interval between marks,
keeping their sum. All these pair moves work in every reading.

**Equal marked data.** Split to pure powers. In each interval push
two strictly interior entries apart until at least one reaches a
boundary. This terminates with at most one interior entry per interval.
The result is unique up to order and zeros. Indeed the marked data
determine the sum of every piecewise linear function with those knots
by writing it as an affine part plus multiples of the hinges $(x-t)_+$.
Equivalently distribute each entry fractionally to its two neighboring
marks by linear interpolation. The total mass at each positive mark
is fixed. Starting at the top, the fractional part there determines
the lone interior entry below it, if any. Subtract that contribution
at both ends and descend, leaving integer copies at the marks.
Treat each axis as a list padded to the common length by zeros.
This gives a pair path whenever all marked data match.

**Unequal marked data.** By the cut theorem the only differences left
are alternating integer excesses on disjoint even cycles. Every cycle
axis has just one interior mark t, since any positive root activates
the whole cycle at the forced heights. Work one alternating unit toward
the target at a time. On a given axis write H for current excess,
L for the sum of the clipped heights min(x,t), and u = h−t.
Any list needs at least $t\lceil H/u\rceil$ clipped mass. This lower
bound on L is also sufficient with zeros available. Pack H into the
fewest high entries and use heights at most t for leftover mass.

* To decrease H, choose a high a and change it into a−1 and a separate
  1. The clipped mass increases by one.
* To increase H, pack H as above. Feasibility of the target implies
  $L-1\ge t\lceil(H+1)/u\rceil$. If the last high a has room, use it
  and a separate 1 to make a+1. If all highs are full, use a=t and a
  separate 1. The inequality supplies both in this latter case.
  All preparations at unchanged H use the equal-data pair procedure.

Perform the changes simultaneously. Put one main entry per axis
on a separate card on each side. For d at least four put each separate
1 on the card two places farther round. For d=2 use a third card.
Each resulting card exists. The box is available, and the high-card
argument of §3 in the earlier proof works through **every** upper
level up to h: follow the pure powers of the joined axis in the active
reading through all lower predecessor cuts and as many upper cuts as
needed. Drop off-cycle coordinates. The predecessor is zero and all
other coordinates can decrease from their marks. This proves the
packing claim. The simultaneous move preserves totals and changes
the excesses by alternating signs, exactly the universal equality test.
Unpack and repeat. At the end use equal-data moves to reach the target.

**With a borrowed corner.** Split it into one pure t per axis. On
a decreasing axis replace a and the loan t by t+1 and a−1 within
the upper interval. On an increasing axis take a separate 1 from
the available low mass and the loan t. The earlier short cycle
witness now applies verbatim: t+1 on one side and t,1 on the other,
packed in max(3,d/2) slots per side. On the decreasing axis the t
has returned. On the increasing axis combine t+1 and the reserved
a to make t and a+1, returning the loan as well. Regroup all loans
at the end. This realizes the earlier formal generator without ever
borrowing a negative number of copies of a card.

For a concrete finite capacity bound let W be the sum of reference
exponents of the padded starting list including any loans. Providing
W plus the maximum move width in additional O cards is more than
enough. At most W nonzero cards can be present and empty positions
supply any unused slots. This estimate is not optimized.

## Search and SK replay

The family was designed using the alternating obstruction. The host
found the three-step path by breadth-first search. With R present
each digit total is six and each excess is still at most two (three
units of excess require at least two high entries, hence total at
least seven). Generate the two possible alternating phases separately.
For each axis append a column of five digits summing to six with its
required excess. Reject a second high in a row, a positive predecessor
of a high, or a nonsorted list of row prefixes, checking the wraparound
at the last column. There are 1,852 lists per phase. Index by retained
submultisets of two cards for width three, or three for width two.
All lists sharing a key are neighbors because their full products
agree. Expand each key only once. Width two reaches just the initial
phase. Width three reaches the target in three steps. The minimal length here is a finite search result.

Run from research/ with Python. The host tries all roots and cancels
unchanged cards. The existing SK terms compare sums of distances at
ten probes using two reducers. They check the displayed witnesses,
not the external proof or search.

```python
from itertools import product
from collections import Counter
from step_threshold import models
from step_relations import graph,replay
rows=[x for x in product(range(5),repeat=4)
      if sum(t>2 for t in x)<=1 and
      all(x[i]<=2 or not x[i-1] for i in range(4))]
roots=models(rows)
print(len(rows),[rows[r] for r in roots])
g=graph(rows)
def ids(s):return [rows.index(tuple(map(int,x))) for x in s.split()]
path=[ids(s) for s in [
    '0040 0103 0301 2222 4000',
    '0042 0103 0301 3010 3210',
    '0103 0420 1030 2103 3010',
    '0004 0400 1030 2222 3010']]
for a,b in [(path[0],path[-1]),*zip(path,path[1:])]:
    replay(g,list((Counter(a)-Counter(b)).elements()),
           list((Counter(b)-Counter(a)).elements()),roots,True)
from step_threshold import alternating,structure
_,rings=structure(rows,[rows[i] for i in roots])
a,b=alternating(rows,rings[0])
replay(g,a,b,roots,True)
```

The five checks (endpoints, three moves, formal cycle generator) used
9,829, 7,363, 7,345, 7,363 and 7,057 contractions respectively, all
within the 500,000 budget. No general minimal padding result is claimed.
