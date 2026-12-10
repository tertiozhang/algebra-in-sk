# Reconstructing a carry operation from two binomial valuations

[Introductory examples](../book/en/natural-numbers.md#how-can-two-counts-remember-a-block-of-addition) · [Interactive addition](https://tertiozhang.github.io/algebra-in-sk/#numbers/kummer) · [Reproduction code](kummer_blocks.py)

## What the measurement sees

Fix a width r ≥ 1 and a base p ≥ 2. The unknown block contains the digits of two nonnegative numbers x,y below pʳ, padded to exactly r places. We process positions from least to most significant, including the padding. For each incoming carry c in {0,1}, write n_c for the number of outgoing ones across its columns and b_c for the last outgoing carry. Count the last carry once even when it leaves the block. The incoming carry itself scores nothing.

We compare blocks by their action on **total carry counts** in every larger addition. A test uses one occurrence of the unknown block, with known low and high columns on its two sides. It sees one integer, the total number of carries. The inputs x,y are hidden from the observer. They are available to the simulator. No digit sums, intermediate states or other binomial information are reported.

For a prime base, these totals are ordinary binomial valuations. Write V(x,y) for the exponent of p in C(x+y,y). In n! each multiple of p contributes a factor, each multiple of p² another, and so on. Subtract the contributions of x! and y! from those of (x+y)!. At each j ≥ 1 the difference

```text
floor((x+y)/pʲ) − floor(x/pʲ) − floor(y/pʲ)
```

is 1 exactly when the bottom j digits overflow. This proves [Kummer’s theorem](https://doi.org/10.1515/crll.1852.44.93), also stated in [Granville’s introduction](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/granville.pdf#page=1). In base 4 the addition 2 + 2 carries once but C(4,2) = 6 has no factor 4. The carry analysis below works in any base. The valuation interpretation requires a prime.

## Classifying the operations

A digit pair with sum below p−1 clears the carry (K), equality passes it (P), and a larger sum generates one (G). Here K, P and G are letters for column types. The corresponding SK actions are `Clear`, `Pass` and `Make`. All three are available even for p = 2. Composition of carry transfers has a familiar use in [Brent and Kung’s parallel adder](https://www.ece.ucdavis.edu/~vojin/CLASSES/EPFL/Papers/10-Brent-Kung-82.pdf). We also retain how many carries occurred.

A block acts on a high continuation g as F(g,c) = n_c + g(b_c). Joining low F to high H gives F(H(g),c), implemented by SK composition B. In particular the two pairs ((n₀,b₀),(n₁,b₁)) suffice for every context. They are necessary too. A low column can impose either input. With no high column we read n_c after subtracting known low contributions. Appending a single P adds exactly b_c.

Suppose the first h low columns pass before a clear or a generation. For the two inputs, only those h columns differ in score. All later carries coincide, so n₁−n₀ = h. If every column passes, we get the exceptional pair ((0,0),(r,1)). Otherwise the common last carry b splits the possibilities into two triangles.

| b | allowed counts | one representative in processing order |
|---|---|---|
| 0 | 0 ≤ n₀ ≤ n₁ ≤ r−1 | Pʰ G^(n₀) K^(r−n₁) |
| 1 | 1 ≤ n₀ ≤ n₁ ≤ r | Pʰ K^(r−n₁) G^(n₀) |

Here G^(n₀) means n₀ copies of G. In the first row at least one K remains at the end. In the second at least one G remains. Reading the representatives verifies every allowed pair. Each triangle contains r(r+1)/2 pairs. Thus the 3ʳ words give exactly **r(r+1)+1 distinct actions**. For r = 10 this reduces 59,049 words to 111 actions. The count concerns the stated observation. It gives no bound on SK reduction cost or on equality of the actual sums.

## Two readings recover an operation

In any test, remove the known low score and the high score for input zero. The remaining reading is

```text
Q(c,d) = n_c + d b_c,
```

where d is the length of the initial run of passing columns in the high part, read from the block upward. In fact the two possible high scores differ exactly along that run. Every such query is realized by d passing columns above the block and, if c = 1, one generating column below.

Take u = Q(0,r−1) and v = Q(1,0). Explicitly, when p is prime, put D = (p^(r−1) − 1) pʳ. The two binomial queries on the hidden inputs are

```text
u = V(x+D, y)
v = V(px+p−1, py+1) − 1.
```

D puts r−1 digits equal to p−1 above x. The second query attaches a low pair (p−1,1) and subtracts the one carry it makes.

- If u ≥ r, the last carry for input 0 was 1. Input 1 must also send 1. Recover ((u−r+1,1),(v,1)).
- Otherwise the last carry for input 0 was 0. The last carry can change only for the all-pass word. That happens here exactly when v = r. Recover ((u,0),(v,[v=r])).

The threshold follows because a block ending in a zero carry earns at most r−1, while one ending in a one earns at least 1 before the extra r−1. The [SK program](kummer_blocks.py) uses `Pack` to turn these four entries into a function. For every valid block, incoming carry and numerical continuation on carries, `Clone r F` has the same observed count as F. The claim uses extensional numerical observations on this domain. We do not identify arbitrary untyped terms or recover the original digits.

## Sharp query and padding bounds

One reading can only use one incoming carry. At input 0, the all-pass and all-clear words agree even on the outgoing carry. At input 1, the all-pass and all-generate words agree. Their other inputs distinguish them. Thus two readings are necessary, even with arbitrary known padding.

**Among two-reading strategies the minimum worst-case number of high columns in the longer test is r−1.** The construction attains it. Width one is immediate. For r ≥ 2 suppose each test uses at most r−2 high columns. This bounds its effective d by r−2. The following adversary allows the second test to depend on the first answer.

If the first input is 0 with padding d₀, answer 1+d₀. If the first input is 1 with padding d₁, answer r−1. If both inputs occur, the two feasible actions

```text
((1+d₀, 0), (r−1,    0))
((1,    1), (r−1−d₁, 1))
```

give exactly the same two answers. Each lies in its triangle since 0 ≤ d₀,d₁ ≤ r−2. The first answer has no dependence on the second choice. If input 0 is repeated instead, ((1,1),(1,1)) and ((1,1),(2,1)) agree on both tests and fit the first answer. For repeated input 1 use ((0,0),(r−1,0)) and ((1,0),(r−1,0)). This finishes the lower bound.

There is a trade-off. With three readings, Q(0,0), Q(1,0) and Q(0,1) recover n₀, n₁ and b₀. Then b₁ = b₀ except when n₁−n₀ = r. Just one extra high column suffices. For r ≥ 2 no number of tests with no high columns can distinguish G followed by r−1 clears from r−1 clears followed by G. These bounds concern one occurrence per test and scalar totals. They do not address tests that can inspect the output digits or reuse the unknown block multiple times.

## Reproduction and scope

Run `python3 -B research/kummer_blocks.py` and `node research/check_symbols.js` from the repository root. We chose the representation and derived the classification and tests by hand. We make no priority claim for the inverse problem.

- The integer audit compares direct binomial valuations with addition for every column through row 200 and p in {2,3,5,7,11,13}, giving 121,806 comparisons. It includes a separate composite-base counterexample.
- Generate the representatives directly. Check the full set against every word through width 10. Check every representative, reconstruction and short-padding obstruction through width 40.
- Python supplies the digits, width and SK application tree. Two reducers check 85 blocks, including all single-column inputs in bases 2, 3 and 5 and a representative of each action at binary widths 2 through 4. They check the two readings against actual binomial valuations. Both the original and restored operations are tested with zero and identity continuations at both inputs. On the seven display cases, `Clone` runs without reading back intermediate counts, using three extra passing columns. The maximum observation took 3,930 steps with a 500,000-step budget. Exhaustion means unknown.
- The browser composes the SK columns and reads back two numbers before running `Restore`. A separate BigInt check compares all 56 settings with binomial valuations. The general results follow from the proofs above.
