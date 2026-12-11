# What a two-row domino strip remembers

Give each square a fixed row and column. Any squares may be removed. A domino occupies a pair of adjacent available squares, and a tiling is a set of such pairs covering every available square once. Rotations and reflections of a labelled board count separately when the sets of pairs differ. Open strips may have any width, including zero. For joined strips take width at least three so boundary edges are distinct from the internal edges. A half-twist joins the last top square to the first bottom square and vice versa.

## Four counts suffice to join strips

At a cut between columns, record which rows have a horizontal domino crossing it. The states in order are empty, top, bottom, both. A strip with prescribed incoming and outgoing states counts tilings reserving precisely those boundary cells. A reservation colliding with a hole or another reservation on the same cell contributes zero. The zero-width strip propagates its input unchanged.

Let $(a,b,c,d)$ count histories arriving in the four states. The four possible columns act as follows.

| Missing squares | Counts after the column |
| --- | --- |
| None | $(a+d,c,b,a)$ |
| Top | $(c,0,a,0)$ |
| Bottom | $(b,a,0,0)$ |
| Both | $(a,0,0,0)$ |

For example, in an intact column an empty input can be filled vertically or send two dominoes across the next cut. A top input forces the bottom row to send a domino across. With the top cell missing, only empty and bottom inputs are compatible. Each allowed transition specifies the local placement uniquely. Following the transitions from cut to cut and gluing the domino halves is therefore a bijection. At a join, the two sides must agree on the crossing state. The product of counts for a common state counts the pairs of compatible tilings, so summing over that state composes the actions.

Splitting an intact open rectangle by its first vertical domino or first pair of horizontal dominoes gives $T_0=T_1=1$ and $T_n=T_{n-1}+T_{n-2}$ for $n\ge2$. Thus $T_n=F_{n+1}$ with $F_0=0,F_1=1$. The width-two example is a standard entry into transfer methods for rectangles. [Trevor Bass, *On Domino Tilings of Rectangles*, introduction](https://sites.math.rutgers.edu/~zeilberg/Theses/TrevorBassMA.pdf#page=2)

## A pair of holes pins down the middle

Delete two distinct squares in columns $i\le j$ numbered from 1. With ordinary checkerboard coloring, the exact number of open tilings is zero for two holes of the same color. For opposite colors it is

$$F_i F_{n-j+1}.$$

For $i=j$, the empty column separates rectangles of widths $i-1$ and $n-j$. For $i<j$, only empty or both can arrive at the first damaged column from the intact prefix. Both collides with the hole, so the cut before the column is empty. Its remaining cell must start a horizontal domino. Each intact column between the holes receives one protrusion and sends one in the opposite row. Viewed backwards, the cut after the last hole must also be empty. At column $j$ the protrusion must land in the surviving row. This holds exactly when the two missing colors differ: at odd column distance the holes must be in the same row, at even distance in opposite rows. There is then just one way to fill the middle. The independent left and right rectangles give the two factors. This proof also shows why their product depends on the outside lengths alone once the color condition is met.

## The same action with a different seam

Call the table of boundary counts $M$, with the incoming state as row. A cylinder has $\sum_s M_{s,s}$ tilings. A half-twisted strip has $\sum_s M_{s,\sigma(s)}$, where $\sigma$ swaps top and bottom and fixes empty and both. Cutting at a labelled seam counts each tiling exactly once, including those with no crossing domino.

For $n$ intact columns, empty and both evolve by the Fibonacci matrix with rows $(1,1),(1,0)$. Its $n$th power has diagonal $F_{n+1},F_{n-1}$ for $n\ge1$, by induction. The other two states swap every column. Their two paths fit the straight join exactly at even widths and the twisted join exactly at odd widths. Writing $L_n=F_{n-1}+F_{n+1}$ gives

$$C_n=L_n+1+(-1)^n,\qquad H_n=L_n+1-(-1)^n.$$

Thus twisting an intact strip changes the count by exactly two. For width four the counts open, straight and twisted are 5, 9 and 7. At width five they are 8, 11 and 13. Cylindrical and Möbius dimer counts also have a much wider literature. Lu and Wu treat finite even-by-even lattices via generating functions. [Lu and Wu, *Dimer statistics on the Möbius strip and the Klein bottle*](https://arxiv.org/abs/cond-mat/9906154)

With holes the difference can change. At width six delete top 3 and bottom 4. These squares have the same color and the straight seam preserves opposite-color adjacency, giving zero open and cylindrical tilings. A half-twist introduces exactly two possible same-color seam edges, one for each color. The color excess forces top 6–bottom 1 and rules out the other seam edge. The four remaining pairs are top 1–2, bottom 2–3, top 4–5 and bottom 5–6. Hence exactly one twisted tiling exists.

## What can ordinary open-board measurements recover?

A single column with no holes and a single column with both holes each have open count one. Appending one intact column distinguishes them, giving two and one. Keeping just the count discards information about future joins.

At either end of any strip, choose one of these four additions. Each describes the boundary configurations compatible with that addition's outer end closed.

| Addition | States supplied at the inner end |
| --- | --- |
| Zero columns | Empty |
| One column with a bottom hole | Top |
| One column with a top hole | Bottom |
| One intact column | Empty and both, one way each |

Make the sixteen ordinary open measurements, one for each pair of additions. For each fixed left addition, subtract the first measurement from the fourth on the right. This extracts the value for a both-occupied right end alone. Now subtract the empty left measurement from the fourth on the left for each recovered right state. The result is exactly $M$. Every subtraction removes an included class, so truncated natural subtraction is exact even in the both/both corner.

It follows that two strips give equal counts in **all open strips with arbitrary left and right extensions** if and only if these sixteen measurements agree. Equality of the tables also implies agreement for both ways of joining the ends at admissible widths. The finite characterization holds for every length and every pattern of holes. It concerns these geometric counting contexts. It makes no minimality claim about the number of measurements and imposes no equivalence on arbitrary untyped SK contexts.

The [textbook](../book/en/natural-numbers.md#what-does-a-domino-strip-remember-at-its-ends) defines the column, composition and closure operations using Church numerals and selectors for four fields. The following three SK terms implement recovery. `I` is the identity strip, `Sub` is the natural subtraction defined earlier, and `i,j` are field selectors.

```text
Extract := [f] Quad (f I) (f BottomHole) (f TopHole) (Sub (f Clean) (f I))
Measure := [tlr] r (t (l EmptyEnd)) First
Entry := [tij] Extract ([l] Extract ([r] Measure t l r) j) i
```

`Measure` accepts a strip and two more strips as inputs. `Entry` obtains a boundary count exclusively by applying this ordinary open measurement and arithmetic. When an intact strip is extended, the four-state recurrence uses one addition per column. This counts arithmetic operations and does not imply a linear bound on the SK steps needed to read a Church numeral.

## Independent reproduction

Run `python3 -B research/domino_strips.py`. The four boundary states and their formulas were derived by hand. The SK terms execute the resulting actions. The independent checker pairs the first available square with each of its available neighbors on the actual graph, recursively counting perfect matchings without the transfer rules.

- For all 341 strips with arbitrary holes through width four, reconstruct the entire boundary table from physical measurements and compare all sixteen entries to direct matching counts with boundary cells reserved. For widths three and four also compare both seam readings with graphs containing the actual seam edges.
- Check all 1,222 pairs of missing squares on widths one through twelve against the open product formula. Check intact open counts through width twelve and both intact closed forms at widths three through twelve.
- On fourteen selected strips, two reductions of each SK term check the open count, both joins at admissible widths, and all sixteen reconstructed entries. There are 256 observations at a limit of 500,000 steps each. The universal identities follow from the bijection and arguments above. No automatic theorem search or claim of literature priority is involved.

[Interactive strip with editable holes](https://tertiozhang.github.io/algebra-in-sk/#numbers/domino-strips) · [Executable experiment](domino_strips.py)
