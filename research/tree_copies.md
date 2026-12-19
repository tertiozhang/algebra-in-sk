# How much does copying a branch buy?

[Lesson 78](../book/en/primes.md#tree-copies) · [Set a target](https://tertiozhang.github.io/algebra-in-sk/#numbers/tree-copies) · [Search and SK replay](tree_copies.py) · [One occurrence](tree_states.md)

Use the [seven rooted tree states](tree_states.md). An expression is
a point, a shared variable $x$, or a graft of two expressions. Each
occurrence of $x$ receives the same rooted shape with fresh prime
labels. Only the root state matters. We allow arbitrary fixed trees.
Count **occurrences in the graft expression**, independently of how
an evaluator shares work. The input must occur at least once unless
otherwise specified.

## Classification

| Exact uses of x | Different state maps | First appearing here |
|---:|---:|---:|
| 1 | 25 | 25 |
| 2 | 109 | 108 |
| 3 | 151 | 126 |
| 4 | 151 | 42 |
| Every larger odd number | 151 | 0 |
| Every larger even number | 151 | 0 |

There are **301** distinct maps overall. Allowing no use at all adds
six more, for **307**. The constant zero map already uses one input
in `(Gx)`. These counts apply to the graft grammar. An unrestricted
SK program can inspect a seven-way selector directly and has no such
limitation.

Pair opposite states as A/D, B/E, C/F. Call these three pairs the
directions. G is zero. The following is a complete test when the
number of uses is unrestricted but positive.

1. The input G must give G.
2. On each opposite pair the outputs must be opposite for odd use
   counts and identical for even use counts. The same parity applies
   to all three pairs.
3. Let the three outputs on A, B, C be the target triple. If it
   contains G, any other entries are allowed. Otherwise the output
   directions must be a cyclic rotation of the three input directions.
   Within this condition the signs are free.

Thus an apparent near-miss such as ACB is impossible at every depth.
Once one output is G, however, both remaining directions can be set
freely. The two parities have the same possible triples and generally
give different maps on the other three inputs.

## Why these constraints are necessary

The rooted coordinates follow the signed convention of the
[previous derivation](tree_states.md), based on the rooted bracket in
[Cutler and Kahl, pp. 2–3](https://arxiv.org/pdf/1410.7726#page=2).
Our operation is the graft, written as juxtaposition in parentheses.
Let $R$ attach a new parent. In coordinates,

$$
A=(1,1),\quad B=(0,-1),\quad C=(-1,0),\quad
D=-A,\quad E=-B,\quad F=-C,\quad G=(0,0),
$$

$$
R(a,b)=(b-a,-a),\qquad (u v)=u\odot Rv,
$$

where $\odot$ multiplies coordinates separately. The rotation cycles
ABC and DEF and fixes G. It equals `(Ax)` on input $x$. Conversely
$u\odot v=(u\, R^2v)$. Negation is `(xF)` since $RF=D$.

Bilinearity gives $f(-x)=(-1)^k f(x)$ for $k$ occurrences. An input
of G forces G through the whole expression. If a triple has no G,
no subexpression can vanish on any of its three inputs either.

Induct on this last kind of expression. The variable starts with the
directions in cyclic order. A coordinate product with a constant can
keep all three directions alive only if the constant is A or D after
any rotation. Otherwise one coordinate is always zero and an input
in the opposite coordinate axis must vanish. For two nonconstant
children with all three directions alive, first rotate the right one.
If their two cyclic orders differ, B's axis meets C's axis somewhere
and gives G. So the directions must match, and their product retains
the common cyclic order. This proves the restriction.

## Explicit witnesses for sufficiency

Here `(uv)` means graft, lower-case `x` is the shared input and
upper-case letters are fixed state representatives from the previous
lesson. The first column gives outputs on A, B, C. Each row can be
checked with the seven-by-seven table in [lesson 77](../book/en/primes.md#tree-states).

```text
Goal    Three uses and four uses, respectively
GGG     ((x(Ax))x)                     (((x(Ax))x)x)
AGG     (x(A(xx)))                     (A(x(((xA)x)x)))
AAG     (A((A((Ax)x))(xA)))            (A((A(((Ax)x)x))((xA)A)))
ABG     ((x(A(Ax)))(A(xA)))            (x((A((Ax)x))(xA)))
ACG     (D(x((Ax)x)))                  (A(x(((Ax)x)x)))
ADG     (A(((A(Ax))(Ax))(xA)))         (A((A((((Ax)x)x)x))B))
AEG     (A(A((A(x(Ax)))x)))            (x(((A(Ax))(Ax))(xA)))
AFG     ((A(A(xA)))(x(Ax)))            ((A(x(Ax)))(x(Ax)))
ABC     (A(A(((Ax)x)x)))               (x((A((Ax)x))(Ax)))
ABF     ((x((A(Ax))(Ax)))F)            ((A(A((((Ax)x)x)x)))F)
AEC     ((xF)(A((Ax)x)))               ((A((A(((Ax)x)x))(Ax)))F)
AEF     (A((A((Ax)x))(Ax)))            (x(A(((Ax)x)x)))
```

To see why this small table suffices, rotate the inputs by replacing
every $x$ with $Rx$ or $R^2x$. Rotate or negate the output as needed.
None of these changes the number of occurrences.

* For a single nonzero output move it to the first position and
  normalize its value to A.
* For two, move the zero to the last position and normalize the first
  output to A. The six choices for the second appear above.
* For three, normalize the first output to A. The other two must
  belong to B/E and C/F respectively. The table covers all four
  choices.

There are $7^3-6^3=127$ triples containing G and $3\cdot2^3=24$
with no G. This proves the total of 151 per parity. Only the zero
map occurs with both parities, so together they give $2\cdot151-1$.
Finally $x\odot x\odot x=x$ on these coordinates. Replacing one
occurrence with that expression adds two uses without changing the
map. Hence all later layers repeat.

## Why a fourth use is sometimes indispensable

The request `ABC` with even parity forgets all signs and keeps each
direction's chosen representative. Odd parity cannot implement this.
With exactly two uses, follow the two occurrences to their lowest
common graft. Below it both programs have one occurrence each. Since
no input direction may vanish, each consists of rotations and an
optional overall negation. At the coordinate product their directions
must align. Squaring A, B, C coordinatewise yields A, E, F. Hence one
sign differs from the other two, even after further rotations and
overall negation. All three signs cannot be positive. The four-use
witness in the table attains the target.

## A finite calculation for the first two layers

The program stores only the outputs on A, B and C for a fixed number
of occurrences. Fixed trees reduce to seven possible states. The
first layer starts at the identity triple. Close it under grafts with
fixed states on either side. For the second layer join every pair of
first-layer triples, then close again under fixed states. This is exact:
the lowest graft containing both occurrences has one in each child.
Every ancestor of it has a fixed side branch. The same splitting rule
applies to all larger layers, considering each positive split of the
occurrence count.

The resulting sizes for one and two uses are 25 and 109. Here is a
standalone check using the previous graft table from `research/`.

```python
from itertools import product
from tree_states import TABLE

def pair(a, b):
    return tuple(TABLE[x][y] for x, y in zip(a, b))

def close(rows):
    rows = set(rows)
    todo = list(rows)
    while todo:
        t = todo.pop()
        for i in range(7):
            c = (i, i, i)
            for u in (pair(t, c), pair(c, t)):
                if u not in rows:
                    rows.add(u)
                    todo.append(u)
    return rows

one = close([(0, 1, 2)])
two = close(pair(a, b) for a, b in product(one, repeat=2))
assert (len(one), len(two)) == (25, 109)
```
## Choosing tests while solving

Suppose an unknown map is any of the 301. Each test supplies a state,
then reads a single score from the output with zero, one or two extra
parents. Each reading is a linear functional of the output pair, with
one of the three directions as kernel. Two different readings recover
the pair. The bounds below are worst-case counts for this interface.

**Fixed tests need exactly twelve.** Two readings at each nonzero
input suffice. If a particular signed input has at most one reading,
choose a nonzero output invisible to that reading. Use a map supported
only on this opposite pair. Hold the output on the other input fixed
and change the sign of the chosen invisible output. Both maps exist
by the classification, one odd and one even. No fixed test in the
proposed list distinguishes them. This argument applies separately
to all six signed inputs.

**Adaptive tests need exactly seven.** Read the score now and after
one parent at each of A, B, C. If all six readings vanish the map is
zero. Otherwise repeat any nonzero reading at the opposite input.
An unchanged value means even parity and a reversed sign means odd
parity. Thus a single extra test determines all three opposite outputs.

For the lower bound follow a transcript of zeros. With fewer than
two tests on some pair, a nonzero map supported on it can remain
invisible. Therefore a successful six-test strategy must test each
pair exactly twice on this path. For the pair visited last, choose
a nonzero vector annihilated by its first reading. If the second
reading has the same kernel, it cannot distinguish this map from
zero. Otherwise the final reading can distinguish the vector from
zero but cannot decide parity. Set the output at the last tested
input to this vector. The other member of its pair can take either
sign, consistent with the earlier zero. This leaves two maps with
the same transcript even when every decision is adaptive.

## How the programs run

The search chooses witnesses by number of uses, then by the number
of fixed vertices for that exact layer. The grammar is hand chosen.
At each fixed occurrence count an equal triple can safely be replaced
by a smaller representative. All costs are nonnegative integers, there
are finitely many triples and equal-cost ties are settled by prefix
order. Closing until no entry improves gives an exact minimum by
induction on the expression tree. No maximum tree height is assumed.

For SK evaluation compile the variable to $I=S K K$, the point to
$K\,\mathrm{TreeA}$, and a graft of programs $u,v$ to

$$
S\,\big(S\,(K\,\mathrm{Graft})\,u\big)\,v .
$$

Applied to $x$, this becomes $\mathrm{Graft}\,(u\,x)\,(v\,x)$ by
the two basic rules. Both subprograms receive the same argument.
The web solver looks up a shortest witness and runs it on all seven
inputs. It uses the count of occurrences in the source grammar,
not the length of the compiled S/K term or its runtime.

Run `python3 -B research/tree_copies.py`. The checks include all
four layers, closure of the proposed triples, agreement with the
previous 25 maps, the fixed and adaptive test protocols, and 3,052
SK normalizations (436 representatives times seven states). The
largest observed cost was 865 contractions with a budget of 50,000
per call. No budget was exhausted. The all-depth classification and
the adaptive lower bound are mathematical arguments outside SK.
This finite example makes no general claim of novelty or of a
four-use bound for other algebras.
