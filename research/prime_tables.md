# Every finite truth table from a translated primality test

[Try all 16 binary gates](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-tables) · [Python and SK](prime_tables.py) · [Lesson](../book/en/primes.md#prime-tables)

One fixed predicate will do. Give each possible input a distinct offset $x$. A parameter $n$ chooses the function by the rule

$$F_n(x)=[n+x\text{ is prime}].$$

For two Boolean arguments use the four offsets $0,4,12,16$ in the order false–false, false–true, true–false, true–true. The offsets came from a search. Only afterwards did we use $16=12+4$ to construct the simple selector.

| Parameter | Four sums | Output | Function |
|---:|---|---|---|
| 21 | 21, 25, 33, 37 | 0001 | AND |
| 25 | 25, 29, 37, 41 | 0111 | OR |
| 49 | 49, 53, 61, 65 | 0110 | XOR |
| 73 | 73, 77, 85, 89 | 1001 | equality |

In increasing output order from 0000 to 1111 the first odd starts at least 3 are

```text
65 21 35 91   9 15 49 25   23 73 5 31   79 3 19 7
```

The table certifies one start per pattern. Whether this particular four-position layout realizes every pattern infinitely often is not settled by the argument below.

## General theorem

Fix any positive integer $m$ and any finite radius $B\ge0$. From any infinite set of nonnegative even integers one can choose $m$ distinct offsets with this property. For **each** subset of them, infinitely many positive odd $n$ make precisely the chosen sums prime. At all the offsets, each sum shifted further by any nonzero integer of absolute value at most $B$ is composite as well.

Thus the same offsets serve every truth table on $m$ inputs. In the language of set systems, translations of primality shatter sets of unbounded finite size, so the VC dimension is infinite. For a function of $r$ Boolean arguments, use $m=2^r$ input positions. This gives no efficient bound on the starts and does not say that a preassigned set of offsets works. For instance $0,2,4$ cannot produce three primes at once for any start above 3.

### 1. Many exact patterns, with the zeros enforced

Use the affine Maynard–Tao theorem in the form stated on [page 1 of Banks, Freiberg and Turnage-Butterbaugh](https://arxiv.org/pdf/1311.7003#page=1). Take $k\ge 2m$ large enough to guarantee at least $2m$ simultaneous primes infinitely often in any admissible family of $k$ distinct translates with a common positive slope. The following construction of composite neighbors uses the same idea as their proof of Theorem 1.

Choose an even $M>B$ divisible by every prime at most $k$. Take $N=k^2$ offsets in a common residue class modulo $M$ from the given infinite set. Call this finite set $X$. Fix any $k$-element subset $T$ of $X$. We want **some** large set of hits inside $T$ and no hits elsewhere in $X$.

Forbid every member of $X\setminus T$ and every $x+e$ for $x\in X$ and $0<|e|\le B$. The spacing makes these forbidden offsets disjoint from $T$. For each distinct forbidden $v$, take a different prime larger than the diameter of the entire configuration and impose $n=-v$ modulo that prime. Combine the congruences with $n$ odd by the Chinese remainder theorem, choosing all auxiliary primes odd. Write the result as $n=c+Lu$. For sufficiently large $u$ the forbidden sums are composite.

The forms $c+Lu+x$ for $x\in T$ are admissible. No prime dividing $L$ divides a desired form. At any other prime at most $k$, the forbidden residues of $u$ all coincide. At a larger prime outside $L$ at most $k$ residues are excluded. The slope is positive and the intercepts distinct. By the quoted theorem at least $2m$ forms are prime infinitely often. There are only finitely many exact outcomes, so one exact set of hits $S\subseteq T$, of size at least $2m$, occurs infinitely often with all the required exclusions. We do not control which $S$ this step provides.

### 2. Extract freedom of choice by counting

Let $\mathcal F$ contain all such recurrent exact sets of size at least $2m$ on $X$, with the neighbor exclusions. Every $k$-subset $T$ contains at least one member. Each member lies in at most $\binom{N-2m}{k-2m}$ such subsets. Counting incidences gives

$$|\mathcal F|\ \ge\ \frac{\binom Nk}{\binom{N-2m}{k-2m}}
=\prod_{j=0}^{2m-1}\frac{N-j}{k-j}
\ \ge\ (N/k)^{2m}=N^m.$$

If no $m$ positions were shattered, the [Sauer–Shelah bound](https://doi.org/10.1016/0097-3165(72)90019-2) would give

$$|\mathcal F|\le\sum_{j=0}^{m-1}\binom Nj\le m N^{m-1}<N^m.$$

For completeness, split a set family at one position into two families on the remaining positions, according as the removed position was absent or present. Their sizes sum to the sizes of their union and intersection. The union cannot shatter $m$ positions. The intersection cannot shatter $m-1$, since one could restore the removed position with either value. Induction using Pascal's identity gives the bound, starting with the empty ground set or the fact that only an empty family fails to shatter the empty set.

Consequently some fixed $m$ positions see every possible intersection. For each requested table, choose a recurrent set whose intersection with those positions is exactly the desired subset. Extra hits at unobserved positions no longer matter. This proves the theorem, including infinitely many starts for **each** table. The infinite statement uses external mathematical results. No priority claim is made.

### Returning to prime summands

The [previous experiment](shared_step.md) kept equal spacing and at most two marked positions. Here the offsets need not be equally spaced. For any odd prime $p\le B$, look at the even numbers $n+p+x$. Subtracting a prime $q\le B$ asks whether $n+x+(p-q)$ is prime. The neighborhood exclusions rule out all $q\ne p$. Thus exactly the requested positions admit $p$, all others have no success through $B$, and there is no bound of two on the number of marks. The offset set works for every common choice of $p$.

One can even prescribe a different odd prime $p_i\le B$ at each position **before fixing the layout**. Use offsets $x_i+p_i-p_1$ and start $n+p_1$. Ordering is preserved by the spacing. Once these positions are fixed, every subset of the prescribed labels can be turned on by translation. This does not permit changing the individual labels independently after the layout is fixed.

## Finite synthesis and verification

For each size we minimize the largest sum needed to show every pattern once. The search uses increasing nonnegative even offsets containing 0, and odd starts at least 3. A positive minimum offset can be absorbed into the start. These bounds are specific to this representation and do not measure the size of the SK terms.

| Positions | Least ceiling | All optimal offset sets |
|---:|---:|---|
| 2 | 25 | {0,4}, {0,10} |
| 3 | 37 | {0,8,10} |
| 4 | 107 | {0,4,12,16} |
| 5 | 241 | {0,8,12,24,32} |

The host fixes the largest offset first, which determines the available starts. Each new column splits the starts by the answers seen so far. With $r$ columns still to fill, every group must have at least $2^r$ members. Otherwise no completion of the remaining columns can produce all extensions. Bit masks implement set intersections in the search. SK numerals themselves use iteration.

`python3 -B research/prime_tables.py --full` also uses a separate sieve and a direct scan of all offset tuples with enough starts at each optimum and the preceding odd ceiling. The predicate `Row n x` uses the [divisibility gate](goldbach_words.py) to try divisors from 2 through $n+x-1$. Its domain here is $n+x\ge2$. On a divisor it discards the rest of the computation. The result is observed by applying it to two distinct fresh symbols. Unknowns stop verification. The full replay checks each entry for each optimal layout and all 16 binary gates. One further test feeds the result of AND directly to XOR inside SK. Neither the search nor the general proof is encoded in those gates.

The number $n$ carries information. To select among $2^m$ tables one needs at least $2^m$ different parameter values. The construction unifies the operation and moves the choice of function into its argument. It provides no general compression of arbitrary truth tables.
