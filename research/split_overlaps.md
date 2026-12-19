# How many overlaps recover coprime splits?

[Lesson 89](../book/en/primes.md#split-overlaps) · [Interactive comparison](https://tertiozhang.github.io/algebra-in-sk/#numbers/split-overlaps) · [Reader and decoder](split_overlaps.py)

## What is hidden?

Take a positive integer with r distinct prime divisors. Regard each full prime power as one indivisible block. In each of m ordered coprime splits, a block goes left or right. Either side may be 1. The data to recover are the **multiset of records** carried by the blocks, each record listing the m choices. Repeated records count with multiplicity. The all-right record counts too. The block names and the exponents inside a block are outside the target.

We know r. A query selects a nonempty subset Q of the splits and returns the number of blocks on the left in **all** of them. Equivalently this is the number of distinct primes common to the selected left factors. The order of the query is the size of Q. The only numerical answers available are these intersection counts. The empty query costs nothing and returns r.

**Example.** For 210 the left factors (35,21,15) give records RRR, RLL, LRL, LLR. The left factors (6,10,14) give LLL, LRR, RLR, RRL. Both answer 2 on every singleton and 1 on every pair. Their triple counts are 0 and 1.

## Three bounds

Assume m ≥ 1 and at most s distinct records where 1 ≤ s ≤ 2^m. Let

$$
k=\min(m,1+\lfloor\log_2 s\rfloor).
$$

1. **Order.** Queries of order at most k always suffice. No smaller order works in general, even adaptively.
2. **Fixed questions.** A list chosen before any answers needs exactly the following number of queries in the worst case, even if queries of higher order are allowed.

$$
F(m,s)=\sum_{j=1}^k {m\choose j}.
$$

3. **Adaptive questions.** An explicit strategy with maximum order k uses at most

$$
A(m,s)=\sum_{i=0}^{m-1}\min(2^i,s)\ \le\ ms.
$$

For m ≥ s a lower bound for any always-correct deterministic strategy is (s − 1)(m − s). In each of these worst-case statements the hard examples already work at the single known total r = s. The upper bounds work at arbitrary total with at most s distinct records. We do not assert the same lower bounds at every larger prescribed total. With r = 0 the empty multiset is known.

| Splits m | Blocks r = s | Necessary order | Fixed list | Adaptive upper bound | Adaptive lower bound from anchors |
|---|---|---|---|---|---|
| 3 | 3 | 2 | 6 | 6 | 0 |
| 16 | 4 | 3 | 696 | 59 | 36 |
| 32 | 8 | 4 | 41,448 | 239 | 168 |

The first lower bound of zero is uninformative. For fixed s ≥ 2 and growing m the adaptive complexity is linear. The comparison counts oracle calls, not CPU time, reduction steps, or the cost of obtaining an intersection.

## Why every small question can be indispensable

Fix any nonempty Q of size d ≤ k. Construct two populations. One has a record for every even subset of Q, the other for every odd subset. A subset specifies precisely the splits in which the block goes left. Every split outside Q is right. Each side uses 2^(d−1) blocks. Pad both with identical all-right records to total s.

A question involving an outside split returns zero on both. For any proper subset of Q, toggling an unused position pairs all matching even and odd subsets. Only Q itself distinguishes the two populations. This forces Q into every universal fixed list. At d = k the same example prevents every strategy restricted to lower order from ever separating the populations.

The quantifiers matter. The fixed-list argument uses a different pair for each missing question. It does not force one adaptive run to ask all these questions.

## A square system with an integer inverse

Suppose we already know a set W of h distinct prefixes. Each w in W has an unknown weight f(w). An overlap query on these positions sums the weights of words left at all requested positions. For this subproblem the empty query also counts as a request. We claim that **exactly h selected sums suffice**, with largest order at most ⌊log₂ h⌋ and using only addition and subtraction to invert them.

When h = 1, ask for the total weight with no restrictions. For h > 1, ignore the common suffix after the last varying position j. Delete j and that suffix. Let U be the union of the resulting shorter prefixes and B the set present on both sides of j.

- Recurse on U with questions omitting j. This gives the total at each shorter prefix.
- At prefixes with only one extension, the total already gives that extension's weight. To solve for the left portions at B, recurse on B. To answer its internal request Q, ask Q together with j and subtract the contributions of matching prefixes known to extend only left.
- At each prefix in B, subtract the recovered left portion from its total to obtain the right portion.

There are |U| + |B| = h requests. The two lists are disjoint since only the second includes j. Only this second recursion raises the order, and |B| ≤ h/2. The first recursion can keep h unchanged when B is empty, but always shortens the words. The empty support costs zero. This proves the bound and the integer inverse. In particular no division, numerical fitting or search over all possible record tables is required.

## Learning the next split

Start with r copies of the empty prefix. After i splits the positive prefix counts and their support W are known. Let f(w) be the number of copies of w taking the left side in split i + 1. Each internal request of the previous construction becomes one real question by adding split i + 1. Solve for all f(w). The remaining copies go right. Discard zero counts and repeat.

Thus the exact number of questions on a particular input is the sum of the numbers of distinct prefixes just before each split. It is bounded by A(m,s). The new split adds one to the order bound. No questions repeat since the last selected position identifies the round. No prior knowledge of s is needed to run this algorithm. Its order and cost adapt to the realized prefixes. Asking all questions of order at most k in advance can simulate it, finishing the fixed-list upper bound.

For example, with three blocks and the first two splits disjoint, the current words can be RR, RL, LR. To split them by C ask C, BC and AC. The latter two answers give the left counts for RL and LR directly. Subtract both from the first answer for RR. If LL is present too, ABC recovers its left count before those subtractions.

## A lower bound for adaptive queries

Restrict attention to inputs where each split sends exactly one block left. Tell the learner in advance that the first s splits select different blocks. Call these the anchors. Every further split has an unknown color denoting which anchor it agrees with. Recovering the multiset determines all the colors relative to the anchors. A nonempty query now asks whether its selected vertices are monochromatic.

An adversary keeps a graph of required inequalities, initially the clique of s anchors. All proper colorings with these s colors and fixed anchor colors remain possible. If some remaining coloring makes a query nonmonochromatic, answer zero and add a single edge between two selected vertices that differ in that coloring. Otherwise answer one. The graph stays colorable, and every remaining coloring agrees with the transcript.

At termination the coloring must be unique. For each pair of colors the graph induced by those colors must be connected. The two anchors are adjacent. On any other component one could interchange the two colors without affecting anchors, contradicting uniqueness. If the class sizes are nᵢ and nⱼ, this requires at least nᵢ + nⱼ − 1 edges of that color pair. Summing gives at least (s − 1)m − binom(s,2) edges. Subtract the initial binom(s,2) edges. Each response added at most one, proving the claimed lower bound. This proof permits queries of arbitrary order. Within this restricted family the bound is exact. For each new vertex compare it to at most s − 1 anchors in turn. If none matches, the last color is forced. The lower bound for the unrestricted problem need not be tight.

## Experiment and provenance

The overlap model and inversion procedure were chosen by hand. The host chooses the next questions and performs the integer subtractions. A single 79-leaf SK term reads the queried overlaps from Church lists of selectors and records. The input records are hidden from the recovery routine. A separate direct count checks every SK reading used in the experiments. The proof of the general bounds is external.

Run `python3 -B research/split_overlaps.py`. The test covers all 5,425 multisets on one through four labeled splits and zero through four blocks, including repeated records. The first three dimensions also replay the questions through two SK reducers. For six splits and eight blocks it checks all 56 parity witnesses of sizes one through four against all 63 nonempty queries. The larger example uses 32 distinct balanced splits of eight blocks, the first three separating all eight. It issues 239 SK queries of order at most four. Peak cost is 2,823 contractions per query under a budget of 50,000. The browser replays the small count queries and derives feasible triple counts by nonnegativity.

As an independent check on the anchor lower bound we also optimized the entire binary decision tree on small cases. Start with all s^b assignments of b extra vertices to s anchor colors. At a node, partition the surviving assignments by whether the selected vertices are monochromatic. Ignore questions with an empty side. A singleton needs depth zero, and a larger pool needs one plus the minimum over questions of the larger child depth. Cache by the surviving pool. The exact depths for (s,b) = (2,3), (3,1), (3,2), (3,3), (4,1), (4,2) were 3, 2, 4, 6, 3, 6. This separate calculation and a 500-case weighted check are outside the default test suite.

The parity examples are instances of combinatorial trades. See [Ghorbani et al., Lemma 4](https://arxiv.org/pdf/1810.02296#page=6) on the minimum volume of a trade. For the broader problem of identifying distributions by low-degree moments see [Chen and Moitra](https://arxiv.org/abs/1803.06521). Their subcube model differs from the exact integer overlap oracle here. Within this project, [earlier recovery on graphs](prime_recovery.md) uses different structural promises and [powered-product measurements](prime_split.md) allow richer questions. The query bounds here apply to raw intersections only. No priority claim is made.
