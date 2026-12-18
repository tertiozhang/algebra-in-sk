# A branch number you can find without reading a label

[Three SK readers](step_forks.py) · [The earlier numbered construction](step_numerals.md)

Take the same idea of a common square and cube, but now give the
reader only opaque state names. It can compare names for equality,
enumerate all states without repetition, look up A and B, and ask
for the unknown F at a selected state. A distinguished entry T is
given. No branch number, size or order of branches is supplied.

Here are three different requirements.

* The structure distinguishes every branch up to relabeling.
* A terminating computation can actually find its number.
* The computation can locate the entry T without being told its name.

On the countably infinite system below, different lengths give the
first property, a fork adds the second, and even then the third
cannot be guaranteed.

## Keep the solutions, change the tails

Take $F_0$ as a blueprint with $Z\to Z,\ T\to Z$. Each branch j has
$Y_j\to Z$, $V_j\to Y_j$ and $X_j\to V_j$. Extend the incoming chain
through $V_j$ to a point $R_j$ at distance $j+4$ from $Y_j$.
Attach two separate incoming paths of lengths 3 and 4 at $R_j$.

```text
• → • → • ────┐
              Rⱼ → ··· → Wⱼ → Vⱼ → Yⱼ → Z
• → • → • → • ┘                 ↑
                                Xⱼ
```

Here $W_j$ is the point two steps from $Y_j$ on the long chain.
Set $A=F_0^2,B=F_0^3$. As before, the other solutions send T to
one $Y_j$ and optionally send $X_j$ to T. Index them by $2j+1$ and
$2j+2$ respectively. Use the same definition on any finite initial
segment of branches.

**Why there are no extra solutions.** On the image of A the forced
map $h(Ax)=Bx$ retains the long chain and the first one and two points
above the fork on the two arms. Each arm loses exactly its outermost
two points. For the end leaf in h on each arm, its parent has only
one outside slot and that slot must point to the leaf. The outermost
point must point to that slot. All four lost arrows are therefore
forced. Only T and the individual $X_j$ remain outside. T is the
only outsider with A value Z and cannot point to itself. It must go
to Z or a Y. For $X_j$ only $V_j$ and, when selected, T are possible.
This also proves completeness on the infinite union of the branches.

The nonsymmetric arm lengths keep the two sides distinct. More
precisely, h has one fixed point Z. Its nontrivial incoming branches
have forks at distinct distances. Outside slots over any one h vertex
have multiplicity at most one. Thus a permutation preserving both A
and B fixes every state. The same rigidity holds with only the
length-four arm, since then the finite chains all have distinct lengths.

## A finite positive certificate

At $r\ne Z$ a fork in h has a witness

$$
B(u)=B(v)=r,\qquad A(u)\ne A(v).
$$

The two A values are distinct h predecessors. Conversely every h
predecessor has a preimage under A. The only such points apart from
Z are the $R_j$. Ask $F(T)$ first. A reply $Z=A(T)$ gives zero.
Otherwise call the reply y. For each witnessed fork try

```text
p, q, i = A r, B r, 0
while A p differs from Z:
    if A p equals y:
        find x different from p with A x = y
        return 2i + 1 + [F x equals T]
    p, q, i = q, A p, i + 1
```

The simultaneous update maintains $p=h^{i+2}r$ and $q=h^{i+3}r$.
Each walk ends because it proceeds toward the fixed point. The right
fork succeeds at $i=j$ with $p=W_j$. The two A-preimages of y are
$W_j$ and $X_j$, so x is forced. The witnesses and x all have finite
positions in any enumeration. Only two point values of F are needed.
The number of A/B lookups has no uniform finite bound over presentations.
The equations are a promise. These readers do not decide whether
arbitrary infinite data satisfy the promise.

**Two obstructions.** Delete the short arm. Suppose a machine
identifies the ordinary choice on branch j using finitely many
point queries, with T given. Choose an untouched longer branch k.
Present the first part of branch k under the old names for branch j,
and put the displaced shorter chain and extra points on the unused
names. Transfer the choice from j to k. The shorter branch is an
initial segment of the longer one, measured out from Z, including
the extra X. Every observed forward arrow, A and B value and name
comparison stays the same. The required index changed. This rules
out a uniform terminating reader even though the full graph is rigid.

Restore the forks but withhold T. Run a proposed test for zero on
the base move until it stops. Choose two untouched branches i and j.
Move the hidden choice to the ordinary case on j and swap the names
of T and $Y_i$. At the old name of T the new move still goes to Z.
No other queried point used T or that fresh branch in its answer.
All three forward tables agree on the finite transcript. This proves
the second obstruction. Both arguments assume an arbitrary naming
and a read-only forward interface. An inverse index or access to the
source text would change the problem.

## Three closed SK implementations

The baseline `LAZY` enumerates pairs by increasing position of
the later point. This visits every finite pair even in an infinite
stream. `READ` asks the successor table to pass each resolved name
to the next continuation, instead of repeatedly reducing a chain
of earlier successors. `LIVE` generates a stream of triples
$(x,A(x),B(x))$ inside SK. A predicate m represents the prefix already
seen. Its update for a row with second and third values d and l is

```text
m′ r u = (l = r and d ≠ u) or m r u
```

Entries with $l=Z$ can be skipped. The test `m l d` starts a fork
walk only on a matching pair. The point search can read the same
stream again. All three terms are bracket-compiled by hand-written
algorithms. The finite adapters supply equality, three maps, T, an
initial name and a cyclic successor visiting each point once per lap.
No matched pair or solved position is put into those tables.

| Branches | States | Lazy | Pass names | Live stream |
|---:|---:|---:|---:|---:|
| 1 | 15 | 253,922 | 122,522 | 24,808 |
| 2 | 29 | 2,953,408 | 759,076 | 100,737 |
| 3 | 44 | — | 2,650,564 | 264,216 |
| 4 | 60 | — | — | 570,357 |
| 5 | 77 | — | — | 1,093,357 |
| 6 | 95 | — | — | 1,929,996 |

Primitive contractions on the last switched branch in construction
order. Reader sizes are 9,710, 9,782 and 9,371 S/K leaves before
the input adapters. Dashes denote unreported cases. Preliminary
larger baseline runs encountered workspace limits, which give no
negative result. For the 29-state example local medians of nine
interleaved warm runs including adapter assembly and two native
reductions were 39.80, 11.39 and 2.89 ms. Timing depends on the
host and on enumeration order.

Run `python3 -B research/step_forks.py --positions`.
The ordinary suite checks the construction with and without forks
through 11 branches against the conditional count, shuffles names
and enumeration independently, and includes 60 shuffled SK reads
through three branches. The longer check tries all 812 ordered
placements of the two witnesses of the second fork on 29 points,
with shuffled other names and positions. All return 4 within
118,196 contractions. These finite checks complement the arguments
about the countable case. The existence of an enumerable presentation
and equality on its names are explicit assumptions.
