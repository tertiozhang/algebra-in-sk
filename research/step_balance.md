# Product equality without a multiplication table

[Interactive six-card deck](https://tertiozhang.github.io/algebra-in-sk/#numbers/step-balance) · [Where can 1 be?](step_origins.md) · [How many readings?](corner_probes.md)

Erase labels and directions in a prime-step graph. Keep the vertices. How can we check `xy = zw` if neither product has a card, or if even the unit is ambiguous?

## One program, two promises

```text
A — B — C        1 — 2 —  4        2 — 1 —  5
|   |   |        |   |    |        |   |    |
D — E — F        3 — 6 — 12        6 — 3 — 15
```

* If the cards are all divisors of one number, `EE = DF` holds in every reading. In the middle picture the product 36 is absent. Choosing D as 1 gives E = 2 and F = 4, so the same product question now lands on a card.
* If every divisor of every card is present, we must also admit the picture on the right. Now 9 differs from 90. The equation `CE = BF` survives even this weaker promise.

Letters are fixed. For a list X of k factors let its reading at vertex t be the sum of the distances to t. Compare only equal-length lists unless stated otherwise.

### Complete divisor box

Let the coordinates of x be prime exponents eᵢ(x) between 0 and hᵢ. At a corner t the distance is a constant plus a signed sum of these coordinates. At the zero corner it is their sum. Flipping that corner along axis i changes the distance by hᵢ − 2eᵢ(x). Thus equality of the readings at all corners is equivalent to equality of the exponent totals, precisely equality of the two products. There is no upper bound hᵢ on a **total** in this test.

Changing the unit reflects some totals Eᵢ ↦ k hᵢ − Eᵢ. Equality survives all such reflections and all axis renamings. Unequal lengths break the argument. For example the old unit squared equals itself, an equation that fails on moving the unit in a nontrivial box.

### The same graph with only divisor closure promised

Now test **all vertices**. Necessity follows by making each vertex the unit, since distance to the unit counts prime factors. For sufficiency, move a probe from j to j+1 on axis i. The change in the total is

```text
2 · #{x in X with eᵢ(x) ≤ j} − k.
```

Hence equal readings at every vertex give the same coordinate multiset on **each axis separately**. Conversely those multisets determine all readings and all exponent totals after any [split of the axes](step_origins.md). The rooted decoder proves these readings exhaust the possible arithmetics.

For pairs the two sorted exponents on each axis are just the exponents in the gcd and the lcm. Equivalently the graph intervals of the two pairs are the same box. For triples the extremes alone forget the middle entry, as in the lists `1,1,2` and `1,2,2`.

### A general divisor-closed deck

With a fixed valid root o, for each axis find the furthest pure power tᵢ of height hᵢ. Distances obey

```text
d(x,tᵢ) = d(x,o) + hᵢ − 2eᵢ(x).
```

So the root and these tips suffice. For a promise allowing several roots, take the union of those sets over the valid roots. Equality in every admitted reading is equivalent to matching the sums there. Other vertices may impose extra conditions. Even the path 1, 2, 4 with a fixed unit demonstrates this for `2·2 = 1·4`.

## Where the SK calculation starts

[step_balance.py](step_balance.py) computes graph distances on the host and encodes each vertex as a closed SK function from a selector t to a Church numeral. A card contains the row of distances, with no number label or prime factorization. The construction of the graph, choice of probes and proof of their sufficiency are external. The same row can be read at different probes by ordinary application.

```text
L := S (K S)          B := L K          Φ := S (K L) B
Φ g a b t  →*  g (a t) (b t)

Lift(g) := L (S (K g))         obtained by four ordinary steps on Φ g
Add     := Lift(B)
Merge   := Lift(Add)

B     f g x      →* f (g x)
Add   a b f x    →* a f (b f x)
Merge a b t f x  →* a t f (b t f x)
```

Here `Lift(g)` is source notation, with g substituted literally. The pointwise operation is familiar from the function applicative, see [McBride and Paterson](https://doi.org/10.1017/S0956796807006326). Its use at two successive levels matters. Church numerals are functions on iterators, so pointwise composition adds counts. Cards are functions on probes, so pointwise addition adds distances. The resulting function can be applied again even when no card represents the product. At a corner t its value includes one constant per input. Preserve arity when comparing these functions. For a three-factor example `Merge (Merge a b) c` needs no new primitive.

```text
Same    v a b      = v (Lift(Equal) a b)
Balance v x y z w  = Same v (Merge x y) (Merge z w)
Fill    v deck x y z
  = Fold ([wr] Balance v x y z w (Some w) r) None deck
```

`v` is the SK conjunction over the selected probes. `Equal` compares Church counts. `Fill` uses the first solution of the equation over the supplied Scott list and returns an option. Cancellation in any one admitted interpretation makes the fourth card unique if it exists. `None` means no card satisfies the **requested** universal condition. A particular reading may still have a solution.

## Exact time synthesis

The first hand construction `B (B S) B` has 13 S/K leaves. The raw search in [step_lift.py](step_lift.py) uses the existing shared-hole interpreter to seek the open behavior of Φ. Among 862,118 source trees through nine leaves it completes 29,810 after pruning, finds two witnesses and leaves 883 unresolved at 64 steps (2 of size seven, 62 of size eight, 819 of size nine). An attempted rewrite-closed grammar did not exclude every shorter unresolved source. **We do not infer a minimum source length.**

Change the objective. Count one contraction per S or K, always leftmost outermost, on literal trees without sharing, shortcuts, η-conversion or input-specific assumptions. The right sides below are exact normal forms on distinct inert variables. The search for a *fastest* program has no size cutoff.

| Required output on the listed arguments | Minimum steps | Optimal closed sources | Partial states branched on |
|---|---:|---:|---:|
| `f g x ↦ f (g x)` | 4 | 1 | 32 |
| `u a b t ↦ u (a t) (b t)` | 9 | 2 | 15,560 |
| `a b f x ↦ a f (b f x)` | 9 | 1 | 15,560 |
| `a b t f x ↦ a t f (b t f x)` | 14 | 1 | 11,578,189 |

The second optimal lift is `S (K (S (K L) S)) K`.

### Why a finite time search covers sources of arbitrary size

Start with a hole standing for an arbitrary **closed** fragment. Inspect it only when the evaluator needs its head. External arguments sit below its internal argument stack. Until it can consume one of those external arguments, all head contractions are internal and independent of the caller.

1. In a successful execution, a demanded closed fragment must first expose an underapplied S or K internally. Infinite internal work cannot reach the target. The available shapes at that instant are `S`, `K`, `S □`, `K □` and `S □ □`.
2. In a fastest source that internal prefix must already cost zero. Otherwise replace that occurrence in the source by its exposed form. Copies made before first demand are opaque in the interim, since leftmost outermost never descends into them before their head is needed. At each demand of such a copy the identical prefix can be skipped. At least the first demand saves steps. All subsequent head actions agree. This argument also applies recursively to the newly exposed closed children. It permits a larger replacement tree.
3. Every successful demand for a new hole costs at least one contraction. An exposed S or K with too few arguments in the whole call cannot match the required free head. Thus the number of refinements along a successful branch is bounded by the time budget. Erased holes can remain arbitrary. The code shares one assignment among all copies and checks **every** argument below a matched free head.
4. With h pending arguments, target arity r and b steps left, prune if h > r + 2b. A K step can lose two arguments and an S step loses one. Unwinding applications can only add them. Exceeding the budget rules out a cost in this range and says nothing about eventual termination.

All optimal leaves here were fully specified. Two independent reducers replay every winner. A second run without the arity test visited 22,852,109 branching states at bound 14 for Merge and returned the same unique winner. The time bounds are computer-assisted conclusions about these open specifications. A program that works only on a particular finite set of numerals faces a different problem.

Using `Φ B` costs 13 steps and `Φ (Φ B)` costs 22. Contract `Φ g →* L (S (K g))` ahead of time, once at each level, and we reach both time minima. Starting with B and repeating `Lift` gives an upper bound of 4 + 5n for n shared inputs followed by x. Indeed `L (S (K g)) a b t →⁵ g (a t) (b t)` without touching g. The script checks both 4 + 5n and the unspecialized 4 + 9n through n = 5. Optimality from n = 4 onward is open here.

### A check with independent copies

For these targets the inputs are `a b t₁ … tₙ x` and the required normal form is `a t₁ … tₙ (b t₁ … tₙ x)`. In [step_bound.c](step_bound.c) every closed fragment is a wildcard. It may select a different action even when revisited. If the next arguments are x, y, z, the five possible calls begin as follows. Keep the unused tail intact.

```text
K       x y     → x
K □     x       → □
S       x y z   → x z (y z)
S □     x y     → □ y (x y)
S □ □   x       → □ x (□ x)
```

A real closed fragment may first take internal steps to expose one of these actions. Give those steps away for free. This simulates every successful real trace at no greater cost. Independent choices can introduce spurious solutions, so we use only **absence** in this enlarged search for a lower bound. The ordinary SK source supplies the matching upper bound.

A stack cannot synthesize a missing free variable. The C version uses that constraint, the arity bound and exact matching at each rigid head. Once a rigid head matches, its children can be minimized independently in this relaxed model. The target argument list is determined by the head here, since a and b each occur once and all other variable occurrences are bare.

```sh
mkdir -p build
cc -std=c11 -O3 -Wall -Wextra -pedantic research/step_bound.c -o build/step-bound
build/step-bound
```

For n = 0, 1, 2, 3 the respective searches through 3, 8, 13, 18 steps branch 6, 1,956, 1,236,971, 1,058,771,034 times and find nothing. The next step suffices in each case. Thus the first four exact minima are **4, 9, 14, 19**. No uniqueness claim is made at n = 3. The still rapid growth is one reason to seek a general lower bound.

## Replay

Run `python3 -B research/step_balance.py` and `python3 -B research/step_lift.py`. The host checks 10,173 pair and triple multisets on divisor boxes through 120 and 1,080 pair multisets on generated ideals through six vertices. On the six-card example SK replays all 1,296 quadruples and 216 triples for each promise. [The browser tests](check_symbols.js) compare both SK answers with explicit arithmetic and independently check every distance sum.
