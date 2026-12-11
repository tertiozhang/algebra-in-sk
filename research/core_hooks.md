# Which forbidden hook lengths follow from the others?

Let T be any nonempty finite set of positive integers and S the set of all finite sums from T, with repetitions and the empty sum allowed. For a positive integer h, the following are equivalent.

1. Every integer partition avoiding hook lengths in T also avoids h.
2. h belongs to S.

When h lies outside S there is an explicit counterexample. Its first-column hook lengths are the positive numbers h−s for s in S and s<h. The equivalence also gives a decision procedure for redundant conditions: forbidding T and forbidding U select exactly the same partitions if and only if each set of generators can be made from the other.

## From cells to differences

Draw a partition with k nonempty rows of lengths λ₁ ≥ … ≥ λₖ ≥ 1. A hook consists of a cell, the cells strictly to its right in its row and the cells strictly below in its column. The first-column hook lengths are the distinct positive numbers xᵢ = λᵢ+k−i. Mark their positions on a ruler starting at 0 and call this finite set B. Conversely, any finite set of positive marks x₁ > … > xₖ gives the unique partition with λᵢ = xᵢ−k+i. These lengths are positive and weakly decreasing. The empty set gives the empty diagram.

Each cell in row i corresponds to one empty ruler position y<xᵢ. Its hook length is xᵢ−y. To see this, let λ′ⱼ denote the height of column j and set yⱼ = k+j−λ′ⱼ−1. These yⱼ are nonnegative and strictly increasing. Rows meeting column j have their marks above yⱼ. Rows below the column have their marks below yⱼ. Thus yⱼ is empty, and for a cell (i,j) the difference xᵢ−yⱼ = λᵢ−j+λ′ⱼ−i+1 counts exactly its hook. There are xᵢ positions below xᵢ, of which k−i are marked. The remaining λᵢ positions account for the entire row and prove the converse.

In particular, the multiplicity of length d is the number of x in B for which x−d ≥ 0 is empty. Length d is absent exactly when every eligible mark stays marked after moving back by d. The boundary at zero matters. Zero is empty, so a bead at d always contributes a d-hook.

## Which absences are forced?

A succession of backward moves of lengths in T can be applied to any mark large enough for their sum. All intermediate positions stay nonnegative. If each individual move preserves marks, their sum does too. This proves every positive member of S is forced absent. In particular, avoiding d is equivalent to avoiding every positive multiple of d, which agrees with the usual definition of a d-core.

For the other direction take h outside S and mark B = {h−s : s ∈ S, s<h}. This includes h because 0 ∈ S. For a mark x = h−s and d ∈ T with x ≥ d, we have x−d = h−(s+d). Equality to zero is impossible, since it would give h=s+d in S. Thus x−d is another mark. The resulting partition avoids T, and the bead at h over the empty position 0 gives an h-hook. Its largest first-column mark is h, so h is also its largest hook. This proves the equivalence for every positive h and supplies a finite certificate in each direction: a sum of forbidden lengths, or a diagram.

Example: forbidding 3 and 4 forces 7 = 3+4. To realize 5, subtract the reachable sums 0, 3, 4 to get marks 5, 2, 1, hence rows (3,1,1). Forbidding 4 and 6 forces all their positive sums. It allows 2, even though 2 divides both numbers. The one-row partition (2) witnesses the distinction.

## How many diagrams can there be?

Every mark in a qualifying partition is a positive gap of S, because the mark itself is a first-column hook. A finite subset of the gaps gives a qualifying partition exactly when it includes the mandatory predecessors x−d ≥ 0 of every chosen x, for every d in T. For a gap such a predecessor is itself a positive gap, since otherwise x would be reachable. This is the order-ideal description.

If gcd(T)=1, there are finitely many gaps: modulo any generator m, all residues are reachable, hence the least reachable value in each residue and every value m steps above it are reachable. There are only finitely many subsets of the gaps. If gcd(T)=g>1, every kg+1 for k≥1 is a gap. The construction above produces a diagram with each of these distinct largest hooks. Thus there are infinitely many qualifying diagrams. This uses the gcd of the whole list: for instance {6,10,15} has gcd 1 even though each pair has a larger gcd.

For T={3,4}, the gaps are 1, 2, 5. Choosing 5 requires both 1 and 2. The five allowed first columns give the empty diagram, (1), (2), (1,1), and (3,1,1). For coprime a,b the classical count, including the empty diagram, is binom(a+b,a)/(a+b). We use this as an independent oracle. The preceding argument proves finiteness and the order-ideal description without using the counting formula. See [Jaclyn Anderson, 2002](https://doi.org/10.1016/S0012-365X(01)00343-0) and [Stanley and Zanello, §1](https://math.mit.edu/`rstan/papers/core.pdf). For the general relation between missing hook lengths and additive semigroups, see [Chen, Kaplan, Lawson, O’Neill and Singhal](https://arxiv.org/abs/2211.17090).

## SK realization and search boundary

The input stream counts representations of each natural number as a sum using the given lengths; the earlier `Allow` operator constructs it in SK. `Positive` reads a count as a Boolean. `Witness h` reverses the first h flags into the positive bead positions of a zero-padded ruler. This constructor is used when h is unreachable. `Hits n d` counts shifted marks minus overlaps for the first n positions, with n greater than the largest bead. Passing the generated ruler directly to `Hits` verifies the prohibited and requested lengths in the same representation. The host converts marks to a row diagram for display. An observed numeral is read by its iterations on fresh symbols f and x.

The problem, representation, reductions and counterexample formula were chosen by hand. Host enumeration of order ideals proceeds upwards, ruling out any choice with an absent prerequisite. It agrees with the classical formula on 20 coprime pairs, totaling 2,944 diagrams. Direct cell counts match every bead-difference multiplicity on all 915 partitions of sizes 0 through 16. Among 3,048 implications for nonempty subsets of {2,…,8} and targets 1 through 24, 636 outside-sum cases have independently checked diagram witnesses. Two SK reducers agree on 141 observations for three step sets and targets 1 through 9; each was capped at 500,000 steps and the largest took 29,429. The finite observations check the implementation. The proof above applies without those bounds. This experiment reconstructs established core-partition mathematics.

[Run the experiment](core_hooks.py) · [Beginner lesson](../book/en/natural-numbers.md#if-two-hook-lengths-are-missing-which-others-must-be-missing) · [Interactive diagrams](https://tertiozhang.github.io/algebra-in-sk/#numbers/core-hooks)
