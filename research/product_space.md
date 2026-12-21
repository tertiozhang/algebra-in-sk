# When product equality needs extra copies of 1

[First calculation](../book/en/primes.md#product-space) · [Earlier linear implication problem](step_threshold.md) · [SK product checks](step_relations.py)

Fix a finite nonempty set of positive integers closed under divisors.
Its elements are allowed cards. Lists are unordered, repetitions are
allowed, and the two endpoints have equal length and equal product.
A move replaces **two** cards by two allowed cards of the same product.
We may append b copies of 1 to both lists. The length stays fixed even
during the calculation. How small can b be?

All cards below are squarefree. Rank means the maximum number of primes
on a card. The positive result uses a fixed numbering. The obstructions
also work when labels are erased and every move must hold in all
divisor-closed readings of the prime-step graph.

* Rank at most two always needs at most one extra 1. This is sharp.
* At rank three some pairs of length n need at least n/32 extra ones
  for every positive multiple n of 32. A linear upper bound follows
  by splitting everything into single primes with at most 2n extra ones.
* A specific pair of length seven needs exactly three extra ones.

This separates two notions in the [earlier work](step_relations.md).
For a fixed numbering the signed relations of pairs generate every
equal-length product identity. Indeed replace a composite card x
formally by p and x/p while subtracting one copy of 1, using
`x · 1 = p · (x/p)`. Both sides end with the same prime multiplicities
and same formal count of 1. A negative count is harmless in this argument
but impossible in an actual list. The results here concern the supply of
1, not the number of replacements.

## Why one suffices at rank two

Distinguish occurrences of each prime temporarily and match them across
the two lists. Each list pairs some occurrences and leaves others single.
If there are T occurrences and m pairs, the list uses T−m nonunit slots.
The two matchings, after removing common pairs, split into alternating
paths and even cycles. Ignore isolated vertices. Along a path, a free
endpoint a can take its desired partner b from the current pair bc via
`a · (bc) = (ab) · c`. This exposes the next free endpoint. Only target
pairs and allowed singletons are created.

* First process paths gaining a pair. Slide from a free end and finish
  by combining two free endpoints, releasing one 1.
* Equal-size paths need just slides. For a cycle, split a current pair
  with one 1, slide around the opened path and close with a target pair,
  restoring the 1.
* Reverse the gaining procedure on paths losing a pair. Each consumes
  one 1. The target list fits, so these final withdrawals are affordable.

For sharpness, allow the six adjacent products on the circular prime
list 2,3,5,7,11,13 and their divisors. The product of all six primes
in three slots forces three pairs. Only the two alternating matchings
exist, with no common pair. No first move can change the list. Yet

```text
6 · 35 · 143 · 1
2 · 3  · 35  · 143
2 · 15 · 7   · 143
2 · 15 · 77  · 13
1 · 15 · 77  · 26
```

uses only legal replacements. Length three is the first possible
obstruction since length two permits immediate replacement.

## Converting a graph into multiplication

Take n rows and n columns with three incident edges at each vertex.
Parallel edges are allowed. Give each edge its own prime. Allow the
product at each vertex and all divisors. Start with all row products
and seek all column products. The total product contains each prime
once. Consequently every nonunit card in any intermediate list is
a subset of a row or column.

Assign each such card to one containing vertex, retaining the assignment
of unchanged cards through a move. Start with all rows and finish with
all columns. We exclude triple parallel edges so these two endpoint assignments
are forced.
Let X be the rows currently without an assigned card. Every neighbor
column of X must have an assigned card for the corresponding edge.
Writing N(X) for the distinct neighbor columns gives

$$n+b\ \ge\ n-|X|+|N(X)|.$$

This holds even if cards have split, assignments are ambiguous, or
progress goes backwards. In a move at most two rows can become empty.
This is related to [vertex cover reconfiguration](https://arxiv.org/abs/1402.4926).
Here cards partition the edges, and one move may reassign two cards.
We prove the bounds directly for this model and make no priority claim.

For an upper bound choose any row order. After clearing an initial
segment X keep one card at each touched column and one at each untouched
row. To clear the next row, transfer its primes to already active
columns first. Split off primes for new columns using ones, letting the
last new column inherit the remaining card. If there are parallel edges
to a column, move their product together. Thus the maximum of
$|N(X)|-|X|$ over prefixes suffices. This gives a constructive upper
bound without assuming all optimal paths follow an order.

## Seven rows

Use residues 0 through 6. Row i touches columns i, i+1, i+3 modulo 7.
Every two rows share exactly one column because the six ordered
nonzero differences of 0,1,3 are distinct modulo 7. Two rows therefore
touch five columns, and three touch at least six. The first time at
least two rows are empty, either two or three are empty. Both force
at least three extra ones. In order 0 through 6 the prefix differences
are 2,3,3,3,2,1,0. This proves the exact minimum. The replay uses 17
moves without claiming they are shortest.

## Why the space requirement grows

Let n=32t. Choose three independent uniform permutations from rows to
columns and use their edges. For a specified set of 16t rows and 17t
columns the probability all neighbors lie in those columns is
$[\binom{17t}{16t}/\binom{32t}{16t}]^3$. Summing over both choices
bounds the probability of any bad event by

$$\binom{32t}{17t}\binom{17t}{t}^3/\binom{32t}{16t}^2
\le (32t+1)^2 2^{-14t}.$$

Indeed the central coefficient is at least the average, the first
factor at most $2^{32t}$ and $\binom{17t}{t}\le(17e)^t<2^{6t}$
by the binomial expansion of $(1+1/17)^{17t}$. The bound is below
1/10 at t=1 and decreases thereafter. The probability of any triple
parallel edge is at most $n/n^2=1/n$ by a union bound over rows.
Choose an outcome avoiding both events. Each full row and column
therefore has a unique assignment at the endpoints.

At the first crossing of 16t empty rows there are at most 16t+1 empty
rows. Any 16t of them touch at least 17t+1 columns. The slot inequality
forces at least t extra ones. More generally, even if up to w cards
can be replaced at once, the same argument gives $b+w\ge t+2$.
The construction is existential. No random experiment is needed for
the bound.

## Why erasing the labels does not remove these examples

Distances in any divisor-closed reading are exponent-vector distances
in the sum metric, by going through the gcd. Suppose a nonempty face A
of the original squarefree deck is the new unit. Write O for the old
unit. Its new exponent sum is |A|. For each prime token j outside A
that cannot be adjoined to A, its singleton is at distance |A|+1
from A and adjacent to O. It must increment one coordinate of O.
Different such singletons increment distinct coordinates.

None can increment a zero coordinate. Otherwise that new prime alone
would also be a card by divisor closure, adjacent to A and at distance
|A| from the singleton j. In the original graph a neighbor of A with
that distance to j could remove an element of A **or** add j. Removing
an element is impossible because the new prime alone would have
distance |A|+1 to O, while removal gives |A|−1. Adding j was excluded.
Thus at most |A| incompatible external tokens are possible.

On the six-cycle each token has three incompatible tokens, more than
|A|. In the cubic examples a token shares a vertex with at most four
others, leaving at least 3n−5 incompatible tokens, more than three.
Only O can be the unit. Once fixed, distances to O and its neighbors
determine the prime supports here: each squarefree face lies one
step closer to every prime in it than to O, and these primes already
account for its full distance to O. Hence only prime names may change.
Every equality above survives all readings. This does not settle the
general case of decks with several possible units.

## Reproduction

Run from research/ with Python. The host constructs decks, checks roots
using the [decoder](step_origins.md), compares 5,040 orders and builds
the path. A bit in the host sets below names an edge. The SK terms
see distance observations, not these sets. Both reducers check the
whole equality and each replacement with the existing
[distance-sum method](step_balance.md).

```python
from step_origins import steps,decode
from step_relations import replay
p=[2,3,5,7,11,13]
de=[1]+p+[p[i-1]*p[i] for i in range(6)]
g=steps(de)
roots=[i for i in range(len(g)) if decode(g,i) is not None]
print(roots)
for a,b in [([6,35,143],[15,77,26]),([6,1],[2,3]),([3,35],[15,7]),([7,143],[77,13]),([13,2],[26,1])]:
 replay(g,list(map(de.index,a)),list(map(de.index,b)),roots,True)

from itertools import permutations
from step_relations import graph
R=range(7)
rows=[{(i+d)%7 for d in (0,1,3)} for i in R]
def gap(order):
    seen=set()
    for j,r in enumerate(order,1):
        seen.update(rows[r])
        yield len(seen)-j
w,order=min((max(gap(o)),o) for o in permutations(R))
print(w,order,list(gap(order)))
coords=[(i,j) for i in R for j in sorted(rows[i])]
A=[sum(1<<k for k,(i,j) in enumerate(coords) if i==r) for r in R]
B=[sum(1<<k for k,(i,j) in enumerate(coords) if j==c) for c in R]
deck=sorted({s for t in A+B for s in [t,0]+[t^(1<<k) for k in range(21) if t>>k&1]}|{1<<k for k in range(21)})
g=graph([tuple(x>>k&1 for k in range(21)) for x in deck])
roots=[i for i in range(len(g)) if decode(g,i)!=None]
print(len(deck),roots)
state=A+[0]*w
moves=[]
def take(a,b,c,d):
    assert a&b==c&d==0 and a|b==c|d and c in deck and d in deck
    state.remove(a);state.remove(b);state.extend([c,d])
    moves.append((a,b,c,d))
for r in order:
    x=A[r]
    for j in sorted(rows[r],key=lambda j:not any(y and not y&~B[j] for y in state)):
        y=next((z for z in state if z and z!=x and not z&~B[j]),0)
        e=x&B[j]
        if x!=e or y:
            take(x,y,x^e,y|e)
        x^=e
assert sorted(state)==sorted(B+[0]*w)
print(len(moves))
replay(g,list(map(deck.index,A)),list(map(deck.index,B)),roots,True)
for a,b,c,d in moves:
    replay(g,[deck.index(a),deck.index(b)],[deck.index(c),deck.index(d)],roots,True)
```

The decks had 13 and 78 vertices, each with the unique original root.
The seven-row case used 22 distance probes. All 23 equality checks
succeeded within the 500,000 budget, peaking at 37,921 contractions.
Search and lower bounds are external to the SK equality test.

### A smaller alphabet when primes may repeat across cards

A separate host census used 1, the first five primes and any subset of
their ten distinct pair products. For each of the 1,024 decks generate
nondecreasing lists of lengths three and four, grouped by length and
ordinary product. Connect two lists when cancelling their common
multiset leaves at most two cards per side. Of 345,021 groups with
multiple lists, 15 at length three and 90 at length four were disconnected.
All 105 became connected at the same product one slot higher. All used
all five primes. This census concerns fixed labels.

For example allow just 6,10,14,22,33,35 and their divisors. The only
length-three lists for 4,620 are (6,22,35) and (10,14,33). Here 2 occurs
twice in the product although each card is squarefree. Thus five distinct
primes suffice for a length-three obstruction and four do not, within
the squarefree rank-two model. Any smaller alphabet can be embedded by
adding unused isolated primes. They cannot enter a list of the given
product.
