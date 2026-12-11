# A labelled tree as a word of numbers

Take a finite, undirected tree on the fixed labels 1 through n, with n ≥ 2. Two trees are equal when they have the same unordered pairs of endpoints. Vertex renaming can change a tree. A word records n−2 labels in order, with repetitions allowed. The project reconstructs the classical Prüfer correspondence in both directions as closed SK terms. The code is short in **number of label slots**. Its length after expanding every symbol into S and K depends on the choice of numerals and lists. [Moon, *Counting Labelled Trees*, §2.1](https://www.math.ucla.edu/~pak/hidden/papers/Moon-counting_labelled_trees.pdf#page=7) · [Knuth, *Another Enumeration of Trees*](https://doi.org/10.4153/CJM-1968-104-8)

## How the word recovers the edges

Remove the smallest leaf, record its neighbor, and repeat until one edge remains. For each vertex v, exactly one incident edge survives until v itself is removed or the final edge is reached. Every other incident edge is removed with a neighbor and contributes one copy of v to the word. The degree of v therefore equals one plus its multiplicity. The same argument applies after every removal.

To decode, start with all labels in increasing order. Choose the smallest live label missing from the entire remaining word, connect it to the first entry, remove the chosen label and consume the first entry. Two more labels are live than there are entries, so an absent label always exists and differs from the first entry. At the end connect the two survivors. Working backwards attaches one new leaf to a tree at each step. Its degrees are one plus the suffix counts, so the next leaf chosen by the encoder is precisely the one just restored. This proves the two procedures inverse, including the empty word when n = 2. For n = 1 the single tree has degree zero and is outside the stated encoding.

There are n choices in each of n−2 places. Hence there are n^(n−2) labelled trees. Prescribing ordered degrees d₁,…,dₙ asks for a word with cᵢ = dᵢ−1 occurrences of label i. Such a word exists exactly when all cᵢ are nonnegative integers of sum n−2. The number of different words is M = (n−2)! / ∏ cᵢ!. This is a count of labelled trees with the degree assigned to each particular vertex.

## A single edge among all reorderings

Fix distinct labels i and j and a feasible degree list, with n ≥ 3. Exactly **M(cᵢ+cⱼ)/(n−2)** of its trees contain the edge ij. This counts the whole family from two letter frequencies. Testing adjacency in one particular tree still depends on the order of its word.

If cᵢ+cⱼ = 0, the two vertices are leaves. An edge joining them would form a separate component. Otherwise contract the marked edge into one vertex of degree cᵢ+cⱼ, leaving the other degrees intact. There are (n−3)! / ((cᵢ+cⱼ−1)! ∏_{v≠i,j} cᵥ!) contracted trees. To split the vertex again, choose cᵢ of its cᵢ+cⱼ distinguishable neighbors for i, attach the rest to j, and put ij back. Contraction and splitting undo one another. Multiplying by the number of ways to choose those neighbors gives the formula. When n = 2 the only tree contains its only possible edge.

For example, on five labels the word 112 gives degrees (3,2,1,1,1). Its three arrangements are 112, 121 and 211. Exactly two trees contain edge 1–3. The words 112 and 211 have the same counts and different adjacency, ruling out reconstruction of an individual tree from the counts alone.

## SK representations

Labels are positive Church numerals and the word and ordered live labels are Scott lists. `Tree labels word` accepts an edge handler and a seed. Giving it a constructor builds the edge list. Giving it a handler that adds one per edge counts connections. `Take` chooses the first live label absent from the current suffix and passes the leaf and remaining list to a continuation. The [textbook](../book/en/natural-numbers.md#can-three-labels-describe-a-whole-tree) gives the bracket abstractions for the decoder and the frequency readers.

For the inverse, represent edge ab by `Pair a b := [h] h a b`. Rebuilding the input edge list in any order and reversing either endpoint pair must give the same word. The following are local definitions using the textbook's equality selector, successor N, predecessor P and list fold.

```text
Incident := [v] Fold ([pt] p ([ab] Eq v a (N t) (Eq v b (N t) t))) 0
Leaf := [ul] Fold ([vt] Eq (Incident v u) 1 v t) 0 l
CutStep := [gvuc] u ([pt] p ([ab] Eq v a (c b t)
    (Eq v b (c a t) (g g v t ([yr] c y (Cons p r)))))) Nil
Cut := CutStep CutStep
Strip := [ltu] Cut (Leaf u l) u ([vr] Cons v (t r))
Length := Fold (K N) 0
Write := [lu] (P (Length u)) (Strip l) (K Nil) u
```

`Incident` counts edges touching v. `Leaf` selects the first label with exactly one incident edge. After a vertex has been removed its count is zero, so the original label list can be reused. `Cut` removes the selected edge and passes its opposite endpoint and the other edges to its continuation. With E edges, E−1 removals leave the last edge unwritten. Both directions assume a valid tree or a word of the stated length on the given labels. The smallest-leaf rule and the algorithms were supplied by hand. The reducer executes their SK expansions.

## Reproduction

Run `python3 -B research/prufer_trees.py`. An independent enumeration examines all 3,237 possible edge sets of size n−1 for 2 ≤ n ≤ 6. Leaf stripping discards disconnected or cyclic candidates. The remaining 1,441 trees match all 1,441 words one for one. Across every degree list the experiment also checks the incidence count of every possible edge (n ≥ 3). These finite checks are separate from the proofs above.

Two reducers replay every word through four labels, plus three longer examples. They read actual edges, recover the word from reordered edges, and check numerical readings. Three further cases feed the decoder's output directly into the SK encoder. All 252 observations terminate within 133,874 steps, with a limit of 500,000 per observation. The web demonstration runs both conversions and calculates both the degree-family size and its exact edge count in SK. To count distinct words, insert the next letter in each available slot and divide by the number of identical copies that can be erased. JavaScript draws the returned edges. [Run the five-label example](https://tertiozhang.github.io/algebra-in-sk/#numbers/prufer-trees)
