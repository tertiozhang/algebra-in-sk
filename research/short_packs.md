# How many disjoint products can return to 1 modulo 24?

Take a list of integers coprime to 24, for example distinct primes above
3. Use each position at most once. A winning group is nonempty and its
product is 1 modulo 24. In the short version each group has at most
three entries. Unused positions are allowed.

| Guaranteed disjoint groups | 1 | 2 | 3 | 4 | $k\ge3$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| Minimum input length, unrestricted | 4 | 7 | 9 | 11 | $2k+3$ |
| Minimum input length, short | 5 | 8 | 9 | 11 | $2k+3$ |

These are worst-case thresholds. For a given list we can actually
construct a maximum packing. In the short version, pair equal residues
first. **At most one of those pairs ever needs to be broken.**

Example: 5 and 29 form a pair. The leftovers 13, 17, 19, 23 contain no
short winner. Separating 5 and 29 gives two triples

$$
5\cdot13\cdot17=24\cdot46+1,\qquad
29\cdot19\cdot23=24\cdot528+1.
$$

## Seven residues and seven lines

All units modulo 24 square to 1. An odd square is 1 modulo 8, and a
square coprime to 3 is 1 modulo 3. Set aside residue 1. Call the other
seven units points. A line is a triple of distinct points with product 1.

| Line | Complement |
| --- | --- |
| 5, 7, 11 | 13, 17, 19, 23 |
| 5, 13, 17 | 7, 11, 19, 23 |
| 5, 19, 23 | 7, 11, 13, 17 |
| 7, 13, 19 | 5, 11, 17, 23 |
| 7, 17, 23 | 5, 11, 13, 19 |
| 11, 13, 23 | 5, 7, 17, 19 |
| 11, 17, 19 | 5, 7, 13, 23 |

For any two different points $a,b$, the unique third is $ab$ modulo
24. This is the Fano plane. Each point lies on three lines and any two
lines meet. Each complement has product 1, with no line inside it.
For completeness, the seven lines account for $7\cdot4=28$ distinct
four-point sets containing a line, because two lines occupy five points.
The remaining seven of the 35 sets are precisely the complements. Every
five-point set contains a line since deleting two points destroys at
most six lines.

## The unrestricted optimum

Take each occurrence of 1 as a singleton. Greedily take all possible
equal pairs. Both operations preserve the optimum. For the pair step,
look at any optimal packing and the two positions we want to pair.

* If at most one group touches those positions, replace that group
  by the pair, or add the pair if neither was used.
* If two groups touch them, take their union and remove the pair.
  The remainder has product 1 and is nonempty because each of the
  touched groups had at least two entries. We still have two groups.

A singleton of residue 1 can similarly replace its group. Repeat the
argument on the remaining positions. Write $b$ for the number of pairs
already taken and $R$ for the remaining distinct points. The residual
optimum is given by this table.

| Residue set $R$ | Extra groups | Reason |
| --- | ---: | --- |
| At most two points, or three off a line | 0 | No winning product |
| A line | 1 | Take the line |
| Four points without a line | 1 | Take the whole complement |
| Any other four, five or six points | 1 | Take a line |
| All seven | 2 | Take a line and its complement |

For six points two groups would have to be disjoint lines, which is
impossible. This construction also proves that four entries per group
suffice to attain the unrestricted optimum on every list.

## The exact repair when only short groups count

The union argument can leave a group of four. This is the only
obstruction. Everywhere the unrestricted construction uses only short
groups it is already optimal. Two cases remain after taking the pairs.

1. **Four leftovers forming a line complement $C$.** If some pair has
   residue $p$ outside $C$, multiplication by $p$ permutes $C$ without
   fixed points. Indeed the complementary line together with 1 is a
   subgroup and $C$ is its other coset. The permutation consists of two
   swaps. Put one copy of $p$ with each swapped pair. This trades one
   pair for two triples, attaining the unrestricted optimum.
   If there is no such pair, all nonidentity entries belong to $C$.
   There are no winning triples even with repeated entries, since a
   repeated point would require a third entry 1. Only the $b$ pairs
   remain available after taking the singletons.
2. **All seven points left.** If $b>0$, choose one pair of residue $p$.
   First use a leftover line through $p$. The four remaining points
   form a complement excluding $p$, so the first repair applies using
   the saved pair. With no pair there is just one short group because
   all lines meet.

Thus the short optimum is either the unrestricted optimum or one less.
The description identifies every loss and constructs the groups without
a search over partitions. For a fixed modulus the host can bucket the
indices in one scan and perform the repair using only seven residue
classes.

## Why the thresholds coincide from three groups on

For a worst case we can assume no residue 1 occurs. Replace every such
entry by any point. Given a packing after replacement, shrink any group
touching a replaced position to the corresponding original singleton.
Thus restoring the 1s can only help.

* Four entries guarantee an unrestricted group, while three distinct
  points off a line fail. A line complement of four fails in the short
  game and any five entries suffice.
* For two unrestricted groups, seven entries suffice. With a repeat
  take a pair, then find a group among the remaining five. Without a
  repeat use all seven points. Six different points fail. For short
  groups the seven distinct points still fail, but eight entries force
  a pair and the remaining six guarantee another short group.
* For $k\ge3$ take $2k+3$ entries. The size of $R$ is 1, 3, 5 or 7.
  For 1 or 3 there are at least $k$ pairs. For 5 there are $k-1$
  pairs and a line. For 7 there are $k-2\ge1$ pairs and the repair
  gives two additional groups overall. So even short groups suffice.
  Conversely start with six distinct points and add $k-2$ equal pairs
  of one of them. At length $2k+2$ the unrestricted optimum is
  $(k-2)+1=k-1$ by the exact pair argument.

All lower examples can use distinct primes above 3. Repeated residues
are realized by fresh primes in the same progression using
[Dirichlet's theorem](https://arxiv.org/abs/0808.1408). The condition
of being coprime to 24 matters. Repeating residue 2 alone would never
produce a winning group.

## SK returns a rearrangement operator

The [lesson](../book/en/primes.md#short-packs) supplies all selectors
and multiplication actions. At the repair step assume the pair has
residue $p$ and the leftovers $a,b,c,d$ form a complement. The test
`Fits24 p a b` composes the three actions on residue 1 and checks
whether the result selects position 1. Bracket abstraction compiles

```text
Pick24 = [f b c d] f b ViaB (f c ViaC (f d ViaD Stay24))
Deal24 = [p a] Pick24 (Fits24 p a)
```

The test returns a Boolean. The whole term returns an **operator**.
For example `ViaC` routes six arbitrary payloads to the two-group
continuation in order `p a c q b d`. The other continuation keeps the
original pair. Only three partners for $a$ have to be considered.
The first successful triple forces the second since all six multiply
to 1. When no test succeeds the pair cannot improve this complement.

[The Python program](short_packs.py) groups positions, chooses a line
and invokes the pure SK operator for the repair. The browser replays it
on positions and checks the ordinary products. The overall optimization
proof is external. No claim is made that SK inferred the theorem or
that the operator alone solves arbitrary packings.

Run `python3 -B research/short_packs.py`. Two reducers verify all
$7\cdot24\cdot7=1176$ ordered repair inputs against the theorem and
check that every label is used once. The operator uses 1,007 leaves
before arguments. Separately, an exhaustive recursion drops the first
entry or groups it with every possible partner set up to the size cap.
It agrees with the constructed packing for all 19,448 multisets of zero
to ten nonidentity entries at limits three and four. In 246 multisets
the shorter limit costs one group. These finite checks exercise the
implementation. The argument above covers arbitrary lengths.

The unrestricted problem is the multiwise Davenport constant of the
elementary group of order eight. [Freeze and Schmid](https://arxiv.org/abs/0905.4248)
discuss this framework and note that ranks up to three were already
known. The length-three restriction here is a separate comparison.
We make no priority claim.

[Try all 49 choices](https://tertiozhang.github.io/algebra-in-sk/#numbers/short-packs)
