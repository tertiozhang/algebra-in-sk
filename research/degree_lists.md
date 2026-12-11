# Can everyone have the requested number of friends?

Given a list of nonnegative integers, seek one undirected graph on those labelled vertices with exactly those degrees. Edges have two distinct endpoints and occur at most once. Vertices of degree zero stay in the vertex set. Sorting the requests carries their labels along.

## One choice suffices at each step

Take the first vertex `v` of a row sorted by descending degree. If it needs `d` neighbors, choose the first `d` other vertices, lower their remaining degrees by one, remove `v` and sort again. Reject if there are fewer than `d` positive choices. An empty row or a row of zeros succeeds. The vertex count drops on every nonterminal step. Attach the chosen edges to the graph returned for the shorter row.

Why may we choose those particular neighbors? Suppose some realization uses a neighbor `w` outside the chosen set, and misses a desired neighbor `u`. Then deg(u) ≥ deg(w). Among vertices other than u and w there is a neighbor `t` of u that is not adjacent to w. Indeed, deleting the potential edge uw from both neighbor counts preserves their order, while v contributes one to w's side only. If every remaining neighbor of u also belonged to w's side, w would have strictly higher degree. The four vertices v,w,u,t are distinct. Replace vw and ut by vu and wt. These two edges were absent, and every vertex keeps its degree. Each switch installs one more desired neighbor of v. Thus any realization can be adjusted to satisfy our choice. In the reverse direction, adjoining v and its recorded edges to any residual solution realizes the original row. This proves the Havel–Hakimi reduction for every finite input. [Havel (1955)](https://dml.cz/handle/10338.dmlcz/108220) · [Hakimi (1962)](https://doi.org/10.1137/0110037)

The row (2,2,1,1) shows why the choice matters. Giving vertex 1 both degree-one neighbors leaves vertex 2 with no partners. Giving it vertices 2 and 3 leaves just the edge 2–4 to add. Even total demand and the bound of at most n−1 neighbors per vertex are insufficient. For (3,3,1,1), each degree-three vertex must know everyone else, forcing both of the last two degrees to be at least two.

## From one realization to every other

Fix the tie order and the vertex labels. Apply the proof above to an arbitrary realization. After arranging v's neighbors, freeze the edges incident to v and repeat the proof **inside the residual graph**. Every switch there is also legal in the full graph. This transforms every realization to the same deterministic witness. Each switch can be reversed. Joining the two paths therefore transforms any realization into any other with the same labelled degrees. This is a statement about the space of realizations. The friendship graph itself can be disconnected. [Fulkerson, Hoffman and McAndrew on interchanges (1965)](https://doi.org/10.4153/CJM-1965-016-2)

For six degrees all equal to two, the constructor gives triangles 1–2–3 and 4–5–6. Replacing 2–3 and 5–6 by 2–5 and 3–6 gives the single cycle 1–2–5–4–6–3–1. The number of connected components changed. In a finite simple graph in which every degree is two, each component is a cycle of length at least three. With six labels there are just these two shapes. Splitting the six people into two unordered triples gives $\binom{6}{3}/2=10$ pairs of triangles. Fix label 1 at the start of a ring and divide the orders of the other five by two for reversal, giving $5!/2=60$ rings. That accounts for all 70 labelled graphs with this degree vector. This also explains the difference between finding *some* graph with the right degrees and inferring which friendships actually occurred.

## The SK constructor

`Cons` and `Nil` are Scott lists, `FoldList` is their right fold, `N` and `P` are the successor and saturating predecessor on Church naturals. `Pair x y` accepts a selector, with `K` selecting x and `0 = K I` selecting y. `Le` returns a selector testing ≤. Brackets abstract variables into S and K; a repeated name such as `Place Place` supplies recursion. The definitions below describe the same closed terms as the [experimental source](degree_lists.py).

```text
Tags := [w] FoldList ([dft] Cons (Pair d t) (f (N t))) (K Nil) w 1
Lower := [a] Pair (P (a K)) (a 0)
Place := [gxl] l ([yt] Le (y K) (x K) (Cons x l) (Cons y (g g x t))) (Cons x l)
Insert := Place Place
Sort := FoldList Insert Nil
IsZero := [n] n (K 0) K
Some := [xch] c x
Done := [lc] c l Nil
Debit := [flc] l ([at] IsZero (a K) 0 (f t ([rq] c (Insert (Lower a) r) (Cons (a 0) q)))) 0
Pay := [n] n Debit Done
Star := [vqhfz] FoldList ([jt] f v j t) (h f z) q
Round := [gl] l ([dt] IsZero (d K) (Some 0) (Pay (d K) t ([rq] g g r ([h] Some (Star (d 0) q h)) 0))) (Some 0)
Net := [w] Round Round (Sort (Tags w))
Scan := [wfzh] Net w ([g] g f z) h
```

`Tags` numbers the vertices before sorting. `Pay` consumes distinct candidates, checking positivity before lowering each degree. Its success continuation receives both the sorted residual row and the list of chosen labels. An impossible payment returns the failure selector `0`. The successful empty graph is `Some 0`: the outer selector marks success, the inner zero folds zero edges. `Star` extends a graph action with edges from v to the chosen labels; that graph can then accept a new rule for measuring it. A label still identifies its input vertex after every sort. The vertex set is the input label range 1 through n. The returned graph action stores its edges. To recover isolated vertices, retain n alongside this action. In particular, zero people and three people with no friendships yield the same empty edge action. The host only encodes the input and reads the resulting list of endpoint pairs. It does not pick any edges for the SK constructor.

## Independent checks

Run `python3 -B research/degree_lists.py`. The reference enumerator groups every labelled simple graph through six vertices by its degree vector. A separate greedy implementation checks all sorted bounded degree lists in this range, including all unrealizable ones. Through five vertices a search by legal switches visits exactly each independently enumerated labelled realization class. Two SK reducers recover full labelled edge lists or rejections and compare them with the independent construction, including unsorted, empty and out-of-range inputs. Each SK observation has a budget of 500,000 reductions. A budget failure is an unknown result. The general existence and connectivity statements follow from the switch proof above.

The extended SK run covers all 638 sorted bounded rows through size six. The largest observation took 38,123 reductions. To repeat it from the repository root, run `PYTHONPATH=research python3 -B` and enter the following block.

```python
from itertools import combinations_with_replacement
from degree_lists import degrees_of, realize, sk_edges

peak = 0
for n in range(7):
    for ascending in combinations_with_replacement(range(n), n):
        row = ascending[::-1]
        edges, steps = sk_edges(row)
        assert edges == realize(row)[0]
        assert edges is None or degrees_of(edges, n) == row
        peak = max(peak, steps)

assert peak == 38123
```

[Worked example](../book/en/natural-numbers.md#can-everyone-have-the-requested-number-of-friends) · [Interactive friendship graphs](https://tertiozhang.github.io/algebra-in-sk/#numbers/degree-lists)
