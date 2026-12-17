# The weight of an extra question

[Interactive comparison](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-split) · [SK compiler and checks](prime_split.py) · [First lesson](../book/en/natural-numbers.md#prime-split)

Three hidden **squarefree** positive integers x, y, z have seven possible
nonempty prime supports. A support records exactly which positions contain
a prime. The goal is to recover all seven counts, with no bound on them.
We may query only the number of divisors of $x^a y^b z^c$. Nonnegative
integer powers are allowed. One such question has weight $a+b+c$.

## Sharp budgets

Minimize the worst-case sum of weights, or separately the largest
weight of any one question. The same witnesses attain both minima.
These are information costs, with exact integer answers and unrestricted
decoding. A repeated question can reuse the earlier answer in this model.

| Questions allowed | Minimum total weight | Minimum heaviest question | A fixed list attaining both |
|---|---:|---:|---|
| 1 | 22 | 22 | (4,6,12) |
| 2 | 11 | 6 | (0,1,4), (1,2,3) |
| 3 | 8 | 4 | (0,1,1), (1,0,1), (1,2,1) |
| 4 or more | 8 | 3 | (0,0,1), (0,1,1), (1,1,0), (1,1,1) |

### Why adaptivity cannot lower these bounds

For a fixed question w, each support S has a marker
$1+\sum_{i\in S} w_i$. Factor each marker and stack its prime
exponents as a column. The vector of prime exponents in the answer
is this matrix times the unknown count vector. Stack the matrices for
all questions on a path. [Full column rank](prime_scan.md#when-a-fixed-question-works)
is sufficient for recovery. Every nonnegative integer vector is a legal
input, by using fresh primes.

Consider any deterministic strategy with bounded depth and a **finite
menu** of possible questions. The answers need not be bounded. There
are still only finitely many lists of questions. For every deficient
list pick a nonzero integer kernel vector by clearing denominators.
Take a single integer M larger than all absolute coordinates of all
these vectors, or 1 if there are none. Run the strategy with every
count equal to M.

If its list were deficient, add the corresponding vector to that input.
The new input remains legal. All answers along the original path are
unchanged, so the strategy follows the very same path, including the
stopping decision. It cannot be correct on both. Thus on this input
the strategy asks a full-rank list. **Freeze that list** and use linear
inversion for every input. Its costs obey the same worst-case limits.

This argument works for any finite collection of nonempty supports
with unrestricted multiplicities. A weight ceiling makes the menu
finite. Under a total budget even the number of useful questions is
bounded since zero weight conveys nothing. The argument does not
optimize average cost, apply to a bounded set of count vectors, or
remove the value of adaptivity when the powers themselves can be
[unbounded](prime_scan.md#two-adaptive-questions-without-a-bound).
For a related classical question, [Cantor and Mills](https://doi.org/10.4153/CJM-1966-007-2)
use intersection sizes to identify a subset. Their unknowns are binary.
Our unrestricted multiplicities are essential to the interior-input
argument above. We make no priority claim.

### Why the fixed lists cannot be cheaper

1. The one-question minimum uses the earlier [finite search certificate](prime_scan.md#shortest-squarefree-questions).
2. A question of weight s gives at most as many independent rows as
   there are primes up to $s+1$. At weights 1 through 10 the bounds
   are 1, 2, 2, 3, 3, 4, 4, 4, 4, 5. With two positive weights
   summing to at most 10, only 4 and 6 could give seven rows.
   For weight 4, omitting a position gives at most two rows of rank:
   the nontrivial splits 1+3 and 2+2 have markers {2,4,5} and {3,5}.
   For weight 6, omitting a position gives at most three distinct
   nonzero columns. So both questions must use every position.
   Then the row for prime 5 in the first question and that for prime 7
   in the second both count just the full support, wasting a row.
   The program also rejects all 420 ordered pairs of these weights
   by exact elimination, independently of the witness search.
3. At least one question must use all three positions. Otherwise
   [the odd and even support families](common_primes.md) give identical
   answers. That question costs at least 3 and supplies strictly fewer
   rows than its weight. All other questions supply at most their
   weight in rows. Seven independent rows therefore cost at least 8
   in total, regardless of the number of questions.
4. With two questions of weight at most 5 the total cannot reach 11.
   With three of weight at most 3 there are at most six rows.
   The full-support requirement rules out any list capped at 2.

### Constructing the witnesses

The program searches the indicated splits of the budget. It sorts the
first question by renaming positions, orders equal-weight questions
and rejects lists with too few available rows. It computes an exact
left inverse using rational row operations. Among candidates giving
integral recipes it minimizes the sum of the absolute coefficients,
breaking ties by list order. This is a heuristic for small decoders.
A fractional inverse is perfectly valid mathematically. Excluding it
only affects the choice of witness. The check multiplies each selected
inverse back into its matrix to obtain the identity.

For three questions let a,b be the multiplicities of 2,3 in the first
answer, c,d those in the second and e,f,g those of 2,3,5 in the third.
Here is the entire inverse in support order.

```text
x       c + f + g − (a + b)
y       f + g − d
xy      e + g − (b + d)
z       a + b + c − (e + f + g)
xz      d − g
yz      b − g
xyz     g
```

For example, g counts all three. The second question uses just x and z.
Its factor 3 sees both xz and xyz. Hence d minus g counts xz alone.
Every subtraction has a nonnegative result on valid inputs.

## What the SK machine does

The host constructs the same closed divisor oracle as in the
[one-question experiment](prime_scan.py) from lexicographically sorted
exponent rows. It also compiles the recipes to SK. Each question is
`[d] d a b c` with Church numerals. Each decoder accepts the unevaluated
answer terms followed by a reader. It expands each coefficient as repeated
copies of `Order prime answer`, adds the positive and negative groups
separately and uses truncated subtraction once if needed. No division
by a matrix determinant occurs at run time. The seven outputs go
straight to the original `Show emit f x`. No intermediate answer is
decoded by the host. The one-question program is checked for syntactic
identity with the original `Ask` and `Scan`.

Run `python3 -B research/prime_split.py --survey` for the wider comparison.
Each run uses leftmost outermost reduction to full normal form with a
2,500,000-contraction budget. If any plan exhausts the budget, the profile
is unknown and excluded from the paired totals. Both reducers check each
result. The optional survey takes every multiset of at most three prime
supports, including repetitions and the empty multiset. All 120 profiles
completed without a tie for fewest steps.

| Plan | Decoder leaves | Fewest steps | Total steps | Worst steps | Smallest peak |
|---|---:|---:|---:|---:|---:|
| One | 3,326 | 10 | 36,499,431 | 1,871,554 | 13 |
| Two | 11,149 | 5 | 7,832,446 | 277,393 | 11 |
| Three | 10,277 | 105 | 3,340,926 | 85,961 | 60 |
| Four | 27,571 | 0 | 7,918,584 | 180,241 | 36 |

These finite results concern four particular programs. Counting fewer
different questions need not reduce the number of oracle evaluations
in the SK tree. The compiler, oracle construction and checks are outside
the step counts. We did not minimize contraction count or elapsed time.

### A shorter run can have a much larger intermediate term

On 110 profiles three questions used fewer steps than one. In 45 of
those, the three-question plan reached a **larger** peak.

| Input | Questions | Answers | Steps | Peak expanded leaves |
|---|---:|---|---:|---:|
| 6, 10, 15 | 1 | 3,553 | 576,992 | 3,175,028,582 |
| 6, 10, 15 | 3 | 12 / 12 / 48 | 42,225 | 468,586,973,290 |
| 6, 10, 14 | 1 | 10,465 | 1,710,441 | 163,489,648,504 |
| 6, 10, 14 | 3 | 12 / 12 / 60 | 50,168 | 2,520,210,534 |

At each contraction count all occurrences of S, K and free readout
symbols, including repeated uses of shared subtrees. In `S x y z`
the change is the size of z minus one. In `K x y` it is minus the size
of y minus one. Annotating each new application with its two children's
total lets us count this without physically expanding every copy.
The meter checks step counts against the reducers and final sizes against
the seven unary readings. The first example ends with only eleven leaves
(one emit, seven x and three f). Physical allocations and elapsed time
are different measurements.

The atlas uses O, D and A as file abbreviations for three closed
subterms. It expands them before parsing. Its four decoders run in
the browser, while question answers and costs are recorded by the
Python experiment. The default run checks all five atlas inputs.
