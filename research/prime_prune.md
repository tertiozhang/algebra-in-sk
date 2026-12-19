# How many failed tests prove that no small selection works?

[Lesson 60](../book/en/primes.md#prime-prune) · [Try all 165 triples](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-prune) · [Source](prime_prune.py)

Start with the [prime coin experiment](prime_coins.md). After keeping the required coins, a single SK program $P$ takes one Boolean per optional denomination. It answers whether all required amounts can be made. Adding coins cannot destroy a representation. We exploit this monotonicity twice.

* During search, SK tests whether skipping a coin is impossible before trying any actual completion.
* After search, a short list of failed tests can certify that the budget was insufficient. This list can be much smaller than the search trace.

These are separate procedures. The second uses a host optimizer with access to the condition. Its output can be checked by consulting $P$ on just the listed sets.

## A closed search term with two roles

The decision variables have a fixed order. The solver tries omission before inclusion, charging one ticket for each inclusion. At each depth an SK pair holds two functions. One applies all remaining yeses to a partially applied predicate. The other searches within the ticket budget. The arity, a Church numeral, iterates an operator that constructs both functions together. See the [definitions](../book/en/primes.md#prime-prune) for the specialized output format.

Suppose the chosen prefix is fixed. Apply **no** at the current position and **yes** at every later position, even if that exceeds the budget. If $P$ rejects this largest possible completion, it rejects every subset with the same omission. Skip the whole branch. If $P$ accepts, continue the actual bounded search. An over-budget probe never becomes a witness.

Induct on the number of undecided positions. The base uses the original predicate. The step eliminates only branches that contain no answers, and otherwise tries the two alternatives in the same order as before. Thus the result is the very same first witness, or the same failure. We require a total Boolean function monotone under inclusion, with the standard SK selectors $K$ and $K\,I$. Neither a timeout nor an unverified monotonicity guess justifies cutting a branch. For $P(a,b)=\neg b$ and budget zero the empty selection works, but this pruning rule incorrectly skips it. The regression test deliberately exhibits this failure outside the contract.

### Measured S/K contractions

The predicate, variable order, budget and answer encoding agree between columns. Costs include the search and reading the resulting list. The host builds the predicate beforehand. No shortcut rules are enabled.

| First prime | Extra budget | Plain | With probe | Answer |
|---:|---:|---:|---:|---|
| 17 | 1 | 542 | 778 | 47 |
| 19 | 1 | 3,339 | 4,640 | 29 |
| 23 | 2 | 4,558 | 3,976 | 47, 59 |
| 29 | 3 | 190,924 | 80,537 | none |
| 29 | 4 | 299,618 | 62,788 | 47, 53, 59, 79 |
| 31 | 4 | 345,152 | 134,816 | none |
| 31 | 5 | 299,525 | 29,593 | 53, 59, 67, 79, 83 |

The last search uses about a tenth as many contractions. The extra probing costs more than it saves on small examples. These are step counts for these terms, not wall-clock benchmarks.

## Exact cost of a negative certificate

Let $U$ be the optional items and $0\le b\le |U|$. Assume no subset of size at most $b$ works. An independent verifier knows only monotonicity and may query $P$ on **any** subset, including one larger than $b$. Each query returns one bit. A certificate must prove rejection for every monotone predicate consistent with the answers. The budget counts selected items. Separately we count how many queries are in a shortest certificate.

**Claim.** The minimum is exactly the fewest failing sets needed to contain every $b$-subset, allowing a different failing set for each subset.

* A negative answer at $M$ excludes every subset of $M$. Every smaller candidate extends to a $b$-subset, so covering this one layer suffices.
* If a $b$-subset $S$ is uncovered, replace $P(X)$ by $P(X)\lor[S\subseteq X]$. This remains monotone. No positive answer changes, and no queried negative set contains $S$. The new predicate accepts $S$, so the transcript cannot certify rejection. This also covers a transcript obtained adaptively.

We may enlarge each failed set to a maximal failed set. Its complement is a minimal collection of omissions causing failure. The solver constructs those omissions directly. Each required total has a family of sufficient coin sets. To make one total fail we must hit every one of its sufficient sets with an omission. Grow these hitting sets one requirement at a time, dropping supersets after each step. Then combine the failures for all totals by union of the families, again removing supersets. This is the usual connection between monotone Boolean dualization and minimal transversals, discussed by [Eiter, Gottlob and Makino](https://arxiv.org/abs/cs/0204009). We make no priority claim.

Each budget-sized selection now specifies a list of failed tests that could exclude it. Retain only inclusion-minimal lists. Choose a still unhit list and branch on one test from it. This produces an exact minimum and all optimal covers among maximal failures. The verifier's query cost does not include the work of finding a cover.

### A five-test proof for 29

Keep 29, 31, 37, 43 and 61. The optional coins are 41, 47, 53, 59, 67, 71, 73, 79, 83, 107 and 113. Query the full optional set **minus** each of these rows.

| Omit | One missed total |
|---|---:|
| 41, 47 | 94 |
| 67, 73, 79 | 110 |
| 53, 59 | 106 |
| 59, 71, 83 | 112 |
| 53, 71, 83 | 112 |

A successful selection must meet every row. The first two cost at least two coins. The last three have empty common intersection and need two more, using coins disjoint from the first two rows. This excludes all $\binom{11}3=165$ triples. The five calls to the compiled predicate take 9,417 contractions in total, excluding the host's work to find the certificate and check coverage.

**Why four tests cannot suffice.** Consider the following five triples.

```text
47 53 59
53 59 79
41 53 79
41 59 79
47 71 79
```

The union of any two triples works with the required coins. Consequently no failing set can contain two of these triples. These ten union checks are a way to establish optimality of the certificate size. They are unnecessary for checking the five-test rejection proof itself.

### When the pair argument falls short

A packing is a family of candidates whose pairwise unions all pass. Every failed query excludes at most one packed candidate. To maximize a packing, find the largest collection of disjoint lists of possible refutations. Replacing a list by a contained list preserves disjointness, so inclusion-minimal lists suffice. The implementation tries both taking and skipping each list, always taking it when disjoint from all the others.

| Prime | Budget | Candidates | Maximal failures | Minimum tests | Optima among maximal failures | Largest packing |
|---:|---:|---:|---:|---:|---:|---:|
| 23 | 1 | 5 | 4 | 2 | 1 | 2 |
| 29 | 3 | 165 | 11 | 5 | 2 | 5 |
| 31 | 4 | 210 | 12 | 10 | 1 | 10 |
| 37 | 4 | 715 | 13 | 9 | 8 | 8 |
| 41 | 5 | 2,002 | 27 | 8 | 2 | 8 |

At 37 the discrepancy can be checked by hand after the reduction to minimal lists. Number the 13 maximal failed sets from 0 to 12 in increasing order of their masks, with the smallest optional coin in the least significant position. Each line below is an inclusion-minimal list of tests that can refute a particular quadruple. We must select at least one test per list.

```text
{1}       {2}       {7}        {8}         {11}
{3,9}     {3,12}    {9,12}
{4,6}     {5,10}    {3,10}     {4,5,9}     {5,6,12}
```

The first five tests are forced. The three edges of the triangle on 3, 9 and 12 require two more tests, even though any two edges intersect. The disjoint lists {4,6} and {5,10} require two further tests outside the triangle. Nine suffice by adding 3, 9, 5 and 6 to the five forced tests. In contrast a packing can take the five singletons and {3,9}, {4,6}, {5,10}. It can do no better because all nonsingletons use only seven distinct indices and consume at least two each. This accounts for the entire gap.

For general monotone predicates the gap can be exponential. On $4b$ items, $b\ge1$, require at least $2b+1$ selections. The union of any two $b$-subsets fails, so the largest packing has size one. But a failed test covers at most $\binom{2b}b$ candidates. The required number of tests is at least

$$
\frac{\binom{4b}b}{\binom{2b}b}
=\prod_{i=0}^{b-1}\frac{4b-i}{2b-i}\ge2^b.
$$

This last family is a constructed threshold predicate. We do not assert such growth for prime coins.

## Reproduction

Run `python3 -B research/prime_prune.py`. The host constructs predicates, solves the two finite optimization problems and checks the maximal failures against truth tables. Two SK reducers replay a minimum certificate at each threshold. They also test the new search on every one of the 168 monotone four-input functions at all five budgets. The general arguments above are external proofs. The browser independently checks both the SK rejection and the missing total for each displayed row.

For the four smaller rows, the following separate check from `research/` enumerates every subset of the maximal failures. It also checks the counting inequality for the first 100 budgets.

```python
from math import comb
from prime_prune import family, certificates
for p in (23,29,31,37):
    names,rows,b,bad,goals=family(p)
    hits=[sum(1<<i for i,x in enumerate(goals) if m&x==x) for m in bad]
    merged=[0]
    for hit in hits:
        merged += [v|hit for v in merged]
    possible=[i for i,v in enumerate(merged) if v==(1<<len(goals))-1]
    k=min(w.bit_count() for w in possible)
    count=sum(w.bit_count()==k for w in possible)
    assert k==len(certificates(bad,goals)[0])
    print(p,len(merged),k,count)
for b in range(1,101):
    assert comb(4*b,b)>=2**b*comb(2*b,b)
```
