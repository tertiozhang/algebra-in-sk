# How many copies of a common intersection do we need?

[Lesson 75](../book/en/primes.md#overlap-weight) · [Check the signs](https://tertiozhang.github.io/algebra-in-sk/#numbers/overlap-weight) · [Experiment](overlap_weight.py) · [Earlier use of inclusion and exclusion](period_inversion.md)

Keep the positive integers divisible by at least one of $a_1,\ldots,a_n$.
A duplicate rule changes nothing. If one rule divides another, remove
the larger one because every hit it supplies was already accepted.
Use the remaining **distinct, pairwise incomparable** rules, $n\ge2$.
Compute $M$ as their least common multiple **after** this removal.

Write $[d\mid x]$ for 1 when $d$ divides $x$ and 0 otherwise.
Inclusion and exclusion give

$$
[\exists i:a_i\mid x]=\sum_{d\mid M}c_d[d\mid x],\qquad
c_d=\sum_{\varnothing\ne S\subseteq [n],\ \mathrm{lcm}(a_i:i\in S)=d}
(-1)^{|S|+1}.
$$

The coefficients are forced. Evaluate the first equation at each
divisor $d$ of $M$ in increasing order and subtract the already known
contributions from its smaller divisors. Thus a large coefficient
cannot simply be replaced with one copy of the same indicator.
The question here concerns $c_M$, the coefficient of the common
intersection. It is distinct from the final value at $x=M$, which
is always one.

## All values, including the gaps one might expect

Set $b_k=(-1)^k\binom{n-1}{k}$ for $1\le k<n$. Then:

* The possible integers $c_M$ are exactly the interval from the
  smallest to the largest $b_k$. Squarefree rules already suffice.
* The greatest absolute value is $\binom{n-1}{\lfloor(n-1)/2\rfloor}$.
  It is attained exactly when there is a central index $k$ in the
  stated range such that a group reaches $M$ precisely when its size
  exceeds $k$. A central index is either floor or ceiling of $(n-1)/2$.
* For this threshold the minimum number of distinct prime factors
  of $M$ is $\binom nk$. The smallest possible $M$ is the product of
  that many smallest primes.

| Rules left | Lowest | Highest |
|---:|---:|---:|
| 2 | −1 | −1 |
| 3 | −2 | +1 |
| 4 | −3 | +3 |
| 5 | −4 | +6 |
| 6 | −10 | +10 |
| 7 | −20 | +15 |
| 8 | −35 | +35 |

## Average a single stopping point

Let $\mathcal F$ consist of the subsets whose LCM falls short of $M$,
including the empty set with LCM 1. Subsets of members are members.
Every singleton belongs because otherwise that rule would be divisible
by all others. The full set is absent. Since the alternating sum over
the entire Boolean lattice is zero,

$$
c_M=\sum_{S\in\mathcal F}(-1)^{|S|}.
$$

This is the negative of the reduced Euler characteristic of the
simplicial complex of unsuccessful groups. For the sign convention
and the connection with inclusion and exclusion, see Roune and
Sáenz de Cabezón, [Complexity and Algorithms for Euler Characteristic
of Simplicial Complexes](https://arxiv.org/pdf/1112.4523#page=1).
We give the argument directly and make no claim of priority.

Shuffle the rules uniformly. Let $K$ be the length of the last prefix
that still falls short. It lies between 1 and $n-1$. A prefix of
length $j$ is uniform among all $j$-subsets. It belongs to $\mathcal F$
exactly when $j\le K$. Therefore

$$
c_M=\mathbb E\left[\sum_{j=0}^{K}(-1)^j\binom nj\right]
=\mathbb E\left[(-1)^K\binom{n-1}K\right].
$$

The last identity follows by cancelling consecutive terms in Pascal's
rule. This proves both bounds. To attain the absolute maximum all
permutations must give a central index with the same sign. If there
are two central indices their signs differ, so a single index $k$
works for all permutations. Every group can be a prefix, proving the
threshold characterization. The converse follows immediately.

## Build the integers instead of guessing them

For any family $\mathcal F$ closed under subsets, containing all
singletons and excluding the full set, give each maximal member $F$
a distinct prime $p_F$. Put this prime into $a_i$ exactly when
$i\notin F$. Every prime occurs since each $F$ is proper. A group
misses $p_F$ exactly when it is contained in $F$. Thus the unsuccessful
groups are exactly $\mathcal F$.

These first numbers may have redundant rules. If separation fails,
add a fresh prime for each singleton omission, putting it into every
rule except that singleton. This gives both directions of separation
for each pair. No new failure is introduced because singletons were
already unsuccessful.

Start with the empty set and all singletons. Insert all pairs, then
all triples and so on up to size $n-1$, one group at a time. Every
intermediate family is closed under subsets. Each insertion changes
the alternating sum by exactly one in absolute value. After completing
level $k$ the value is $b_k$, so the walk visits every intervening
integer. Only one such walk is needed.

## Why a prime cannot stand in for two maximal failures

Allow arbitrary powers now. For each prime $p$ dividing $M$ let
$F_p$ consist of the rules whose exponent of $p$ falls short of its
exponent in $M$. A group fails exactly when it is contained in at
least one $F_p$. Hence each maximal failed group must itself equal
some $F_p$. Repeating a prime to a higher power still supplies just
one such set.

At a size threshold $k$ there are $\binom nk$ maximal failures.
The construction using only those $k$-sets already separates every
pair of rules because for $i\ne j$ some $k$-set contains $i$ and
omits $j$. This proves the prime bound and the minimum LCM. In
particular, with four rules:

| Rules | Full LCM | First size always reaching it | Coefficient |
|---|---:|---:|---:|
| 30, 42, 70, 105 | 210 | 2 | −3 |
| 42, 110, 195, 1001 | 30030 | 3 | +3 |

The two signs cost four and six distinct primes respectively. In
the first case the six pairs, four triples and full group give
$-6+4-1=-3$. In the second case only the triples and full group
contribute, giving $4-1=3$.

At the minimum LCM the number of **unordered** rule sets realizing
the chosen threshold is $d!/n!$, where $d=\binom nk$. Indeed the
LCM is squarefree and each of its primes must be assigned to a
different failed $k$-set. There are $d!$ assignments to labelled
rules. Each assignment can be read back from the labelled rules.
The rules are distinct, so forgetting their order identifies exactly
$n!$ assignments. Thus the negative example at 210 is unique, while
there are 30 positive examples at 30030. An independent check for
four rules:

```python
from itertools import combinations, permutations
from math import prod
for k in (1, 2):
    failed = list(combinations(range(4), k))
    labels = (2, 3, 5, 7, 11, 13)[:len(failed)]
    answers = set()
    for assignment in permutations(labels):
        rules = [prod(p for f, p in zip(failed, assignment) if i not in f)
                 for i in range(4)]
        answers.add(tuple(sorted(rules)))
    print(k, len(answers), min(answers))
```

## What SK computes

The host supplies a curried predicate $h$ on $n$ choices. It checks
whether the selected divisors have LCM $M$. The compiler shares
equal states indexed by position and current LCM. Equal continuations
let it omit a choice by using K. No signs are supplied by the compiler.

```text
CoverYes = K
CoverNo  = K (S K K)
SignLeaf = [b u v z] b (u z) z
SignFork = [g h u v z] g (h CoverNo) u v (g (h CoverYes) v u z)
OverlapWord = [n h u v z] n SignFork SignLeaf h u v z
```

Brackets compile into S and K. Start with the constructors `minus`
and `plus`, and a final marker `stop`. Induct on the remaining
choices. With none left, the leaf writes the first constructor on
success and writes nothing on failure. A fork concatenates the skip
word with the take word, swapping constructors only on the take side.
Thus the first constructor at a leaf is plus precisely after an odd
number of takes. SK generates the whole signed word. The host totals
it and checks it against a separate computation that merges identical
LCMs as each rule enters. The displayed word can itself be exponential
in length. The construction of witnesses from failed groups avoids a
search through integer tuples.

The mathematics, representation and fork are human chosen. No SK proof
search is claimed. Run `python3 -B research/overlap_weight.py` to
reconstruct witnesses across every interval through eight rules,
check the union on their subset LCMs through six rules, and enumerate
all allowed families of failures through five rules, including the
absolute equality cases. For each of the five interactive examples
the program checks all predicate inputs and every sign in order.
The respective budgets are 2,000 and 50,000 SK steps per call, with
no exhausted budget.
