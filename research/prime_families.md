# One square, seven realizations and a missing prime name

[Try the SK terms](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-families) ·
[Uniqueness criterion and census](prime_uniqueness.md) ·
[Recovery from triples and the cubic information bound](prime_recovery.md)

## A small example where every possible pair query agrees

Assign numbers to a square A—B—C—D—A and a central vertex H joined to
all corners. Exactly the joined pairs must share a prime. Opposite
corners must be coprime. Use as few distinct primes as possible.

Each rim edge requires a separate prime. Give AB, BC, CD and DA the primes
2, 5, 7 and 3 respectively. Then A, B, C, D carry 6, 10, 35, 21. Let H
use one of the following seven squarefree labels.

| Sides whose primes H takes | Possible values of H | Count |
|---|---|---:|
| Two opposite sides | 14, 15 | 2 |
| Any three sides | 30, 42, 70, 105 | 4 |
| All four sides | 210 | 1 |

These are seven different support families after forgetting prime names.
Each prime is pinned to its rim edge, so renaming cannot move it to another
edge. Points keep their identities. A reflection of the square is not a
renaming of primes.

Compare H = 14 and H = 15. Both have two primes. Each shares exactly one
with each corner. Thus any pair including H, raised to any powers i and j,
gives (1+i)(1+j)(1+i+j) positive divisors. The rim is unchanged. Even
unlimited adaptive pair queries give identical transcripts. Yet

```text
divisors(6 × 10 × 14²) = 60     5 divides 60 once
divisors(6 × 10 × 15²) = 48     5 does not divide 48
```

This is precisely the [three-input test](common_primes.md). It asks
whether H took the prime on AB. It works here because the labels are
squarefree. In a graph with arbitrary prime powers, the underlying
question about supports still makes sense but this divisor test may fail.

## Extending a graph by a clique of hubs

Start with any nonempty graph without isolated vertices. Add r labeled
vertices adjacent to each other and to every old vertex. The minimum
prime budget is unchanged. Restriction to the old graph is a lower bound,
and every new vertex can simply take all old primes.

More precisely, fix one old minimum support family. Its possible extensions
are exactly the ordered r-tuples of subsets of its primes satisfying two
conditions.

* Each subset meets the prime set at every old vertex.
* Any two subsets intersect. Repetitions are allowed.

At minimum cost, restricting an extended family back to the original
vertices cannot lose or merge a column. That would yield a cheaper old
representation. Thus the subsets are read back without ambiguity and
choices from different old families cannot be counted twice.

For a triangle-free base graph every edge needs its own prime. The subsets
above are exactly edge covers of its vertices. Here **edge cover** means
choosing edges that touch every vertex. This differs from covering the
graph's edges by cliques. In particular, with one hub the extension is
unique exactly when every edge has an endpoint of degree one. An edge
with both degrees at least two could be omitted, while all edges at
leaves are compulsory.

## When can two realizations have identical pair measurements?

Fix a triangle-free base without isolated vertices, and r ≥ 1 new
labeled hubs. Use minimum squarefree representations. A pair profile
means all divisor counts of powered products of the two labels.
As [explained here](prime_recovery.md#how-often-do-exact-pair-data-leave-a-tie),
it gives both sizes and the number of common primes. For a hub and
an old vertex this last number is the degree of that vertex among
the edges selected by the hub.

**Criterion.** Two distinct realizations with identical pair profiles
exist exactly when the base contains an even cycle or two odd cycles
with exactly one common vertex. Cycles need not be induced.

For necessity, take a hub whose choices differ. Color the edges unique
to its first choice red, the edges unique to its second blue. Each
vertex sees equal red and blue degrees. A nonempty connected component
of these colored edges has even degrees and an even number of edges.
Decompose it into edge-disjoint simple cycles by successively cutting
out cycles. If all are odd there must be at least two, and by connectivity
two must meet. If they meet in more than one vertex, take an arc of
one between consecutive common vertices. The two paths joining its
ends in the other odd cycle have opposite parities. One closes the
arc to an even cycle.

Conversely, walk once around the even cycle, or around both odd cycles
starting at their common point. Color successive edges alternately red
and blue. Both colors touch every visited vertex equally often. Take all
other edges in both choices, then add only the red or only the blue
edges. Both choices cover all vertices with identical degree lists
and sizes. Any further hubs may take every edge. Even the hub-to-hub
intersection sizes then agree.

These two shapes also appear in [the circuit classification for graph
toric ideals, p. 3](https://arxiv.org/pdf/1306.3305#page=3), attributed
there to Villarreal. A walk between disjoint odd cycles and back
would use a connecting path twice. A single hub can select each edge
at most once. The argument above proves the criterion directly for this
observation problem.

The host enumerates all bases and every single-hub edge cover separately.

| Vertices | Eligible labeled bases | Some pair profile has a tie |
|---:|---:|---:|
| 2 | 1 | 0 |
| 3 | 3 | 0 |
| 4 | 22 | 3 |
| 5 | 237 | 70 |
| 6 | 3,961 | 1,960 |

Two pentagons sharing a vertex have 165 choices and 164 profiles.
Two disjoint pentagons joined by one edge have 290 choices and 290
profiles. The bridge cannot participate in any closed trail without
repeating an edge.

## How many extra yes/no triple questions?

**Given just the graph**, let q count base edges whose endpoints both
have degree at least two in the base. Exactly rq questions are needed
in the deterministic worst case. Edges incident to leaves are forced.
For each other edge and each hub, ask whether both endpoints and the
hub share a prime. For the lower bound, let every hub take every edge.
Omitting just one optional edge at just one hub changes exactly that
one answer. A triple with two hubs and one endpoint still shares
another incident prime. A triple of hubs also retains a prime. Thus
every such question is necessary on the full choice.

**Given exact pair profiles on a cycle**, the worst cost falls from mr
to **zero for odd m and one for even m**, independently of the number
of hubs. At each corner the two incident selection bits of a hub must
sum to the prescribed degree. A degree of two forces both bits, then
successive sums fix every other bit. If every degree equals one, the
bits alternate. This requires even m. All alternating hubs must choose
the same phase or they would be disjoint. One question at any such
hub suffices. Two worlds with every hub alternating in unison show
that one is sometimes necessary. Compare the [grid construction](prime_recovery.md)
where even complete pair profiles can leave cubically many bits hidden.

### Count precisely how often the last bit is hidden

For even m, let b count edge covers using equally many even and odd
edge positions. The number of full pair profiles compatible with
**two** realizations is

```text
(b + 1)^r − b^r.
```

Indeed, to have a tie at least one hub must alternate. A nonalternating
hub has already been identified by the corner sums. Its intersection
with an alternating hub determines the phase unless it uses equally
many edges of each parity. If every nonalternating hub is balanced,
flipping the common phase changes no intersection. Each hub thus has
b choices or the single marker “alternating”, and at least one marker
must occur. Distinct marked tuples have distinct corner sums. On a
square only the full cover is balanced. With four hubs there are 1,967
realizations, 1,952 profiles and exactly 15 ties.

Here is an optional independent enumeration from the repository root.
It also checks that querying the first edge of the first alternating
hub distinguishes both realizations in every tie.

```sh
PYTHONPATH=research python3 -B - <<'PY'
from prime_families import choices, combinations, product, count
for m,r in [(4,4),(5,3),(6,3),(7,3),(8,2),(9,2),(10,2)]:
    groups = {}
    for hs in product(choices(m), repeat=r):
        if not all(a & b for a,b in combinations(hs,2)):
            continue
        rows = tuple(tuple(((h>>i)&1) + ((h>>((i-1)%m))&1) for i in range(m)) for h in hs)
        inter = tuple((a & b).bit_count() for a,b in combinations(hs,2))
        groups.setdefault((rows,inter), []).append(hs)
    assert sum(map(len,groups.values())) == count(m,r)
    assert max(map(len,groups.values())) == (1 if m % 2 else 2)
    for (rows,_),opts in groups.items():
        if len(opts) == 2:
            j = next(i for i,row in enumerate(rows) if max(row)==1)
            assert (opts[0][j]^opts[1][j]) & 1
    ties = sum(len(g)==2 for g in groups.values())
    if m % 2 == 0:
        even = sum(1 << i for i in range(0,m,2))
        b = sum((h & even).bit_count()==(h & ~even).bit_count() for h in choices(m))
        assert ties == (b+1)**r - b**r
    print(m, r, count(m,r), len(groups), ties)
PY
```

## The ring formula

Let the base be a simple cycle of length m ≥ 4. Its minimum budget is m.
Let L₀ = 2, L₁ = 1, Lₘ₊₂ = Lₘ₊₁ + Lₘ be the Lucas numbers.
The number of minimum families after adjoining r ≥ 0 labeled hubs is

```text
odd m     Lₘ^r
even m    2 (Lₘ − 1)^r − (Lₘ − 2)^r.
```

**One hub.** An edge cover of the cycle is a circular word of choices
with no two consecutive omissions. The two possible states are the
previous edge being taken or omitted. Their allowed transitions form
the matrix M with rows (1,1) and (1,0). Counting walks that return to
the starting state gives trace(M^m). Each edge position is fixed, so
no division by rotations occurs. Since M² = M + I, the traces start at
2 and 1 and obey the Lucas recurrence. This connection is classical.
See Alayont and Henning, [Edge Covers of Caterpillars, Cycles with
Pendants, and Spider Graphs](https://cs.uwaterloo.ca/journals/JIS/VOL26/Alayont/ala4.html).

**Two or more hubs.** Disjoint covers would each have to take exactly
one of the two edges at every corner. Hence they alternate and are
complements. Odd cycles forbid this. Even cycles admit just one such
unordered pair. In that case a tuple must omit the first alternating
cover or omit the second. Inclusion and exclusion gives the formula.

On a square each extra hub must avoid mixing 14 with 15. With two
hubs there are 49 ordered choices minus (14,15) and (15,14), giving
47. With three there are 307. The number of required primes stays four.

## An SK counter without subtraction

Write cₘ = 2 for even m and 0 otherwise, with aₘ = Lₘ − cₘ. During
the first iteration keep (aₘ, aₘ₊₁, cₘ, cₘ₊₁). The seeds at zero are
(0,1,2,0), and aₘ₊₂ = aₘ + aₘ₊₁ + cₘ₊₁. This gives `Spin` below.

During the second iteration x counts unrestricted valid suffixes and
y counts suffixes with one alternating cover forbidden. Both start at
1 for the empty suffix. There are a ordinary choices leaving the suffix
unrestricted. Each of the c alternating choices forbids its opposite.
If an opposite is already forbidden, a+1 choices remain. When m is odd
there is no alternating choice and y is never used in the output.

```text
I := S K K       B := S (K S) K       N := S B
Spin   := [h a b c d] h b (Add a (Add b d)) d c
Tick   := [a c h x y] h (Add (B a x) (B c y)) (B (N a) y)
Grow   := [r a b c d] r (Tick a c) K I I
Ring   := [m r] m Spin (Grow r) 0 I 2 0
Square := [r] Grow r 5 0 2 0
```

`B` multiplies Church numerals and `Add` is the usual iteration sum.
The K continuation reads the first count. All symbols are defined by
hand and expanded by bracket abstraction. The generic `Ring` uses 352
S/K leaves. `Square` uses 228. The proof and choice of states are
external mathematical reasoning.

## Reproduction

Run `python3 -B research/prime_families.py`. Two reducers read the
result on fresh f and x. Direct enumeration of edge subsets and ordered
tuples independently checks 23 inputs of `Ring` and the first six
square cases, including zero hubs. The latter give
1, 7, 47, 307, 1967, 12427. A count obtained without expanding all
solutions can still be expensive to read as a Church numeral. An initial
300,000-step probe of `Ring` on (7,3), (8,3), (9,3), (10,2) and (10,3)
did not return counts within that budget. Those particular runs were unknown.
With five million steps, the native dual traversal finished (7,3)
and (10,2) and exhausted its workspace on the other three. Replaying
the same five inputs with both iterative Python traversals recovered
all five results. This optional large replay is outside the default
suite. Each step count is for one traversal, including readout.

| m | r | Count | Steps |
|---:|---:|---:|---:|
| 7 | 3 | 24,389 | 1,209,656 |
| 8 | 3 | 103,547 | 5,047,797 |
| 9 | 3 | 438,976 | 21,241,385 |
| 10 | 2 | 15,127 | 728,566 |
| 10 | 3 | 1,860,135 | 89,478,904 |

```sh
PYTHONPATH=research python3 -B -u - <<'PY'
from prime_families import RING, app, numeral, count
from sk_engine import _deep_reference
from partitions import number
for m,r in [(7,3),(10,2),(8,3),(9,3),(10,3)]:
    nf,steps = _deep_reference(app(RING,numeral(m),numeral(r),"f","x"), 120_000_000)
    value = number(nf)
    assert value == count(m,r)
    print(m,r,value,steps)
PY
```

For each of the seven labels the host also counts divisors of all ten
three-input products by trial division, checks the SK oracle constructed
from exponents, and applies the SK valuation test. It prepares incidence
rows from the pair and triple answers. The [recovery term](prime_recovery.md)
selects the groups in both row orders. The page uses the same split
between arithmetic input preparation and SK decoding. Displayed prime
names are attached afterwards using the original rim assignment.
