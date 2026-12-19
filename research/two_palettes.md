# Three thresholds for sums of distinct primes

Each prime is available once **per sum**. A single prime is a valid sum.
After changing the target we may use the same cards again. In each row
we ask for the least $N$ such that the requirement holds for **every**
integer $n\ge N$.

| Requirement | $N$ | Last obstruction |
|---|---:|---|
| After any one prime is banned, a representation still exists | 13 | Every representation of 12 uses 7 |
| Two representations with disjoint supports exist for each target | 28 | The five supports for 27 intersect pairwise |
| One fixed partition of all primes lets both sides make every target | 37 | No partition works on 36 through 50 |

A fixed partition gives two disjoint representations. Two disjoint
representations let us avoid any one prime. The reverse implications
fail. We prove the infinite upper bound for the strongest condition
first. Small finite checks then give the other two thresholds.

## A deal that never needs to change

Give 2 to side A to remove the symmetry. For the primes through 67
the following choices are **necessary and sufficient for extension**
to a partition working for every $n\ge37$.

| Side | Primes |
|---|---|
| A | 2, 7, 11, 31, 37, 41, 43, 47, 53, 67 |
| B | 3, 5, 13, 17, 19, 23, 29 |
| Either, independently | 59, 61 |

Starting with 71, pair consecutive primes as $(71,73),(79,83),(89,97),\ldots$.
Give one prime of each pair to each side. Either orientation works,
independently in each pair. This supplies uncountably many partitions
and shows that **no other individual prime is forced**. It is a
sufficient rule for extending the deal. Other extensions may exist.

**Finite seed.** For each side take the number of consecutive sums it
makes starting at 37. Compute the set of sums from $\{0\}$, replacing
a set $S$ by $S\cup(S+p)$ when adding a fresh prime $p$. The shift
must use the old set, so the new prime is used at most once.

| Extra cards from 59, 61 on A | Widths A, B if A gets 71 | Widths A, B if A gets 73 |
|---|---|---|
| neither | 337, 250 | 339, 248 |
| 59 | 396, 191 | 398, 189 |
| 61 | 398, 189 | 400, 187 |
| both | 457, 130 | 459, 128 |

**Infinite step.** A covered interval of width $w$ starting at 37
extends to width at least $w+p$ when the next fresh prime satisfies
$p\le w$. The old interval and its translate overlap or touch. Thus
the second pair works in either order. After it, the width on each
side is at least $128+79=207$, hence at least twice its most recent
prime.

Now suppose that a side has width at least $2p$ after receiving $p$.
Its next card $q$ is at most three primes ahead. The third Ramanujan
prime is 17, so $(p,2p]$ contains at least three primes for $2p\ge17$.
See [Sondow, *Ramanujan Primes and Bertrand’s Postulate*](https://arxiv.org/abs/0907.5232).
Thus $q\le2p$, and the new width is at least $2p+q\ge2q$. Induction
covers every integer from 37 on both sides. Waiting for the second
pair matters to this proof. A width of 128 after 71 need not be twice
the most recent prime.

## Why starting at 36 fails

A larger prime cannot help a smaller target. Assign primes in order,
updating the two sets of sums. Once the next prime exceeds a target,
discard any prefix missing that target on either side. These counts
keep 2 on A and include primes up to the last target shown.

| Last target | 40 | 42 | 46 | 49 | 50 | 52 | 58 | 60 | 66 | 70 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| First target 36 | 28 | 19 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| First target 37 | 39 | 22 | 4 | 4 | 2 | 2 | 2 | 4 | 4 | 4 |

Counts can increase when new primes enter. At 36 through 49, A must
hold exactly $2,5,13,17,19,23,41$ and optionally 47. Neither set can
make 50. The next prime is 53. This rules out every proposed start
at or below 36. For 37 through 70 the four survivors are precisely the
prefixes in the first table, proving necessity.

The following independent check uses ordinary sets and no prefix pruning.
It makes the finite part of the proof reproducible with only Python.

```python
primes = [n for n in range(2, 71) if all(n % d for d in range(2, n))]

def sums(cards):
    s = {0}
    for p in cards:
        s |= {v + p for v in s}
    return s

def partitions(lo, hi):
    rest = [p for p in primes if 2 < p <= hi]
    need = set(range(lo, hi + 1))
    for mask in range(1 << len(rest)):
        a = {2} | {p for i, p in enumerate(rest) if mask >> i & 1}
        if need <= sums(a) and need <= sums(set(rest) - a):
            yield sorted(a)

for bounds in [(36, 49), (36, 50), (37, 70)]:
    print(bounds, list(partitions(*bounds)))
```

## Changing the order of the choices

For 12 the only sums are $5+7$ and $2+3+7$. For 27 the full list is

$$
2+5+7+13,\quad 3+11+13,\quad 2+3+5+17,\quad
3+7+17,\quad 3+5+19.
$$

The last four share 3. The first meets each of them, yet no prime
belongs to all five. Hence each single ban can be avoided at 27 even
though no disjoint pair exists there. The [experiment](two_palettes.py)
enumerates the supports through 36 by adding each prime once with a
descending target loop. For 13 through 36 the intersection is always
empty. In that range every target except 27 admits two disjoint supports.
The infinite result above handles all remaining targets.

For a small example of the second distinction, try the four targets
[28, 29, 32, 34](https://tertiozhang.github.io/algebra-in-sk/#numbers/two-palettes).
Every proper subfamily admits a single deal. No deal covers all four.

## What the SK term actually decides

The host generates all subset supports for a target. A support is a
conjunction of card switches, and any one support suffices. For each
switch the compiler builds a yes branch that removes the fulfilled
requirement, and a no branch dropping every support that needed the
switch. A support containing a smaller one can be dropped. A target
whose value is already known still consumes the remaining arguments.
The result is a curried monotone Boolean predicate. The pointwise
conjunction of all targets is built using `AND` and its repeated lift
`[h f g x] h (f x) (g x)`. No joint assignment is chosen in this step.

The closed term `BOTH` maintains two predicates $p,q$ for the two sides.
Initially they are the same conjunction with opposite first arguments.
Its recursion on the number of unassigned primes has this meaning.

```text
probe(0, p) = p
probe(n+1, p) = probe(n, p yes)
solve(0, p, q) succeeds exactly when p and q
solve(n+1, p, q)
    reject if either probe(n+1, p) or probe(n+1, q) fails
    try A with solve(n, p yes, q no)
    on failure try B with solve(n, p no, q yes)
```

Monotonicity makes each failed probe conclusive. Two successful probes
can borrow the same unassigned card. Only opposite assignments in the
two recursive calls are legal. A Church numeral iterates a pair of
functions for probing and solving. Success and failure continuations
return a color word or an explicit failure. A reduction budget overrun
does not count as failure.

| Joint targets | Result with 2 on A | S/K contractions |
|---|---|---:|
| 36 through 49 | witness | 822,864 |
| 36 through 50 | impossible | 2,587,055 |
| 37 through 50 | witness | 1,216,268 |
| 37 through 66 | witness | 2,554,663 |
| 37 through 70 | witness | 3,011,363 |

Run `python3 -B research/two_palettes.py`. Two reducers check each search
and a separate host computation checks the returned split. Direct
exhaustion through 50 also checks the finite impossibility. The fixed
prefix counts, the chosen pairing rule and the induction to infinity
are external to SK. The thresholds are results of this reconstruction,
with no priority claim. [Lesson 63](../book/en/primes.md#two-palettes)
shows the final one-card choice.
