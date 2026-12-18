# How much space do two erasers need?

[Alternating moves](alternating_zeros.md) · [Optimizer](eraser_space.py) · [SK realization](eraser_slots.py) · [Why borrowing one point can save many](eraser_saving.md)

Fix a nonempty finite set X of n inputs and a total action g from X to X. Write R = g(X), r = |R|. Besides X we allow a distinguished empty state ⊥ and q auxiliary states. Empty is separate even if an input is called zero. We count states, excluding the common empty state. We count neither SK syntax nor bytes. Products act right to left.

Find two total actions U and V fixing ⊥ with

```text
U² = V² = constant ⊥       V U x = g(x)    for every x in X.
```

The first equations hold on the entire enlarged set. We compare two requirements.

* Without symmetry the minimum is **r**, even if U and V are required to be isomorphic as single transformations.
* With one mirror J fixing ⊥, `J² = id` and `J U J = V`, the answer depends on g. For example, swapping two points costs six auxiliary states. Swapping two disjoint pairs costs only four. The mirror in the second problem exchanges both actions in one relabeling.

For comparison with the literature see [Sullivan on products of nilpotent partial transformations](https://www.sciencedirect.com/science/article/pii/0021869387900494) and [Leaños, Moreno and Rivera-Martínez on permutation roots](https://arxiv.org/abs/1005.1531). We impose an exact two-step restriction, count added states, and in the second problem impose a simultaneous involution. No priority claim.

## Without a mirror

U cannot vanish on X. Its image there must avoid X since U vanishes on its own image. At least r different intermediate states are needed to distinguish the r outputs. Use one token per output. Send x to the token for g(x), and send that token by V to g(x). Send remaining arrows to ⊥.

Even individual isomorphism costs nothing. Set V on the n−r elements of X outside R so each y in R has exactly as many incoming arrows as its token has under U. This uses exactly `Σ (|g⁻¹(y)|−1) = n−r` spare elements. No arrow of V targets those elements. The two height-two trees now agree up to renaming.

## With a mirror

Define the half step `h = J U`. Then `h² = V U`. Write D = X ∪ h(X). No point of D can map to ⊥ under h because both h(X) and h²(X) avoid ⊥. The set D is closed under h. Since U vanishes on its image and is nonzero on D, the set `U(D) = J(h(D))` lies outside D. Thus

```text
q ≥ |D outside X| + |h(D)|.
```

Conversely take any h with `h²|X = g` on such a D. Give each point of h(D) a fresh mirror copy, swap each pair by J and fix the others. Use `U = J h` on D and send all other states to ⊥. Then `V = J U J` works. This proves equality after minimizing over h. In particular the first term counts borrowed points as well.

For a permutation, h is injective on X and h(D) = D. The established [permutation root calculation](permutation_roots.md) requires one new d-cycle for each even d occurring an odd number of times. If their lengths sum to b, the exact cost is **n + 2b**. A pair of equal cycles can be interleaved. The two original swaps above can therefore share a four-cycle half step.

## Search only on the image

The following finite formula applies even to maps with trees feeding into cycles. Take a subset C of R and a map w from C to C such that `w² = g` on C. Include the empty choice. Set

```text
P = w(C)                     u = |P|
demand(z) = number of a in C outside P with w(a) = z
supply(z) = number of x outside R in X with g(x) = z
t = Σ over z of min(demand(z), supply(z))
k = r − u − t
```

The answer is **min (r + t + 2k)**. Here k counts fresh half-step points. Each of the t matched inputs needs one mirror copy.

**Lower bound.** From any h take C = h(X) ∩ R and w its restriction. For a in C, h(a) lies in both h(X) and g(X), proving closure. Among the r outputs, u are supplied by h on C. All old points in h(X) outside R map into C. To cover a new target a in C outside P by such a point x requires `g(x) = w(a)`. These distinct targets therefore use a matching of size at most t. If b are covered this way, at least b old non-image points need copies, and at least r−u−b fresh half-step points are required. Each fresh point and its copy cost two. This gives `q ≥ r + b + 2(r−u−b) ≥ r + t + 2k`.

**Attainment.** Keep w. For each match set h(x) = a. Every remaining input maps to a chosen h-predecessor of its required output if one is already available. For each still uncovered output y create just one fresh middle point mapping to y. All new assignments have the required square. The resulting h(D) consists of R, the matched inputs and the fresh points. Indeed each target of a match lacks a predecessor under w, so some original input with that target must use the matched input. The same argument applies to each fresh point. This attains the formula.

In particular q = r exactly when g restricted to R is a permutation with a square root there. At equality h(X) = R and h(R) = R. Conversely extend any such root w by `h(x) = w⁻¹(g(x))` outside R.

The program branches on one point of R. Declaring `w(x) = y` immediately forces `w(y) = g(x)` and so on until repetition or conflict. Another option omits x from C. The equalities propagate across the whole branch. The optimizer does not search through names of auxiliary states.

## All possible extra costs

For fixed n and r, vary the table g. The set of possible excesses **q − r** under the mirror requirement is exact.

| Parameters | Possible excesses |
|---|---|
| r = 1 | 0 |
| n = r ≥ 2 | multiples of 4 from 0 to 2r inclusive |
| n = r+1, r ≥ 2 | even numbers from 0 to 2r |
| n ≥ r+2, r ≥ 2 | all integers from 0 to 2r except 2r−1 |

In the permutation case use the cycle formula. Any positive multiple of four in range is realized by one cycle of half that excess and fixed points elsewhere. In general the empty choice gives excess 2r. A nonempty choice has u ≥ 1, so its excess `2r−2u−t` is at most 2r−2. Rank one always has a root on its singleton image.

When n = r+1 the functional graph consists of cycles and one incoming chain. There is one point of indegree zero, one of indegree two and all other indegrees are one. For any root w on an included subset of R, cycles remain periodic. A nonperiodic point at height i (distance to a cycle) maps under w to height i or i−1. This follows from commutation with the square and from two applications decreasing positive height by one. There is only one point at each positive height on the chain, so equal height would fix it. Therefore only height one can be included, since two strict drops at height two or higher are impossible. Any demand is at a periodic point, and requires the height-one point to belong to R. In that case the only outside supply maps to a nonperiodic point. Hence t = 0.

For the constructions below use r points in R and n−r further inputs.

* For excess 2j with 0 ≤ j < r use j points in a chain feeding one fixed point, with the rest fixed. Send all further inputs to the tip of that chain, or to the fixed point for j = 0. The preceding height argument still applies inside R. No supply meets a demand. All r−j periodic points can be used.
* For 2r take one two-cycle and feed the remaining r−2 image points into it along a chain. Supply the tip from outside. Every nonempty choice would have to square-root a lone two-cycle.
* For 2j−1 with 1 ≤ j < r and n ≥ r+2 use the first chain, redirecting exactly one outside input to its fixed point. At most one demand can be met. Fix the periodic points and map the height-one point to its fixed point to meet it.

## Fixed SK terms

There is no need to recompile the moves for each g. Reuse [the two slots](alternating_zeros.md), including the update that sends `Pair h x` to `Pair h (h x)`. The following names are local. E, D₀ denote that lesson's empty slot and payload constructor.

```text
Both x = Pair (D₀ x) (D₀ x)
J p    = Pair (p (K I)) (p K)
Write  = U Advance
Mirror = V Advance
Back   = V I
```

Without symmetry, encode old points by `L (Pair g x)` and use right copies only for outputs. Write and Back suffice. With symmetry encode each point of h(D) on the left and its copy on the right, with payload `Pair h x`. For points of D outside h(D) write the **same payload in both slots**. Swapping fields fixes these points. Write and Mirror on them produce the appropriate right and left results. Two successive half steps return an original output in R, always represented on the left. Thus the state count above is realized using fixed closed operators, with the chosen h represented inside the states. Finite inputs are distinguished by their selectors. The code verifies distinct normal forms.

On arbitrary p the open equations include `J (Write (J p)) = Mirror p`, `J³ p = J p` and erasure by either repeated move. The stronger `J² p = p` is required only on the carrier. For arbitrary p it rebuilds the pair of projections. This distinction matters for the mathematics.

## Reproduction

```sh
python3 -B research/eraser_space.py
python3 -B research/eraser_slots.py
python3 -B research/eraser_saving.py
```

On all 3,413 maps through five points compare the image algorithm to branching on all original inputs. On all 32 maps through three points independently enumerate involutions and possible first moves at q and q−1. The remaining forced arrows suffice, since unspecified arrows may go to ⊥. Feasibility is monotone by adding unused points. Check the constructions for 233 spectrum entries through nine points and permutation extensions through seven.

For tables up to four points, 576 realizations give 30,954 SK checks. Independently the fixed-term version checks 16 symbolic equalities and 14,224 concrete cases in 372 realizations. Python chooses the finite model and half step. SK performs the actions. The proof for general sizes is mathematical. The small selector compiler's alphabet limit does not enter the bounds.
