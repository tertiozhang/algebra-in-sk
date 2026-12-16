# Unique sums without a common repeat

[Run the experiment](cyclic_boxes.py) · [Try a shift](https://tertiozhang.github.io/algebra-in-sk/#numbers/cyclic-boxes)

Place a copy of A at each start in B. We require that every position on a circle
of N numbered slots be covered **exactly once**, so every residue has a unique
expression a + b. A period of a set is a shift by 1 to N−1 that preserves it.

The construction at 72 belongs to the known theory of Vuza canons.
[Franck Jedrzejewski, *Enumeration of Vuza Canons*, Example 18 and the table on p. 10](https://arxiv.org/pdf/1304.6609)
gives the six-element tile, the two periodic pieces and the count of six
outer patterns up to translation. Here we exchange the parity assignments of
the pieces, derive the count for a fixed tile from rectangular covers, and
implement the inverse of the addition map on the A side in SK.
We make no priority claim and do not use a minimality result.

## A test using four evaluations

```text
N = 72
A = {0, 8, 16, 18, 26, 34}
B = {0, 20, 24, 44, 48, 68} ∪ {1, 25, 31, 37, 61, 67}
```

If F(n) is the A part, then **B+h = B iff F(n+h) = F(n) for every n**.
In one direction translate the B part and apply uniqueness. In the other,
B is exactly the set where F returns 0, since 0 belongs to A.

Any nontrivial subgroup of a finite cyclic group contains a subgroup of prime
order. Here a period would therefore force a shift by 72/3 or 72/2.
The following outputs refute both.

| Shift | Before | After |
|---|---|---|
| +24 | F(25) = 0 | F(49) = 18 |
| +36 | F(0) = 0 | F(36) = 16 |

Neither shift preserves A either, since 0 belongs to A but 24 and 36 do not.
This certificate depends on unique coverage, which we prove next.

## All complements of the fixed tile

For any positive m, take N = 36m and A = m·{0,4,8,9,13,17}. All entries of
A lie in the subgroup H of multiples of m. A start covers only its own
residue class modulo m, called a layer. Label each position by

```text
e + m(4x + 9y) mod N,     0 ≤ e < m,  0 ≤ x < 9,  0 ≤ y < 4.
```

The labels are unique. Take the remainder modulo m, subtract it and divide by m.
Reducing the quotient modulo 9 determines x and modulo 4 determines y.
A translate is a 3 × 2 rectangle on this wrapped grid. Each layer takes six.

In any row, three consecutive cells of a rectangle must be followed immediately
by the next block of three. All left edges in that row have the same residue
modulo 3. Likewise every column has one starting residue modulo 2.
If two adjacent rows have different residues, no rectangle crosses the seam
between them. The row just below the seam begins a new rectangle in every
column, forcing a common vertical residue. If no such seam exists all rows
have the same horizontal residue. This gives the entire list, including seams
across the wrap.

| Family | Starts, with i = 0,1,2 and j = 0,1 | Number | Guaranteed shift |
|---|---|---:|---|
| Rows | (3i + aⱼ, 2j + d) | 3² · 2 = 18 | 12m |
| Columns | (3i + c, 2j + bᵢ) | 3 · 2³ = 24 | 18m |
| Both | (3i + c, 2j + d) | 3 · 2 = 6 | both |

Horizontal offsets are 0,1,2 and vertical ones 0,1. Every choice tiles the
layer by ordinary strips. Each parameter can be read from the starts.
The shift 12m moves three columns and 18m moves two rows.
A row pattern with unequal offsets loses the second shift, and a column
pattern with nonconstant offsets loses the first. Thus there are 36 choices
per layer. Each has a period within H.

For m = 2 use rows d = 0, a = (0,1) on evens and columns c = 0,
b = (0,0,1) on odds to obtain B above. All 36² pairs work for unique
coverage. Exactly 2 · (18−6) · (24−6) = **432** have one strictly row
pattern and one strictly column pattern. Precisely these break both prime
shifts. Each has 72 distinct rotations, giving six classes when rotating
B alone. We count labelled sets before this last division.

## When a rotation moves the layers

For general m, a complementary B has no period **in H** precisely when both
strict types occur. The period subgroup inside H would otherwise contain a
subgroup of order 2 or 3. By inclusion and exclusion the count is

```text
M(m) = 36^m − 24^m − 18^m + 6^m.
```

Let V(m) count complements with no period anywhere. A period subgroup of
size d disjoint from H except for zero must satisfy gcd(d,36) = 1 and d | m,
since subgroups of a cyclic group intersect in order equal to the gcd.
Partitioning the M(m) sets by their **exact** period subgroup gives

```text
M(m) = Σ V(m/d)    over d | m with gcd(d,36) = 1.
```

Indeed, quotient by the unique subgroup of order d, i.e. reduce modulo 36m/d.
A stays injective and becomes d times the tile for m/d. Multiplication by a
unit u with ud ≡ 1 mod 36 sends it to that tile. Such a u exists by prescribing
the inverse modulo 36 and 1 modulo every prime of m/d other than 2 and 3.
A union of cosets B is the full preimage of its image. Every representation
downstairs lifts uniquely for a specified target upstairs, since the A term
has a unique lift and the B term is then forced. Thus coverage with
multiplicity one is equivalent in both groups. The image of B has no
nonzero period exactly when its full preimage has precisely the specified
period subgroup. This proves the formula in both directions.

The first correction is at m = 10. For m < 10 any allowed divisor d > 1
has m/d = 1 and V(1) = 0. At 360 positions, 432 mixed patterns still
repeat by +72. Take any of the 432 aperiodic complements at 72, multiply
by 5 modulo 72, then take all five lifts of each start. The shift moves
between layers. The remaining **3,589,184,652,336,720** are aperiodic.
This last count comes from the proof, without enumerating all 36¹⁰ choices.

## What runs in SK

Write `P(n,i) = [v₀ … vₙ₋₁] vᵢ`, with positions starting at zero. Brackets
compile to S and K by [bracket abstraction](clock_bit.py). The host supplies
E = P(2,e), X = P(9,x), Y = P(4,y) when m = 2. For a fixed layer let
a(y) be its horizontal starting residue in row y, and b(x) the vertical one
in column x. Define T(n,h) by rotating the argument list right h places
before passing it to its input selector. Then T(n,h) P(n,i) selects i−h
modulo n. All selectors and corrections are closed SK terms.

```text
Low3 = [X a b c] X a b c a b c a b c
Low2 = [Y a b] Y a b a b
U    = [Y] Y T(3,a(0)) … T(3,a(3))
V    = [X] X T(2,b(0)) … T(2,b(8))
Grid = [U V X Y] Add (U Y (Low3 X) 0 8 16) (V X (Low2 Y) 0 18)
F    = [E X Y] E (Grid Ueven Veven) (Grid Uodd Vodd) X Y
```

A constant zero phase uses `[w] I` for the correction provider. This
implements the same selection for the specified inputs. The two corrected
indices are exactly the position inside the rectangle, so F returns the A
part as a Church numeral. The host observes it on fresh f and x and subtracts
it modulo 72 to display the B part. There is no host arithmetic between
selection and the numeric output.

The [program](cyclic_boxes.py) independently covers the first free slot by
one of six possible translates, rejecting overlaps immediately. It compares
the entire resulting set with the strip classification, checks all 1,296
pairs against all nonzero shifts and tests the 432 lifts at 360. The SK
replay checks every layer in both roles on all its cells, plus the two
displayed arrangements, with a budget of 5,000 contractions per observation.
The counting proof and the choice of representation are external to SK.
