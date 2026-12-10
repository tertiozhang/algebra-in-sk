# Cancelling paths by area parity

[Try the swaps](https://tertiozhang.github.io/algebra-in-sk/#numbers/path-parity) · [First examples](../book/en/natural-numbers.md#why-are-there-six-extra-paths-of-even-area) · [Code](path_parity.py)

## A signed count inside a rectangle

A word has a east steps E and b north steps N. The height of each east step counts the squares below it. Thus its area A is the number of pairs of letters N before E. Reading the column heights in reverse gives a partition in an a by b rectangle, including zero columns as padding. Each such diagram gives a unique word. We distinguish paths by their entire ordered lists of steps, even when areas agree.

Give a word weight +1 for even area and −1 for odd area. Compare disjoint consecutive pairs from the left and swap the first unlike pair. Each earlier pair remains equal. The same swap therefore undoes itself. The corner moves across one square, so the two weights cancel.

A word stays fixed exactly when it consists of doubled letters followed by at most one single letter. Both counts odd is impossible for such a word. In every other case the counts force the final fragment. Retain one copy per pair and set that fragment aside. This gives every path of dimensions floor(a/2) by floor(b/2) exactly once. Doubling all letters restores four squares per small square. A final E adds twice the small height, a final N adds nothing. With B the smaller area,

```text
A = 4B + 2(a mod 2) floor(b/2).
```

All fixed paths have even area. Writing C(n,k) for the number of k-element subsets of n positions, we obtain

```text
even − odd = 0                                  if a and b are both odd
           = C(floor((a+b)/2), floor(a/2))       otherwise.
```

For example, 4 by 4 gives 38 − 32 = 6. For 3 by 3 all 20 paths cancel. The empty path contributes +1.

This recovers a known evaluation. The area polynomial P(a,b) has boundary values 1 when either side vanishes. Sorting by the last step gives P(a,b) = P(a,b−1) + qᵇ P(a−1,b), the Gaussian binomial recurrence. At q = −1 the formula is the order-two case of q-Lucas. See [Sagan, Congruence properties of q-analogs](https://doi.org/10.1016/0001-8708(92)90046-N) and the [statement of q-Lucas in Lemma 2.2](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v19i3p1/pdf/#page=3). The cancellation proof above is self-contained.

## Which lists of comparisons work?

Fix a length L and any ordered list of unordered pairs of distinct positions. Scan the list without changing the word until the first unequal pair. Swap that pair and stop, or return the word if none differs. A repeated comparison can be dropped, since reaching it means its earlier copy was equal. The following statements concern the resulting list. They require the rule to work on **all** words of length L, across all rectangles with a + b = L.

**Criterion.** The map is an involution reversing area parity on every moved word if and only if the comparisons use disjoint positions and each joins an odd position to an even position.

* For disjoint pairs the swap leaves all earlier tests unchanged. If a north step moves from position i to j, the area changes by i−j. Indeed, add L−i over all north positions i and subtract C(b,2) to remove north–north pairs. An odd distance is exactly what reverses parity.
* At the first overlap, all earlier tests are disjoint. Make the earlier block containing one current endpoint all N, taking a singleton block if that endpoint is unused. Fill every other position with E. The current endpoints belong to different blocks because duplicate comparisons are gone. After the swap at least one earlier equality breaks. The next swap changes a different pair, so it cannot undo the first one.
* With no overlap, a same-parity comparison fails on a word with just one N at one of its endpoints. Its move changes the area by an even number.

**A sharp bound on witnesses.** The construction needs at most two north steps. Thus testing the L + C(L,2) words with one or two north steps suffices. The bound on north steps cannot drop to one in general. The list (1,2), (3,4), (1,4) passes every one-N test. Yet NNEE goes to ENEN and then NEEN. Likewise EENN goes to NENE and then ENNE. Appending unused positions gives the same obstruction at every length at least four. This proves a bound on the number of north steps in a witness, without claiming that the number of tests is minimal.

## All optimal rules come from one operation

Call a valid rule optimal if it leaves as few fixed paths as possible at **each** endpoint. The absolute signed excess is a lower bound there. The neighbor rule attains it. With k disjoint tests, exactly L−2k one-N words are fixed. The minimum for that endpoint is L mod 2, forcing k = floor(L/2).

Conversely, list the pairs in priority order, odd position first within each pair. Append the one unused odd position if needed. Read the word in this order by a permutation P. Since P preserves position parity it preserves area parity by the position formula above. It also preserves the endpoint. Thus every full rule is

```text
P⁻¹ ∘ Match ∘ P.
```

It attains the same minimum at every endpoint. To generate all such rules, permute the odd slots and even slots independently. There are ceil(L/2)! floor(L/2)! normalized ordered lists. They induce distinct functions. The one-N inputs recover each partner or unused position. Putting one N into each of two distinct pairs reveals which pair is tested first. At length eight there are 576 functions. Selecting a single representative suffices for the signed count, while different representatives retain different paths.

For example P exchanges slots 2 and 4 on four steps. It equals its inverse. EENN is fixed by Match and moves to NENE under the conjugate. ENNE does the reverse in the sense that only the conjugate fixes it. Area itself can change by three. This classification leaves open rules that inspect the input to choose the next comparison, rules on one rectangle only and operations that move more than two steps.

## What runs in SK?

The [chapter](../book/en/natural-numbers.md#why-are-there-six-extra-paths-of-even-area) gives all local abbreviations. Steps use Church numerals 1 and 2 in a Scott list. Equality of observed lists means equal lengths and matching numeral observations in order. `Area` folds into a function of the starting height. `Match` consumes a pair per recursive call until it can swap. `Half l h z` applies h to the reduced word and the final fragment exactly on fixed inputs. Each equal pair wraps the continuation in `Push`, and a mismatch returns z. Induction on the number of pairs proves these descriptions and that `Half l Expand z` reconstructs every fixed input. `Perm` and `Nest` implement the four-step instance. A general permutation requires its own inverse, while `Carry` here uses the same self-inverse term twice.

The rules, encoding and SK programs are hand-designed. Python constructs counterexamples and schedules. The finite checks can be repeated with `python3 -B research/path_parity.py` from the repository root.

- Through length 14, check every path against the signed formula, including empty sides.
- For lengths 2 through 6, examine every ordered list of up to four distinct comparisons, including the empty list. Direct evaluation agrees with the criterion on 42,112 lists, 115 of which qualify. Check each rejection witness and its two-step bound. Generate every optimal list through length 9 and check each endpoint.
- Run two SK reducers on all words through length 6 and two longer examples, 129 inputs in all. Observe `Match (Match l)` directly and verify the four-step conjugate on all 16 words of length four. Also reject an unequal first pair with an open tail. The peak is 2,939 steps per observation with a 500,000-step limit. Exhaustion means unknown.

These experiments replay the constructions. The general argument above is mathematical reasoning outside the reducer. No priority claim is made for the schedule classification.
