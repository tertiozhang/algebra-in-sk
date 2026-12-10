# Why four required outputs force three Pythagorean trees

[Try the three routes](https://tertiozhang.github.io/algebra-in-sk/#numbers/pythagorean) · [First calculation](../book/en/natural-numbers.md#what-two-triangles-can-one-route-draw) · [Search and replay](pythagorean.py)

A primitive Pythagorean triple has positive integer sides a² + b² = c² with no common factor greater than 1. Put the odd leg first. Each triple has exactly one address in each of three trees. This experiment recovers the three rule sets by requiring just four outputs, then proves that the three surviving sets work everywhere.

This is a reconstruction of a known classification. See [V. E. Firstov's 2008 paper](https://doi.org/10.1134/S0001434608070262), [H. Lee Price's construction](https://arxiv.org/abs/0809.4324) and [Kevin Ryde's account, including the three-tree theorem](https://absinthe.tuxfamily.org/user42/triples/triples.pdf#page=31). In our coordinates the trees LMR, DAQ and LTQ correspond to the UAD, Fibonacci boxes and UMT trees, respectively, up to branch order. Letters here name the updates below.

## A pair with a simple parity condition

Exactly one leg is even, since two odd squares sum to 2 modulo 4 and two even legs contradict primitivity. Then c is odd. The positive integers (c+a)/2 and (c−a)/2 are coprime, since a common prime would divide both c and a and hence b. Their product is (b/2)². Each is therefore a square, say m² and v² in descending order. Then b = 2mv, gcd(m,v) = 1 and m and v have opposite parity.

Put u = m−v. This gives a bijection between the triples and

```text
U = { (u,v) | u,v positive, u odd, gcd(u,v) = 1 }
Shape(u,v) = (u(u+2v), 2v(u+v), (u+v)² + v²).
```

In reverse, m = u+v and v are coprime and have opposite parity. The displayed sides satisfy the square identity. An odd prime dividing both a and c would divide both m and v, and a is odd. This proves primitivity. The root (1,1) represents (3,4,5).

## What the search is allowed to choose

Use a fixed set of total updates (u,v) ↦ (αu+βv, γu+δv) with nonnegative integer coefficients. Every finite word must give a different pair and every pair in U must occur. The empty word gives the root. We assume neither a maximum coefficient nor a branch count. This class excludes tests inside a move, extra state and nonlinear operations.

Each map must be injective on U. A singular map would send the entire domain to one ray with at most one primitive point. The first entry on (1,1) and (1,2) forces α odd and β even. Both column sums are at least one. If both equal one, nonsingularity leaves only the two permutations, and both fix the root. Consequently every move strictly increases the sum of the entries.

Require the four outputs (1,2), (1,3), (3,1), (3,2). A map responsible for (x,y) must have α+β ≤ x and γ+δ ≤ y. Its parent has sum at most four. We now have a complete local search with no guessed size cutoff. Every parent is among the first four probes below. Keep the fifth to expose collisions away from the requested outputs.

```text
(1,1)   (1,2)   (1,3)   (3,1)   (5,1)
```

For each target, try the bounded rows, reject singular maps, require a target hit, and discard any map returning the root or a nonprimitive pair on these probes. The full surviving list follows. E and F are provisional candidates only.

| Move | Output on (u,v) | Required outputs reached |
|---|---|---|
| L | (u, u+v) | (1,2), (1,3) |
| D | (u, 2v) | (1,2), (3,2) |
| A | (u, u+2v) | (1,3) |
| E | (u, 2u+v) | (1,3) |
| R | (u+2v, v) | (3,1) |
| Q | (u+2v, u) | (3,1) |
| M | (u+2v, u+v) | (3,2) |
| T | (u+2v, 2v) | (3,2) |
| F | (u+2v, 2u) | (3,2) |

Choose the first uncovered target and try only moves that reach it. Discard the entire branch whenever any two probe images coincide. This is an exact cover with extra incompatibilities.

* With D, (1,3) needs A or E. E(1,2) = D(1,2) rules out E. R(1,2) = D(5,1) rules out R, forcing Q. This leaves **DAQ**.
* With L, (3,2) needs M, T or F. F(3,1) = L(5,1) rules out F. R(1,2) = T(3,1) and M(1,2) = Q(3,1). This leaves **LMR** and **LTQ**.

Without the fifth probe, DAR and LQF also pass. The two collisions involving (5,1) refute them. The search has found necessary subsets. To exclude a fourth move that misses all small targets, we must still prove global coverage.

## Unique descent

Each retained map preserves U by the gcd identities for addition, and gcd(u,2v) = 1 for odd u coprime to v. The following inverse rules partition the nonroot target pairs (x,y).

| Tree | Condition | Final move | Parent |
|---|---|---|---|
| LMR | x < y | L | (x, y−x) |
| LMR | y < x < 2y | M | (2y−x, x−y) |
| LMR | x > 2y | R | (x−2y, y) |
| DAQ | y even | D | (x, y/2) |
| DAQ | y odd and x < y | A | (x, (y−x)/2) |
| DAQ | y odd and x > y | Q | (y, (x−y)/2) |
| LTQ | x < y | L | (x, y−x) |
| LTQ | x > y and y even | T | (x−y, y/2) |
| LTQ | x > y and y odd | Q | (y, (x−y)/2) |

The boundary x = 2y is impossible, and x = y forces the root. In each row the parent is positive with an odd first entry. A common factor of the parent would divide the target. Substitution recovers (x,y), and the sum decreases strictly. Thus descent terminates uniquely. Each of the three sets already covers every nonroot point, so any extra move would duplicate a result. This completes the classification under the stated rules.

## The same word runs on different operations

A word is a closed SK program after bracket abstraction. Each digit selects one of three inputs in forward order. For example, 31 becomes `[ijoz] i (o z)`. Running it on D, A, Q and the root computes D(Q(1,1)) = (3,2) and hence (21,20,29). Running it on three successors and zero gives 2. In the latter reading the word acts as a numeral. [The lesson](../book/en/natural-numbers.md#what-two-triangles-can-one-route-draw) gives all seven moves and Shape using only pair formation, addition, multiplication and bracket abstraction.

Write d for the number of moves. In DAQ the product uv changes to 2uv, u²+2uv or u²+2uv. Starting from 1 gives

```text
2^d ≤ uv < c/2.
```

Each entry is at most three times the previous maximum, so c ≤ 5 × 9^d. Together these give logarithmic depth in c for DAQ. In every tree the sum increases by at least one, so d ≤ √(c−1)−2. For the pairs (1,2^k), DAQ takes exactly k moves D. Both other trees require 2^k−1 moves L, by unique descent. Here c = (1+2^k)² + 4^k. Their worst-case depth therefore grows on the scale of the square root of the hypotenuse. DAQ does not win on every input. The pair (3,2) takes one move M or T, versus two moves Q then D.

The exponential separation concerns **route lengths**. To read all sides of (17,144,145), seven L moves take 7,387 SK contractions in the current tree evaluator and three D moves take 7,697. This includes the route, Shape and side readout, excluding separate observations of the pair and length. Duplicate subterms are evaluated without sharing. No machine-independent runtime ordering follows.

## Reproduction

Run `python3 -B research/pythagorean.py`. The host selects the coordinates, the linear grammar, four targets and five probes. It synthesizes the compatible sets, checks them against the named matrices and generates paths. It prunes above a hypotenuse limit because every move increases c. For Q the new c is 4(u+v)²+u², and all other moves increase at least one coordinate without decreasing the other.

An independent leg scan agrees on 158 triples through c = 1000 in each tree. Two reducers replay the 69 paths for all 23 triples through c = 145, reading the length, pair and three sides. A numeral is observed by applying it to fresh f and x and counting the f layers ending at x. The limit is 500,000 contractions per observation. A limit hit stops the test as unknown. The proof above covers the infinite domain. The search does not optimize arbitrary SK terms.
