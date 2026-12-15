# Forty-two independent patterns cover all 273 four-color solutions

[Change the colors](https://tertiozhang.github.io/algebra-in-sk/#numbers/schur-boxes) · [Certificate](schur_boxes.txt) · [Search and SK checks](schur_boxes.py) · [First lesson](../book/en/natural-numbers.md#schur-boxes)

Color the integers from 1 through n with k named colors. Require that
a, b and a+b never all have the same color when their sum is in range.
Allow a = b. We identify completed rows under global permutations of
color names. For example, ABBA and BAAB describe one partition.

The Schur numbers for two, three and four colors are 4, 13 and 44.
There are respectively 1, 3 and 273 extremal partitions up to renaming.
For the background and counts see [Heule, *Schur Number Five*, pp. 2–3](https://arxiv.org/pdf/1711.08076#page=3).
Our extra question is how much freedom a partial solution can retain.
We make no priority claim.

## What counts as one pattern?

Give each position a nonempty list of allowed colors. All choices must
be independent and **every** filling must work. A pattern is a Cartesian
product of lists, called a box below. Correlated choices or a separate
filter would change the question. Global renaming after filling is free.

For 13 the single pattern `ABBACC[ABC]CCABBA` suffices. For 44 the
minimum is **42**, even allowing overlaps. There is a cover at that
bound in which every partition occurs exactly once.

| Fillings in a box | 1 | 2 | 4 | 6 | 8 | 12 | 16 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Boxes in the certificate | 1 | 3 | 16 | 1 | 17 | 1 | 3 |

A box is safe exactly when for each color its **possible positions**
are sum-free. If a color is allowed at a, b and a+b, set those positions
to that color. This also works if a = b. Conversely any bad filling
exhibits those three permissions. This test uses all allowed colors
at once and never loops over the product of choices.

## A certificate for both bounds

Each line of [the data file](schur_boxes.txt) gives a pattern followed
by one marked filling. The first two lines are the two- and three-color
cases. The remaining 42 lines give the four-color cover.

* **Upper bound.** Expanding the 42 patterns gives exactly the 273
  canonical rows found independently by the coloring search. Every
  row uses A, B, C and D in order of first occurrence.
* **Lower bound.** For every two marked fillings, try all 24 relative
  permutations of the second row. At each position, take the union of
  the two offered colors. This is the smallest possible box containing
  the two aligned fillings. Each of the 861 × 24 unions fails the sum
  test. Any larger box fails for the same reason. Thus one safe box
  can contain at most one marked partition. This bound applies even
  to boxes that do not respect the canonical order.

For instance, the first two four-color witnesses differ only at positions
37 and 44. One uses B,A there and the other uses D,B. Allowing both
choices independently would admit B,B. Position 7 is already B and
7 + 37 = 44. The permutation check rules out every other alignment.

### Independent check of the certificate

Run the following in `research/` with Python 3. It uses only the text
certificate and the known count 273. The project search below also
derives that count without assuming it.

```python
from itertools import combinations, permutations, product
from pathlib import Path
import re

def safe(cols):
    for c in "ABCD":
        s = {i for i, options in enumerate(cols, 1) if c in options}
        if any(a+b in s for a in s for b in s):
            return False
    return True

rows, marked = set(), []
for line in Path("schur_boxes.txt").read_text().splitlines()[2:]:
    box, witness = line.split()
    cols = [
        x.strip("[]") for x in re.findall(r"\[[A-D]+\]|[A-D]", box)]
    assert len(cols) == len(witness) == 44 and safe(cols)
    fillings = {"".join(r) for r in product(*cols)}
    assert witness in fillings and not rows.intersection(fillings)
    assert all("".join(dict.fromkeys(r)) == "ABCD" for r in fillings)
    rows.update(fillings)
    marked.append(witness)
assert (len(rows), len(marked)) == (273, 42)
for u, v in combinations(marked, 2):
    for p in permutations("ABCD"):
        w = v.translate(str.maketrans("ABCD", "".join(p)))
        assert not safe(list(zip(u, w)))
```

## Why pairs are enough here but not in general

Keep the labels fixed for this question. The smallest box containing a
family of rows allows every color seen in each column. If that box
fails, **at most three rows** witness failure. Take one source row for
each of the three permissions in the failed sum.

Three can be necessary. With the rows `ABBC`, `ABCA` and `CBBA`, every
pair can be mixed freely. Mixing all three permits C at 1, 3 and 4.
At the 44-position boundary a finite check gives a stronger property.
Among the 273 canonical rows, if every pair can be mixed freely, the
whole family can. It suffices to check triangles in the graph of safe
pairs by the three-row argument. This test concerns a fixed alignment
of colors throughout the family.

```python
def mix(*group):
    return safe(list(zip(*group)))

example = ("ABBC", "ABCA", "CBBA")
assert all(mix(*p) for p in combinations(example, 2)) and not mix(*example)
edges = {u: set() for u in rows}
for u, v in combinations(sorted(rows), 2):
    if mix(u, v):
        edges[u].add(v)
for u in rows:
    for v in edges[u]:
        for w in edges[u] & edges[v]:
            assert mix(u, v, w)
```

## How the search works

Maintain the set of allowed positions for each color. Assigning i a
color removes 2i and, if i is even, i/2 from that color. For every
previous position j of that color also remove i+j and |i−j|. These
updates exclude only choices that would immediately complete a
forbidden sum. Bit sets perform the shifts together. Reject an empty
domain, take a forced position first, otherwise take the lowest open
position. Try colors already used and at most one new color. Since the
position rule is invariant under renaming, a single new name represents
all unused names. Finally relabel in order of first occurrence.

| k | n | Prefix calls | Calls with propagation | Forced visits | Partitions |
|---|---|---:|---:|---:|---:|
| 2 | 4 | 6 | 5 | 3 | 1 |
| 3 | 13 | 327 | 123 | 69 | 3 |
| 4 | 44 | 220,859,322 | 3,266,780 | 1,959,863 | 273 |

Both counts include the root and completed rows. The simpler search
fills in increasing order and rejects an immediately forbidden sum.
The roughly 68-fold reduction at 44 measures visits, not elapsed time.
For each finished row and each color, a pair in that color sums to n+1,
which proves that no solution extends. Any longer row would restrict
to one of these rows.

To search for boxes, connect solutions differing at one position.
Every independent box is connected by such moves. The code checks
that all legal single changes stay canonical in these three cases.
At 44 there are 23 components. From a row, every allowed change must
also work alone. Combine subsets of those changes and check all
resulting fillings against the component. This yields 43 maximal
boxes. Search the full collection, including smaller boxes, for a
disjoint cover in each component. Branch first on the row in the
fewest remaining boxes. For a matching lower bound find marked rows
that share no maximal box, then check all alignments directly.

## What runs in SK

Use Church addition for the sums. For the three membership flags of
one color use the closed term obtained by bracket abstraction from

```text
T := K
F := S K
Safe := [x y z] x (y (z F T) T) T
```

The two SK reducers evaluate the eight flag triples once, using distinct
free observations for success and failure. Python reuses this truth
table in 81,312 tests for the four-color patterns (42 × 484 × 4).
The browser replays SK addition and the flag tests. Python searches the
rows, constructs the boxes and proves the finite packing bound by
enumeration. We selected the rules and derived the criterion by hand.
The 500,000-step budget is per SK reading. Exhaustion would leave an
unknown and stop verification.

`python3 -B research/schur_boxes.py` regenerates the certificate in memory
and checks it against the tracked text. Use `--prefix` for the slower
independent four-color search, or `--write` to regenerate the text.
`node research/check_symbols.js` checks all 277 displayed fillings,
including how each color fails at the next position.
