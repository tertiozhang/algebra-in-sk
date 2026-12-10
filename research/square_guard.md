# How much of a numeral must a solver read?

[Try both questions](https://tertiozhang.github.io/algebra-in-sk/#numbers/factors) · [Textbook](../book/en/natural-numbers.md#which-part-of-a-number-can-we-skip) · [Program](square_guard.py) · [中文推导](../研究日志.md#L3442)

For x² + y² = n, a solver using the input (50,4) returns (80,80) in 7,964 SK steps. A solver given the **same value 12,800** in our unary representation needs at least **63,997 steps even to say yes**. Here is the lower bound, its quantifiers and the change that makes the smaller count possible.

## Interface and cost

One step contracts one S or K redex in a tree without sharing, leftmost outermost. Count until one of two distinct fresh markers heads the result. For example, a result choosing between a hit handler and a miss handler receives `K (K yes)` and `no`. The reader that produces `p (x f a) (y g b)` or `m` also has distinct head markers. Reading the entire pair includes all remaining contractions.

The program and reader form a fixed context. Only the supplied input varies. There is no inspection of the source tree, elapsed time, step budget or external integer. The program must answer correctly on **all** natural inputs. We use

```text
I = S K K      B = S (K S) K      N = S B
U(0) = K I     U(1) = I           U(n+1) = N U(n) for n ≥ 1.
```

The following result depends on this particular syntax. A term that acts like the same Church numeral can have a different cost.

## A lower bound for every non-eventually-constant yes/no question

Suppose arbitrarily large inputs give each of the two answers. On **every** n ≥ 1, any correct program in this interface needs at least 5(n−1)+2 contractions to expose its answer.

**Proof.** Give the context the unfinished term `N^(n−1) □`, with powers denoting repeated wrapping. Every U(m) with m ≥ n is a completion. During head evaluation keep the same hole in every copy made by S. K may erase copies. Before a hole is demanded as the head, every head contraction is independent of its filling. An answer already exposed at this point would be common to all completions, contradicting the hypothesis. The head must eventually demand a surviving copy.

Each marked successor on the ancestry of that copy is an intact `S B u` until it becomes the head with enough arguments. No reduction takes place inside an argument on the way to a fresh head marker. An undersupplied successor cannot expose such a marker. With enough arguments, its first five contractions are forced, even when more arguments follow.

```text
S B u f z
→ B f (u f) z
→ K S f (K f) (u f) z
→ S (K f) (u f) z
→ K f z (u f z)
→ f (u f z)
```

These five steps occur before the wrapped u can itself be demanded. The blocks along that ancestry are disjoint. This accounts for 5(n−1) steps, regardless of duplication or discarded branches. On the actual input the hole contains I, which needs at least two more steps to expose an argument. An inert head elsewhere could never turn into the requested fresh marker by reducing its arguments. This proves the bound.

**Converse.** Suppose the answer is constant b from index r onward. Store the first r answers as a finite list, each answer a selector K or K I. The following abbreviations use the [same bracket compiler](diophantine_squares.md).

```text
Node = [xyab] a x y        Empty = K I
Seed = [l] l K b           Move = [tl] l (K t) b
Answer n = n Move Seed list yes no
```

Seed reads the first stored label or the default b. Move on a nonempty list calls t on the tail. On Empty it returns b, dropping t completely. Thus r+1 exposed successors suffice even when the remaining input is a hole. The finitely many shorter inputs have a finite maximum cost as well. This proves existence of a bounded-cost program precisely for eventually constant predicates. The lower bound makes no decidability claim for arbitrary predicates.

To reproduce the finite check, run the following in Python from the `research/` directory. It tests all 62 lists with their defaults through r = 4, closed inputs 0 through 10, and an open prefix per list.

```python
from itertools import product
from number_division import replay
from number_divisibility import repeat
from natural_numbers import I, K, NEXT, app, numeral
from clock_bit import abstract

tags = (K, (K, I))
node = abstract("xyab", app("a", "x", "y"))
empty = tags[1]
for r in range(5):
    worst = 0
    for bits in product(range(2), repeat=r + 1):
        tail = tags[bits[-1]]
        table = empty
        for bit in reversed(bits[:-1]):
            table = app(node, tags[bit], table)
        move = abstract("tl", app("l", (K, "t"), tail))
        seed = abstract("l", app("l", K, tail))
        def cost(n, bit):
            return replay(app(n, move, seed, table, "yes", "no"), ("yes", "no")[bit])
        bound = cost(repeat(NEXT, r+1, "hole"), bits[-1])
        for n in range(11):
            count = cost(numeral(n), bits[min(n, r)])
            if n >= r+2:
                assert count == bound
        worst = max(worst, bound)
    print(r, worst)
```

## Applying the bound to two squares

Every square gives a yes instance. Every number of the form 4t+3 gives a no instance since each square leaves zero or one modulo four. Both families are unbounded. Even a solver that aims only to find some pair must distinguish hits from misses if it meets our full interface.

The [quartering program](square_quarter.md) costs Θ(n) on n = c·4ᵏ for each fixed positive c. The lower bound now matches that order among **all** programs answering every U(n). If the program is promised that the only targets are powers of four it can answer yes immediately. Such a promise changes the problem.

## A different input can avoid the bound

Use the pair (c,k) of ordinary numerals to denote c·4ᵏ. It may contain further factors of four in c. Every n has at least the encoding (n,0). Two representations are equivalent exactly when their decoded natural numbers agree. The following programs are written by hand. Here j is the original [Direct or Gap solver](diophantine_squares.md), and Twice doubles both coordinates of a hit.

```text
Pair     = [uvh] h u v
Value    = [uv] v (B 4) u
Up       = [z] z Twice Miss
Full     = [jp] p ([uv] v Up (j u))
BaseOnly = [jp] p ([uv] j u)

p = Pair c k
p Value                             reads as c·4ᵏ
BaseOnly j p (K (K yes)) no         answers existence
Full j p Read m                     reads the actual first pair or miss
```

Each multiplication by four preserves existence and doubles both entries of the sorted solution, preserving both orders. Induction proves that the two observations respect the equivalence relation, including c = 0 and redundant factors. The intermediate result of BaseOnly by itself may contain a pair for c. It is safe only with an observation invariant under doubling.

In 26 head steps BaseOnly reaches j with the argument `K c junk`. All occurrences of the exponent in that argument are discarded by K. For a fixed c and solver, the decision count is independent of k, even on no instances. The diagnostic probe replacing k by a divergent term tests non-demand only. It is outside the natural-number domain. Preparing the pair or converting an expanded numeral is excluded. A conversion from U(n) followed by a decision is itself subject to the original lower bound.

## Exact full costs and a second lower bound

Let h be the cost of `j (K c junk) hit miss` to its head marker. On a hit let x,y be the returned numbers and s the sum of the two independent reading costs on fresh action and seed arguments. The decision takes h+28 steps on a hit, h+26 on a miss. For k ≥ 1 the complete costs are

```text
hit    h + 27 + 42k + (s + 26 + x + y)·2ᵏ
miss   h + 33 + 14k.
```

Add six steps at k = 0. To see the constants, Full reaches k applied to a delayed Up and a seed in 33 steps. The numeral emits k actions for 5k−3 steps, or three steps for zero. Each delayed Up takes five steps to forward two handlers, each delayed by one K. The seed takes three steps to reach j. On the way out, a hit pays 1+31 per layer, a miss 1+3. The [two-coordinate readout](square_quarter.md#counting-the-return) contributes (s+26+x+y)·2ᵏ−6 on a hit.

For fixed positive solvable c the hit cost is Θ(2ᵏ) = Θ(√n). This is optimal in order for the specified **explicit output**. Initially the whole input and program have height O(k+1). One K contraction cannot increase tree height. One S contraction can increase it by at most one, since only the duplicated last argument can move one level deeper. The finished output contains a chain of length at least √(n/2) because at least one coordinate is that large. The difference in heights is Ω(√n). A compressed output or a yes/no answer has a different requirement.

## Audit

Run `python3 -B research/square_guard.py` and `node research/check_symbols.js`. Two normal-order reducers check 78 decisions and 78 full outputs with their exact counts, including zero, misses and redundant encodings. An arithmetic oracle supplies the extrema on the base and checks small expanded targets. The script also checks 18 decodings and 34 demands on an open unary tail. The browser independently reduces 42 decisions and 42 full outputs. The 250,000-step guard reports unknown. The general bounds follow from the arguments above, independently of this sample.

Representation-sensitive cost has a long history. For one comparison in lambda calculus see [Goldberg on efficient numeral systems](https://doi.org/10.1017/S0956796800003804). Our bounds use the explicit SK trees, observation and contraction policy defined here. We make no claim of historical priority.
