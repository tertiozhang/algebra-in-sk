# A column and its remainder give a factor pair

[Explore the rows](https://tertiozhang.github.io/algebra-in-sk/#numbers/pascal) · [Beginner lesson](../book/en/natural-numbers.md#which-two-factors-are-hidden-in-pascals-triangle) · [Reproduce the calculation](pascal.py)

For every n ≥ 2, start at column 1 of row n and **include the right edge**. Divide each binomial coefficient by n. Let p be the first column with nonzero remainder and r that remainder. Then p is the least prime divisor of n and **pr = n**. In particular, all the interior entries are divisible by n exactly when n is prime.

The index criterion is recorded in [OEIS A020639](https://oeis.org/A020639) and proved in [Prunescu and Shunia, *Elementary closed-forms for non-trivial divisors*, Lemma 8.1](https://arxiv.org/pdf/2510.26939v2#page=11). Here we use [rotation classes](necklaces.md) to account for both the index and the exact residue. This is a reconstruction of known mathematics.

## Compute a whole row as an action

```text
NextRow := S (Zip Zip) Pad
Pascal  := [n] n NextRow Unit
Choose  := [nj] At j (Pascal n)
```

The [stream operators](forward_steps.py) use Church numerals. Unit is 1 followed by zeros. Pad prepends a zero and Zip Zip adds two streams pointwise. Streams here are compared by their values at all finite indices. Each value is read by applying it to f and x and counting the successive applications of f. These operations respect that equality.

One S contraction sends NextRow t to Zip Zip t (Pad t). For a choice of j positions from n+1, omit the last position and choose j from n, or include it and choose j−1 from n. These cases are disjoint and exhaustive. The zero on the left handles j = 0. Starting from Unit, induction proves that the stream contains row n followed by zeros. No bound on the queried index is built into the term.

## The first short rotation class

Fix **exactly j marked positions**. Row equality is position by position. Group rows if they are rotations of each other, keeping reflections separate unless a rotation already relates them. The binomial coefficient counts rows before grouping.

Let p be the least prime divisor of n. If a row has fewer than n different rotations, its least positive period t is less than n. Division with remainder of n by t shows t divides n, since any nonzero remainder would be a smaller period. The row is a block repeated d = n/t times. Thus d > 1 divides both n and j.

* For 1 ≤ j < p this is impossible. Each class contains exactly n rows, giving remainder zero.
* At j = p the only possibility is d = p. The block has length n/p with a single mark. The n/p choices for that mark are rotations of one another, all distinct. They give one class of size n/p. Every other class has size n.

Thus the first nonzero remainder is n/p, including the case p = n where all positions are marked and the remainder is 1. The product claim does not hold for arbitrary later columns. For instance, column 4 of row 6 has remainder 3.

## Let the coefficient select the continuation

```text
Pick   := [hjur] r (K (h j r)) u
Try    := [nhgjt] Pick h j (g (N j) (Tail t)) (Rem (t K) n)
Factor := [nh] n (Try n h) 0 1 (Tail (Pascal n))
```

The program first drops column zero. At each step j is the current positive column and t starts at its coefficient. [Rem](number_remainder.py) returns its residue r. Iterating the constant function K (h j r) zero times gives u, so the next column is inspected. Any positive number of iterations yields h j r, discarding the continuation under normal order. There are n available steps and the last coefficient is 1. The initial fallback 0 is never reached for n ≥ 2. No such guarantee is made for n = 0 or 1.

K selects the index and S K selects the cofactor. The term contains no trial division by candidate factors, no primality test and no table of coefficients. It computes the cofactor as the residue itself. This saves the need for a separate quotient operation. It does not imply an efficient factorization algorithm. The coefficients can be huge and ordinary SK reduction can repeat work.

## Checks

The operators and proof were chosen by hand. Bracket abstraction produces 236, 297 and 563 S/K leaves for NextRow, Pascal and Factor. Run `python3 -B research/pascal.py`. Two normal-order reducers check 65 entries across rows 0–9 including one trailing zero per row, and both outputs for 2–9. The budget is 500,000 contractions per observation. Exhaustion means unknown.

Separate Python checks enumerate the periodic subsets up to the first exceptional column for 2 ≤ n ≤ 16 and check the binomial congruences directly through n = 500. These larger checks use ordinary integers. The proof above supplies generality.

Run `node research/check_symbols.js` to check the 52 displayed coefficients, their SK residues and all eight factor pairs. The browser reads Factor independently of the displayed row. JavaScript draws the evenly spaced marks from the returned pair.
