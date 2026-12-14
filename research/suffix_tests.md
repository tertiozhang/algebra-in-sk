# The least decimal multiple and the cost of identifying a prefix

[Run the questions](https://tertiozhang.github.io/algebra-in-sk/#numbers/suffix-tests) · [Code](suffix_tests.py) · [First example](../book/en/natural-numbers.md#suffix-tests)

Use positive decimal strings beginning with 1 and continuing with 0 or 1.
Choose a divisor `n ≥ 1`. A test appends a suffix of these digits to an
unknown prefix and asks only whether the result is divisible by n. The empty
suffix is allowed. **Each question starts afresh from the original prefix.**
The price is one per answer regardless of suffix length. There is no access
to intermediate answers, the prefix length or a state index.

Two prefixes represent the same state exactly when every suffix gives
the same answer. We want the state, not the original digits. Compare two
machines with seven states each.

| Divisor | Least multiple in this alphabet | Fixed questions | Adaptive, worst case |
|---:|---:|---:|---:|
| 7 | 1001 | 6 | 6 |
| 64 | 1000000 | 6 | 3 |
| 12 | 11100 | 4 | 3 |
| 28 | 100100 | 8 | 6 |
| 384 | 1110000000 | 9 | 4 |

With 7, every question can pick out just one remainder. With 64, appending
two zeros asks whether the original number has at least four trailing
zeros. This splits the seven possibilities three against four.

## Which prefixes can be merged?

Write `n = 2^a 5^b m` with `gcd(m,10)=1` and `h = max(a,b)`.
Removing all trailing zeros leaves a number ending in 1, coprime to 10.
Thus divisibility requires both a zero residue modulo m and at least h final
zeros. We get the following **m + h states**.

- `R(r)` for each nonzero remainder r modulo m.
- `Z(c)` for residue zero, with c the number of trailing zeros capped at h.

Only `Z(h)` accepts. Reading digit d changes the residue to `(10r+d) mod m`.
A nonzero residue stays nonzero under digit 0. A transition from nonzero to
zero must therefore use 1, resetting the count to zero. At residue zero, 0
increments the capped count and 1 resets it if the new residue is still zero.
These rules show that equal states stay equal under every continuation.

All classes are reachable. Choose a positive t with `10^t ≡ 1 (mod m)`
by finiteness and invertibility, taking t = 1 for m = 1. Repeating the
t-digit block consisting of 1 followed by t−1 zeros adds one modulo m.
For a prefix ending in 1 use blocks of t−1 zeros followed by 1, dropping
initial zeros. Exactly m of these blocks reach `Z(0)`, then zeros reach
the other chain positions. The start convention for evaluating a word is
`Z(h)`. The search itself always consumes a leading 1.

Now fix a suffix of length k and decimal value v. Divisibility requires
`10^k r + v ≡ 0 (mod m)`, singling out just one residue. When k ≥ h, the
last h digits settle the trailing-zero condition. When k < h, success requires
that the suffix be all zeros, and then r must be zero. Consequently every
nonempty yes set has one of two forms.

1. A singleton `R(r)`. From any nonzero r, concatenate m−r of the first
   kind of block above, then h zeros. This accepts exactly that residue.
2. A final segment `Z(j), …, Z(h)` for any j from 0 to h. Use h−j zeros.

An empty yes set is possible exactly when h > 0, by appending a 1.
This exhausts the tests, separates all the proposed states and proves
minimality. Allowing other decimal digits would invalidate the trailing-zero
argument. For example, 64 itself has no trailing zeros.

## The smallest positive multiple

Let M(n) denote its decimal word. Then **M(n) = M(m) followed by h zeros**.
Every solution ends with those zeros. Deleting them leaves a positive
multiple of m since 10 is invertible modulo m. Conversely appending them
to any solution for m works. The operation preserves order.

To find M(m), start at the residue of 1 and use breadth-first search with
edge 0 before edge 1. Store the parent and digit only on the first visit.
A later prefix at that residue is longer or lexicographically larger at the
same length. Every suffix that completes it also completes the earlier one
with a smaller final value. The first path to zero is minimal, and following
its parents recovers the word. There are at most m visits and the answer for
n has at most m+h digits. This construction works even when m = 1.

## How many questions?

Put `q = m−1` and `z = h+1`. For a fixed list, z−1 cuts are necessary
to separate adjacent chain positions. To distinguish the lowest chain
position and the q other residues, another q tests are necessary because
each test on these q+1 possibilities can isolate at most one. All q
singleton tests plus those z−1 cuts suffice. The exact cost is **q+z−1**.

For adaptive tests the minimum worst-case depth is

- `ceil(log₂ z)` if q = 0, by ordinary binary search on the chain.
- `ceil(log₂(z + 2^(q−1)))` if q ≥ 1.

Here is a capacity proof for the second line. A subproblem may have z = 0.
With q ≥ 1 singleton states and d questions left we need d ≥ q−1 even
without the chain. For such d the largest chain that can also be identified
has length **2^d − 2^(q−1)**.

For the upper bound on capacity, induct on d. At d = 0 only q = 1, z = 0
is possible. Discard constant questions. A chain cut can take at most
`2^(d−1)` chain positions into the yes branch. The no branch still has
q singletons, hence it can handle at most `2^(d−1) − 2^(q−1)` chain
positions by induction. If instead we test a singleton and q ≥ 2, the no
branch can handle at most `2^(d−1) − 2^(q−2)` positions, within the same
bound. For q = 1 the no branch has at most `2^(d−1) ≤ 2^d−1` positions.

To attain the bound, with z > 0 we have d ≥ q. Cut off the top
`min(z,2^(d−1))` chain positions. On yes, binary search them. On no,
the remaining chain fits the capacity for d−1 and the same q. Once the
chain is gone, at most q−1 singleton questions suffice. This also works
for a single state, which takes no questions.

## Closed SK operators and independent checks

Index the states by c for `Z(c)` and h+r for `R(r)`. Use the corresponding
projection `Qᵢ = [x₀ … xₗ] xᵢ`, with ℓ = m+h−1. Brackets denote SK
abstraction. Writing δ for the transition rule gives these closed terms.

```text
I = S K K                  B = S (K S) K
Yes = K                    No = S K
D_d = [q] q Q_{δ(0,d)} … Q_{δ(ℓ,d)}
Hit = [q] q b₀ … bₗ        bᵢ = Yes exactly at i=h, otherwise No
Word(empty) = I            Word(wd) = B D_d (Word(w))
Probe(w) = B Hit (Word(w))
Leaf(i) = K (numeral i)
Branch(p,L,R) = S (S p L) R
```

The last expression applied to q reduces to `p q (L q) (R q)`. One suffix
predicate chooses between two programs that each receive the **same** q.
The host designs the representation, searches the finite graph and compiles
the tree. The SK term executes the choices and returns an iteration numeral
without decoding an intermediate state. The lower bound concerns trees
whose only observations are the permitted probes. If one could apply a
projection to arbitrary labels, one application would reveal its index.

Run `python3 -B research/suffix_tests.py`. For divisors 1 through 512,
a separate search on full remainders and repeated partition refinement
check the least word, the quotient and both edges of every reachable residue.
For all 69 cases with at most 12 states, inverse images of the accepting set
enumerate every distinct suffix test. Enumeration of fixed test subsets and
minimax over smaller pools check both formulas. The five examples above add
487 dual-reducer checks of transitions, prefixes, questions and compiled
trees. The maximum observed cost is 1,584 contractions against a per-call
budget of 500,000. A cutoff is inconclusive and fails the run.

## Background

The least multiples are [OEIS A004290](https://oeis.org/A004290/internal).
[Boris Alexeev](https://arxiv.org/pdf/cs/0309052) studies minimal divisibility
automata for a full base alphabet. Here the alphabet is restricted even
though the base remains ten. [Arthur Gill](https://doi.org/10.1016/S0019-9958(61)80003-X)
distinguishes preset and adaptive state identification experiments.
The proof above derives the counts for resettable suffix questions with
one terminal answer. We make no priority claim.
