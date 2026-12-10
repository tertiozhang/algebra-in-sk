# What do rotations tell us about primes?

[Turn the rings](https://tertiozhang.github.io/algebra-in-sk/#numbers/necklaces) · [Beginner lesson](../book/en/natural-numbers.md#how-many-necklaces-can-four-beads-make) · [SK implementation](necklaces.py)

Take n ≥ 1 positions and q ≥ 1 distinct colors. A row is a sequence of n colors. Rows agree when their colors agree position by position. Two rows represent the same necklace if rotating one gives the other. Shifts add modulo n and have inverses, so this is an equivalence relation. Reflections are excluded. Let C(q,n) be the number of classes.

## Two computations from the same length

```text
Turn  := [nj] j (Slide (P n))
First := [duv] d
Fix   := [qnj] Euclid n j First First q
AddAt := [fgj] A (f j) (g (N j))
Sum   := [nf] n (AddAt f) (K 0) 0
Neck  := [qn] DivMod (Sum n (Fix q n)) n
```

Here P is the [predecessor](number_steps.py). The [previous argument router](permutation_sign.md) Slide (P n) moves the first position past the other n−1. The Church numeral j iterates that action. On a receiver h followed by the n entries, Turn n j reads the row starting j positions later, wrapping around. Rotating the input first just changes the starting point again. In particular, whether a given shift fixes a row is independent of the representative.

The counting term takes another route. A shift j has d = gcd(n,j) cycles of positions. Indeed, a position first returns after the least positive r for which n divides rj. Dividing by d leaves coprime n/d and j/d, so this first return takes n/d steps, also valid for j = 0. A fixed row is constant on each cycle and different cycles can be colored independently. This gives q^d fixed rows.

Both continuations of [Euclid](euclid.md) take the same projection First. The result d immediately acts on q as a Church exponent. In `d q f x`, iterating the operator that replaces a function by its q-fold iterate gives q^d applications of f to x. Thus Fix computes the count without generating a row. After r applications of AddAt f to the constant zero function, applying the result to j gives the sum of f at j through j+r−1, by induction. Sum starts at zero and uses n steps.

## Why the division is exact

Count pairs (row, shift) for which the shift fixes the row. For a necklace with t different rows, all t rows are obtained equally often among the n shifts of any one of them. Composing with a rotation taking one output to another gives a bijection of the two sets of shifts. Exactly n/t shifts therefore return each row to itself. Every necklace contributes t × (n/t) = n pairs. Counting by shift instead proves

```text
n C(q,n) = Σ_{0 ≤ j < n} q^gcd(n,j).
```

This is Burnside’s lemma for rotations. See [the rotation and necklace formulas, Proposition 14.12 and Corollary 14.13](https://guraltsev.github.io/combinatorics-fall2026/lecture-notes/unit-4-symmetry/_pdf/02-group-actions-and-burnsides-lemma.pdf#page=5). [DivMod](number_division.py) in Neck returns the quotient C(q,n) and remainder zero. Applying K selects the first, applying S K selects the second. Ordinary numerals are observed on f and x. No identification of different raw SK syntax trees is needed.

## What the remainder forgets

For n ≥ 2, all nonzero shifts fix at least the q constant rows. Consequently

```text
n C(q,n) ≥ q^n + (n−1)q.
```

**For any fixed q ≥ 2, equality holds exactly for primes n.** For a prime, all nonzero shifts have a single cycle. For a composite, take a proper divisor j with 1 < j < n. That shift alone fixes q^j > q rows. There is no negative contribution to cancel the excess. With only one color equality always holds.

For prime p, the equality gives p(C(q,p)−q) = q^p−q, proving Fermat’s little theorem for positive q. Compare [Cornell’s necklace proof](https://www.cs.cornell.edu/courses/cs2800/2015sp/lnotes/31_fermat_little.pdf#page=18). Zero is immediate, and every integer has a nonnegative residue modulo p.

The divisibility test alone loses information. For q = 2, n = 341 = 11 × 31, we have 2^10 = 3 × 341 + 1. Since 340 is a multiple of 10, 341 divides 2^341−2. Yet 30 positive shifts below 341 have gcd 11 and 10 have gcd 31. The true count exceeds the prime formula by

```text
(30(2^11−2) + 10(2^31−2)) / 341 = 62,976,240.
```

This is an arithmetic deduction, not a 341-bead SK run. Exact counting is not proposed as an efficient primality test. The sum uses n terms, but the numbers themselves grow exponentially in this unary representation.

## Reproduction

The construction and proofs are manual. Run `python3 -B research/necklaces.py`. Two normal-order reducers check the closed terms Turn, Fix and Neck (79, 904 and 1,127 S/K leaves), including a full turn and repeated arguments. The independent enumeration covers 252 rows over 16 pairs of sizes, q = 1, 2 for lengths 1–6 and q = 3 for lengths 1–4. It compares all 52 fixed counts, the quotient, the remainder and the class contributions. Each observation has a budget of 500,000 contractions. Exceeding the budget leaves the result unknown.

Run `node research/check_symbols.js` for all 126 two-color rows of lengths 1–6. The interactive gallery groups small rows in JavaScript using position maps read from Turn. The SK terms Fix and Neck receive only the numeric inputs. The gallery checks its totals against their independent results. General validity follows from the arguments above.
