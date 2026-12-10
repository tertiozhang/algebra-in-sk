# A hidden integer from longest consecutive sums

[First calculation](../book/en/natural-numbers.md#can-the-longest-sum-reveal-a-hidden-number) · [Play the puzzle](https://tertiozhang.github.io/algebra-in-sk/#numbers/consecutive-runs) · [SK terms and tests](consecutive_runs.py)

Let M(n) be the greatest number of consecutive positive integers summing to n. A singleton counts. A measuring device holds a positive integer n. For a positive integer multiplier c it reports only M(cn). The decoder has no access to the total, any starting point, or the other lengths.

**Every n can be identified after finitely many readings using only multipliers 1,2,4,… and, if needed, 3,9,27,…, each applied to the original n. No deterministic strategy has a uniform finite bound on the number of readings, even with arbitrary positive integer multipliers.**

For example, 20, 40 and 80 all give 5 forever under doubling. Start again with the original input and triple it repeatedly.

| Hidden input | Doubling readings through the stop | Tripling readings through the stop | Reconstruction |
|---:|---|---|---|
| 20 | 5, 5, 5 | 8 | 5 × 8/2 |
| 40 | 5, 5, 5 | 15, 16 | 5 × 16/2 |
| 80 | 5, 5, 5 | 15, 32 | 5 × 32/2 |

## An odd divisor names exactly one run

For the classical correspondence and the study of all lengths of one number see Wai Yan Pong, [Sums of Consecutive Integers](https://arxiv.org/abs/math/0701149) and [Length Spectra of Natural Numbers](https://arxiv.org/abs/math/0701232). We use the correspondence to study a different observation, the maximum alone at successive multiples. We make no claim of priority.

A run starting at a ≥ 1 of length l ≥ 1 has 2n = l(2a+l−1). The second factor is strictly larger and has the opposite parity. Write the odd factor as d, the even factor as 2q. Then n = dq and the inverse construction is

```text
l = min(d,2q)       a = (|d−2q|+1)/2.
```

The factors cannot tie. If d = 2u+1, the start is q−u for u < q, and u−q+1 otherwise. In the second case a run of length d centered at q would reach zero or below. Choosing length 2q restores positivity. Conversely, for l = 2v+1 the factors give (d,q) = (l,a+v). For l = 2v they give (l+2a−1,v). These formulas prove both round trips. The number of runs equals the number of odd divisors. Only powers of two, including 1, have no run of length at least two.

## Doubling identifies the odd part

Write n = 2ʰm with m odd. For a fixed d dividing m, its length at stage j is

```text
min(d, 2^(h+j+1) m/d).
```

The maximum zⱼ of these lengths cannot decrease and cannot exceed m. Put bⱼ = 2^(h+j+1). The divisor m alone contributes min(m,bⱼ). Thus zⱼ = m exactly when bⱼ > m. If bⱼ < m, every smaller divisor contributes less than m too. Equality bⱼ = m is excluded by parity.

The device does not disclose h. Still, **stop at the first j with zⱼ < 2^(j+1)**. Indeed this inequality holds exactly when m < 2^(j+1), since bⱼ ≥ 2^(j+1). The stopping index is T = floor(log₂ m) and the last reading is m. In particular, a repeated reading is insufficient. Both 15 and 20 begin with 5,5, but their next readings are 8 and 5.

The first index giving m is k = max(0,T−h). Consequently:

* If some reading changed, k > 0. There are T−k repeats after the first occurrence of the final value. Double that value once per repeat to recover n.
* If all readings equal m, precisely the numbers m·2ʲ with j ≥ T are possible. Every one of them gives the same reading forever. Even keeping *all* lengths under doubling would give the divisors of m every time.

Thus the decoder can distinguish a unique answer from a full infinite family without waiting to see an infinite sequence.

## One change of multiplier resolves every remaining family

In the constant case put b = 2^(h+1), so m < b. Restart from n. After i triplings the odd part is w = 3ⁱm, while b is fixed. As long as w < b the reading is w. At the first crossing, b < w < 3b. Every proper divisor of the odd number w is at most w/3, strictly below b. The divisor w itself now contributes exactly b. Therefore **the first reading smaller than three times its predecessor is b**, using m as the predecessor of the first new reading. Return m·(b/2).

Both phases terminate. The first takes T+1 readings. If needed, the second takes the least positive i with 3ⁱm > b. The proof uses the fact that 3 is the smallest possible nontrivial odd factor. Replacing 3 by 5 in the same stopping rule fails. For n = 6 the odd part starts at 3 and b = 4. The first reading at 5n = 30 is 5, contributed by the proper divisor 5 of 15.

## Why no fixed budget suffices

Restrict the hidden input to powers 2ʰ. For each fixed c with odd part u, M(c·2ʰ) eventually equals u for all sufficiently large h. Consider any finite budget and follow the deterministic strategy on answers equal to the odd parts of its chosen multipliers. Only finitely many multipliers occur on this path, even if each depends on all preceding answers. Infinitely many h are large enough to realize that entire path. They cannot be distinguished. The same obstruction holds if each query returns the entire set of lengths.

## What is executed

The [program](consecutive_runs.py) uses Church numerals. A numeral is read by the number of iterations it gives a fresh step and seed. `FROM` uses positive inputs (d,q) with d odd. `AT` expects a positive total and one of its odd divisors. `BACK` accepts any positive start and length. `ROOF` takes a total and the complete list of its odd divisors. Supplying divisors is external to these terms. No candidate interval search is required once the divisors are known.

`DECODE` operates on a list of doubling readings. Its registers are the next comparison threshold, the current length, a candidate and an output tag. On a change, reset the candidate to the new value and mark it exact. On a repeat, double the candidate. At the stopping threshold the candidate is either the answer or the least member of the remaining family. `SOLVE` accepts two lists and handles the restart if necessary. They are promised to be prefixes of valid observations. Missing data return an explicit unknown tag. These terms do not validate fabricated measurements. A reduction budget overrun is a separate unknown.

The arithmetic, measurement protocol and combinators are hand constructions. Run `python3 -B research/consecutive_runs.py` and `node research/check_symbols.js`. Independent direct interval addition checks 18,783 runs for totals through 4,096, along with finite tests of the observation classes and restart rule. Two reducers check 59 round trips, 18 maxima, 25 doubling traces and their prefixes, and 32 two-list decodings. Each observation has a 500,000-step limit. The browser measures lengths independently by testing possible lengths, and SK decodes the readings and reconstructs runs. Its test covers 50 puzzles, including 16 restarts. None of these finite checks supplies the general proof above.
