# How many prime denominations preserve the last gap?

[Lesson 59](../book/en/primes.md#prime-coins) · [Ask SK to choose](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-coins) · [Experiment](prime_coins.py)

Allow every prime denomination from a prime $p$ upwards, with unlimited copies. Include the empty sum. Let $F(p)$ be the last unreachable integer and $k(p)$ the fewest denominations from this supply that preserve $F(p)$. Earlier reachable sums may disappear. This differs from preserving the entire semigroup studied by [Hellus, Rechenauer and Waldi](https://link.springer.com/article/10.1007/s00233-020-10102-9). We make no priority claim.

**Example.** At $p=79$ the last gap is 253. Every larger denomination can individually be dropped from the full supply. Yet **83 occurs in every smallest solution**. The optimum has 16 denominations and 357 solutions. Banning 83 raises the optimum to 17, with 65 solutions. Examples in the two classes are

```text
79 83 89 97 101 109 113 127 131 139 149 151 157 163 173 179
79 89 97 101 103 109 137 139 149 151 157 163 167 173 181 191 263
```

Only 79 and 83 belong to all 357 smallest sets. At $p=53$ only 53, 59 and 61 are individually indispensable, yet the unique smallest set contains twelve denominations.

## Certifying all future sums

Two distinct primes alone generate every sufficiently large integer. Multiples of one visit every residue modulo the other. Thus the last gap exists. If we retain $p$, it suffices to make every integer from $F+1$ through $F+p$. Adding copies of $p$ then covers every later interval, and deletion cannot fill $F$. For any selected minimum coin the same argument works with that coin as the interval length.

For every prime through 79 we check that the next prime has a strictly greater last gap. Hence removing $p$ itself cannot work in these cases. We make no assertion of strict growth in general. For the finite search discard primes above $F+p$ since they cannot participate in any required sum. At 79 this leaves 46 denominations, of which 45 are optional at the outset.

For each amount, store sets of denominations that can make it. Adding another copy of an already used coin leaves its set unchanged. If one set contains another for the same amount, keep only the smaller one. A row succeeds whenever some retained set is included in the current selection. Intersect the alternatives within each row, then take the union across rows, to find individually necessary coins.

To find all optima, choose an unsatisfied row with the fewest affordable alternatives. Each continuation must include at least one of them. Branch by adding just its missing coins. Memoize selections and prune only above the best known cost, preserving ties. As the bound decreases a discarded branch stays irrelevant. The 79 search visits 18,056 distinct selections out of $2^{45}$ possible subsets. A second search forbids 83. The gap, the optimality claims and counts here are finite computational results.

| First prime | Last gap | Minimum size | Number of optima |
|---:|---:|---:|---:|
| 17 | 49 | 7 | 2 |
| 19 | 63 | 6 | 1 |
| 23 | 65 | 11 | 2 |
| 29 | 85 | 9 | 5 |
| 53 | 169 | 12 | 1 |
| 59 | 175 | 14 | 105 |
| 71 | 209 | 15 | 1 |
| 79 | 253 | 16 | 357 |

## SK searches a joint condition

The host computes the necessary coins and compiles the remaining rows into one monotone Boolean function of the optional coins. Alternatives are joined by OR, requirements within an alternative by AND, and all the rows by AND. The function itself is an input to a closed SK search term. Each occurrence of a coin gets the same choice.

The Church numeral for the number of variables builds a stack of decisions. A second numeral supplies a budget in the form of a chain of tickets. Try omission first. If it fails and a ticket remains, try inclusion with one fewer ticket. At zero variables evaluate the condition and either return the empty witness or trigger the failure continuation. Induction on the variable count covers every selection of size at most the budget. The first successful witness need not be cheapest. Lower budgets must fail before it certifies a minimum. Exhausting the reduction budget is an error, never a negative answer.

The [lesson](../book/en/primes.md#prime-coins) specializes the output markers and simplifies a redundant alternative at 19. In the full experiment from 29, five required coins leave twelve simultaneous conditions on eleven choices. SK rules out budgets 0 through 3, then returns 47, 53, 59 and 79 at budget 4. This last call takes 299,618 primitive reductions. The larger all-optima calculations use the host search described above.

## How small can the set stay as p grows?

Here $p\ge5$. Let $a,b$ count selected primes in classes 1 and 2 modulo 3. Put $k=a+b$. Each even integer strictly between $F$ and $4p$ requires exactly two coins. Each odd integer strictly between $F$ and $5p$ requires either one or three. Grouping by residue gives these upper bounds on the number of **distinct** reachable totals in the indicated intervals. Different multisets can collide.

| Residue mod 3 | Even, below $4p$ | Odd, below $5p$ |
|---:|---:|---:|
| 0 | $ab$ | $\binom{a+2}{3}+\binom{b+2}{3}$ |
| 1 | $\binom{b+1}{2}$ | $a+b\binom{a+1}{2}$ |
| 2 | $\binom{a+1}{2}$ | $b+a\binom{b+1}{2}$ |

**Unconditional consequence.** [Hellus, Rechenauer and Waldi, Theorem 1.2](https://arxiv.org/pdf/2001.11204#page=2) with width parameter 1 gives a last gap asymptotic to $4p$ using primes in $[p,2p]$. Our larger supply gives $F\le(4+o(1))p$. Thus each odd class above contains at least $(1-o(1))p/6$ required integers. In particular $k$ tends to infinity.

Set $t=\min(a,b)/k\in[0,1/2]$. The smallest odd capacity is

$$
\frac{k^3}{6}\min\{t^3+(1-t)^3,\ 3t^2(1-t)\}+O(k^2).
$$

The first function decreases, the second increases, so their minimum is largest at the unique crossing $t_0\approx0.39493084$. Write $\mu=3t_0^2(1-t_0)$. Consequently

$$
\liminf_{p\to\infty}\frac{k(p)^3}{p}\ \ge\ \frac1\mu\ \approx\ 3.53208889 .
$$

Counting all triples without separating the residues gives only 3. This is an external deduction using the cited theorem. No conjecture on sums of two primes is needed.

**Conditional refinement.** Along any sequence where $F=(3+o(1))p$, the two nonzero even classes each require $(1+o(1))p/6$ totals. The second column forces both $a$ and $b$ to be at least $(1-o(1))\sqrt{p/3}$. This gives $k\ge(2/\sqrt3-o(1))\sqrt p$ on that sequence. We do not assume that asymptotic for all primes.

## Reproduction

Run `python3 -B research/prime_coins.py`. It recomputes all prime thresholds through 79, checks the necessity of retaining the smallest coin against the next threshold, compares with subset enumeration through 17, rechecks every winning set by direct reachability, and runs the SK searches for 17, 19, 23 and 29.

Here is a separate check for 79. Enumerate multisets of at most four coins since $5\cdot79>332$. Use explicit sets and fixed budgets with a static row order. This checks every viable minimum size with and without 83. The lower budgets have no solutions, so the winning sets at the next budget are all minimal. Run with Python 3.

```python
from itertools import combinations_with_replacement
from math import isqrt
from functools import lru_cache

q = [n for n in range(79,333) if all(n%d for d in range(2,isqrt(n)+1))]
choices = {n:set() for n in range(253,333)}
for k in range(1,5):
    for xs in combinations_with_replacement(q,k):
        if sum(xs) in choices:
            choices[sum(xs)].add(frozenset(xs))
assert not choices.pop(253)
def audit(budget,ban):
    rows = [list(sorted((s for s in r if ban not in s),key=lambda s:(len(s),sorted(s))))
            for r in choices.values()]
    rows.sort(key=len)
    wins = set()
    @lru_cache(None)
    def visit(coins):
        room = budget-len(coins)
        for row in rows:
            if not any(s<=coins for s in row):
                if room:
                    for s in row:
                        if len(s-coins)<=room:
                            visit(coins|s)
                return
        wins.add(coins)
    visit(frozenset([79]))
    return wins

for budget,ban,count in [(15,None,0),(16,None,357),(16,83,0),(17,83,65)]:
    assert len(audit(budget,ban)) == count
```
