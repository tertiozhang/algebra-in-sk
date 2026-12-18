# When primes act as colors

[Run the experiment](prime_graph.py) · [General product clauses](prime_clauses.md) · [First example](../book/en/primes.md#prime-colors)

Fix any integer $m>1$. Let $r$ be its number of distinct prime factors. Label every vertex i of a finite simple graph with a positive integer $x_i$. Use the same predicate $D(u)$ meaning $m\mid u$ everywhere.

$$
\bigwedge_{\{i,j\}\ \mathrm{edge}} D(x_i x_j)
\quad\Longrightarrow\quad
\bigvee_i D(x_i^2).
$$

**A counterexample exists if and only if the graph can be properly colored with at most r colors.** Repetitions of a prime in m make no difference to this particular test.

* From a counterexample, color each vertex by any prime power $p^e$ of m whose full exponent is missing from $x_i^2$. The exponent of p in $x_i$ is then less than $e/2$. Neighbors cannot choose the same prime since their exponents would add to less than e.
* From a coloring, assign each color a different prime p of m. Put $x_i=m/p^e$ at every vertex of that color, removing the whole prime power. Adjacent labels supply every prime power between them. Each square still lacks its own prime.

For a cycle of length five, the implication holds at 6 and 12. Two colors would have to alternate, which cannot close an odd cycle. At 30 take 15, 10, 15, 10, 6 in order. Every edge product is divisible by 30. None of the five squares is.

The square in the conclusions matters for repeated prime factors. With $m=4$ the graph consisting of one edge cannot be colored with one color. Putting 2 on both ends makes the product divisible by 4 and neither single label divisible by 4. The square condition correctly excludes that assignment.

This uses the classical zero-product adjacency in the residue ring. Compare [Anderson and Livingston, The Zero-Divisor Graph of a Commutative Ring](https://www.sciencedirect.com/science/article/pii/S0021869398978401). Here we explicitly exclude labels with square zero and allow vertices of the input graph to share labels. We do not assert novelty.

## What limiting the number of variables changes

Now restrict to **squarefree** m and n with $1\le r<s$ prime factors respectively. As in [the general theorem](prime_clauses.md), allow any number of product premises. Suppose there are at most v distinct variables and at most k alternative conclusions. A separating law exists exactly when

$$
r < \min\left(k,\binom{v}{\lfloor v/2\rfloor}\right).
$$

**Upper bound on the number of primes needed to exhibit failure.** A failure for r primes can always be reproduced with s by supplying the extra primes in every variable. For the other direction take a counterexample for s. For each prime record the set of variables **missing** that prime. A product fails the divisibility test precisely when its set of variable names lies inside one of those sets. Discard duplicate sets and sets contained in another. The remaining incomparable sets preserve every product test. There are at most as many as the middle binomial coefficient. Indeed, a random permutation of the variables has a given j-element set as a prefix set with probability $1/\binom{v}{j}$. No two incomparable sets can both be prefixes, so the sum of these probabilities is at most one.

We can also keep just one witnessing prime per failed conclusion. Either way, restricting to the retained primes preserves the given counterexample. If r suffices, use a distinct prime of m for each retained set and put every unused prime in every variable. Therefore no separator can exist when either bound is at most r.

**Matching construction.** Choose $r+1$ different subsets of size $\lceil v/2\rceil$. For each pair of subsets require the product over their union to be divisible. For the conclusions ask that at least one of the individual subset products be divisible. Any failure needs $r+1$ different primes since a prime missing from two subsets is missing from their union. With s primes, assign a different prime to be missing precisely on each subset and supply all remaining primes everywhere. The equal sizes ensure no subset contains another. This proves sharpness.

With **one premise** the exact bound instead uses v in place of the binomial coefficient. For each prime, retain just one variable containing it in the premise. Removing its other occurrences cannot repair any failed conclusion. There are at most v distinct choices, and primes with identical choices can be collapsed. For sharpness the omitting-one-factor law uses $r+1$ variables and $r+1$ alternatives.

### Four variables and six primes

With just four variables we can distinguish 2,310 (five primes) from 30,030 (six). Assume each of the four triple products is divisible and ask that one of the six pair products be divisible. The union of two different pairs contains a triple, so the same proof works. For 30,030 the four inputs

```text
1001, 195, 110, 42
```

make every triple pass and every pair fail. Four variables are minimal, six alternatives are minimal, and one premise would require at least six variables.

## SK and independent checks

The coloring and variable bounds above are external mathematical arguments. In `python3 -B research/prime_graph.py --full`, a closed SK predicate uses [multiplication](natural_numbers.py) and [remainder](number_remainder.py) on Church numerals. A second term accepts the predicate and five labels. It tests the five squares and the five edges with short-circuit selection. It returns K on a counterexample and K I otherwise. Neither coloring nor a lookup table is used by this term.

Two reducers agree on all 307 assignments using the color representatives for 6, 12 and 30, with 0, 0 and 30 counterexamples respectively. The combined cost is 2,308,963 contractions. Separately a Python check compares residue enumeration with color enumeration on all 1,125 combinations of labeled simple graphs on one to four vertices and moduli 2 through 16. The default run uses six SK examples and the full small-graph comparison.
