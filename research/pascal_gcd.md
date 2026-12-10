# Reading a Pascal row by the columns that matter

In row 60 the running greatest common divisor reaches 1 by column 5. Yet **column 30** lets us shorten a selection that already skips most of the row. This is a difference between preserving every prefix and answering one final question.

[Pick columns](https://tertiozhang.github.io/algebra-in-sk/#numbers/pascal-gcd) · [SK definitions](../book/en/natural-numbers.md#which-columns-can-we-leave-out) · [Reproduce the search](pascal_gcd.py)

## What changes the running GCD?

Number the row and columns from zero. Let `n ≥ 2` and ignore both outside ones. Let `D(n,j)` be the GCD of entries 1 through `j`, for `1 ≤ j < n`. Start with `D(n,1) = n`.

**Drop rule.** Divide the running answer by `p` exactly at columns `p, p², …, p^a` that lie inside the row, for each prime `p` occurring exactly `a` times in `n`. Nothing changes at any other column. Equivalently,

```text
D(n,j) = n / gcd(n, lcm(1, …, j)).
```

Here is a proof that also tells us which entries witness equality. Write `v_p(x)` for the number of factors `p` in `x`. Since the first entry is `n`, only primes dividing `n` need attention. Fix one such prime with `v_p(n) = a`. Counting choices with a marked member gives

```text
i C(n,i) = n C(n−1,i−1).
```

So the valuation of the entry in column `i` is at least `max(0,a−v_p(i))`. Let `b` be the largest integer in `[0,a]` for which `p^b ≤ j`. Every entry seen has at least `a−b` factors `p`. Column `i = p^b` attains that bound. Indeed,

```text
C(n−1,i−1) = ∏ (n−t)/t    for 1 ≤ t < p^b.
```

Each `t` has fewer than `b` factors `p`, whereas `n` has at least `b`. Thus `v_p(n−t) = v_p(t)`. The factors cancel exactly in the product, also valid for the empty product at `i = 1`. This proves the drop rule for every prime at once.

At the last interior column we get **Ram’s theorem**. The answer is `p` for `n = p^a`, otherwise 1. Every full prime power dividing a number with two different prime factors occurs before the end. For a single prime power, its last turn would be the excluded right edge. See [McTague, Theorem 1](https://arxiv.org/pdf/1510.06696#page=1) for the classical statement and attribution. We give the arguments here without claiming priority.

## The unique smallest fixed list

Fix a bound `N ≥ 2`. Choose one list of absolute column indices for **all** rows from 2 through `N`, ignoring any index at or past the right edge. We require the GCD of the selected entries to equal the full interior GCD in every row. An empty selection supplies no answer.

**Exactly the following indices are forced.** Take 1 and all prime powers at most `⌊N/2⌋`, including the primes. In fact this list preserves every running GCD when applied to prefixes.

* Sufficiency follows from the drop rule. A drop index is a proper divisor of the row number, hence at most half of it. Skipping an entry that leaves the running GCD unchanged has no effect on later steps.
* Row 2 forces column 1. For any required prime power `m = p^a`, consider row `2m`. Its only interior index divisible by `m` is `m` itself. For odd `p`, all other entries contain at least one factor `p`, and the middle contains none. For `p = 2`, all other entries contain at least two factors 2, and the middle contains just one. These statements follow from the same valuation proof. Even keeping **every** other column cannot replace the middle.

These witnesses prove necessity for final answers alone. Hence the smallest list is the same under either requirement. For rows through 12 it is `1,2,3,4,5`. The rule has a useful feedback property. For candidate indices `m ≥ 2` within the half-bound, keep `m` exactly when the full interior GCD of **row m** exceeds 1.

## A shortest selection for one row

Now specialize the list to one row and keep column 1. A prime power index can lower the exponent of at most one prime in the running GCD, by the marked-member identity. Using the largest proper power of each relevant prime attains this lower bound. For a prime row only column 1 is needed.

For 60 this gives four columns. An unrestricted choice of indices can do better.

| Indices | Running GCD after each choice |
| --- | --- |
| 1, 2, 3, 4, 5 | 60, 30, 10, 5, 1 |
| 1, 3, 4, 5 | 60, 20, 5, 1 |
| 1, 4, 30 | 60, 15, 1 |

The entry at 4 is 487635. The one at 30 is 118264581564861424 and has GCD 4 with 60. It removes both 3 and 5 from 15. Two entries including column 1 cannot suffice. An entry coprime to 60 would need an index divisible by 4, 3 and 5, hence by 60, which is impossible inside the row.

In this row the three-entry minimum survives even if we drop the requirement to include column 1. Every entry from columns 2 through 58 is divisible by 59. In the factorial quotient for such an entry only the numerator contains 59. Thus one selected entry must be column 1 or its mirror 59, both equal to 60.

The search keeps only the shortest selection for each current GCD while processing columns from left to right. Identical GCDs have identical futures. This leaves at most as many states as there are divisors of `n`. Reflection lets us stop at the middle. At the end every reachable GCD is a multiple of the full answer, and the full answer is reachable, so the numerically smallest state gives the target. This search returns one minimizer, without counting tied selections.

## Column 30 belongs to every shortest selection for row 60

With column 1 fixed, there is no saving for a prime or a power of one prime. With two distinct prime factors, a single extra column could clear both only at an index divisible by the entire row number. Below 60 the only numbers with at least three distinct prime factors are 30 and 42. The smallest product is 2 × 3 × 5. An extra factor already brings it to at least 60, and the next two squarefree products are 42 and 66.

Group each prime with its full exponent. If two extra columns clear three groups, at least one of them must completely clear two groups. The valuation bound requires its index to be divisible by both full powers. By reflection we need only check indices up to the middle. Here are all the candidates in the form `(index, gcd(n,entry))` after the row number and its three groups.

```text
30    (2,3,5)    (6,15) (10,15) (12,15) (15,30)
42    (2,3,7)    (6,14) (12,14) (14,6) (18,42) (21,6)
60    (4,3,5)    (12,15) (15,60) (20,15) (24,15) (30,4)
```

In rows 30 and 42 no candidate clears two groups. In row 60 only column 30 does. Its partner must clear both factors of 2. Every multiple of 4 from 4 to 28 works, giving seven choices in the left half. Even without fixing column 1, the argument with 59 forces column 1 or 59. Both would be redundant together. Each of the seven partners also has a distinct mirror. There are exactly 2 × 7 × 2 = 28 shortest selections by absolute index, and their intersection is **just column 30**. The [independent enumeration](../研究日志.md#L6915) checks all triples separately from the shortest-path search.

## What the SK terms actually read

The input is a complete prime factorization prepared outside SK, with one block per distinct prime and positive exponents. In the [prime record](prime_readings.py), giving a reader to the record composes its responses. For the prefix, the response to `p^e` is a Church numeral. Composition multiplies these contributions. With threshold `j`, start at `t = p`. Each of the `e` steps contributes 1 if `t ≤ j`, otherwise `p`, then replaces `t` by `p t`. This leaves exactly the unspent factors from the proof. The empty continuation contributes 1.

For the endpoint, use the same record to compose **actions on a number**. `Mark p e` sends 0 to `p` and every positive input to 1. Starting at zero gives the prime with one block and 1 with two or more. Exponents can remain open. Splitting a single prime into two blocks violates the representation contract and would misread 4 as having GCD 1. The 164-leaf prefix reader and 27-leaf endpoint reader were constructed by hand. The SK observations are unary counts after applying the terms to fresh symbols `f,x`. They do not factor a bare integer.

There is a stronger open reduction. Write `N` for successor. `Mark p e 0` reduces to the free variable `p`. In `Mark p e (N u)`, the first application of `K I` discards the rest and yields `I`. Thus `Whole ([h] B (h p e) (h (N u) v))` reduces to the closed term `I` with both bases and both exponents still unspecified except for the successor shape. The reduction uses no primality assumption. Interpreting it as a theorem about a particular row requires a valid record.

## Reproduction

Run `python3 -B research/pascal_gcd.py` and `node research/check_symbols.js`. The independent integer comparison uses actual binomial coefficients for 130,816 prefixes through row 512. All 2,048 fixed subsets through row 12 are checked, including the empty subset. The minimum search with column 1 fixed saves at least one entry over the prime-power selection in 77 rows through 512, first at 60. For rows through 32 a separate exhaustive check excludes shorter choices.

Two SK reducers check 462 prefixes across rows 2 through 24 and the extra examples 30, 36, 60, 64. They also check 63 endpoints through row 64. The largest observed prefix cost was 11,868 reductions under a 500,000-step budget per observation. A timeout would be unknown. The browser test rebuilds rows by adjacent addition with exact integers and checks all 122 displayed half-row prefixes across ten examples. The browser computes arbitrary selections with integer GCD. The shortest selections come from the Python search.
