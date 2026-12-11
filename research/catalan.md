# Three readings of a Catalan shape and the cost of finding it

[Flip a diagonal](https://tertiozhang.github.io/algebra-in-sk/#numbers/catalan) · [Short SK definitions](../book/en/natural-numbers.md#can-three-positions-reveal-all-the-brackets) · [Source](catalan.py) · [中文证明](../研究日志.md#L8019)

A row of n letters has a fixed order and an unknown full binary grouping. One experiment puts 0, 0 and 1 on three chosen leaves in that order, with blanks elsewhere. The binary operation drops blanks and applies NAND to two active values. We observe just the final value. How many such experiments identify the grouping?

* A fixed list works **if and only if** it covers every pair of nonadjacent endpoints with some middle position. The minimum is $(n-1)(n-2)/2$.
* Choosing a triple after seeing previous answers takes at most $2n-5$ questions for $n\ge3$ with a stack. Exact decision-tree search at n = 8 gives 10 in the worst case, compared with 11 for the stack and 21 for a fixed list.

These statements assume noiseless answers, known leaf order and unrestricted access to the specified triples. They do not bound experiments using more active values, other observations or inspection of the SK source.

## A tree is an instruction for combining results

Take `Leaf = K I` and `Fork x y b z = b (x b z) (y b z)` in the sense of SK reduction on arguments. Each tree consumes the operation b and leaf value z. With multiplication and z = 2 all trees give the same power of two for fixed n. Change b and z and the tree can describe its own shape or act on a list of different inputs.

**Balanced words.** A leaf emits nothing. An internal node emits an opening bracket, the left word, a closing bracket and the right word. Splitting at the close matching the first open uniquely recovers both children. `Word` uses functions waiting for the remainder of the word. Its inverse `Parse` scans from the right starting with one leaf. A close pushes a leaf and an open replaces the top two trees by their fork, first popped on the left. More precisely, processing a tree word with a fresh leaf on top replaces it by the tree and preserves the stack below. This follows by induction, processing the right word first. The reader assumes a valid balanced word.

**Triangulations.** Number a convex polygon's vertices 0 through n. Leaf i is side (i,i+1). A node spanning leaves i through k−1 with split j contributes triangle (i,j,k). Conversely the triangle touching base (i,k) determines j and the two subproblems. For n = 1 we use an empty diagram. For n ≥ 2 this pairs groupings with triangulations of a labelled polygon with fixed base. Counting balanced words with n−1 pairs gives the Catalan number $\binom{2n-2}{n-1}/n$. For example, reflecting a prefix up to the first excess close pairs bad words with words having n opens and n−2 closes.

**A compact record.** Credit each triangle to its least vertex. Only vertices 0 through n−2 can receive credit. Every opening bracket for a node with first leaf i occurs after exactly i closes, by induction on the two child words. Thus the credits are the lengths of the runs of opens before successive closes. `Fans` counts these runs and `Unfans` expands them. The valid lists have nonnegative entries, sum n−1 and each prefix sum at least the prefix length. This is the balanced-word condition. Equality of the ordered lists suffices for equality of shapes on this domain.

## What does a single flip do?

For blocks A,B,C bounded by vertices i < j < k < l, the rotation ((AB)C) → (A(BC)) replaces diagonal (i,k) by (j,l). Triangles (i,j,k) and (i,k,l) become (i,j,l) and (j,k,l). One credit moves from i to j. The converse needs care. The valid vectors [2,1,0] and [1,1,1] differ by one transfer but share no pentagon diagonal, so a single flip cannot connect them.

Here is the exact rightward rule for a vector x. Let H₀ = 0 and Hᵢ₊₁ = Hᵢ + xᵢ − 1 be the height after each close. Move a credit from i to a later j precisely when

```text
Hⱼ > Hᵢ    and    Hⱼ < Hₖ for every i < k < j.
```

A rotation needs a node with an internal left child. These two opens are consecutive in run i. The child's matching close leaves the height above Hᵢ and below every intervening close. Conversely those inequalities put the matching open in run i with a preceding open there. Moving one open just past that matching close writes the rotated word, increasing run j. The geometric flip, tree rotation and height rule can thus check one another.

## What a triple sees

A blank is a two-sided unit, including when paired with itself. The other two elements are tagged Church numbers 0 and 1. They combine by `Nand x y = x (y 0)`. The tags keep a blank distinct from an active zero. `Ask` supplies inputs left to right by passing the unused list to the next child. After deleting all blanks and suppressing unary nodes, three leaves i < j < k have only two outcomes.

```text
((0 NAND 0) NAND 1) = 0      ((i j) k)
(0 NAND (0 NAND 1)) = 1      (i (j k))
```

The answer is 1 exactly when j and k lie on the same side of the split separating i and k. A rotation is detected precisely when one active leaf falls in each of its three blocks. Otherwise deleting unselected leaves gives the same restricted tree on both sides.

## All minimum fixed lists

**Necessity.** For each i < k with a nonempty middle, let M group all leaves strictly between them. Put ((i M) k) and (i (M k)) into identical surrounding trees. A distinguishing triple must hit each block, so its endpoints must be i and k. Each test covers just one required endpoint pair.

**Sufficiency.** Restrict two distinct trees to a shortest consecutive interval [i,k] on which their shapes differ. If their root splits there were the same, one child would give a shorter such interval. Let the two different splits be after a and b with a < b. Deleting the first leaf must erase the difference, forcing a = i. Otherwise the two root splits would both survive. Deleting the last leaf similarly forces b = k−1. Consequently **every** i < j < k separates these trees. A single chosen middle for these endpoints suffices.

So every minimum list, disregarding order, picks exactly one middle independently for each required pair. There are $\prod_{r=1}^{n-2}r^{n-1-r}$ such lists. Six letters have 288. For four letters, `((a(bc))d)` and `(a((bc)d))` agree on abc and bcd, and either abd or acd distinguishes them.

## Choosing the next question

Reconstruct successive prefixes. The only way to add the next rightmost leaf k is to insert its parent on the previous right spine, possibly above the root. Record the left children on that spine together with their split gaps i (between i and i+1). Start at the bottom with the last leaf as the current subtree.

Ask (i,i+1,k) at the deepest remaining gap. A 0 means that this entire node stays together before meeting k. Pop the gap and join its left child to the current subtree. A 1 means that the insertion belongs inside its right side. Stop popping there. When the stack is exhausted the insertion is above the old root. In either case push the current subtree at gap k−1 and start a new current leaf k. The invariant follows because restricting to the preceding prefix deletes exactly the new leaf and its parent. After the final leaf, close all remaining gaps without queries.

There are at most n−2 positive answers and n−2 pops during queries. If all n−2 pops occur, at the final insertion the stack empties and no positive answer is needed there. Hence at most 2n−5 questions. A fully right-associated prefix of length n−1 followed by a new root attains this bound. Since each answer is binary, at least the ceiling of the base-two logarithm of the Catalan count is necessary. The stack therefore has the optimal leading term, with an additive gap at most logarithmic in n.

| Letters | Shapes | Fixed minimum | Stack worst | Optimal adaptive worst |
|---:|---:|---:|---:|---:|
| 3 | 2 | 1 | 1 | 1 |
| 4 | 5 | 3 | 3 | 3 |
| 5 | 14 | 6 | 5 | 4 |
| 6 | 42 | 10 | 7 | 6 |
| 7 | 132 | 15 | 9 | 8 |
| 8 | 429 | 21 | 11 | 10 |

The last column is a finite computation. `optimum` keeps the remaining shapes as a bit set. A singleton succeeds immediately. At depth d, a test must split the set into two nonempty parts each of size at most $2^{d-1}$. Try distinct splits, beginning with the most balanced, and require **both** subproblems to fit depth d−1. Memoize by set and depth. Start at the information bound. These reductions preserve feasibility by induction. At eight leaves 9 questions pass the information bound but fail the decision search, and 10 succeed.

For an independent check, read the tests off the polygon. The answer is 1 exactly when some diagonal (a,c) has i < a ≤ j < k < c, enclosing j and k while excluding i. Repeating the search with these signatures and ordinary sets gives the same depths at n = 8. Only 24 of the 56 possible first tests leave at most 256 shapes on each side. None of those splits works with eight more questions in both branches.

## Evidence and scope

Run `python3 -B research/catalan.py`. The host checks shapes, rotations and stack recovery through ten leaves, every minimum fixed family through six, and the endpoint witnesses and optimal depths through eight. Two independent SK reducers read 65 shapes through six leaves and 1002 triple answers. The round trip uses the actual compound term `Word (Parse (Unfans (Fans (Word t))))`. Equality of words means ordered Church readouts, without a claim that the two tree programs have identical syntax. `node research/check_symbols.js` exercises the 63 displayed shapes, 222 directed flips and all their probes. Polygon drawing, query selection and exact search are host operations. The proofs here are external to the SK interpreter.

For the classical correspondences see [Stanley, exercise 19](https://math.mit.edu/~rstan/ec/catalan.pdf#page=1) and [Cardinal, Langerman and Pérez-Lantero, figure 1](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v25i4p18/pdf/#page=2). For the general setting of reconstructing rooted trees from restrictions see [Semple](https://www.math.canterbury.ac.nz/~c.semple/papers/S03.pdf). The results above use a fixed order and the stated SK test model. No historical priority is claimed.
