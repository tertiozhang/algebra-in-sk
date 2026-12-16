# Giving up column 1 in Pascal's triangle

[Program](pascal_cover.py) · [Try row 66](https://tertiozhang.github.io/algebra-in-sk/#numbers/pascal-cover) · [Earlier prefix problem](pascal_gcd.md)

Number the columns from zero. For n ≥ 2 choose a nonempty set of interior
columns. Its entries must have the same GCD as the whole interior. Let
A(n) be the least size if column 1 is mandatory and F(n) the least size
with no restriction. Both count entries. The row number is never supplied
as a free GCD operand. Reflection preserves the values so one can work
in the left half, including the middle.

**A(n) − 1 ≤ F(n) ≤ A(n).** Add column 1 to any free optimum. The new GCD
is still the target since the target divides every entry. Our question
is when adding that one column costs something.

## Why 66 is first

For a prime p let H(p) be the set of left-half columns i where p does
**not** divide C(n,i). Write n and i in base p. Membership means that
every digit of i is at most the corresponding digit of n. Indeed, modulo p,

```text
(1+x)^n = product over j of (1 + x^(p^j))^(digit j of n).
```

This follows by taking p-th powers successively. The coefficient at i
is nonzero precisely when its unique digit choices are allowed, since
the small factorials have no factor p. This is the nonvanishing part
of Lucas's theorem. To get GCD 1 one must hit every H(p) for p ≤ n,
since every prime of a binomial coefficient divides n!.

For 66 it suffices to hit these five sets. The first one forces column
2, whose entry is 2,145 = 3 × 5 × 11 × 13. Hence only those four
additional primes can survive. All sets follow from the digit rule.

| p | 66 in base p | H(p) |
|---|---|---|
| 2 | 1000010 | 2 |
| 3 | 2110 | 3, 9, 12, 27, 30 |
| 11 | 60 | 11, 22, 33 |
| 5 | 231 | 1, 5, 6, 10, 11, 15, 16, 25, 26, 30, 31 |
| 13 | 51 | 1, 13, 14, 26, 27 |

The first three are disjoint and miss 1. With column 1 we need four
entries, for instance 1, 2, 3, 11. Without it, three would leave one
choice each for 3 and 11. To hit 13 the choice for 3 must be 27.
Now the only way to hit 5 is to choose 11. Thus the unique triple up
to reflection is **2, 11, 27**. All three can be reflected independently,
giving eight triples of absolute positions. Merely dropping column 1
from the four-entry example fails. Columns 2, 3, 11 still share 13.

For a prime row both minima are one. For a higher prime power p^a
both are two, by the [prefix proof](pascal_gcd.md) applied to columns
1 and p^(a−1), and since every interior entry is at least n > p.
For every other row the target is 1. Two interior entries always have
a common divisor greater than one by [Erdős and Szekeres, proof in Bergman,
Theorem 1](https://arxiv.org/pdf/0806.0607#page=1). For i ≤ j ≤ n/2,
C(n,i) C(n−i,j−i) = C(n,j) C(j,i). Coprimality would force C(n,i)
to divide the strictly smaller positive C(j,i).

With two distinct prime factors, column 1 and the two full prime powers
already suffice by the digit test. Below 66, the only remaining rows are
30, 42 and 60. Each has n−1 prime, so H(n−1) contains only column 1.
This proves the first occurrence independently of a large search.

## Searching without building entire rows

Suppose n has at least two distinct prime factors. Let k be the minimum
number of columns needed to hit H(p) for just the primes of n. Then
A(n)=k+1, since column 1 misses all these tests but clears every other
prime. An improvement must use exactly k columns. Every one must hit
at least one test for a prime of n. Denote the union of these sets by U.
When k < 3 the two-entry theorem rules out a saving.

Take r to be the preceding prime. For every left-half i > n−r the numerator of C(n,i) contains r and its
denominator does not. In that case r > n−i ≥ i. Thus any saving
must use some i in U up to n−r. Also p | n forces every member of H(p)
to be a multiple of p, so we can skip rows with no sufficiently small
prime divisor. After choosing i, test only the prime factors of C(n,i).
All occur among the factors of n−i+1 through n, and all remaining columns
can still be restricted to U.

`scan` packs sets of positions into Python integers. Multiplying geometric
sums with exponents d·p^j gives exactly the allowed positions. Each digit
choice has a unique sum, so evaluating at 2 causes no carries. This encoding
is internal to the host search. The solver branches on a smallest
remaining set, merges columns leaving identical obligations, and with one
slot left takes the intersection. It only needs to find one witness.
Here a budget is a bound on the size of a solution. A failed branch
exhausts the possibilities within that bound. A reducer timeout would
instead give no answer.

## A later obstruction

In row 35,238, columns **3, 1477, 2338, 17619** give GCD 1. The four
sets for 2, 3, 7 and 839 are pairwise disjoint, so four entries are
necessary. They all miss 1. To rule out 2 as well, use the four disjoint
sets for 3, 7, 167 and 839. Each prime divides C(35238,2). Keeping either
1 or 2 therefore takes at least five entries. The program checks both
certificates by digit enumeration and the witness with exact integers.

## Reproduction and scope

- `python3 -B research/pascal_cover.py` checks minima for rows with interior GCD 1 through 66
  by direct combinations, then compares the set solver with the packed
  solver and the earlier fixed-column search on non-prime-power rows
  through 512. It runs the two disjointness checks above. The default
  search through 12,000 finds savings only at 66, 6666, 6786, 8322, 10746.
- `python3 -B research/pascal_cover.py --limit 50000` found exactly 31
  savings, with a direct integer GCD check on each witness. For 30 of
  these rows a shortest selection uses column 2. Row 35,238 is the
  exception, with the independent obstruction above. These counts are
  finite findings. No density or priority claim is intended.
- For 66 the host supplies the digit strings and uses the three disjoint
  sets to restrict attention to 15 triples. A closed SK term compares
  the digits, combines the five tests and filters all 15, passing the
  successful pair to a reader. The program also checks every individual
  test (165 cases, up to 359 contractions). The filter takes 18,039
  contractions. Both native and Python dual evaluation completed at a
  budget of 500,000 per read. See the [lesson](../book/en/natural-numbers.md#pascal-cover)
  for the compressed terms. The general search and proofs run outside SK.
