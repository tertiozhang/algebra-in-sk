# When does one proof work on new products?

[Code](transfer_library.py) · [Try three claims](https://tertiozhang.github.io/algebra-in-sk/#numbers/transfer-library) · [English lesson](../book/en/primes.md#transfer-library) · [中文教材](../book/zh/primes.md#transfer-library)

We give a criterion for sharing a divisibility proof across different problems, a sharp bound on the size of a conflicting group, and a held-out test of the cost of keeping reusable proofs. The criterion and bounds concern a specified language of proofs. They do not characterize arbitrary SK terms.

## Four proof constructors

Let $D(t)$ mean that a given prime divides $t$. Each problem is $D(X)\to D(Y)$ on nonempty binary products of variables with fixed parentheses. Give the proof the [same three premises](prime_transport.md) as before. The input `q` does case analysis on the two factors of a product divisible by the prime. Inputs `l` and `r` lift divisibility from the left or right factor to the whole product. With those inputs implicit, write $f$ and $g$ for functions carrying evidence.

| Prefix code | Rule for proving $X\to Y$ | Action on evidence $d$ |
|---|---|---|
| `I` | Require identical expressions | $d$ |
| `L f` | $Y=U*V$, prove $X\to U$ by $f$ | $l(f(d))$ |
| `R f` | $Y=U*V$, prove $X\to V$ by $f$ | $r(f(d))$ |
| `Q f g` | $X=A*B$, prove $A\to Y$ and $B\to Y$ | $q\,f\,g\,d$ |

The arrows in the table abbreviate implications about $D$. The code records a route, with a deterministic compilation to a closed SK expression. A repeated code must use exactly the same choices at every occurrence, even if the object variables or types differ. The Python builder supplies type annotations, and [the small checker](sk_evidence.py) checks the specialized proof. Application, S, K, and the existing quantifier rules suffice. The erased expression does not depend on the type annotations. A route with $i,l,r,q$ occurrences of the four symbols expands to $6i+36l+34r+31q$ leaves under this builder. These constants follow by counting `constant(identity(...))`, `compose_under` with either premise, and the two applications of `under` to the split premise. They are checked on replay. They are not universal lower bounds.

**A route describes its own lemma.** To recover its most general statement, follow every path to an `I`, recording target moves `L` and `R` and ignoring `Q`. Build the smallest target tree supporting all these paths. Give its leaves distinct names. Now read the route again. At an `I` copy the current target subtree into the source, at a `Q` join the two reconstructed sources, and at `L` or `R` descend the target. For example `QLIRLI` gives

$$
D(a*b)\ \longrightarrow\ D(a*(b*c)).
$$

Every instance obtained by substituting arbitrary product trees for the names works, including substituting the same expression for different names. Conversely any successful use must contain the required target paths. Its subtrees at the leaves of the minimal target give just such a substitution. The `I` tests force the source to be the reconstructed instance. Thus a library entry need not store a separate statement. It can be recovered before application. The goal itself is known to both encoder and checker.

## Exact criterion for a shared route

Place the sources side by side and descend together. If every current tree is a product, split the column into a column of left children and a column of right children. Otherwise stop **the whole column**. Collect the resulting tuples of subtrees in a set $F(X)$. Use the same operation independently on the targets to form $F(Y)$.

**Theorem.** A nonempty finite batch admits one route if and only if $F(X)\subseteq F(Y)$.

* Necessity follows by induction on the route. Identity gives equal sets. A lift takes a subset of the available target columns. A split proves inclusion for both parts of the source, and the two sets have union $F(X)$.
* For sufficiency split the source using `Q` until each column stops. For each stopped tuple, choose an equal target tuple, take its path of lifts, then use `I`. The same target position can serve more than one branch. Equality here is syntactic in each row. No equality test between variable names belonging to different rows is needed.

For one row this reduces to the usual variable inclusion criterion. For multiple rows, replacing a stopped tuple by just the variables appearing somewhere below it loses information. The search uses the theorem to reject entire states. At remaining states it compares identity, either possible target descent, and source splitting with both subgoals required. Each transition decreases tree size. Memoization and additive costs give an exact dynamic program for a shortest route in the grammar. The choice of the library itself is a separate optimization.

### How many claims can be needed to expose a conflict?

If every target has at most $N$ leaves, the sharp worst-case bound is $\max(2,N)$, with **no bound on source size**.

Take a failed source column at path $u$. Choose a row A whose source there is a leaf $a$. In A the only possible target paths for the column lead to occurrences of $a$. Each such path is blocked by at least one row, either because it does not exist or because the subtree is wrong. Keep A and one blocker per path. The source frontier still contains $u$ because A stops there. This gives at most $N+1$ rows.

For $N\ge2$ the extra row can always be saved. The only case left is an inclusion-minimal conflict with $N+1$ rows. Then A has exactly $N$ target leaves, all $a$, and each of the other rows blocks just its own distinct path. Indeed removing any one blocker must restore a path while A remains. In each blocker, the other $N-1$ target paths exist and match its source subtree at $u$. The remaining path exists as a node too, since at each proper prefix a sibling leads to another required leaf. These $N$ disjoint subtrees exhaust the leaf budget. They must all be leaves. Thus every blocker still stops at $u$, and their targets have exactly A's shape. Even without A each possible path is blocked. This contradicts minimality.

For sharpness take a common target shape with $N\ge2$ leaves and source $a$ in every row. Put $b$ at the $i$-th target leaf in row $i$ and $a$ everywhere else. Any proper subfamily can choose an omitted position. All $N$ rows together cannot. With $N=1$ use $a\to a$ and $(a*a)\to a$. The first requires identity and the second a split.

The proof is external. `exercise` compares the criterion and two minimum-cost solvers with literal intersections of route sets for 7,806 batches of one to three distinct rows drawn from the 36 implications on two letters and at most two leaves per side. It also removes every possible row of the sharp examples for $N=2,\ldots,12$ and checks that the remaining typed proofs erase to one SK tree. These finite checks include false implications.

## Changing the proof search before choosing any library

The [earlier generator](prime_transport.md) normally splits a composite source before trying a target lift. On its original 44 directions the direct version takes 46,281 SK leaves and 41,905 open contractions. With local choices including power lemmas it takes 32,861 and 31,704. The new direct solver, with no dictionary and no power rule, takes **22,943 and 20,600**. It can lift a whole subtree and it can choose among multiple target occurrences. These are different proof systems built over the same three premises and checked against the same types. The numbers do not isolate a single change.

Here is one change we can isolate. For a balanced product $X$ of $n=2^k$ distinct names, prove $X\to X*b$ with $b$ fresh. The route `LI` always compiles to 42 leaves and takes 40 open contractions, regardless of $n$. The earlier split-first algorithm cannot use a power block. It pays for $n-1$ splits, $n$ identities and $n$ lifts into the outer left child. At each of the other $k$ levels half the paths go left and half right. Its exact size is

$$
31(n-1)+6n+36n+35nk=73n-31+35nk.
$$

At 128 factors that gives 40,673 leaves. The constant-size route treats $X$ as one object. Checking the type and finding the matching subtree can still depend on its size. The two proofs need not act alike on arbitrary untyped arguments.

```python
from prime_transport import certify
from transfer_library import leaves, mul, replay, solve
from natural_numbers import app
from sk_engine import reduce_both

def tree(i,n):
    if n==1:
        return "ft"+chr(97+i//26)+chr(97+i%26)
    return mul(tree(i,n//2),tree(i+n//2,n//2))

for k in range(8):
    n = 2**k
    x = tree(0,n)
    y = mul(x,"fz")
    old = certify(x,y,reuse="short")
    route = solve([(x,y)])
    new = replay(route,x,y)
    assert leaves(old)==73*n-31+35*k*n
    assert route=="LI" and leaves(new)==42
    print(n,leaves(old),leaves(new),
          [reduce_both(app(t,"q","l","r","d"))[1] for t in (old,new)])
```

## Cost of a library on unseen shapes

The design choices below are fixed for this experiment. The question is whether compact **proof descriptions** transfer when products grow. Input problems, the decoder, proof builder and checking kernel are common infrastructure. We count the library, all route choices, reference indices and fallback flags. This is not the size of an entire distribution including the Python tools, goal statements or type annotations. Expanded SK size and open reduction steps are separate measurements.

### Encoding and selection

1. **Direct.** Give `I,L,R,Q` the two-bit codes `00,01,10,11`. Arity determines boundaries. Choose a shortest route for each problem, breaking ties by expanded leaves and then lexicographic order. This is a stronger baseline than walking to the first available target occurrence.
2. **Keep the route.** Store eight entries in direct code. Prefix each task by 0 for direct coding or 1 for dictionary coding. In dictionary mode keep `00,01,10`, change `Q` to `110`, and let `111iii` name entry `iii`. A reference can replace a whole subtree. Choose the cheapest segmentation of the direct winner and use the direct fallback on a tie.
3. **Replan.** Use exactly the same dictionary and bit format, but compare all legal moves and applicable references at each subproblem. The recurrence adds bit costs, taking a minimum after including every applicable reference. This optimizes transmitted length for the fixed dictionary. A longer original route can win.

Training uses every valid implication with at most three leaves on either side, up to consistent variable renaming. Factors are named in first-appearance order, reading source then target. Reversed goals stay in the same size class. Each test problem has four leaves on its larger side. We cap the alphabet at three on both sides of the split. We also test the earlier [44 prime-partner directions](prime_transport.md) as a separate distribution. They do not enter selection. Two of these 44 directions occur among the four-leaf tests after renaming. We do not add the batches as if disjoint. A different alphabet size can still share a product shape. The held-out distinction is the larger tree size, not a claim of independent random sampling.

Python enumerates 332 distinct legal training routes, including alternatives to the direct winners. Add one entry at a time by minimizing total replanned training bits including the entry's literal cost. The index width stays three throughout. Break ties by shorter entry, then lexicographic order. This takes 2,628 candidate-library scores on 302 training goals. Repeated subproblems share a cache within each score. This greedy procedure does not certify an optimal dictionary. On training goals the packed optimum is also checked by enumerating valid routes and optimally segmenting each.

```text
000 QRILI     001 QIQII     010 QQIII     011 QLIRLI
100 QLRIRI    101 QRILLI    110 QRRILI    111 QLIRQII
```

The eight entries cost 92 bits together. Each stored lemma is type-checked at its recovered schema. After encoding, the test decodes the complete bitstream including the dictionary, checks the chosen routes, constructs and checks the proof at each goal, then reduces the erased term on free `q,l,r,d`. The host handles parsing, optimization and annotation. These measurements exclude their runtime. No proof or reference can replace a failed type check.

### Results

The dictionary is charged afresh in **each row** of this table. The last two columns compare direct with replanned. Keeping the same route leaves its execution unchanged.

| Batch | Goals | Direct bits | Keep route | Replan | Expanded SK leaves | Open contractions |
|---|---:|---:|---:|---:|---:|---:|
| Training | 302 | 3,962 | 3,808 | 3,692 | 46,060 → 47,019 | 41,455 → 42,305 |
| Four leaves, one name | 65 | 660 | 745 | 707 | 6,600 → 7,045 | 5,938 → 6,334 |
| Four leaves, two names | 4,130 | 79,774 | 77,220 | 74,046 | 949,870 → 978,462 | 857,347 → 882,907 |
| Four leaves, three names | 14,940 | 352,348 | 344,652 | 341,162 | 4,412,200 → 4,437,230 | 3,980,802 → 4,003,250 |
| Prime partners | 44 | 1,990 | 2,054 | 2,036 | 22,943 → 23,021 | 20,600 → 20,672 |

In the two-name batch 994 routes change, including 530 that become strictly longer before encoding. The three-name batch changes 1,092 routes, 452 of them strictly longer. On the older 44 directions only six of the 946 pairs can share one entire route. Replanning saves 46 bits on those 44 directions **if** the library is already available, but loses 46 if it must ship with them. The archive and reduction results do not support a universal benefit from reuse.

### A frequency baseline and the value of one entry

As a control, rank distinct shortest-route winners by their whole-route frequency in training. Exclude lengths up to three because a six-bit reference cannot beat their direct length. Break ties by length and then alphabetically. Use the same replanning encoder. Its eight choices produce 78,168 bits on the two-name batch and **355,424** on the three-name batch. On the latter this loses to no dictionary at all.

For a marginal comparison, remove just one entry and replan. Keep indices three bits wide and charge for the seven remaining definitions. Their number is fixed for this comparison. Report the new cost minus the eight-entry cost, so positive means the entry helped. The swap `QRILI` contributes 86 bits on training, 900 on two names, 4,074 on three names and **−10** on prime partners. In the latter batch `QLRIRI` helps by 27. These marginal values depend on the other entries and need not add up to the total.

From `research/` the following reproduces the control and every one-entry removal.

```python
from collections import Counter
from transfer_library import LIBRARY, goals, header, packed, samples, solve, training

def total(rows,raw,book):
    choose = packed(book)
    size = len(header(book)) + sum(1+min(2*len(c),len(choose(*row)[1]))
                                  for row,c in zip(rows,raw))
    choose.cache_clear()
    return size

def direct(rows):
    return [solve([r]) for r in rows]

freq = Counter(direct(training()))
common = tuple(sorted((c for c in freq if len(c)>3),
                      key=lambda c:(-freq[c],len(c),c))[:8])
print(common)
historic = [r for _,(a,b) in samples() for r in ((a,b),(b,a))]
for rows in (training(),list(goals(4,1)),list(goals(4,2)),list(goals(4,3)),historic):
    raw = direct(rows)
    full = total(rows,raw,LIBRARY)
    losses = [total(rows,raw,LIBRARY[:i]+LIBRARY[i+1:])-full
              for i in range(8)]
    print(len(rows),total(rows,raw,common),full,losses)
```

## A family where committing early loses arbitrarily many bits

Consider $a*a\to a*(a*(a*b))$. The unique shortest direct route is `LQII`. Going left first leaves the two trivial branches. Going right first still leaves at least a split and another lift. Splitting first needs a target move on both sides. The dictionary can instead use `QLIRLI`. Its left branch chooses the first a, its right branch the second.

| Route | Standalone bits | Bits in the collection including mode | Leaves | Open steps |
|---|---:|---:|---:|---:|
| `LQII` | 8 | 9 | 79 | 71 |
| `QLIRLI` | 12 | 7 | 149 | 133 |

Join $n$ copies using any common binary parenthesization of the sources and targets. Use fresh variables per copy. At a join neither target child contains all source names. Hence the route must start with `Q`. The two branches of a shortest route then start with `L` and `R` respectively. To see why, all terminal identities in the left branch must enter the left target child, since the other half has disjoint names. None can use the whole target. If the route split again before turning left, pull one common left move above those splits. This replaces at least two moves by one. The same proof applies on the right.

Induction now forces a unique shortest route with $4n+3(n-1)=7n-3$ symbols. No dictionary entry occurs in it. Each entry begins with `Q`, but a `Q` subtree of the shortest route either has length 3 or at least 11. All entries have length 5 through 7. So committing to that route and then compressing cannot beat its direct cost of $14n-6$ bits.

Keep the same joins but choose `QLIRLI` in each copy. A packed join costs seven bits for `Q,L,R` together and each base case six. Including the entire library and one mode bit for the combined goal yields

$$
92+1+6n+7(n-1)=13n+86.
$$

This explicit construction wins for $n\ge93$ even on a **single** goal. The gap is unbounded in bits. No claim of optimality for the longer route, or of an unbounded ratio, is needed. For $n=128$ it costs 1,750 rather than 1,786 bits, but expands to 31,899 rather than 22,939 leaves and takes 28,962 rather than 20,770 open steps. Here is a finite replay from `research/`.

```python
from transfer_library import (LIBRARY, app, fixed, header, leaves, literal,
                              message, mul, read, reduce_both, replay)

def family(lo,hi):
    if hi-lo==1:
        tag = chr(97+lo//26)+chr(97+lo%26)
        a,b = "fa"+tag,"fb"+tag
        return mul(a,a),mul(a,mul(a,mul(a,b))),"LQII","QLIRLI"
    mid = (lo+hi)//2
    x,y,f,g = family(lo,mid)
    u,v,r,t = family(mid,hi)
    return mul(x,u),mul(y,v),"QL"+f+"R"+r,"QL"+g+"R"+t

for n in (1,2,4,16,92,93,128):
    x,y,short,longer = family(0,n)
    for c in (short,longer):
        blob = header(LIBRARY)+message(c,fixed(c,LIBRARY))[1]
        assert read(blob)==(LIBRARY,[c])
        program = replay(c,x,y)
        _,steps = reduce_both(app(program,"q","l","r","d"))
        print(n,len(literal(short)),len(blob),leaves(program),steps)
```

## Counting the work before execution

In one local run the greedy selection plus its training baselines took 4.683 seconds. On the 4,130 two-name goals, direct search took 0.258 seconds. Search with replanning, encoding and decoding took 0.301 seconds. Building and checking the typed proofs took 1.129 and 1.124 seconds respectively. The open reductions took 0.081 and 0.080 seconds. These are single observations with another test suite running. The last difference is too small to interpret. Counted contractions increase. Goal enumeration and the fixed code of the tool are excluded. Caches are shared within each run, and the two paths run in the order shown. Reproduce from `research/` with the following timing split.

```python
from time import perf_counter
from transfer_library import (LIBRARY, app, goals, header, message, packed,
                              read, reduce_both, replay, solve, train, training)
from sk_evidence import infer

def stamp():
    return perf_counter()

def baseline(rows):
    return [solve([r]) for r in rows]

rows = training()
start = stamp()
book = train(rows,baseline(rows))
assert book==LIBRARY
print("select",round(stamp()-start,3))
rows = list(goals(4,2))
for mode in ("direct","replan"):
    infer.cache_clear()
    start = stamp()
    codes = baseline(rows)
    if mode=="replan":
        best = packed(book)
        blob = header(book)+"".join(message(c,best(*r))[1] for r,c in zip(rows,codes))
        _,codes = read(blob)
        best.cache_clear()
    generation = stamp()-start
    build = run = steps = 0
    for i,(r,c) in enumerate(zip(rows,codes)):
        start = stamp()
        term = replay(c,*r)
        build += stamp()-start
        start = stamp()
        steps += reduce_both(app(term,"q","l","r","d"))[1]
        run += stamp()-start
        if i%128==127:
            infer.cache_clear()
    print(mode,round(generation,3),round(build,3),round(run,3),steps)
```

## Scope and reproduction

```sh
python3 -B research/transfer_library.py --full
SK_ENGINE=python python3 -B research/transfer_library.py
```

The full run regenerates the selected dictionary and checks all the held-out batches. The default run keeps the eight entries fixed and tests the first 20 rows in each four-leaf batch, all training goals and all 44 older directions. Neither budget exhaustion nor invalid evidence counts as a negative mathematical result. The theoretical proofs above are external. The generated certificates establish particular implications conditional on the three premises. The symbolic execution costs are neither type-checking times nor search times.

For background on selecting lemmas from existing proofs see [Kaliszyk and Urban](https://arxiv.org/abs/1402.3578). For learning reusable programs across tasks see [Ellis et al.](https://arxiv.org/abs/2006.08381). The grammar, conflict bound, encoding and experiments here have their own assumptions. We make no priority claim.
