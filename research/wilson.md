# When the same extra operation separates two isomorphic systems

[Interactive squares](https://tertiozhang.github.io/algebra-in-sk/#numbers/wilson) · [First steps with remainders](../book/en/natural-numbers.md#can-one-new-rule-tell-two-matching-systems-apart) · [Experiment](wilson.py)

For a finite abelian group G, write Jₐ(x) = a/x. In the examples G is the group of units modulo n, with each residue represented by its least positive integer. The same rule gives an inverse, a square-root test and a representation of a number by a unary operation.

## From a partner to a product

Each Jₐ is an involution. A fixed point is precisely a solution of x² = a. If one solution is r, all solutions form rH, where H = {x : x² = 1}. For a group of units, the inverse exists by Bézout’s identity and is unique by cancellation.

For a prime p, pair the nonzero residues using J₁. The only fixed points satisfy (x−1)(x+1) = 0 in the field. For odd p these are 1 and −1. Each other pair contributes 1, so (p−1)! ≡ −1 modulo p. For p = 2 this holds directly. Conversely, if n > 1 is composite, a proper divisor greater than one divides both (n−1)! and n, ruling out remainder −1. This proves [Wilson’s theorem and its converse](https://ocw.mit.edu/courses/18-781-theory-of-numbers-spring-2012/de23a8d881a615303f6d4fa665669dc9_MIT18_781S12_lec4.pdf#page=3).

For odd p switch to Jₐ. Write m = (p−1)/2. A nonsquare gives m ordinary pairs, so aᵐ = −1. A square has two roots r and −r, whose product is −a. The other m−1 pairs then give −aᵐ = −1. This recovers [Euler’s criterion](https://www.math-cs.gordon.edu/ntic/ntic2021/section-euler-crit.html).

Over a composite modulus, the product of the units need not be the factorial. In any finite abelian group, inverse pairs reduce the product to the product of H. If H has two elements, only its nonidentity element remains. If |H| ≥ 4, pair h with zh for a fixed nonidentity z in H. Each pair contributes z and there are an even number of pairs, since H is a vector space over the two-element field. The result is 1. Modulo 15, H = {1,4,11,14}. All eight units have fourth power 1, but only 1 and 4 occur as squares. The half-order test has lost the distinction.

## Operations as numbers

Let R = J₁. The SK term `Join := [jfgx] f (j (g x))` gives

    Join R Jₐ Jᵦ (x) = a / (x / b) = ab / x = Jₐᵦ(x).

Evaluation at 1 recovers the target a. Thus a ↦ Jₐ identifies G with this family of operations under `Join R`, with identity R. Ordinary composition of two of them gives a translation x ↦ (a/b)x instead. The middle argument makes a mathematical difference.

## Two colored moves

Keep only the named moves A and B on the eight units modulo 15. Both sides have A = J₂. On the left B = J₈, on the right B = J₇. Neither multiplication, inverse, nor the original residue labels are part of this two-operation language.

| Left | 1 | 2 | 4 | 7 | 8 | 11 | 13 | 14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Right | 1 | 2 | 11 | 4 | 7 | 8 | 14 | 13 |

Call this bijection π. It obeys πJ₂ = J₂π and πJ₈ = J₇π. Two alternating squares on each side suffice to construct it. Match a starting corner and propagate along both edge colors, then repeat on the unused component.

Add the same R = J₁ to both. The identity R A R = B now holds everywhere on the left and nowhere on the right, because R Jₐ R = J(1/a) where J(t) denotes the pairing with target t. In particular 2 × 8 ≡ 1 and 2 × 7 ≡ 14 modulo 15. At x = 2, both three-step paths visit 2, 8, 4, 4. The vertical move ends at 4 on the left and 11 on the right. This rules out every isomorphism of the expanded systems. Transporting R as πRπ⁻¹ would preserve the original isomorphism by definition.

We initially used the five-step word A R A R A, which multiplies three copies of target 2. To search for shorter equations, append letters to both systems in parallel. Store the two complete permutations induced by a word. Identical pairs have identical futures under all continuations, so keep only a shortest path to each pair. With A and B the queue closes after four states. Adding R, a breadth-first search reaches R A R B, an identity on just one side. Each letter is its own inverse. Consequently an equation between two words on the same input is equivalent to a loop formed by following the first word and the reverse of the second. This preserves total length. Four letters are minimal in this language, counting both sides. This minimum concerns words of named operations.

## What the shapes forget

There are two different comparisons.

1. **Between systems**, can an arbitrary bijection preserve each named move?
2. **Within one system**, can multiplying every label by some u turn the A edges into the B edges?

For the second question, conjugating Jₐ by x ↦ ux gives J(au²). For target 2 to become 8 modulo 15, the valid multipliers are 2, 7, 8 and 13. For it to become 7 there are none.

For the first question suppose a and b are nonsquares in G. Set z = b/a and d = ord(z). Two successive moves Jₐ then Jᵦ multiply x by z. The two alternating halves of a component are the cosets x⟨z⟩ and (a/x)⟨z⟩. They cannot overlap, since overlap would make x² = a zᵏ, which is a nonsquare for even k by the choice of a and for odd k by the choice of b. Each component is therefore an alternating cycle of length 2d, allowing coincident edges when d = 1. On a fixed G the order d completely classifies these pairs up to color-preserving isomorphism. The second question asks whether z is a square.

### Exactly when can the two answers come apart?

Consider two fixed-point-free pairs (Jₐ,Jᵦ) and (Jₐ,J(c)) on a finite abelian group, with the same first operation. Ask for isomorphic colored pairs where b/a is a square and c/a is not. **Such a choice exists exactly when the cyclic factors of the 2-primary part have at least two different orders.** The examples can also be chosen so that adding inversion distinguishes the systems.

Use the [finite abelian group decomposition, Theorem 1.1](https://kconrad.math.uconn.edu/blurbs/grouptheory/finite-abelian.pdf#page=1). Squaring is bijective on the odd part. With no even part there are no nonsquares. If all nontrivial 2-primary factors have order 2ʰ, an element is a square precisely when its order has 2-part strictly below 2ʰ. Indeed each coordinate in a cyclic factor must have even exponent. Two equal orders therefore cannot have different square status.

Conversely, take independent generators a and v of cyclic factors of orders 2ʰ and 2ˢ with h > s ≥ 1. Set k = 2^(h−s), b = a·aᵏ and c = av. All three targets are nonsquares. The ratios aᵏ and v have order 2ˢ, and only the first is a square. The first comparison succeeds and the second gives different answers. After adding R, the law (Jₐ R)ᵏ Jₐ = B selects the left system, with composition read right to left. This criterion addresses the stated square-status difference. Other kinds of extensions may distinguish other pairs.

## Evidence and limits

- Run `python3 -B research/wilson.py`. The Python search groups ratios by order and square status before picking an anchor. Modulus 15 is the first from 2 onward satisfying the specified conditions. Among units modulo each n from 2 through 300, compare that search with the successive sizes of the kernels of the powers 1, 2, 4, 8, … . Each growth ratio is 2 raised to the number of cyclic 2-factors still growing. Two distinct ratios greater than 1 detect unequal exponents. The proof above is independent of the finite check.
- We chose the pairing rule, encodings, scan and observation model by hand. The search found the example, the renaming by propagation and the short word. In the arithmetic encoding, `Mate` scans candidates 1 through n using multiplication, remainder and equality in SK. `Roots` and `Moves` collect every solution. Only units and unit targets are used for the group claims. The extra failed lookup `Mate 6 1 2` returns the sentinel 0.
- In the second encoding the i-th residue is the selector `[abcdefgh]` followed by the i-th variable. The host compiles a permutation f into the term sending a selector x to x applied to the eight selectors for its images in order. Thus the entire composed word runs in SK without intermediate decoding. Equality is read by applying the result to eight distinct names. All 512 products at all inputs, both sides of the intertwining equalities and the two distinguishing walks are checked.
- Two independent reducers check 140 arithmetic and 560 selector observations. The maximum is 61,402 contractions against a budget of 500,000 per observation. Run `node research/check_symbols.js` for the atlas. The browser arranges the squares and chains separate SK arithmetic calls. The group proofs are external mathematics. No historical priority or general SK minimality is asserted.
