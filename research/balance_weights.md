# Two-pan weights with missing pieces

A kit is a finite multiset of positive integers. Each physical piece can contribute its weight, zero, or its negative to the difference between two pans. Placements distinguish physical pieces even when they weigh the same. Reversing the pans changes the sign, so the solver takes nonnegative targets. A kit is **complete** when every integer from zero through its total is reachable.

## From three choices to an interval

Sort the pieces as $w_1\le\cdots\le w_m$. Let $S_i$ be the sum through piece $i$, taking $S_j=0$ for $j\le0$. Shift the signed target $x$ by the total $S_m$. Each piece now contributes zero, one or two times its weight. If a prefix of sum $s$ covers every shifted value in $[0,2s]$, the next piece $w$ produces this interval and its translates by $w$ and $2w$. They touch or overlap exactly when $w\le 2s+1$.

Conversely, if $w_i>2S_{i-1}+1$, the shifted target $2S_{i-1}+1$ is unreachable in the **whole** kit. Earlier pieces contribute too little even at their maximum, and every nonzero contribution from this piece or a later piece is too large. Thus the inequalities at all indices characterize completeness. This recovers the criterion for 2-complete partitions and the classical balance problem. [Edwin O’Shea, *Bachet’s Problem*, Lemmas 2–3](https://arxiv.org/pdf/1010.5486#page=5)

A complete kit has $2S_m+1\le 3^m$ since there are only $3^m$ placements. Taking equality in every prefix bound yields $1,3,9,\ldots$ and total $(3^m-1)/2$. Each step then gives three disjoint, adjacent intervals, so every signed target has exactly one placement. Any slack at a step with a complete prefix gives an overlap, hence two different placements that still agree after all later pieces are left unused. These are the only complete kits with unique placements. Balanced ternary arises here by maximizing coverage under the three placement rules.

## Loss of up to r pieces

Require every surviving kit, after any zero to $r$ losses, to cover its **own** total. The necessary and sufficient conditions on the original sorted kit are

$$w_i\le 1+2S_{i-1-r}\qquad(1\le i\le m).$$

Keep piece $i$. The least possible sum of earlier survivors is $S_{i-1-r}$, attained by deleting the largest $\min(r,i-1)$ earlier pieces. Necessity follows by applying ordinary completeness to that survivor kit. For sufficiency, every permitted deletion leaves at least that earlier sum at each retained piece, so every inequality for ordinary completeness holds. The empty survivor covers zero.

The equality recurrence gives the largest possible weight at every position, by induction on the earlier sums. Consequently it uniquely maximizes the original total. For one allowed loss it gives $1,1,3,5,11,21,\ldots$. With four pieces the original total is 10 and every single loss leaves coverage at least through 5. In general, for $r\le m$, deleting the largest $r$ pieces gives the smallest surviving total $S_{m-r}$. Maximizing only this guaranteed endpoint within the complete-survivor class can leave later weights undetermined.

## Three pieces and a common interval

Change the objective. Each surviving pair must weigh every integer up to a **common** endpoint, with gaps permitted above it. The unique optimal sorted triple is $(1,2,3)$ and the endpoint is 3.

For any pair $a\le b$, the possible positive values are among $a,b,b-a,a+b$. If it weighs 1, 2 and 3, then:

- For $a=1$, $b=1$ misses 3 and $b\ge4$ misses 2. Only $b=2,3$ work.
- For $a=2$, the difference must be 1, forcing $b=3$.
- For $a\ge3$, only the difference can supply either 1 or 2, so it cannot supply both.

Thus every surviving pair must be one of $(1,2),(1,3),(2,3)$. Each pair works and only a triple with three distinct values 1, 2 and 3 can consist of such pairs. Losing the 1 gives $(2,3)$, which reaches 5 but misses 4. This proves the upper bound without a limit on the sizes of the three pieces. By comparison, requiring full coverage for each surviving pair forces the first two weights to be 1, giving a worst-case endpoint of at most 2. The common-interval optimization for larger kits remains open in this experiment.

## Executing a certificate and a placement

Church numerals denote natural numbers and Scott lists hold the pieces in descending order. The right fold begins with the lightest piece. `Full` checks the prefix condition with a history of sums. `Ask` takes a kit, target, success handler and failure value. It returns either the success handler applied to an entire placement, or the failure value. A placement takes three handlers and a seed. It can list the pieces by pan, sum the weight on either pan or feed another calculation without decoding its intermediate result.

Here are the compressed terms for the search. Each bracket abstracts its variables to S and K. The constructors `Empty`, `Put`, `Left`, `Off`, `Right` and the coverage term `Full` are defined in the [textbook](../book/en/natural-numbers.md#what-can-a-balance-weigh-after-losing-a-weight). `Sub` is truncated subtraction. In `Layer`, $a$ is the total including the current weight $w$, and $f$ is the solver for the remaining lighter pieces.

```text
Try := [idwfqyn] Le i q (f (Sub q i) ([p] y (Put d w p)) n) n
Layer := [awf] Pair a ([qyn] Le q (Double a)
    (Try (Double w) Right w f q y
      (Try w Off w f q y
        (f q ([p] y (Put Left w p)) n))) n)
BuildStep := [wu] u ([bf] Layer (A b w) w f)
Base := [qyn] q (K n) (y Empty)
Build := Fold BuildStep (Pair 0 Base)
Ask := [lx] Build l ([af] f (A a x))
```

At a node of total $a$, a shifted remainder above $2a$ is impossible. For a smaller remainder $q$, the search tries costs $2w,w,0$ in order, skips costs above $q$, and passes the remaining cost to the lighter pieces. At an empty kit, zero succeeds and a positive remainder fails. On success each level wraps its placement around the returned tail. On failure it resumes the next admissible choice. Induction on the number of pieces proves completeness and correctness for every finite kit and target. For a complete kit and a target inside its range, the largest affordable digit always works. If it is less than two the remainder is below $w\le2s+1$ for lighter sum $s$, otherwise it is at most $2s$ by the node bound.

For $(2,3)$ and target 2, the shifted target is 7. Putting the 3 on the right costs 6 and leaves 1, impossible with a 2. Leaving the 3 off costs 3 and leaves 4, exactly the cost of putting the 2 on the right. This is a concrete failure of the greedy shortcut outside complete kits. With $(1,3,9)$ and target 5, the same SK answer read twice gives left mass 4 and right mass 9.

## Reproduction and scope

Run `python3 -B research/balance_weights.py` from the repository root. The interval argument, deletion criterion, three-piece classification and SK construction are human-derived. The program searches placements and corroborates the proofs with separate calculations.

- For every multiset of up to five weights in 1 through 6 and each allowed loss count, compare the criterion with deleting physical pieces and accumulating all reachable signed totals. This checks 2,442 kit/budget combinations. A separate search checks all 120 sorted triples with entries in 1 through 8 for the common interval.
- On eight example kits, two SK reducers check three loss budgets per kit, every nonnegative target through one above the total, and two arithmetic readings of a returned placement. All 87 observations finish within the 500,000-step bound, with a peak of 44,051. Reference plans come from independent enumeration of signed assignments in the same priority order.
- The [English demonstration](https://tertiozhang.github.io/algebra-in-sk/#numbers/balance-weights) runs the emitted SK terms. The host supplies the sorted physical kit, removes the chosen piece and formats the result. SK reduction establishes the displayed verdict and placement. The general arguments above are mathematical proofs outside the evaluator.
