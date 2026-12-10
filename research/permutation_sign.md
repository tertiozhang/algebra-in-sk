# How many crossings survive composition?

[Try the block interchange](https://tertiozhang.github.io/algebra-in-sk/#numbers/permutations) · [Beginner lesson](../book/en/natural-numbers.md#how-many-pairs-change-order) · [Reproduction](permutation_sign.py)

## An action on arguments

Fix an arity n. A router P for a permutation π takes a receiver h and then n arguments. It passes them on as h x_{π(1)} … x_{π(n)}. The domain consists of such routers, with arbitrary arguments and receivers. We compare the induced position maps, tested with fresh distinct labels. This is neither equality of SK trees nor a claim about untested terms that happen to imitate the example rows.

`B := S (K S) K` gives `B p q h →* p (q h)`. For routers P and Q of the same arity, B P Q represents π ∘ σ, where Q represents σ. To see the order, P first gives its reordered arguments to Q h. Q then selects positions σ(i) in that row, hence the final index π(σ(i)). Composition is well defined on these position maps. I acts as the identity.

There is a second reading of the **same** expression. In `B p h x →* p (h x)`, the first argument x stays in place and p acts on the remaining arguments. The arity has grown by one. Thus `i B Swap` interchanges positions i+1 and i+2 for any Church numeral i, with any later arguments passed through.

```text
Swap   := [hxy] h y x
Push   := [p] B Swap (B p)
Slide  := [n] n Push I
Across := [np] B (B p) (Slide n)
Block  := [mn] m (Across n) I
```

Slide n moves the first argument past n others. Inductively, swap the first two and then slide the second past the remaining n. To exchange a block of m+1 with a block of n, keep one argument in front while interchanging the remaining m with n, then slide that first argument past the n. With zero iterations I works. These inductions show that the two internal orders are preserved.

## Read the result without a history

Use the [list constructors and fold](partitions.md), [three-way choice C](number_choice.py), Church addition A, successor N and the zero test Z. The brackets are compiled with [SK abstraction](clock_bit.py).

```text
End    := [h] h Nil
Take   := [ghx] g (B h (Cons x))
Feed   := [ghx] g (h x) (N x)
Row    := [np] n Feed K (p (n Take End I)) 1
Tick   := [xyu] C x y u u (N u)
Head   := [gxt] A (Fold (Tick x) 0 t) (g g t)
Scan   := [gt] t (Head g) 0
Inv    := [np] Scan Scan (Row n p)
Parity := [np] Inv n p Z 0
```

Applying Take n times to End gives a collector. Given h and n labels it passes their list to h. Each Take replaces h by the composition of h with prepending the current label. Applying Feed n times to K supplies n consecutive labels starting at 1. Row thus makes a list **in order**. Unlike the previous partition experiment, sorting would erase the information being measured.

Tick increments only when the label on the left exceeds the one on the right. The fold counts such pairs starting with the current head. Scan adds the count for the tail, so every reversed pair is counted exactly once. Iterating Z from zero once per inversion returns 0 for even and 1 for odd. No swap counter enters this calculation.

With m+n labels a block interchange reverses exactly the mn pairs in different blocks. Consequently `Inv (A m n) (Block m n)` and `B m n` give equal Church readouts. The former counts reversed pairs in a permutation. The latter composes iteration to compute multiplication. This equality concerns observations with f and x, not literal SK syntax.

## What can a commutative group remember?

An adjacent swap changes the inversion count by one in absolute value. It changes only the relative order of that pair. A swap of positions at distance d takes 2d−1 adjacent swaps, moving one entry d places and the other back d−1. Thus every transposition flips parity. Sorting adjacent inversions removes one inversion per swap, proving both generation by swaps and minimality of the inversion count for adjacent swaps.

Any swap history from the identity has the same parity as the final inversion count. Concatenation of histories gives addition modulo two. Equivalently sign, defined as (−1) to the inversion count, is multiplicative. Compare [Keith Conrad, The Sign of a Permutation, Theorems 2.1, 2.10 and 4.1](https://kconrad.math.uconn.edu/blurbs/grouptheory/sign.pdf). The following standard argument works with any abelian target group.

Let n ≥ 2. Suppose H sends permutations into an abelian group and preserves composition. Every transposition is obtained from every other by relabelling, so is a conjugate. Then H(gτg⁻¹) = H(g)H(τ)H(g)⁻¹ = H(τ). All swaps therefore have the same image t, with t² equal to the identity. A product of k swaps goes to t^k. Hence **every such H factors through parity**. The trivial map can forget even that distinction. Parity itself retains it. This statement requires composition preservation. An arbitrary statistic such as the exact inversion count need not satisfy it.

With repeated labels, distinct permutations can give the same visible row. On [a,a] both I and Swap return [a,a] but their parities differ. In general swapping any repeated pair leaves the visible input unchanged and reverses parity. Distinct positional labels eliminate this ambiguity.

## Checks and limits

Run `python3 -B research/permutation_sign.py` and `node research/check_symbols.js`. Construction and proofs are manual. The closed terms Swap, Block, Row, Inv and Parity contain 10, 61, 124, 722 and 747 S/K leaves. The integer mn and the final row are never supplied to the block reader. The page draws the lines from the observed row and separately reads the product.

Two independent normal-order reducers check all 24 permutations on four positions and all 576 ordered compositions, comparing the action on fresh labels and using cycle counts for an independent parity prediction. The prediction follows because a cycle of length j is a product of j−1 swaps. Further checks cover 25 block sizes with 0 ≤ m,n ≤ 4, the two repeated labels and a reversal. JavaScript checks the same block sizes and all 121 sequences of up to four adjacent swaps on four positions. Observations use a 500,000-contraction budget. Exceeding it means unknown. These finite tests support the implementation. The arguments above apply to all finite arities under the stated hypotheses.
