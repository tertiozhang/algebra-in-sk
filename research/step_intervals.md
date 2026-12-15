# Can a complete SK reduction skip a step count?

[Try a length](https://tertiozhang.github.io/algebra-in-sk/#numbers/step-intervals) · [Book example](../book/en/natural-numbers.md#step-intervals) · [Constructor and tests](step_intervals.py)

**For ordinary SK trees, if one term reaches normal form in a steps and
also in b steps, it can do so in every integer number of steps between
them.** Both paths may pass through very different intermediate terms.
The construction takes the two paths as input. It does not find a
shortest path or decide whether a term normalizes.

Each step contracts one occurrence anywhere, including inside arguments.
Only these two rules count, with application associating to the left.

```text
K x y   → x
S x y z → x z (y z)
```

Use finite trees with optional inert symbols. A normal form contains no
instance of either left side. Changing the cost to parallel rounds, node
updates on a shared graph, or shortcut instructions changes the question.

## Moving one step to the front

The proof uses the residuals of a redex (the surviving copies of a
selected rule instance). For the background see [Huet and Lévy,
Computations in Orthogonal Rewriting Systems I](https://pauillac.inria.fr/~levy/pubs/81robinson1.pdf)
and [Klop on parallel moves](https://www.cs.tau.ac.il/~nachum/papers/klop.pdf#page=72).
The following length accounting specializes this argument to the two SK
rules. We make no claim of priority.

Consider two different available steps. Disjoint steps commute.
Otherwise one is inside an argument of the other, because the rigid
parts of the rules cannot overlap. Doing the inner step and then the
outer takes two steps. Doing the outer first and then all surviving
inner copies reaches the identical tree. Its cost is given below.

| Position of the inner step | Surviving copies | Total with outer first |
|---|---:|---:|
| y of K | 0 | 1 |
| x of K, x or y of S | 1 | 2 |
| z of S | 2 | 3 |

Every exchange changes length by **at most one**. For instance, if
u → v, the two steps S f g u → S f g v → f v (g v) can be exchanged
for S f g u → f u (g u) → f v (g u) → f v (g v).

Here is why local exchanges suffice even when many copies accumulate.

1. Take a finite path to normal form and mark the step q we want first.
   Follow its surviving occurrences forward through each step. Contracting
   a mark removes it. A step below a mark leaves the mark at the same
   position. A step above marks moves, copies or deletes them by the
   table. At each stage the marks remain pairwise disjoint. None remain
   at the normal endpoint.
2. Work backward along the path. Immediately after the current original
   step p, a block firing all outgoing marks has already been arranged.
   It is empty at the end. Our aim is to put the corresponding block of
   incoming marks immediately before p, followed by whatever remains of p.
3. If p was marked, it already belongs to the incoming block and the
   other marks commute past it. Otherwise group the outgoing marks by
   their incoming originals, including empty groups. Their disjointness
   allows any order. Move one original at a time before p by the local
   exchanges above. If a mark contains p, take it last, so that p can
   disappear or split only after the other exchanges. All other moves
   leave p at its original position. This establishes the backward
   invariant and changes length by at most one **per exchange**.
4. At the beginning only q was marked. We have connected the original
   path to one starting with q, preserving its endpoint throughout.

Given paths P and Q to normal forms, promote the first step of Q in P.
Keep this common first step and repeat on the tails, inducting on the
length of Q. When Q is empty its source is already normal, so P is
empty too. This also shows the endpoints coincide. Along the resulting
finite sequence of paths, lengths cannot jump across an integer.
`promote` and `bridge` implement these operations. Reorderings of disjoint
marks with zero change in length can be batched.

**An infinite path can coexist with an interval extending forever.**
Apply promotion successively to any finite prefix of that path. It can
be completed to the same normal form. Hence, if a normal form exists
and an infinite path exists, every length from the minimum onward
occurs. Conversely, arbitrarily long paths imply an infinite path since
each finite tree has finitely many next steps. With no normal form the
set is empty. Thus the possible sets are empty, a finite integer
interval, or an integer ray.

For example, set I = S K K, W = S I I, Ω = W W. A five-step loop is

```text
W W → I W (I W) → K W (K W) (I W) → W (I W) → W (K W (K W)) → W W.
```

In K L Ω with L normal, run any prefix of this loop inside Ω and
then erase the argument. Every positive length works. A budget overrun
on its own supplies neither a loop nor a proof that a normal form exists.

The copy bound is essential to this proof. If a new primitive could
replace R u by a triple of u in one step, a one-step argument with
normal output would give lengths 2 and 4 only (with an inert triple
constructor). Such a rule is not an SK contraction.

## A numeral for which the interval can be read off the source

The [addition-chain experiment](addition_chains.md) counts compositions
of stored powers. For example 1, 2, 3, 6, 12, 15 costs five products.
Four products cannot reach 15. Before the fourth product the largest
exponent is at most 8 and any other distinct one at most 4, while
doubling cannot give 15. Here we ask instead how much work is copied
within **one SK expression**.

```text
I = S K K                 B = S (K S) K
N = S B                   T = S (K (S I)) K
L = S (K T) N             D = S S K
J(u,v) = S u (K v)
```

N is the Church successor. T a b reduces to b a. The notation J
expands at writing time. L is a closed normal form with 14 leaves.
For any expression built from L, J and D, give L value 1, add the
values at J and double at D. Every such term U of value n satisfies

```text
U a b →* b (N^n a).
```

Here N^n means n nested applications. For L the rule follows from
T. For J(u,v), reduce S u (K v) a b to u a v b, letting u pass the
accumulator to v. D u becomes J(u,u) in one S step. Thus U (K I) I f x
reduces to n copies of f applied to x. The cost of reading a numeral
is separate from the cost of reducing the closed U to normal form.

In the closed grammar only D applications can fire. Each written D
must fire at least once and at most 2^d times, where d counts its D
ancestors. The two extremes are simultaneous, by working inside first
or outside first respectively. In the latter case every ancestor has
already made both copies before the selected occurrence is touched.
Summing the two bounds gives both endpoints, and the interval theorem
gives all lengths between them.

## How much source fits a step budget?

Charge one leaf per S or K in the initial tree. Under a budget b we
require **some** path of at most b steps to the closed normal form.
Within this grammar the minimum size for n ≥ 1 is

```text
r = min(b, floor(log₂ n))
c = floor(n / 2^r) + popcount(n mod 2^r)
size = 16c + 3r − 2
```

A program with c copies of L and r doubles has c−1 joins, hence this
size since each join adds two leaves. The minimum step count is r.
Each L contributes a power of two no larger than 2^r. To minimize
their number, merge equal powers below the cap until the smaller
powers are distinct. This forces exactly the displayed c. To attain
it, join the high quotient's copies of L, then double r times and join
one L for each set bit encountered from high to low in the remainder.
Raising the cap up to the highest bit saves at least one copy each time,
worth 16 leaves for three spent. Beyond that bit no copy is saved.

For 15 the optimal sizes for budgets 0, 1, 2, 3 are 238, 129, 84, 71
respectively. This optimization is confined to the stated grammar.
With enough budget this construction for any n from 8 to 15 has three
nested doubles, so it can take exactly 3 through 7 steps. Its fully
expanded normal form has 16n−2 leaves. A contraction can copy a large
tree, so counting contractions does not measure allocation or elapsed time.

## Reproduction

Run `python3 -B research/step_intervals.py`. The two reference strategies
were compared on all 20,134 closed trees through seven leaves. With a
128-step cap, 20,132 gave two normalizing paths and two remained
unclassified by this comparison. For the 5,499 pairs with different
positions, the program bridges in both directions. Each intermediate
path is replayed against the independent one-step enumerator. The loop
example also tests lengths 1 through 26 and a surrounding duplication.

For a separate exhaustive check, run this snippet in `research/`. It
includes every ordered pair of distinct complete paths through six
leaves, including different paths of the same length. The recursion here
has no cutoff and is intended only for this finite range.

```python
from itertools import permutations, product
from step_intervals import S, K, fire, positions, routes


def trees(n):
    if n == 1:
        yield from (S, K)
    for a in range(1, n):
        yield from product(trees(a), trees(n-a))


def paths(t):
    ps = list(positions(t))
    if not ps:
        yield ()
    for p in ps:
        for tail in paths(fire(t, p)):
            yield (p,) + tail


terms = count = tests = 0
for n in range(1, 7):
    for t in trees(n):
        terms += 1
        choices = list(paths(t))
        count += len(choices)
        lengths = set(map(len, choices))
        assert len(lengths) == max(lengths) - min(lengths) + 1
        for a, b in permutations(choices, 2):
            assert set(routes(t, a, b)) <= lengths
            tests += 1
assert (terms, count, tests) == (3238, 3800, 1544)
```

A separate size dynamic program checks n = 1 through 128 and budgets
0 through 7. Dual reduction checks both raw and expanded numerals at
the Church observer. The atlas uses 63 paths for six examples.
Run `python3 -B research/atlas.py --write` and `node research/check_symbols.js`
to regenerate and replay the paths in JavaScript. The interval argument
and size proof are by hand. The executable checks are finite.
