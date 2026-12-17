# Giving consecutive composites distinct prime divisors

[Try the two directions](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-run) · [Reproduce the check](prime_run.py) · [General matching](distinct_representatives.md)

**Result.** In every block of 1 to 30 consecutive composite positive integers, with no bound on its starting value, the following rule succeeds in at most two passes.

1. At each number x, list its distinct prime divisors p in decreasing order of the **value** of the largest power of p dividing x. There are no ties.
2. Read from left to right, assigning the first unused prime in each list.
3. If a list is exhausted, discard the entire assignment and read from right to left with an empty set of used primes.

Grimm’s conjecture asks for the existence of distinct prime representatives. [Laishram and Shorey](https://www.isid.ac.in/~shanta/PAPERS/Grimm-IJNT.pdf#page=1) give background and a computational verification for n ≤ 1.9 × 10¹⁰ in n+1 through n+k. Here we bound the length and test a specified rule. The ranking and the reduction to a finite check are human choices. We make no priority claim and no inference for arbitrary lengths from the cutoff 30.

## Why infinitely many starts leave a finite check

Let the maximum length be w ≥ 2. Without a repeated first choice the first pass succeeds. If x and y both prefer p, the smaller winning power q divides both, hence divides their distance, which is at most w−1. At the endpoint with winning power q **every** exact prime power is ≤ w−1. They are pairwise coprime, so that endpoint divides

```text
L = lcm(1, …, w−1).
```

In particular, all starts above L work in either direction. One family of unbounded length follows directly. For m ≥ 3 the numbers m!+2 through m!+m are composite and exceed lcm(1,…,m−2), which divides m!. They all have different first choices. A singleton is immediate.

For w = 30, L = 2,329,089,562,800 has 7,680 divisors. For every composite divisor x, test both signs of every nonzero multiple of its winning power through distance 29. Keep pairs with the same winning prime and no prime in the entire closed interval. Extend both ends in all ways through adjacent composites up to length 30, including shorter blocks that cannot be extended to 30. Deduplicate pairs and blocks. All arithmetic uses exact integer tests. The argument above guarantees coverage.

| Test | Number | First example by length, then start |
| --- | ---: | --- |
| Pairs sharing a first choice | 65 | 140 and 147, both prefer 7 |
| Blocks containing such a pair | 782 | 140–147 |
| Failed forward passes | 41 | 2184–2197 (length 14) |
| Failed backward passes | 4 | 3740–3757 (length 18) |
| Blocks failing both | 0 | — |

For an independent check up to length 14, a sieve marks the highest power at each integer through 360,374, beyond L + 13 for that width. It finds the same five pairs as the divisor enumeration. Dropping any row with a private prime would lose cases. For example 621 has the private prime 23, yet 27 beats 23 and 621 competes with 630 for 3.

## What actually runs in SK

A row whose **first** choice is absent from every other remaining list always gets it. Deleting that row affects no other decision. Repeat, then restore these fixed choices in reverse deletion order. Rename the remaining primes 1, 2, … in increasing order. Membership uses only equality, and the lists retain their ranking. The host compares both directions before and after deletion, including the exact surviving choices on success. This leaves 69 different ordered inputs of at most five rows.

```text
I        := S K K
B        := S (K S) K
Member   := [i l] Fold ([a t] Equal a i K t) 0 l
Empty    := [t u n] n
Push     := [p g t u n] Member p u (g t u n) (t (Cons p u) n)
Node     := [r w h z] h r (w h z)
Back     := [r t g] t (r g)
Done     := [i u n] Cons i u
Scan     := [w i d n] w d I (Done i) Nil n
Both     := [w] Scan w 1 B (Scan w 2 Back Nil)
```

Brackets denote abstraction into S and K. Use the [membership test](distinct_representatives.py), Church numbers, and [list operations](partitions.py). Each row is a chain of Push ending in Empty. A word of rows is built with Node ending in 0, so `w h z` folds the row operators with h. B composes them in visit order and Back in reverse. Push tries the next option g if p is used, otherwise calls the remaining rows t with p prepended to u. Empty returns the failure continuation n. Only a failed first pass needs the second scan.

A success contains the direction tag and chosen labels in reverse visit order. For 2184–2197, the three remaining lists are (13,2,7,3), (3), (13). After renaming they read (4,1,3,2), (2), (4). The forward scan gives [], the backward scan and Both give [2,1,2,4]. Thus 2197 receives 13 and 2184 receives 2.

Run `python3 -B research/prime_run.py`. The host factors, ranks, enumerates, and checks the full assignments. SK computes the forward, backward and combined answers on each reduced input. All 207 reads agree, with at most 4,971 contractions per read. A budget overrun would leave the check incomplete.

A failed pass certifies only a failure of that order. Even both orders can miss a matching on arbitrary inputs. For 40, 4, 9, 63 the ranked rows are (2,5), (2), (3), (3,7). Both passes get stuck, yet (5,2,3,7) works. These numbers are not consecutive.
