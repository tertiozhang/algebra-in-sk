# The first missing divisor sum and what comes after it

Pick each positive divisor of `n` at most once. Both 66 and 70 have eight divisors totaling 144. The divisors of 66 make **every** sum from 0 to 144. For 70 the first missing sum is 4. Yet every sum from 5 through 20 is possible.

[Try both decks](https://tertiozhang.github.io/algebra-in-sk/#numbers/practical) · [Names for the SK expressions](../book/en/natural-numbers.md#can-the-same-total-hide-a-gap) · [Executable checks](practical_numbers.py)

The one-copy criterion for practical numbers is classical. See [Stewart, *Sums of Distinct Divisors* (1954)](https://doi.org/10.2307/2372651) and [Pollack and Thompson, *Practical pretenders*, Lemma 2.1](https://arxiv.org/pdf/1201.3168#page=3) for the exact initial interval. We give a constructive argument with a uniform allowance of `r ≥ 1` copies, then use the resulting SK program inside a search for arbitrary sums. We make no claim of priority.

## A prefix that answers two questions

Let `n ≥ 1`. Read its factorization in increasing order of distinct primes, one whole power at a time. Begin with `M = 1` and `u = r`. The cards are the positive divisors of `M`, each available `r` times, and their total is `u = r σ(M)`. The invariant is that every integer in `[0,u]` can be made.

* If the next prime `p` exceeds `u+1`, stop. Every divisor of `n` outside the current deck contains an unprocessed prime at least `p`. Even taking the entire current deck cannot reach `u+1`. This proves the first gap, which is below `p ≤ n`.
* Otherwise accept the whole power `p^e`. Replace `M` by `M p^e` and multiply `u` by `1+p+…+p^e`. The new cards form independent copies of the old deck scaled by `1,p,…,p^e`. Before adding layer `j ≥ 1`, the earlier layers reach `u(1+…+p^(j−1)) ≥ p^j−1`, using the old `u ≥ p−1`. Translates starting at consecutive multiples of `p^j` therefore leave no gap.

If every block passes, the interval reaches `r σ(n)`. Thus covering through `n` already guarantees coverage through the full total. For one copy this is practicality, including `n = 1`. The smallest allowance that covers the total is

```text
max( {1} ∪ { ceil((p−1)/σ(M)) for each block p^e with preceding product M } ).
```

Here the preceding products use the full factorization, even past a block that would fail with one copy. For `742 = 2 · 7 · 53`, one copy stops at 3 before 7. Two copies stop at 48 before 53. Three copies reach 3888. The prime that forces the largest allowance need not be the first one that blocks a single copy.

## Why the SK program can commit to a card

Maintain an ordered deck with this property. Each card `d` is at most one plus the sum `S` of all cards **after** it. This holds for `r` copies of 1. On accepting a prime power, stack the scaled decks from highest power down to the original deck. A card `d p^j` has at least `S p^j` behind it in its own layer and a further `p^j−1` in lower layers, by the inequality above. This preserves the property.

For a target within the total, keep the first card whenever it fits. Keeping it leaves a target between zero and the tail sum. Skipping it leaves a target at most `d−1 ≤ S`. Induction ends at the empty deck with zero left. No backtracking or sorting is required. The proof promises a representation, with no guarantee of minimal length. For 12 the order is `12,6,3,4,2,1`, so 4 becomes 3 + 1 even though a single 4 would do.

The record supplies two things to `Done`, a Church numeral `u` and an action `g` that can run the ordered deck at any scale. `Layer` composes the actions. `Limit` reads just the bound. `Pick` represents the requested amount as a stack of ticks. `Take` uses the numeral `d` to ask for `d` pops. A failed pop passes the original stack to the remaining action. Success emits the card and passes the shorter stack. At zero the result is the empty list. An out-of-range request uses a separate continuation.

In particular, try the open expression

```text
[h] B (h 2 1) (B (h 5 1) □)
```

With one copy the test at 5 discards the continuation containing the hole. Two reducers read 3 from the bound and [2,1] from a request for 3 without inspecting the hole. Substitution preserves those finite reductions even for a divergent replacement. The number-theoretic reading requires a valid ordered record with all later primes larger than 5. The hole is a variable used in the argument.

## Exact search after the gap

Let `Q = n/M`. The split is between whole prime powers, so `M` and `Q` are coprime. Each divisor has a unique form `d a` with `d | Q` and `a | M`. Each group with fixed `d` has its own cards. Its unscaled sums are exactly the integers from 0 to `u`. Hence the full set of attainable targets is exactly

```text
{ Σ (d x_d) over d | Q, with integer 0 ≤ x_d ≤ u independently }.
```

For 70, `M = 2`, `Q = 35` and `u = 3`. A largest-first attempt at 18 takes 14 and gets stuck at 4. The four groups have scales 35, 7, 5 and 1. The coefficients 0, 1, 2 and 1 give 7 + 10 + 1. There is no conflict between using the unscaled card 1 in two different groups.

**Exactly two gaps.** The first three scales give the set `{a + 5b + 7c | a,b,c ∈ {0,1,2,3}}`. To check it by hand, start with the intervals [0,3], [5,8], [10,13], [15,18] and take their translates by 0, 7, 14 and 21. Their union is [0,39] with just 4 and 35 missing. Translate that set by 0, 35, 70 and 105. At each join the next copy supplies the missing 35 of the preceding copy, and the preceding copy supplies the missing 4 of the next. Only 4 and 140 remain missing in [0,144].

For any deck with total `T`, taking exactly the unused cards exchanges a solution for `x` with one for `T−x`. Thus even the gaps come in reflected pairs, with a possible fixed point at the middle. An independent check can restrict itself to the lower half and reflect. The exhaustive checks below still examine both halves.

Process scales in descending order. If the remaining request is `x` and all later groups together can supply at most `H`, the only coefficients worth trying at scale `d` satisfy

```text
max(0, ceil((x−H)/d)) ≤ c ≤ min(u, floor(x/d)).
```

Cache the scale index and remaining request. This preserves every solution possibility and can still involve branching. The host program factors the integer and searches the coefficients. Each selected coefficient can be realized by `Pick` on the same record, then scaled externally. `Pick` alone returning “outside” never rules out a later sum.

## Reproduction and limits

Run `python3 -B research/practical_numbers.py` and `node research/check_symbols.js` from the repository root.

* The Python oracle independently lists divisors for `1 ≤ n ≤ 2048` and compares subset reachability at allowances 1, 2, 3 and 5. It finds 66 and 70 as the first opposite outcomes with matched count and total, ordered by the larger member. It checks the minimum allowance separately through 150.
* For `n ≤ 100` and one or two copies, 25,297 queries from zero through one beyond the total compare the grouped search and its reconstructed cards with explicit reachable sets. This sweep uses a host implementation of the proved deck order.
* Two SK reducers check 16 bounds and 257 requests on eight records, plus specific witnesses and the open record. The budget is 500,000 steps per observation. Exhaustion would be unknown. The JavaScript check covers all 1,259 target cases across the displayed decks and allowances, including one beyond each total.

The representation and terms were designed by hand. The paired example and the coefficient choices come from finite searches. The interval and construction arguments above apply to arbitrary valid finite records.
