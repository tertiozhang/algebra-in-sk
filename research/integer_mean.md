# An integer mean with the last entry still unknown

[Choose a last number](https://tertiozhang.github.io/algebra-in-sk/#numbers/integer-mean) · [First examples](../book/en/natural-numbers.md#can-we-choose-before-the-last-number-arrives) · [Code](integer_mean.py)

For `n ≥ 1`, any sequence of `2n−1` integers has n distinct positions whose sum is divisible by n. For `n ≥ 2`, `n−1` zeros followed by `n−1` ones show sharpness. At n=1 the empty sequence is too short. This is the [Erdős–Ginzburg–Ziv theorem, 1961](https://nonagon.org/ExLibris/sites/default/files/pdf/Erdos-Ginzburg-Ziv-Theorem-1961.pdf#page=1). The following construction uses the prime pairing and multiplicative reduction explained by [Choi, Kang and Lim, §1](https://arxiv.org/abs/2208.07728). Their faster algorithm has a different cost model. We use a small residue table so the compiled program can be read and replayed.

## Compile before x arrives

Given the first `2n−2` nonnegative integers, return a **closed SK term**. Give it an output action, the missing value x and a builder carrying that position. It returns an exact mean and the n original positions. The compiler runs in Python. Sorting, table construction and prime factorization happen only on the known data. No choice of x is required to construct the term. The compiled term performs division, selection and composition in SK. All values in the implementation are Church naturals; the integer existence theorem also follows by translating the original row into the naturals and translating the mean back.

**Prime n=p.** Sort the prefix by residue modulo p, preserving positions. If p entries have the same residue, fix that group and its integer mean. Otherwise pair entry i with entry `i+p−1` for `1 ≤ i ≤ p−1`. Their residues differ, since equality would enclose at least p equal residues.

Pick one entry per pair. After each pair keep just one sum and its positions per reachable residue. Replacing one partial choice by another of the same residue preserves every possible continuation. If R is the old nonempty set of residues and a,b are the next pair, the new set is `(R+a) ∪ (R+b)`. If R is proper, its size grows by at least one. Equality of the translates would make R invariant under the nonzero shift b−a, whose multiples visit every residue modulo p. After p−1 pairs all p residues occur.

For each possible remainder r of the late x, save positions u with sum `s ≡ −r (mod p)` and the offset `c = (s+r)/p`. Given `x=pq+r`, this entry returns mean `q+c` and the saved positions followed by the incoming ones. The intermediate search keeps at most p states per pair instead of storing all `2^(p−1)` choices. This bounds the number of states, not the cost of copying their witnesses.

**Why unequal pairs alone can fail.** Modulo four, three pairs (0,2) give only even residues. A late 1 cannot be included with one member of each pair. The four-position solution can ignore the late input altogether. In the original six entries choose two zeros and two twos.

**Composite n=pm.** Use the p-solver on known items to extract `2m−2` disjoint groups of p. Before the final such extraction there are `3p−2 ≥ 2p−1` known items. Exactly `2p−2` remain after the extractions. Compile those into a p-stage that waits for the late item. The already prepared `2m−2` group means are the prefix for an m-solver waiting for that p-stage's result. Selecting m groups uses pm different original positions. All groups have the same size, hence their mean is the mean of their union. Induct on the number of prime factors. At n=1 pass the incoming item directly to the output action.

## A program that passes both a number and its evidence

A builder w represents a row of positions by what it does to a tail. `I` denotes the empty row, `Cons i` adds a position, and `B u w` joins the rows. A stage takes its continuation first. Thus `B Early Late Out x w →* Early (Late Out) x w`. No intermediate list has to be decoded and handed back to the program by its host. `Out` finally reads the mean and fills the tail with the empty list. The [textbook](../book/en/natural-numbers.md#can-we-choose-before-the-last-number-arrives) gives the bracket abstractions and worked reductions. The [browser](https://tertiozhang.github.io/algebra-in-sk/#numbers/integer-mean) runs the expanded term and checks the positions against the original cards.

## How much does factor order cost?

There are two cases for the compiled stages. A fixed stage ignores its incoming arguments. All later results are then constant in x, with an earlier witness. Otherwise every stage uses the live item. The output positions then distinguish **exactly n cases**:

* If two x give the same set of positions, the earlier sum is the same, and divisibility requires the two x to agree modulo n.
* Increasing x by n keeps every remainder unchanged and increases the last mean by one. More generally, for successive factors `p₁,…,pₖ`, each remainder path occurs. Reverse `y = floor(x/p)+c_r` by taking `x=p(y−c_r)+r`, then reduce the recovered input modulo n. Later adding a multiple of n retains the path. There are n paths in all.

The tight zero/one prefix forces every method to use the late position. Each of its n residues requires a different answer set. If a decision procedure uses binary tests and its leaves prescribe fixed position sets, its worst case needs at least `ceil(log₂ n)` tests. For `n=2^k` our k stages meet that decision bound. Each stage uses one binary remainder to choose its row. Performing the division, representing integers and constructing output are separate costs. A live plan can also be produced for a prefix that already contains a witness, so it is not a test for the absence of earlier witnesses.

Count **literal occurrences of earlier position labels in the prepared rows**. A table with one full witness for every residue needs `n(n−1)` occurrences on a tight prefix. In a live factorization stage j the incoming blocks have size `M = p₁···p_(j−1)`. Its p rows each store p−1 earlier blocks, giving `M p(p−1)` occurrences. Summing these costs over the stages gives an exact count for this encoding.

For adjacent factors a,b, putting a first instead of b changes this count by `M(b−a)(a−1)(b−1)`. Later costs are unchanged. Swapping adjacent factors therefore makes **descending order cheapest** among these live factorizations. At n=6 the orders (3,2) and (2,3) need 12 and 14 labels, respectively, against 30 in a flat table. At eight, three binary stages need 14 labels against 56. For powers of two the sum telescopes to `2(n−1)`. On the tight prefix residues 0 and 1 force the use of every earlier zero and every earlier one between them. In a representation that must store each used old position literally, `2n−2` is therefore a lower bound, attained in this binary construction.

These comparisons count neither the expanded SK syntax nor preprocessing time. Generating indices from a formula, sharing subterms or ignoring the live input can change the comparison. We do not claim optimality among all programs or a new additive number theory theorem.

## Checks

Run `python3 -B research/integer_mean.py`. The compiler is exercised on every sorted residue prefix through n=6, then every possible last residue. Both prime orders are checked on the tight family through n=100. Separate SK reducers read one list of Church naturals from each compiled term. Equality means exact agreement on the ordered positions and mean. A separate arithmetic check accepts any n distinct in-range positions with the correct sum. The shared observation limit is 500,000 steps. Exhausting it would leave the reading unknown.
