# When does a table act on every SK input?

[Compiler](action_monoids.py) · [Try cancellation](https://tertiozhang.github.io/algebra-in-sk/#numbers/identity-words) · [Consequences of word laws](identity_words.md)

A *unary action* is a closed SK term F observed on a fresh input p. Two actions are equal if `F p` and `G p` are SK-convertible as open terms. This equality permits arbitrary substitution for p. It says nothing about replacing bare F by G when passed as data. For example `S K S` and `S K K` are different normal forms which both return their argument.

Compose by `(F · G) p = F (G p)`, implemented by `B = S (K S) K`. This is well-defined on the stated equality classes. The global identity is the action `I p = p`. A faithful table realization assigns pairwise different actions Tᵢ with `Tᵢ (Tⱼ p) = Tᵢⱼ p` for each table entry ij, on a free p.

**Results.** Every finite associative table has a faithful realization. If the table has an identity e and we additionally require `Tₑ p = p`, a faithful realization exists **if and only if the only invertible element of the table is e**.

### Why two-sided inverses are restrictive

Suppose `F (G p) = p` and `G (F p) = p`. Evaluate F x at the head for fresh x. The head computation must expose x with some arguments. Otherwise it would run forever or stop at an unsaturated primitive, and the same would happen for `x = G p`. That would contradict normalization to p. Similarly G x must expose x with some arguments.

If the two argument counts are a and b, `F (G p)` reaches p with b+a arguments. Nothing can remove arguments from the head p. Therefore a = b = 0. Both actions are the global identity. The same reasoning applies to blocks of letters. If a block has a left and a right inverse, these inverses agree by associativity.

This uses [confluence of weak combinatory reduction](https://plato.stanford.edu/entries/logic-combinatory/) and the [normalizing property of leftmost-outermost reduction, Example 7.6](https://ir.cwi.nl/pub/5468/5468D.pdf#page=23). There is no η rule. Compare the different equality convention in [Vial, *Sequence Types for Hereditary Permutators*, Theorem 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol131-fscd2019/LIPIcs.FSCD.2019.33/LIPIcs.FSCD.2019.33.pdf#page=3).

In particular, any action with a positive power equal to the global identity already acts as the identity. An isolated one-sided inverse is possible. Take `D x = Pair x x`, `P p = p K`. Then `P (D x) = x` but `D (P x)` rebuilds a pair. If `A B = I` and B acts nontrivially, all powers of B differ. Otherwise cancel matching powers on the left with A, obtaining a positive power of B equal to I. This explains how a pair of equations and a distinction can force infinitely many actions.

### Building all the tables

Use the [right regular representation](https://planetmath.org/cayleystheoremforsemigroups) and an explicit tuple of observations. Adjoin a fresh identity if necessary. Index coordinates by the elements i. Write `πᵢ` for the selector of coordinate i and `Tuple` for the SK abstraction of `[x₁ … xₙ c] c x₁ … xₙ`. Define

```text
Tₐ p = Tuple (p π₁ₐ) … (p πₙₐ)
```

Here the subscript ia is the product i times a in the given table. Applying Tₐ to Tᵦ p gives fields `p π₍ᵢₐ₎ᵦ`, precisely the fields indexed by i(ab). That proves the table equations even when p has no tuple shape. The identity coordinate gives `p πₐ`, which distinguishes a from every other b. The adjoined identity may now be dropped.

The table identity P rebuilds a tuple. `P (P p) = P p` and `P (Tₐ p) = Tₐ (P p) = Tₐ p`. Hence on the image of P, it really is the identity. For the two-element cyclic group the nonidentity operator is literally the [mirror](eraser_space.md#fixed-sk-terms) from the two-slot experiment. Its square acts as P on arbitrary inputs.

If a finite monoid has no other units, no product of two nonidentity elements can be e. Indeed, ab = e makes left multiplication by a surjective, hence injective on a finite set. Comparing a(ba) and a proves ba = e. Thus replace just the table identity by I. No other product requires the old P as its result, so all laws still hold. No other element previously acted as I, since then composition with P would identify it with P. The obstruction proved above supplies necessity.

### Tests

```sh
python3 -B research/action_monoids.py
```

The host enumerates tables, checks associativity and compiles closed terms. Two SK reducers compare products and distinguish the normal forms at a free input. For labeled monoids with identity fixed at 0 the counts are

| Size | All | Allow global identity |
|---:|---:|---:|
| 1 | 1 | 1 |
| 2 | 2 | 1 |
| 3 | 11 | 8 |
| 4 | 156 | 113 |

All labeled associative tables through size three are also included without a prescribed identity (1, 8, 113). Across both controls 5,539 products use 1,023 distinct pair evaluations. The compiler and tests deliberately reconstruct known algebraic mechanisms. No historical priority is claimed.
