# One short proof for many equations

[Rotations in SK](sk_proof_rotation.py) · [How the verifier counts steps](sk_proof_cost.md) · [Solving several equations together](sk_shared_proof.md)

Can the fastest literal **pairing** be much harder to describe than some other pairing? Yes. Even permitting arbitrary closed SK descriptions for both position lists, the ratio of the two minimum lengths can grow without bound. The question fixes the pairing sequence that was fastest in the [literal encoding](sk_proof_cost.md). Once a sequence is compressed, we do not assume it is still the fastest.

## One equation, two proofs

A word names a sum, so the word `yxx` stands for $y+x+x$. Let w be any length-n word in x and y. Compare the sum for **w followed by x** with the sum for **x followed by w**. Moving the first x on the right to the end suffices. The [checker](sk_matching.md) consumes the positives on the left in their given order and chooses positions on the right, starting at zero.

| Next letter of w | Take first equal | Always take position 1 |
|---|---|---|
| x | 0 | 1 |
| y | 1 | 1 |
| Final x after w | 0 | 0 |

Both policies leave x followed by the unread suffix after every step before the last. When two copies of x come first, taking either one leaves exactly the same word. By induction both policies work for every w. Yet their proofs contain very different information.

* The first policy, fastest among literal lists, yields **one distinct position list for every word**. Reading back the ranks recovers w by deleting the last zero and replacing 0 by x and 1 by y.
* The second yields the **same position list for every word** of that length, n ones followed by zero. It is a recipe for a permutation, independent of the letters that are moved.

These are claims about the two **position sequences**. The first policy itself has a short description if it can read the equation. In fact the SK producer already implements it. The lower bound below explicitly disallows that side information.

## A closed description

Fix an observation interface. A standalone proof program must let the reader recover a single list of positions using the same free constructors for every problem. It receives no equation, extra constants or oracle. We count leaves of ordinary finite SK application trees, including the numerals within them.

Take $n=2^k$, $k\ge1$. Use `Two = NEXT I` and `N = (numeral k) Two` with the ordinary positive Church numerals. N iterates an action n times. Use the [list combinators](sk_proof_compile.md) with the short zero.

```text
Universal = Join (Repeat N (One I)) (One (S K))
Universal f z →* (f I)ⁿ (f (S K) z)
```

Here the superscript means repeated application. N has $5k+6$ leaves. `One I` and `One (S K)` have 8 and 7. Repeat adds 2 leaves apart from its arguments and Join adds 7. Thus the whole program has **$5k+30$ leaves**. No named combinator is free. A checker can consume the program directly, without expanding a text file of ranks.

## Counting all possible SK descriptions

For the stronger statement restrict to balanced words, exactly n/2 occurrences of each letter. There are $\binom n{n/2}\ge 2^n/(n+1)$ such words, since the largest binomial coefficient is at least the average. All the corresponding equations are true. Every standalone program producing a valid, unambiguous list can describe at most one of their first-match lists.

There are fewer than $8^L$ closed SK trees with at most L leaves for $L\ge1$. For j leaves there are two choices per leaf and at most $4^{j-1}$ ordered binary shapes by the Catalan bound, so summing $2^j4^{j-1}$ proves the estimate. This bound even counts invalid and nonterminating programs.

For $n=2^k$, $k\ge2$, the fraction of balanced words whose first-match list has **any** standalone description of at most $n/4$ leaves is therefore at most

$$
(n+1)2^{-n/4}.
$$

For all remaining words the shortest standalone first-match description has more than $n/4$ leaves. The shortest description of a valid pairing has at most $5k+30$. Their ratio is greater than $n/(4(5k+30))$ and so is unbounded. This is a counting proof. It does not certify an incompressibility lower bound for any particular displayed word. It neither estimates the shortest proof in another proof system nor counts the cost of the original equation.

## What does the shared proof cost to run?

On the two-letter inputs, including both letters, let m count the x entries of w. When both proofs are literal with the original zero, switching to the universal sequence adds $81m$ steps by the [cost formula](sk_proof_cost.md). Compiling just the universal sequence as above saves $9n/2+22$ steps relative to its literal encoding.

Indeed the open action of N on a free step and seed has cost $a_1=9$ and $a_{k+1}=12+2a_k$. A successor takes 5 steps to call Two. Two takes 7 steps of its own to apply the preceding function twice. Thus $a_k=21n/2-12$. The [cost of the compiled list](sk_proof_compile.md) apart from its consumer is $a_k+6n+2+7+6=33n/2+3$. The literal list costs $19(n+1)+3+2n+3=21n+25$. On balanced inputs the net change relative to the fastest literal list is $36n-22$ extra steps.

For $n=1024$, the same **80-leaf program** works for every word of that length. On the alternating word our checker took 578,595 steps on the first-match literal list and 615,437 on the shared program. **The alternating word is itself easy to compress.** It illustrates timing only. The counting proof shows that the fraction of balanced inputs having a first-match description of 256 leaves or fewer is at most $1025\cdot 2^{-256}$.

## Finite checks

Run `python3 -B research/sk_proof_rotation.py` for the ten powers through 1,024, plus all words of lengths 2, 4 and 8. With `--balanced` it compares all 12,870 balanced words of length 16. In each case the 50-leaf shared certificate was shorter than the shortest first-match certificate from our particular compiler. The latter averaged 149.78 leaves and reached 198. These measured lengths concern the finite compiler grammar. The asymptotic lower bound above ranges over **all** standalone closed SK trees.

Can we discover the common permutation without giving it to the computer? With only two letters per equation, [eleven equations suffice and are necessary for 1,025 positions](sk_shared_proof.md).
