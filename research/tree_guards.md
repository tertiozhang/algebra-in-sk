# Passing a tree state through a test

[Lesson 80](../book/en/primes.md#tree-guards) · [Edit a grid](https://tertiozhang.github.io/algebra-in-sk/#numbers/tree-guards) · [Reproduce](tree_guards.py)

Keep the [two-input graft language](tree_pairs.md). Each expression
uses both inputs, fresh copies and the singleton `.`. A left filter
for a set $M$ of lit direction pairs returns the exact signed
[seven-state value](tree_states.md) of $x$ on $M$ and G elsewhere.
Either input G gives G. We preserve all future graft observations,
without reconstructing the original labelled tree.

**Theorem.** Among the 427 possible survival patterns, a left filter
exists exactly when no row is completely lit. For a right filter
replace row by column. There are 262 patterns allowing either choice,
78 allowing only the left, 78 only the right and 9 allowing neither.
The two choices may require different programs.

## The obstruction and the sign

Fix $x$ in a completely lit row. A filter must now return a fixed
nonzero direction as $y$ varies over all three directions. Since
$y$ occurs, the [unary rotation lemma](tree_copies.md) forces the
three surviving directions to be a cyclic permutation. This also
rules out preserving just the direction on a full row.

Conversely, suppose a graft $h$ gives the right support and returns
the direction of $x$ on it. Put $R(t)=(.t)$ and
$u\odot v=(u\,R^2(v))$. Since grafting applies one more rotation
and $R^3=1$, this multiplies the two coordinates separately. Set

$$P_M(x,y)=x\odot h(x,y)\odot h(x,y).$$

On a lit cell $h=\pm x$, so every coordinate $a$ gives $a^3=a$.
Elsewhere $h=G=(0,0)$. This construction uses only grafts. In
particular it keeps access to the original $x$ while computing $h$.
The result of $h$ alone can lose the sign.

## From 340 filters to 42 necessary building blocks

In row $i$, write $D_i$ for the **blocked** columns $j$, recorded
as offsets $j-i\bmod 3$. Each row needs a nonempty set of offsets.
By the [survival criterion](tree_pairs.md), the only exclusions
among these $7^3$ triples are three identical singletons
$(\{a\},\{a\},\{a\})$. Indeed four or more blocked cells force a
collision on a wrapping diagonal. For exactly three, one per row,
distinct diagonal indices $i+j$ mean they form a permutation of
the rows. A permutation on three residues has form $\pm i+a$.
The plus sign gives an entirely blocked column, which is allowed.
The minus sign gives $j=i+a$, the excluded case. The full-cross
obstruction cannot apply here.

Serial application satisfies

$$P_N(P_M(x,y),y)=P_{M\cap N}(x,y).$$

A failure stays G. A success passes the exact original state to the
next stage. Thus serial composition takes rowwise **unions** of the
blocked offsets. Two types of triples are indispensable.

* Choose one offset in each row, with at least two different values.
  These 24 triples have no smaller admissible triple.
* Start with three copies of the same singleton and add a second
  offset in one row. There are $3\cdot3\cdot2=18$ such triples.
  Each contains only one strictly smaller admissible triple, so no
  union of smaller ones can recover it.

For example, pattern 110 has blocked sets {0}, {0}, {0,2}. Only
366 strictly contains its lit cells among left filters. Using all
24 six-cell filters gives just 313 patterns even with unlimited
serial composition.

### Explicit graft witnesses

The bit for cell $(i,j)$ is $2^{3i+j}$. These six programs $h$ were
found by searching for a surviving output in the **row direction**.
One can verify each by applying the seven-state graft table. They
represent the 42 triples up to independent cyclic shifts of the rows
and columns, with orbit sizes 9, 9, 3, 9, 9 and 3. For a shift by
$(u,v)$ use $R^u h(R^{-u}x,R^{-v}y)$, with exponents modulo three.
Apply the sign correction above.

```text
110    (.(.((.x)(.((.(.x))(.((.(.y))((.y)(.x)))))))))
115    (.(.((.x)(x((.y)(.(x(.y))))))))
219    (x(.(y.)))
221    (.(.((.x)(.(y(.x))))))
222    (.((.(.x))((.x)(.y))))
245    (x((.(..))(x(.y))))
```

The executable searches all 42 directly. It uses the [earlier
search](tree_pairs.py) with the additional row requirement on the
final output. It still discards a partial expression as soon as it
loses a required cell, since no outer graft can restore it.

## How many stages are needed?

Here is a direct rule. Sort the three blocked sets by size and call
them $U,V,W$ in that order. Sorting only helps us count. Restore the
row order when constructing the filters.

* If $|W|\le 2$, use one stage for a basic triple and two otherwise.
  If just one row varies, take its two choices separately. An
  all-equal choice would make the target itself basic. If two rows
  vary, pair their two choices so that each pair differs. This is
  always possible by putting shared values in opposite positions.
  Cover the third row in the same two stages.
* If only $W$ has size three, two stages suffice exactly when
  $U\cap V$ is nonempty. To cover $W$, one stage must block two
  offsets there, so it needs a common offset in the other rows.
  Conversely choose that common offset and one more in $W$ for
  the first stage. In the second, finish $U,V$ (repeat a singleton).
  Choose the remaining offset of $W$ to avoid three identical
  singletons. There are two options for which offset to leave.
* If exactly two rows have size three, each needs its own double
  block. Their common offsets must differ, or each of those rows
  covers only two values. This works exactly when the small row
  contains two values $a,b$. With $c$ the third value, use
  $(\{a\},\{a,c\},\{a\})$ and $(\{b\},\{b\},\{b,c\})$.
* If all three rows have size three, two stages block at most eight
  cells, which is insufficient.

Three stages always suffice in the outstanding cases. If just one
row has size three and the others are disjoint, use each value once
in that row while covering the other sets. If two or more rows have
size three, list their values in two different cyclic orders so
they disagree in every stage. Fill the last row to cover its set.

This proves sufficiency and minimality. Exactly 42 patterns need one
stage, 252 need two and 46 need three. The bound concerns serial use
of this fixed library with the other input held constant. Arbitrary
SK programs can inspect tags directly. The bound makes no claim
about their size, reduction time or a globally shortest graft.

## Reproduction

Run `python3 -B research/tree_guards.py`. Independently of the offset
argument it tests each pattern against the intersection of all its
strict admissible supersets. It tries all subsets of the resulting
42 generators of sizes one through three in order. It checks coverage
against the previous classification and replays every selected plan
on all 49 signed input pairs. Each stage normalizes to an SK tag
passed directly into the next one. Across 16,660 cases, 33,516
stages required at most 2,892 contractions each. The limit was 50,000
per stage, with no unknowns. The browser also checks the transposed
plans for passing the right state. These numerical checks concern
this finite state algebra. The obstruction for arbitrary expression
size follows from the unary lemma.
