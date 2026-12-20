# Fibonacci weights can coexist with every partial map on a finite set

A word records skips (0) and picks (1), read left to right. Two histories
agree when **every** continuation has the same survival answer. Include
rejection as an absorbing state. A word acts on all these states, and words
compose by concatenation. The empty word is the identity.

## What the short SK search found

Closing the two actions under composition on the [90 minimized tables](sk_choices.md)
gives the following counts. We extend a word only when its entire transformation
is new. Equal transformations have equal extensions. For each transformation
we iterate powers from the identity until the first repeat to get the eventual period.

| Fibonacci rule | distinct actions | largest eventual period | globally invertible actions |
|---|---:|---:|---:|
| A | 6 | 1 | 1 |
| B | 8 | 1 | 1 |
| C | 39 | 3 | 1 |
| D | 19 | 2 | 1 |
| E | 55 | 3 | 1 |

For instance `01` in D exchanges states 0 and 1 but sends 2 to 0 as well.
In C and E it cycles 0, 1, 3. Across the 90 tables, 42 have only period
one and 8 admit a nonidentity global permutation. A cycle on part of the
state space need not give a global inverse. On a finite set a permutation's
inverse is a power of it.

## A constructed family beyond that search

**Claim.** For every n ≥ 2 we can choose two closed SK states and two closed
SK instructions whose least-missing weights are 1, 2, 3, 5, 8, … forever.
Within the resulting monoid of actions on distinguishable histories, there
is an idempotent e such that eMe (all actions sandwiched between copies of e)
is isomorphic to all partial maps on n points. Its identity is e.

Here is the construction. Write r for cyclic increment modulo n, s for
swapping 0 and 1, and m for changing 0 to 1 while fixing the rest.
Start in A. Compare the running state with a second copy starting in ⊥.

| state | skip | pick |
|---|---|---|
| A | A | B |
| B | R₀ | ⊥ |
| Rᵢ | Rᵣ₍ᵢ₎ | Pᵢ |
| Pᵢ | Rₛ₍ᵢ₎ | Qᵢ |
| Qᵢ | Rₘ₍ᵢ₎ | ⊥ if i = 0, otherwise Rᵢ |
| ⊥ | ⊥ | ⊥ |

**SK realization.** Order the 3n+3 states as A, B, the triples Rᵢ, Pᵢ, Qᵢ,
then ⊥. For each position j take the normal form of the selector
`E_j = [x_0 … x_last] x_j`. For each column d use
`U_d = [z] z E_{d(0)} … E_{d(last)}`. Brackets are the project's SK
abstraction, with I = S K K. Selecting the indicated argument proves
`U_d E_j →* E_{d(j)}`. Different selectors cannot have equal normal forms
since applying them to fresh variables selects different variables.
Thus merging with ⊥ is exactly rejection. The selector terms here normalize
by construction (each abstraction over a distinct variable builds K wrappers
or a partially applied S around normal subterms). For n = 3 the start pair
has 31 and 14 leaves and the two instructions have 282 and 242 leaves,
counting expanded S and K without sharing. The size grows with n.

**Weights.** No word with adjacent first two picks survives. Every word
without adjacent picks survives, since reaching Q already needs consecutive
picks. The [interval and missing-sum argument](sk_choices.md) now forces
all Fibonacci weights. In brief, nonadjacent selections on k positions cover
0 through f_(k+1) − 1 by splitting on the last pick. To make f_(k+1)
one must take position k (all preceding values sum to f_(k+1) − 2).
The remaining f_(k−1) would require either taking k−1 alone, violating
the first-pair condition, or making it on k−2 positions, impossible by
induction. The cases k = 1, 2 start the induction.

**Visibility.** From A, `10` followed by i skips reaches Rᵢ. Rotate i to zero
by skips and append `111`. This rejects exactly Rᵢ among the ready states.
So all n survive minimization as distinct histories. Rejection is distinct
from all of them even with an empty continuation.

**Actions.** On the ready states the blocks `0`, `10`, `110` and `111`
implement r, s, m and deletion of point 0 respectively. Deletion sends a
point to ⊥. All words fix ⊥. The block `10` sends *every* state to a ready
state or ⊥ and acts as s on ready states. Therefore `1010` is a projection e
onto the ready states and ⊥, also after minimization.

An action e w e is determined by its restriction to that image. On it,
rotating the swap gives all adjacent swaps, hence all permutations. Relabeling
m then gives any single merge i → j. For a desired partial function first
delete every undefined input using relabeled deletions, next merge each
nonempty fiber onto one chosen representative, then permute the representatives
to their distinct outputs. The last bijection extends arbitrarily on the
unused points. Sandwich this block sequence with e. Thus restriction is
bijective and preserves composition, proving the claim. In particular the
corner has (n+1)^n elements, of which n! are invertible **within the corner**.

The cycle, swap and rank n−1 generator construction is classical, see
[Brzozowski, Szykuła and Ye, *Syntactic Complexity of Regular Ideals*](https://doi.org/10.1007/s00224-017-9803-8).
Here we imposed the Fibonacci constraints and built the binary instructions by
hand. No priority claim is made. The weights alone cannot reveal these maps.

Run `python3 -B research/choice_maps.py`. The host computes the finite closures,
checks distinguishing suffixes and enumerates the projected maps for n = 2
through 5. Two reducers replay all 108 single-step table entries in SK
(up to 70 contractions each). The proof for arbitrary n is external.
[Code](choice_maps.py) · [Beginner example](../book/en/natural-numbers.md#choice-maps)
