# Which return counts can one system have?

[Read the lesson](../book/en/natural-numbers.md#when-is-a-return-really-the-first) · [Change the counts](https://tertiozhang.github.io/algebra-in-sk/#numbers/periods) · [SK and independent checks](period_inversion.py)

A deterministic map T sends each state to its next state. For every positive n assume only finitely many states return to themselves after n steps. The whole set of states may be infinite. We count starting states, so a cycle of length d contributes d states.

## The general test

Write F(n) for the number returning at step n and G(n) for the number whose **first** positive return is n. A state of least period d returns at exactly the multiples of d. Indeed, divide n by d and discard whole cycles. A positive remainder giving a return would contradict minimality. Therefore

```text
F(n) = Σ_{d | n} G(d)
G(n) = F(n) − Σ_{d | n, d < n} G(d).
```

The second equation is recursive Möbius inversion. It recovers a unique signed sequence from any integer sequence on the positive integers. Each row uses only earlier rows. Substitution gives both inverse identities by induction.

**Realizability criterion.** Each G(n) must be nonnegative and divisible by n. Conversely take G(n)/n disjoint cycles of length n for each n. The divisor sum gives precisely F. This is [Puri and Ward, *Arithmetic and growth of periodic orbits*, Lemma 2.1](https://arxiv.org/pdf/math/9907003#page=3). For a prescribed finite prefix, these conditions through the last index suffice for some extension, by taking no longer cycles. They do not certify an independently prescribed continuation.

For example, shift a periodic two-color sequence by one place. A sequence fixed by n shifts is specified by its first n colors, so F(n) = 2ⁿ. At step 6 we get G(6) = 64 − 2 − 2 − 6 = 54, giving nine cycles of length six. An ordinary finite word with a partial overlap is not enough for a return. We use cyclic rotation.

## What the self-application does

The [implementation](period_inversion.py) uses signed pairs of Church numerals, with (a,b) equivalent to (c,d) exactly when a+d = b+c. Addition and negation preserve this relation. The following are bracket abstractions into S and K, with 1 = I, O = Pair 0 0 and P the predecessor.

```text
Step  := [nfgj] Test n j (Add (f j)) I (g (N j))
Below := [fn] (P n) (Step n f) (K O) 1
Total := [fn] Add (f n) (Below f n)
Loop  := [hfn] Add (f n) (Neg (Below (h h f) n))
Exact := Loop Loop
```

`Test n j` selects its first branch precisely when j divides n. Iterating `Step n f` t times on `K O`, starting at j, sums the entries with indices dividing n among j through j+t−1. The base is the empty sum and the step tests the leftmost index. Thus `Below` visits 1 through n−1 and adds only the proper divisors' entries. Applying `Exact` to f produces another function. Its self-reference is used only at smaller positive inputs. For a total signed input the intended observation terminates by induction under normal-order reduction. We do not assert that arbitrary reduction orders normalize the open-ended recursion, or that every abstract sequence has a finite term.

A separate attempt to normalize the partially applied `Exact f` with f a free symbol reached the 500-step limit of the open-term checker. The normal form is unknown from this check. To check just the unfolding, leave `Add`, `Neg`, `Below` and the three arguments as fresh symbols. Both reducers reach the displayed body of `Loop` in 23 contractions. Substituting the closed operations and the recursive argument into this reduction gives a valid unfolding without a requirement to normalize the whole function.

## Why six is the first obstruction

Fix a positive integer m. Consider proposals taking only 0 and m that pass **both** preliminary tests.

1. If d divides n then F(d) ≤ F(n).
2. The recovered G(n) is divisible by n, including when G(n) is negative.

**Classification.** Such proposals correspond exactly to antichains of divisors of m. An antichain is a set A in which no two distinct members divide one another. The proposal reports m at n exactly when some member of A divides n. It is realizable precisely when A has at most one member.

*Proof.* Take the minimal indices with value m in the divisibility order. Every marked index is a multiple of at least one minimal index, by descent. At a minimal index d all proper divisors have zero count, so G(d) = m and d divides m. Conversely a union of multiples satisfies the first test. Expand that union by inclusion–exclusion. For each nonempty subset of A the intersection consists of multiples of its least common multiple L. An indicator of the multiples of L inverts to a single 1 at L. Hence all nonzero G entries are integer multiples of m at divisors of m. This proves the second test.

An empty A is realized by the empty system, and a singleton {d} by m/d cycles of length d. Two distinct minimal indices a,b would require two disjoint groups of m points at their common multiple, whose proposed count is only m. This proves the classification.

The divisors of 1 or a prime power form a chain. Any m with two distinct prime factors has an incomparable pair. The least such m is 6. For m = 6 the unique bad antichain is {2,3}. Its first six terms already give a contradiction.

```text
step                       1  2  3  4  5   6
A, three 2-cycles          0  6  0  6  0   6
B, two 3-cycles            0  0  6  0  0   6
maximum                    0  6  6  6  0   6
first returns of maximum   0  6  6  0  0  −6
A + B                      0  6  6  6  0  12
```

Here minimality refers to the height m under the two stated tests. If we drop divisibility, for example, even one first return at step 2 is impossible.

## A missing least upper bound

Order realizable sequences by entrywise comparison. A and B above have two realizable upper bounds. The constant sequence C = 6 comes from six fixed points. D = A+B comes from their disjoint union. At every positive index

```text
max(A,B) = min(C,D).
```

A least upper bound for A,B would have to lie above the left side and below the right side, forcing exactly the rejected sequence. The dual argument rules out a greatest lower bound for C,D. Thus even the return counts of finite systems do not form a lattice in this order. This argument uses all indices and remains valid if infinite systems with finite return counts are allowed.

## Evidence and scope

The recurrence and examples were chosen by hand. The code generates antichains by discarding all larger multiples of each included divisor. For m from 1 through 12 it gives 52 distinct proposals. An independent exhaustive scan of 8,190 prefixes of length m over {0,m} gives the same survivors of the preliminary tests. Only under these hypotheses does the prefix through m determine the entire sequence, since all minimal indices divide m.

Run `python3 -B research/period_inversion.py`. Two SK reducers check 20 palette/length pairs against rotation of all 252 words, including the empty palette. They also check four proposals at six indices, both directions of inversion across the two batches, and the raw signed outputs (68,14) and (6,12). The integer oracle checks 144 pairs of periods with common height equal to their least common multiple. `node research/check_symbols.js` checks the 30 displayed entries and their reconstructed totals. Each SK observation is capped at 500,000 steps. Exhaustion means unknown. The browser reads the two signed components and handles subtraction, divisibility and display outside SK.

The general criterion is established mathematics. The classification and order argument are deductions given here without a priority claim.
