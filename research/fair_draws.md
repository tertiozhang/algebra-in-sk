# Exact three-way choices with fair tosses

A deterministic SK program receives a supplied stream of H and T. Probability statements below put the independent fair-coin distribution on that input. A sample starts with no stored randomness. The cost is the number of fresh tosses read until the result is handed back. Read-ahead and unused suffixes matter when running the program twice.

## Three outputs and one unfinished branch

Read two tosses. HH chooses 0, HT chooses 1, TH chooses 2, and TT returns to the starting state. Before any fixed number of tosses k, all outcomes decided by that deadline have probabilities that are integer multiples of 2⁻ᵏ. This remains true for early exits, since their records can be padded to length k. As 3 does not divide 2ᵏ, bounded-depth exact thirds are impossible. More generally a uniform choice among m alternatives (m ≥ 1) has a fixed bound precisely when m is a power of two (including m = 1).

A given output first appears with probabilities 1/4, 1/16, 1/64, … on successive attempts. Their sum is 1/3. The chance of remaining undecided after r pairs is 4⁻ʳ, tending to zero. The all-T stream never returns a choice. Its probability under independent fair tosses is zero. `Wait` on a finite record means that the record ended before the choice was determined.

## Why the expected cost is optimal

Fix a deadline k and n equally likely final outcomes. Each length-k history has probability 2⁻ᵏ. The histories already committed to a given output have total mass at most 1/n, so at most floor(2ᵏ/n) such histories can belong to it. Writing T for the number of tosses read,

```text
P(T > k) ≥ (2ᵏ mod n) / 2ᵏ .
```

For n = 3 the residual history counts alternate between 1 and 2. The two-toss construction attains the bound at every k. Since E[T] is the sum over k ≥ 0 of P(T > k), the minimum mean is 2(1 + 1/4 + 1/16 + …) = **8/3**. No assumption of a finite decision tree is required.

## Drawing two independent digits jointly

Calling the single sampler twice on successive parts of a stream gives each ordered pair probability 1/9 and costs **16/3** tosses on average. To see why the unused suffix is still fair, fix any finite stopping record u. Under independent tosses the probability of seeing u followed by a particular v is P(u)/2^len(v). Sum over the disjoint stopping records for each first digit. The second draw therefore has the same distribution for every first result.

For a direct nine-way tree, double the unfinished nodes at each level, listing H before T and keeping their spatial order. Whenever at least nine children are available, assign the first nine one per ordered pair in the order (0,0), (0,1), …, (2,2). Continue with the rest. One period is as follows.

| Tosses read | Available children | Assigned this level | Still unfinished |
| ---: | ---: | ---: | ---: |
| 1 | 2 | 0 | 2 |
| 2 | 4 | 0 | 4 |
| 3 | 8 | 0 | 8 |
| 4 | 16 | 9 | 7 |
| 5 | 14 | 9 | 5 |
| 6 | 10 | 9 | 1 |

The single remaining node is TTTTTT. Repeat the whole tree below it. In one period each pair gets mass 1/16 + 1/32 + 1/64 = 7/64. Restarting with probability 1/64 gives each pair mass (7/64)/(1−1/64) = 1/9. Each coordinate is uniform and the coordinates are independent.

The unfinished counts repeat the residues 2ᵏ mod 9. Thus this tree also attains the counting lower bound at every deadline. The first six tail probabilities sum to 1+1+1+1+7/16+5/32 = 147/32. Each subsequent block is scaled by 1/64. The resulting optimal mean is **14/3**, saving **2/3** of a toss per pair over two separate optimal draws. The improvement is distributional. On THTH the separate method already yields (2,2) while the joint tree needs more input.

## SK implementation and tests

`Branch` gives the unused stream to the handler selected by its first toss. The single-draw recursion and the composition of two draws are defined in the [textbook](../book/en/natural-numbers.md#can-a-fair-coin-choose-among-three). For the joint sampler a host compiler builds the indicated six levels, replaces each success leaf with a handler applied to a Church pair and connects the one restart leaf by self-application. Bracket abstraction closes the resulting term. Once compiled, all choices, restarts and suffix passing execute by S and K reduction.

`python3 -B research/fair_draws.py` checks every record of length 0 through 6 for all three samplers against an independently programmed range-and-value sampler. It checks outcomes, unused suffixes, retries, the open-tail equations and an observation on a closed infinite suffix. The two reducers agree on all 398 observations (maximum 1,890 steps, budget 500,000). The finite census exercises the terms. The probability and optimality proofs apply to all depths. The algorithms and probabilities belong to classical random generation. We reconstructed this instance and its SK realizations. [Lumbroso, *Optimal Discrete Uniform Generation from Coin Flips, and Applications*](https://arxiv.org/abs/1304.1916) · [Implementation](fair_draws.py) · [Run the three samplers](https://tertiozhang.github.io/algebra-in-sk/#numbers/fair-draws)
