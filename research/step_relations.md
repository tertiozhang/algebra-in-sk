# When can two anonymous decks first disagree?

[Try the six-card example](https://tertiozhang.github.io/algebra-in-sk/#numbers/step-relations) · [Code](step_relations.py) · [Reading products in SK](step_balance.md)

Keep the letters of the cards. A deck is the undirected prime-step graph of a finite, divisor-closed set of distinct positive integers. A reading is **any** assignment realizing exactly this graph with those promises. For each k compare two lists of k letters, with repeats allowed. Answer yes if the products are equal in **every** reading of the deck, including when the products have no cards.

**For every m ≥ 3 there are two such graphs on the same letters whose answers agree on every comparison with fewer than m factors per side, but differ at m.** The comparison is of these yes/no answers. The graphs themselves are visible and different. One could use their edges to tell them apart immediately. We make no claim about two complete binary multiplication tables. A known associative operation on a closed carrier determines all of its iterates.

## A small separation

| | A | B | C | D | E | F |
|---|---:|---:|---:|---:|---:|---:|
| I, first unit | 1 | 2 | 3 | 4 | 6 | 9 |
| I, other unit | 6 | 2 | 3 | 4 | 1 | 9 |
| II | 1 | 2 | 3 | 5 | 6 | 7 |

These are all the readings up to prime names, by the [rooted decoder](step_origins.md) or the argument below with two coordinates. Of the 21 two-card multisets, only AE and BC are distinct lists that balance in either deck. With a third card, multiply this law by any of the six letters. All six resulting laws are common. Only deck I has the additional equation

```text
B B F = C C D.
```

In deck I both products are 36. In deck II they are 28 and 45. [SK Merge and Same](step_balance.md) check all 210 unordered comparisons of distinct pairs and all 1,540 comparisons of distinct triples on each graph. The third-order equation cannot follow from the common second-order data even if one assumes a commutative cancellative ambient monoid. Deck II provides a countermodel.

## Six cards are minimal for losing information beyond order two

Stay entirely inside deck I. Exchange D and F. This involution leaves the sole nontrivial pair relation AE = BC untouched, so it preserves every two-card comparison in both directions. But it sends BBF = CCD to BBD = CCF, where 16 differs from 81. In the [interactive comparison](https://tertiozhang.github.io/algebra-in-sk/#numbers/step-relations) select BBD and CCF to see the effect in deck I. The script also implements the permutation itself in SK, by applying each six-way selector to the six selectors in order A, B, C, F, E, D. The answer is yes, no, yes on successive applications starting from the original lists.

Here is a finite minimality check that handles **all** longer lists at once.

1. Make one column per letter. Start each with 1, followed by its prime exponents in each admissible rooted reading, concatenated. Prime names do not matter, since a common permutation of coordinates changes no equality. Let M be this integer matrix.
2. A difference of letter multiplicities z represents a guaranteed equation exactly when Mz = 0. The first row enforces equal lengths. Conversely split any integer kernel vector into positive and negative parts to obtain lists. Integer vectors span the rational kernel by clearing denominators.
3. For every pair of two-letter lists with matching column sums, take the difference of their count vectors. It suffices to compare each to the first list with that sum. Their rational span P is a subspace of the kernel. If the dimensions coincide, all longer answers are determined by the two-letter answers. This tests linear implication over exponent vectors. It does not require a derivation by local swaps within a fixed list length.
4. Enumerate all downward closed exponent sets of each size with active axes named. The [generator](step_origins.py) starts with zero and all unit vectors, then adjoins later nonunit vectors in lexicographic order once all predecessors are present. Every ideal occurs because predecessors are lexicographically earlier. No enumeration of card names is needed since column permutations preserve both dimensions. The [rank check](step_relations.py) uses integer elimination.

| Cards | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Named-axis ideals | 1 | 1 | 2 | 5 | 13 | 39 |
| Positive dimension gap | 0 | 0 | 0 | 0 | 0 | 1 |

The unique six-card exception is the exponent triangle `i+j ≤ 2`, precisely deck I. Its gap is one. For at most five cards, any two decks with identical two-card answers have identical P and hence identical answers at every order. The same argument applies to permutations within one deck. This computer-assisted minimum is for the stated class of anonymous divisor-closed decks.

## Constructing the two graphs

Take d = 2m positions in a circle, indexed modulo d. The same letters in both graphs are vectors x with entries 0, 1, 2. Include

* all vectors of zeros and ones,
* all vectors with exactly one 2, at i, whose preceding entry at i−1 is zero, and arbitrary zeros and ones elsewhere.

There are (4+d)2ᵈ⁻² cards. Use the following coordinates as exponents of distinct primes.

**Graph I.** Use x as written. Decrementing a positive coordinate keeps the vector in the deck.

**Graph II.** Use two separate primes per position. At position i use neither for 0, the first for 1 and the second for 2. Deleting any present prime sets that position to 0, so this deck is also divisor closed. The second prime changes the step 1—2 to 0—2.

### Identifying all possible units

For an edge, the two sets of vertices closer to each endpoint are intrinsic to the graph. In exponent coordinates the half away from the unit is the set with one exponent at least a specified level. This follows from [the distance formula](step_origins.md). Such halves on the same axis are nested. Halves on different axes are incomparable because the corresponding pure powers are present. Consequently **two away halves containing the same third away half must be comparable**, as must two away halves contained in the same third one.

For graph I write Uᵢ = {x with xᵢ ≥ 1} and Vᵢ = {x with xᵢ = 2}. These are halves of the two successive edges on the pure i-axis. Suppose a proposed unit r has rᵢ positive. Then rᵢ₊₁ cannot be 2. The complement of Uᵢ and the set Vᵢ₊₁ are both away halves. If rᵢ₊₁ were 0, Uᵢ₊₁ would also be an away half. But both the complement of Uᵢ and Uᵢ₊₁ contain Vᵢ₊₁, and they are incomparable (use the all-zero and all-one cards). This is impossible. Hence rᵢ₊₁ = 1. Going around the circle forces every entry to be 1.

The zero unit works by construction. For the all-one unit use

```text
yᵢ = [xᵢ = 0] + [xᵢ₊₁ = 2].
```

Here brackets denote 1 for true and 0 for false. This sends the deck to the same construction with the circular direction reversed. A 2 at i in y requires yᵢ₊₁ = 0. The inverse is xᵢ = [yᵢ = 0] + [yᵢ₋₁ = 2]. Changing xᵢ between 0 and 1 changes only yᵢ by one. Changing it between 1 and 2 changes only yᵢ₋₁ by one. The inverse has the same property. The two roots therefore work, and the rooted decoder leaves only prime renamings.

For graph II every prime tag is incompatible with at least two others. A first tag excludes its own second tag and the next second tag. A second tag excludes its own first tag and the preceding first tag. If a proposed unit included a tag, the two incompatible tag halves would both lie inside its complement and be incomparable, again impossible. Only the zero unit works.

### Why no shorter equation can distinguish them

Use Δ for a sum over the left list minus the same sum over the right. Set

```text
aᵢ = Δ[xᵢ = 2],      bᵢ = Δ[xᵢ = 1].
```

Graph II says yes precisely when aᵢ = bᵢ = 0 everywhere. Graph I in its zero reading requires 2aᵢ + bᵢ = 0. Because the lists have the same length, this implies Δ[xᵢ = 0] = aᵢ. The other reading therefore requires

```text
aᵢ + aᵢ₊₁ = 0    for every i.
```

Thus any difference between the graphs requires a nonzero alternating vector. At m positions the left list must have at least one extra 2. Since each card has at most one 2, at least m cards are needed. The same argument applies to the right list. This rules out **every** shorter difference.

### A witness at exactly m

For each i let Tᵢ have a 2 at i, ones at i+1 and i+3, and zeros elsewhere. The assumption m ≥ 3 ensures neither 1 lands on the forbidden predecessor. Use all even Tᵢ on one side and all odd Tᵢ on the other. Each position has one 2 on one side and two ones on the other. Both readings of graph I balance, but the separate primes of graph II distinguish the products. This completes the proof.

## A single deck and one operation that stops preserving the laws

There is a sharper way to state the separation. For any m ≥ 3 one deck admits an involution that preserves **all** guaranteed equations of order less than m in both directions and breaks one of order m.

Take the Cartesian product of the two graphs, using disjoint primes. Its vertices are pairs (p,q) of letters. Keep only the edges that move exactly one component by one step. In any valid reading with unit (r,s), the slice through (r,s) obtained by fixing the second coordinate to s is divisor closed. Every divisor of a card in the slice lies on a shortest path from the unit to that card, and no such path can change the second coordinate. The other slice works the same way. Thus r and s are admissible units in their own graphs. Conversely any two such choices give a product reading using disjoint primes. By [uniqueness for a fixed root](step_origins.md), these exhaust the readings up to prime names.

A product equation is guaranteed precisely when both projected equations are guaranteed. The involution τ(p,q) = (q,p) therefore preserves all shorter equations. For the separating equation put the lists in the first component and use one fixed letter throughout the second. After the swap the second component fails. This is a symmetry of the short-equation data. It need not preserve the prime-step edges.

In the six-card example the product deck has 36 cards. The host decoder finds two unit choices and 400 classes of two-card products among 666 lists. The permutation carries each entire class to another class and back. To implement τ in SK, store two letter selectors in a Church pair. Use each selector to fetch the corresponding distance card **after** choosing its component.

```text
Pair := [abg] g a b
Swap := [pg] p ([ab] g b a)
      = S B (K (S (L (S (K K) S)) (K K)))     with L = S (K S), B = L K

(B,A) (B,A) (F,A) = (C,A) (C,A) (D,A)
```

The program checks one and two swaps on all 36 inputs and feeds the unobserved SK results directly to both product tests. The displayed equation gives yes, no, yes after zero, one and two swaps.

### Why the ambiguity matters

For a single fixed arithmetic on a divisor-closed set, all equal-length product identities follow from the two-card identities with padding and cancellation. Each step `y = xp` gives `y·1 = x·p`. Add a sufficient number of unit cards to both sides and use such equalities repeatedly until only prime and unit cards remain. Equal products have the same prime multiset. The numbers of remaining unit cards agree too, so cancel the padding.

With several readings the necessary two-card identities may depend on the reading. Keeping only the identities common to all readings can discard the intermediate steps in every such derivation. This is the information loss exploited above.

## Evidence and interpretation

The construction and proof are external mathematics. The program explicitly builds both graphs, checks the reversed labeling and uses the graph decoder to enumerate every possible origin for the six-card example and for m = 3, 4. On the 160-card example it groups all 12,880 pair lists and 695,520 triple lists by exact exponent signatures. The 5,103 pair classes agree. Exactly one of the 71,841 triple classes in graph I splits in graph II. This grouping is done on the host using a radix larger than every component sum.

For m = 3, 4, 5, the two sides of the separating equation are fed to ordinary closed SK distance cards. For each allowed origin take the unit and the tips of its axes. The union suffices by the [distance identity](step_balance.md). SK folds Merge on both sides and applies Same to these readings. It accepts the first graph and rejects the second on decks of 160, 768 and 3,584 cards. Run `python3 -B research/step_relations.py`.

In additive notation, preserving all sums of a given length in both directions is the familiar notion of [Freiman isomorphism of that order](https://people.maths.ox.ac.uk/greenbj/papers/additive-combinatorics.pdf#page=41). Concatenating exponent rows over all admissible roots puts our question in that language. The extra requirement here is realization by divisor-closed graphs with the universal reading convention. We make no claim of priority. A practical consequence for SK search is precise. Caching a single representative by answers to all short questions can lose distinctions on longer products. Cache the scope along with the answers.
