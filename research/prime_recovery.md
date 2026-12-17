# Pairs can hide cubically many bits. Triples recover every indispensable group.

[Square example and SK counter](prime_families.md) ·
[Minimum covers](prime_uniqueness.md) ·
[Recovery program](prime_recovery.py)

## What is being recovered?

The vertices are labeled. For each prime record the set of vertices
whose numbers it divides. We seek these **supports**, up to renaming
the primes, ignoring exponents. Every prime must be indispensable:
removing that prime everywhere must make at least one adjacent pair
coprime. Equivalently, every support has a **private pair** that occurs
in no other support. This holds for every minimum representation and
also for some larger ones.

For every pair we know if it shares a prime. For every three distinct
vertices we may ask one yes/no question about whether all three share a prime. On squarefree labels the [earlier SK test](common_primes.md)
answers this by counting factors of 5 in the divisor count of x y z².
For arbitrary exponents, use the common-prime predicate directly.

## Reconstruction theorem

For each joined pair e = {i,j}, start a row R(e) with i and j.
Add each k for which i, j and k have a common prime. **Keep only the
inclusion-minimal rows and discard repeated copies.** These are exactly
the original supports.

Indeed R(e) is the union of the supports containing e. For any private
pair that union is just its support. Thus every support appears as a
row, and every row contains at least one support. No support can contain
another, since the smaller one would have no private pair. The minimal
rows are therefore precisely the supports. Neither their names nor
the locations of their private pairs have to be guessed.

The word *minimal* refers to containment, not minimum size. On the
square with H = 14, ABH and CDH must survive together with BC and AD.
Keeping only the shortest rows would lose the first two.

### Testing the promise

A complete table can be screened for the existence of an indispensable
realization. First reject any positive triple with a negative pair.
Recover the candidate family and regenerate **every** pair and triple
answer. Reject on any disagreement. If all agree, each retained row
R(e) has e as a private pair. Indeed any other recovered support
containing e would be contained in R(e) by the regenerated answers,
contradicting minimality. This also proves uniqueness within the
promised class. Minimality in number of columns is a separate test.

For example, generate a table from ABC, ABE, ACD and BCD. The first
column has no private pair. The minimal rows recover ABE, ACD and BCD
only. They cannot explain the positive triple ABC, so the table has
no indispensable realization. Conversely ABC and the redundant pair
of columns ABC, AB give identical tables. Passing this check cannot
certify that an unknown physical source did not add redundant primes.

## The pure SK filter

Both the decision about strict containment and duplicate removal take
place by SK reduction. The host makes one membership predicate per
row, using just the observation table. A vertex selects its coordinate
from a predicate. `v` implements universal quantification over those
vertices by a finite conjunction. `e` is a Scott list of row predicates.
Use T = K, F = K I, and `Fold` for right folding a Scott list.

```text
Inside  := [v a b] v ([x] a x (b x) T)
Minimal := [v e a] Fold ([b r] Inside v b a (Inside v a b r F) r) T e
Final   := [v t a] Fold ([b r] Inside v b a F r) T t

Walk := [g v e h z l] l
  ([a t] Final v t a (Minimal v e a (h a) I) I (g g v e h z t))
  z
Recover := [v e h z] Walk Walk v e h z e
```

`Inside v a b` tests a ⊆ b. `Minimal` rejects a strict subset witness
anywhere in e. `Final` skips a row if it has a subset, including an equal
copy, later in the list t. A retained predicate is handed to h with the
remaining output. The final copy of each minimal row is retained. Row
order can affect the printed order, never the family.

`Recover` has 1,503 S/K leaves independent of the table size. The
quantifier, input predicates and readout are additional terms. The
included selector factory is for two through nine vertices. The
program checks complete tables in the host after reading the result.
No claim about a missing answer follows from its absence in a partial
table. This experiment requires a complete table.

## Why all pair measurements can still leave a large ambiguity

The following construction uses squarefree representatives. We give
even the **exact** divisor counts for arbitrary powers of any pair.
A binary triple query is a separate observation with one bit of output.

Take three labeled lists of t vertices each for the rows, columns and hubs.
There is one distinct prime pᵢⱼ in every cell of a t by t grid.

* A row vertex carries its whole row. A column vertex carries its
  whole column. Rows are mutually coprime, as are columns.
* Each hub takes every diagonal prime and chooses independently which
  off-diagonal primes to take. Hence it meets every row, every column
  and every other hub.

All choices realize the same graph. Each of the t² row-column edges
needs a different prime since no prime may occur on two rows or two
columns. Thus every choice is minimum. Each prime can be identified by
its private row-column pair, even after a global renaming. The choices
give exactly 2^(t²(t−1)) different families in this construction.

### An exact worst-case number of binary questions for this family

If given only the graph and the construction, ask about row i,
column j and hub h. Their only possible common prime is pᵢⱼ.
This reads exactly one chosen membership. Skip the known diagonal.
The t²(t−1) questions recover every family. No adaptive binary decision
tree can do better in the worst case because its leaves must distinguish
2^(t²(t−1)) outcomes. This exact count assumes no other observations.

### Even if all pair profiles are given for free

For a squarefree pair, the two individual support sizes and their
intersection size determine every answer about the divisor count
of any powered product of the pair. If the sizes are a,b and their
intersection size is c, the count for powers i,j is

```text
(1+i)^(a−c) (1+j)^(b−c) (1+i+j)^c.
```

Here the row and column sizes are fixed. The full pair data can be
specified by the following shorter record.

* For each hub, record its intersections with the t rows and t columns.
  Each count is between 1 and t. These 2t² counts also determine each
  hub's size by summing its row counts.
* Record the intersection of every two hubs. Each of the t(t−1)/2
  counts has at most t² possibilities, since the diagonal is shared.

There are at most t^(3t²−t) records. By the pigeonhole principle, **some**
complete pair transcript leaves at least

```text
2^[t²(t−1) − (3t²−t) ceil(log₂ t)]
```

different optimal families. For t = 32 this is 96 vertices, 1,024 primes,
31,744 independent choices before disclosing pair data, and **at least
$2^{16544}$ families afterwards**. This is an existence bound, not an
enumeration of that instance. It does not specify the hardest transcript.

Consequently, even with all exact pair data, the worst-case number of
additional **binary** triple questions is of order n³ for n vertices.
The lower bound follows above, using isolated vertices to pad sizes if
needed. The upper bound asks about all triples and applies the recovery
theorem. This does not charge for external computation. It does not assert
the same lower bound if a triple query returns an arbitrary integer,
if prime names are known, or if the original numbers can be inspected.

### A nine-vertex pair of witnesses

Use a 3 by 3 grid. Two hubs take just the diagonal. The other hub takes
the diagonal and one of the two directed three-cycles of off-diagonal
cells. Each row and column now meets this hub twice. Its overlap with
each other hub is still three. The complete pair transcripts agree.
Asking about the first row, second column and changed hub distinguishes
the two worlds. Both recoveries use the same `Recover` term.

## How often do exact pair data leave a tie?

On squarefree labels, the profiles recover the two sizes and the
intersection size. Taking powers (1,0) and (0,1) gives the two powers
of 2. At (1,1) the exponent of 3 counts the shared primes. If both
powers must be positive, (1,1) still gives c and a+b, and (1,2)
gives b−c as the exponent of 3.

Group the minimum families **within each graph** by these profiles.
For each graph report only its largest group of indistinguishable
families. Entries count labeled graphs.

| Vertices | Largest group 1 | Largest group 2 | Largest group 3 |
|---:|---:|---:|---:|
| 5 | 1,009 | 15 | 0 |
| 6 | 31,388 | 1,320 | 60 |

On five vertices all 15 exceptions have degrees 3,3,3,3,4. Removing
the universal vertex leaves a cycle of length four. This explains
why [the square](prime_families.md) is a good first example.

## One hub as a hidden permutation

Change the promise. Use the same row and column cards but only **one**
hub, with one cell chosen per row and per column. No cell is prescribed.
All t! choices have exactly the same pair profiles. Every informative
triple uses the hub, a row i and a column j. It asks whether π(i) = j.
Other triples contain two disjoint rows or two disjoint columns. At
t = 2 this gives precisely the two indistinguishable centers of the square.

This is the known problem of learning a bipartite perfect matching
by edge queries. See Mande, Sanyal and Zamaraev,
[Complexity of learning matchings and half graphs via edge queries](https://arxiv.org/abs/2507.03151).
Here is a direct proof of the deterministic worst-case cost in our setting.

* Search a row among the remaining columns. Stop on a yes, or infer
  the final column after all the others give no. Remove the matched
  column. At most (t−1) + (t−2) + … + 1 questions suffice.
* Answer no whenever at least one perfect matching would survive
  deleting that edge. Otherwise every remaining perfect matching
  already uses it, so answering yes adds no constraint. At termination
  the graph of edges never denied must have a unique perfect matching.
  Between any two matched pairs at most one of the two cross edges can
  remain, or a swap would give a second matching. At most t + t(t−1)/2
  edges survive out of t². At least t(t−1)/2 no answers were necessary.

### SK chooses which question to ask next

The term `Match` consumes a Scott list of row predicates `l` and a
Scott list of column selectors `c`. Its arguments `a` and `b` record
a question and a chosen column respectively. The next row starts
immediately after each choice. `z` ends the trace.

```text
Hit  := h x (u t)
Miss := g g p y z (B u (Cons x)) h a
Find := [g p x t u h a] t ([y z] a x (p x Hit Miss)) Hit
Emit := [j d] b j (f f r d a b z)
Go   := [f l c a b z] l ([p r] c ([x t] Find Find p x t I Emit a) z) z
Match := Go Go
```

Here `Hit`, `Miss` and `Emit` abbreviate open expressions inserted
before abstraction. `Find` considers column x with tail t. When t is
empty it uses `Hit` directly, without applying the predicate p. A miss
extends u, the function prepending all skipped columns to a list.
Thus `u t` supplies the next row with exactly the columns still in play.

`Match` has 3,210 S/K leaves before providing the data and readout.
For each permutation, a host check compares every event to the
row-by-row strategy. A second replay replaces all unqueried answers
with an inert free atom, including every inferred match. Both traces
must agree. The cost in questions counts the logical tests. This
measures neither physical memory reads nor the cost of preparing
the predicates. Peak steps below use the unmasked input.

| Side | Permutations | Worst questions | Peak SK steps |
|---:|---:|---:|---:|
| 2 | 2 | 1 | 1,748 |
| 3 | 6 | 3 | 3,424 |
| 4 | 24 | 6 | 5,705 |
| 5 | 120 | 10 | 8,629 |
| 6 | 720 | 15 | 12,234 |

## Reproduction and scope

Run `python3 -B research/prime_recovery.py --full`. The shorter default
run skips the exhaustive five-vertex consistency test and uses three
selected six-vertex graphs. The observation tables and input encodings are
prepared by the host. Two reducers check the SK term. The proofs above
are mathematical reasoning outside SK. Here are the full replay counts.

| Vertices | Graphs | Minimum families checked by SK | Peak contractions per replay |
|---:|---:|---:|---:|
| 5 | 1,024 | 1,174 | 24,634 |
| 6 | 32,768 | 55,193 | 55,651 |

On five vertices there are 6,212 complete pair/triple tables in which a
positive triple has three positive pairs. The consistency check accepts
5,427 and rejects 785. Independent enumeration of families that retain
a private pair in every column gives exactly the same accepted tables.
The count 5,427 includes indispensable families of nonminimum size.

The host separately enumerates all 262,144 grid choices at t = 3. There
are 260,820 distinct complete pair profiles, 1,324 of them realized twice.
The two nine-vertex examples each take 209,462 contractions with the
given readout. These measurements are finite checks. No novelty or
priority claim is intended.
