# How short can a ring containing every word be?

Choose an alphabet of q labelled symbols and a positive width k. A ring has one starting position per written symbol. Read k symbols clockwise at each position, continuing across the seam as many times as needed. To contain all q^k words, the ring must have at least q^k positions. Equality means each word appears exactly once. Rings attaining the bound are called de Bruijn cycles. Rotating the starting position gives the same ring; reversing the direction or renaming letters is a separate operation. [De Bruijn's original binary construction and enumeration (1946)](https://pure.tue.nl/ws/portalfiles/portal/4442708/597473.pdf)

## Overlap turns words into edges

Use the words of length k−1 as vertices. An edge labelled by the word of length k goes from its prefix of length k−1 to its suffix of that length. ABA, for example, goes from AB to BA. Each vertex has q incoming and q outgoing edges. Appending the symbols of any destination reaches it in k−1 steps. For k=1 the sole vertex is the empty word, with q distinct loops.

A closed walk taking every edge exactly once is an Euler tour. Write down just the letter appended at each step. On repeating the tour periodically, the last k−1 letters at each position give its vertex, so the cyclic windows give precisely the edge labels. Conversely each ring attaining the bound gives such a tour. This correspondence includes edges across the seam. It shows where the compression comes from: two consecutive k-letter words share k−1 positions.

## Which local orders work?

Choose a root (the all-zero word) and give each vertex an ordered list of its outgoing edges. Follow the next unused edge until the current list is exhausted. Each step consumes an edge, so the walk terminates. Balance forces it to stop at the root: a stop elsewhere would require one more arrival than departure at a vertex that already used all its departures.

**Last-exit criterion.** This walk takes every edge exactly when repeatedly following the last listed edge from each nonroot vertex eventually reaches the root. The arrows used in this test form a directed spanning tree pointing toward the root. The root's own last edge plays no role in the test.

For necessity, consider a complete tour and record the last departure time of each nonroot vertex. If the last exit from u reaches a nonroot v, the walk must subsequently leave v. Last-departure times strictly increase along these arrows, so they cannot form a cycle away from the root.

For sufficiency, suppose a closed walk stopped early. The unused edges are balanced at every vertex, since we subtracted a closed walk from a balanced graph. A vertex with an unused departure still has its last exit available. That unused edge leads to a vertex with an unused arrival, hence an unused departure. Following the designated last exits would carry this property to the root. But the root has already exhausted its outgoing edges. This contradiction proves completeness. [Van Aardenne-Ehrenfest and de Bruijn, *Circuits and trees in oriented linear graphs* (1951)](https://pure.tue.nl/ws/files/3311129/597493.pdf)

In particular, reserve the symbol zero for last at every nonroot vertex. After at most k−1 such shifts, the context consists entirely of zeros. All orders of the earlier exits are therefore safe. Uniform descending order is one deterministic construction for every q≥1 and k≥1. Uniform ascending order for q=2, k=3 instead uses only AAA, AAB, ABA and BAA. Its last edge at BB is the loop BBB.

## Counting the rings

Let r=k−1 and m=q^r. Label one edge in every tour as the first by rotating until the all-zero k-letter word is first. Its starting vertex is the root, and its appended letter is zero. For each tree of last exits into that root, order the other q−1 outgoing edges freely at each nonroot vertex. At the root keep the distinguished first edge fixed and order the other q−1 freely. The criterion proves that each choice produces a tour. Reading the order of actual departures recovers the choice. Thus the number of rings is the number of rooted trees times $((q-1)!)^m$.

Here is a short derivation of the tree factor. Let A be the adjacency matrix, counting loops and edge multiplicities, and put L=qI−A. Delete the root row and column of L. Each remaining row is a sum of vectors $e_u-e_v$, one per outgoing edge u→v, with the root coordinate omitted. Multilinearity expands the determinant into one term for each choice of an exit at every nonroot vertex. If the chosen exits form a cycle, its rows sum to zero. If all exits lead to the root, ordering by distance to the root makes the matrix triangular with diagonal entries one. The determinant therefore counts precisely the desired trees. This is the directed matrix-tree argument specialized to this graph.

There is exactly one r-step walk from any context to any other: append the destination word. Thus $A^r$ is the all-ones matrix. Each row and column of A sums to q. On the subspace of vectors whose coordinates sum to zero, A is nilpotent, so $\det(tI+L)=t(t+q)^{m-1}$. The coefficient of t is the sum of the m principal cofactors of L. They are equal: L has rank m−1 and both its left and right kernels are spanned by the all-ones vector, so its adjugate is a constant multiple of the all-ones matrix. Each root consequently has $q^{m-1}/m$ trees. For m=1 the empty tree contributes one directly. Combining the factors gives

$$\frac{(q!)^{q^{k-1}}}{q^k}.$$

For two symbols there are 2 rings at width three and 16 at width four, up to rotation. At width three the two representatives beginning with AAA are AAABABBB and AAABBBAB. For three symbols at width two there are 24 rings.

## The SK constructor

The inputs of `Ring q n` are positive Church numerals for alphabet size and word width. Its output is a Scott list of exactly q^n appended symbols, with the final position joined back to the first by the reading convention. Inside the constructor, v is the index of a context over the chosen alphabet, m is the number of contexts and a is the appended letter. The new context index is (qv+a) modulo m. This numbering indexes words over *any* finite alphabet of size q. The list at each context records the still-unused exits. The SK walk produces its next list element before its recursive call and consumes one card at a time.

```text
Here := [bcz] b ([rh] r ([et] e ([aj] c a j (Cons t h))) z) z
There := [fbcz] b ([rh] f h ([ajt] c a j (Cons r t)) z) z
WalkStep := [gbv] v There Here b ([ajt] Cons a (g g t j)) Nil
Walk := WalkStep WalkStep
Shift := [qmva] Div (Plus (B q v) a) m Right
Bank := [qml] FoldList ([rhv] Cons (Map ([a] Pair a (Shift q m v a)) r) (h (N v))) (K Nil) l 0
Run := [qml] Walk (Bank q m l) 0
Down := [n] n ([fd] Cons (P d) (f (P d))) (K Nil) n
Uniform := [qm] Run q m (m (Cons (Down q)) Nil)
Ring := [qn] Uniform q ((P n) (B q) 1)
```

`Here` takes the first card of the first drawer; `There` skips a drawer and restores it after a deeper update. On success they pass the letter, destination and revised bank to the continuation c. Empty drawers return z. `Walk` emits one letter on success and ends the list on exhaustion. `Shift` reads the remainder from the project's division term with `Right = S K`. `Bank` numbers contexts from zero and pairs each requested letter with its computed destination. `Run` accepts an explicit table of local permutations. `Uniform` supplies identical descending rows; `Ring` also computes the table size in SK. A short walk with a different table is evidence against that table, while the general construction still attains the bound.

## Reproduce the checks

Run `python3 -B research/word_rings.py`. Host checks enumerate all local order tables for (q,k) in (1,4), (2,1…5), (3,1…2) and (4,1). Each complete walk is checked by its cyclic windows, canonically rotated and compared against the tree count. A separate enumeration of the 256 binary strings of length eight recovers the two rings without using the graph construction. Two SK reducers read all 16 binary width-three tables and seven runs of the closed constructor, including a one-letter alphabet and width one. They check the resulting Scott lists by observing each Church symbol with fresh variables. Each observation has a limit of 500,000 steps. The general proofs above apply beyond these finite tests.

[Source](word_rings.py) · [Worked SK expressions](../book/en/natural-numbers.md#can-eight-letters-contain-every-three-letter-word) · [Change the local orders](https://tertiozhang.github.io/algebra-in-sk/#numbers/word-rings)
