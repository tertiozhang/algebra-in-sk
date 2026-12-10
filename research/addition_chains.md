# When a third slot saves an addition

[Try the schedules](https://tertiozhang.github.io/algebra-in-sk/#numbers/addition-chains) · [First calculation](../book/en/natural-numbers.md#when-does-a-third-slot-save-an-addition) · [Search and replay](addition_chains.py)

**395 is the first positive target where two slots cost more additions than unrestricted storage under the following rules.** At that target the minimum is 13 if both slots must be read, 12 if doubling is allowed, and 11 with three slots. The last number is also the unrestricted minimum. The distinction between 13 and 12 is about the permitted inputs to one addition. The distinction between 12 and 11 is about storage.

## Rules and the link to SK

Start each slot at 1. Read two current entries, add them, and overwrite one slot. Read before writing. The destination can be any slot. The goal is to have n in some slot. No other storage, subtraction, free constant or reload is available. Recomputing a value costs additions. Slot names do not affect the minimum.

| Cost | Slots | May read the same slot twice? |
|---|---|---|
| E(n) | two | no |
| R₂(n), R₃(n) | two or three | yes |
| ℓ(n) | keep every result | yes |

Start a slot with a fresh action f. If it contains f iterated a times, composing it with a slot containing b iterations gives a+b iterations. Here B = S (K S) K is ordinary composition. For instance, the following two instructions both write the first of two slots. The argument g is the rest of the program.

```text
Mix   := [gab] g (B a b) b
Twice := [gab] g (B a a) b
End   := [ab] a

Mix (Twice End) f f x  →*  f (f (f (f x)))
```

The bracket abstraction compiler removes the variables. The observer compares the number of outer f applications ending in x. The bound counts additions in this specified programming language. An SK tree can duplicate subterms. Its reduction count, size and evaluation space are separate quantities.

## An exact formula when both slots must be used

For n ≥ 2 the final addition reads a pair a ≥ b > 0 with a+b = n. The greatest common divisor is invariant. Conversely every coprime pair can be reached. At unequal entries the larger must be the most recent sum. Subtract the smaller from it and repeat to reach (1,1), as in the [positive rational paths](rational_paths.md). Reversing those steps constructs the program.

Let Q(a,b) sum the quotients from ordinary Euclidean division, including the last exact division. Batched subtraction makes Q(a,b)−1 additions necessary to reach (a,b) from (1,1). The missing subtraction would have gone from (1,1) to a zero. The final addition restores that one unit of cost.

```text
E(1) = 0
E(n) = min { Q(n−b,b) | 1 ≤ b ≤ n/2, gcd(n,b) = 1 }     for n ≥ 2
```

For 395 one optimal split is 242 + 153. Each split has a forced history up to exchanging slots. Merely picking a balanced split need not minimize the sum. Already E(4) = 3 while R₂(4) = 2. A comparison at 4 cannot demonstrate the value of a third slot.

## Two independent searches for R₂

**Forward.** Search pairs in breadth-first order. Merge slot permutations while keeping a concrete program for one representative. An overshoot above a bound N can never contribute to any goal through N because all inputs are positive. Delete instructions outside the dependency graph of an output. Such deletions can leave spare values in unused slots without changing any required read. If a sum is already in a slot, overwriting the other slot with a second copy is unnecessary. Since the same slot may be read twice, one copy can supply both reads. After the next write retain a copy if needed. For the stricter E rules the sum always exceeds both operands. These reductions allow all targets through N to share one search.

**Backward.** Start with the coefficient pair (1,0) for the chosen output. Suppose the slot about to be overwritten has weight u in the future result and the retained slot has weight v. Undo the write. According to which operands were read the earlier weights are

```text
(2u,v)       (u,u+v)       (0,2u+v).
```

Both choices of overwritten slot are considered. At the start both values are 1, so the answer is the sum of the weights. Each reverse step increases this sum by u ≥ 0. This permits a cutoff at N even when one weight vanishes. The first depth reaching each sum agrees with the forward search for every n through 395.

## A finite certificate for the first strict gap

With unrestricted storage, remove unused steps and repeated values and sort the values increasingly. Every operand is strictly smaller than its sum, so this order remains valid. Conversely every such addition chain is a program. To rule out all shorter lengths, start at the least d with 2ᵈ ≥ n. For each proposed length below the available upper bound, the next value z must satisfy

```text
z > previous maximum,     2ʳ z ≥ n
```

where r is the number of additions still available after z. Generate distinct feasible sums only. At the last step test whether the complement of any stored value is present. For n < 395 the two-slot witnesses give the upper bounds. No shorter unrestricted chain survives. At 395 an 11-addition upper bound is

```text
1, 2, 4, 8, 16, 32, 64, 128, 129, 258, 387, 395
```

Here 129 = 128 + 1, 387 = 258 + 129 and 395 = 387 + 8. No unrestricted chain uses ten or fewer additions. One two-slot witness produces the successive new values

```text
2, 3, 4, 7, 11, 18, 36, 43, 79, 158, 237, 395.
```

### Why changing the execution order cannot save the third slot

For any shortest chain, retain **every** possible pair of parents at each sum, considering the resulting dependency graphs separately. An execution with the unrestricted minimum cannot waste a step or recompute a value. Hence some ordering of one of these graphs must describe it.

For a completed set of vertices D, a value in D is live if it is still an operand of an uncomputed vertex. At every proper cut each distinct live value needs its own slot. Conversely, for a fixed order, this condition suffices. Overwrite a dead entry or an operand whose last use is this addition. If no such slot exists then retaining the new value would exceed the bound at the next cut. At the final step only the output is needed. The initial value 1 counts like every other value.

For 395 there are 20 increasing shortest lists and 20 graphs. Grow the completed sets from {1} by adding any vertex whose two parents have been computed. Merge identical completed sets **within one graph**. The complete histogram after four additions follows. The last column counts graph and completed-set pairs, not orderings.

| Values that must remain | Count |
|---|---:|
| 1, 3, 12 | 4 |
| 2, 3, 12 | 4 |
| 1, 4, 16 | 4 |
| 1, 8, 16 | 8 |

Every row needs three slots. This independently explains the obstruction at 395. The example displayed above keeps 8, 16 and 1 after four additions. They are next used at steps 11, 5 and 8 respectively.

**A rule that changes the answer.** If an extra permanent 1 is free, two writable slots can keep 3 and successively make 6, 12, 24, 48, 49, 98, 196, 392, then add 3. Including 2 and 3 at the start this takes 11 additions. The constant is read again at 49. This example explains why the initial value must be accounted for.

## A consequence for counting shortest Fibonacci sums

Write M(h) for the least number of terms in the standard representation of a **positive** integer with exactly h shortest Fibonacci representations. The [two-counter proof](zeckendorf.md) turns a block of neighboring index gaps of two or three into a program. Starting at (1,0), ignore initial steps that leave this pair unchanged. The first effective step gives (1,1). Each subsequent step keeps one of the two old counts and replaces the other by their sum. The answer adds the final pair.

A block with m terms giving h > 1 therefore has m ≥ E(h)+1. Conversely begin with a gap of three, then choose a gap of three to keep the larger old count or two to keep the smaller. This realizes any shortest E program up to swapping slots. The exceptional initial pair (0,2) gives the same start and is never necessary. A gap of at least four resets the second count to zero, so block counts multiply and block lengths add. Any prescribed blocks can be placed four indices apart using a gap of three to start each nonsingleton block. Blocks contributing one can be omitted for h > 1.

```text
M(1) = 1
M(h) = min { Σ (E(hᵢ)+1) | h = ∏ hᵢ, all hᵢ ≥ 2 }     for h > 1
```

For h = 6 a single block costs six terms. Using 2 × 3 needs just five. Indices [0,3,7,10,13] give 794 = 1 + 5 + 34 + 144 + 610. The SK counter returns six. The table of all gap patterns through eleven terms is checked in the [research log](../研究日志.md#L6330).

## Sources and checks

For the standard addition-chain definition and its relation to evaluating powers see [Brlek, Castéran, Habsieger and Mallette, pp. 431–432](https://www.numdam.org/item/ITA_1995__29_5_431_0.pdf#page=2). For prior work on storage restrictions see [Parker and Plater, 2004](https://doi.org/10.1016/j.ipl.2004.02.015). We specify our own read, write and constant conventions. The threshold here is established by the reproducible finite argument above. No priority claim is intended.

Run `python3 -B research/addition_chains.py` and `node research/check_symbols.js`. The host searches and verifies minimality. Bracket abstraction produces the instruction terms. Two Python reducers and the web evaluator replay 27 schedules on nine targets. The observation budget is 500,000 SK steps per result, with exhaustion treated as unknown. The general Euclidean formula, live-value criterion and block formula are separate from the finite search.
