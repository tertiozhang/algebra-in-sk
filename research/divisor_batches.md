# How many questions fit into one divisor query?

[First example](../book/en/primes.md#divisor-batches) · [One-edge model and synthesis](divisor_median.md)

Keep the previous promise. A hidden n-input formula uses only gcd and
lcm, no constants, and its operation survives erasure of edge directions.
Identify the operation on all divisors of a fixed N > 1, without requiring
a unique syntax. This time a call accepts **any** n divisors and returns
one divisor. One call costs one, regardless of its SK execution cost.

## Which questions fit?

By the one-edge result, the same monotone self-dual Boolean function f
acts on every exponent threshold. A question S asks for f when exactly
the slots in S are true. Its complement gives the opposite answer.
On the axis of $p^e$ in N one call tests a descending chain of e sets,
the slots reaching levels 1 through e. Conversely assign to each slot
the number of sets containing it as its exponent. This realizes the chain.
Different prime axes can be chosen independently. Graph labels can be
chosen arbitrarily among compatible labelings by the invariance promise.

Thus a batch fits exactly when its questions, after optional individual
complementation, can be distributed into chains of the available lengths.
This describes direct threshold readings, before making logical deductions.
For example 12 and 35 (sets of slot indices) fit by complementing 35,
since 12 is contained in 124. The overlapping pairs 12 and 23 do not fit
on one axis, however large the exponent. They do fit on two distinct
prime axes.

## Five slots, one prime

| Allowed inputs | Predetermined calls | Adaptive worst case |
|---|---:|---:|
| Divisors of p | 15 | 10 |
| Divisors of p² | 8 | 5 |
| Divisors of p³ or any higher power | 5 | 5 |

There are 15 nonconstant questions up to complementation, five singletons
and ten pairs. Every one is indispensable to a predetermined list by the
tie argument in the [previous proof](divisor_median.md). Along the
majority run even an adaptive strategy must ask all ten pairs up to
complementation. A chain has room for only one set of size 2 and one of
size 3, so five calls are unavoidable even with arbitrarily high powers.
For p² a predetermined list also needs at least eight calls by capacity.

Here is a schedule for the pairs. Put p² in the first pair A, 1 in
the second B and p in the remaining slot. The high threshold asks A
and the low one asks the complement of B. Output p² means A wins,
1 means B wins, p means neither. Two disjoint sets cannot both win.

| A | B | Example inputs for p=2 |
|---|---|---|
| 12 | 35 | 4,4,1,2,1 |
| 23 | 14 | 1,4,4,1,2 |
| 34 | 25 | 2,1,4,4,1 |
| 45 | 13 | 1,2,1,4,4 |
| 51 | 24 | 4,1,2,1,4 |

On p² add three calls for singletons, grouping 1 with 2 and 3 with 4
and asking 5 alone. On p³ append a third, higher threshold to each row,
the first listed member of A. All singletons are then covered for free.

### How to save the three calls on p²

A winning singleton forces its projection, by monotonicity and self-duality.
It must belong to every winning pair and all four pairs containing it
must win. Start the schedule above and branch at the first winning pair
W = {i,j}. This strategy was developed after a search over partitions
of the surviving 81 truth tables. It is not a claim of automatic proof.

* **No winner, or first winner in round three or later.** Finish the
  schedule. Two earlier blank rounds already covered every slot by a
  losing pair, so all singletons lose.
* **Round one.** The three pairs outside W lose. For the other three
  slots u,v,w ask iu against jv, iv against jw and iw against ju.
  This gives all pairs. If i or j could still win as a singleton, ask
  the two singletons together in the last call. Otherwise stop at four.
* **Round two.** Only the slot missed in round one could win alone. If
  it is outside W, finish the schedule. Otherwise call it i. The first
  round tested ju and vw for some u,v,w. Ask iv against jw and iw
  against jv. Use the last call for the nested sets {i} and {i,u}.
  All remaining pairs are disjoint from W and lose.

The branch where both members of W were seen earlier matters. A first
draft assumed every second-round winner contains the omitted slot.
The answer 23 after a blank first round refutes that assumption.

## Arbitrarily many odd slots

Let $n=2k+1\ge3$, $C=\binom{n}{k}$. With r distinct primes, each of
exponent at least n−1, the optimum for **both** strategies is

$$\left\lceil\frac{C}{2r}\right\rceil.$$

The majority run needs all C questions of size k. An axis can contain
at most two up to complementation, one each at ranks k and k+1. This
lower bound holds for all exponents. To attain it, attach the questions
of sizes 1 through k to chains ending at the k-sets by truncating the
symmetric chain partition in the previous proof. Pair disjoint k-sets,
leaving at most one unpaired. The chain below one fits below the
complemented, reversed chain of its partner. Length is at most 2k.
Group the resulting chains r at a time. This covers every question.

**Why the pairing exists.** Join disjoint k-subsets of a (2k+1)-set.
This graph is vertex-transitive by permutations, regular of degree
d=k+1 and connected. Two k-sets differing in one element have a common
neighbor, and single replacements connect all k-sets.

Every nontrivial cut has at least d edges. Choose a smallest shore A
among all minimum cuts, so its size s is at most half the graph.
Any translate of A meeting A must equal A. Otherwise intersection
and union are nonempty proper sets, and their boundary sizes sum to
at most the original two boundary sizes by counting edges. Both would
be minimum cuts, contradicting minimality of s. By transitivity every
vertex of A therefore has the same positive number of outside neighbors.
For s at least d this suffices. For smaller s the boundary is at least
$s(d-s+1)\ge d$.

Deleting a nonempty set S of vertices now leaves at most |S| components,
since each costs at least d boundary edges into S. For even order this
gives [Tutte's perfect matching criterion](https://doi.org/10.1112/jlms/s1-22.2.107)
(the empty deletion leaves a connected even graph). For odd order add
one universal vertex. Deletions including it satisfy the criterion by
the previous bound or connectedness. Otherwise the remaining graph is
connected, and the augmented order is even. Drop the added vertex
after matching. This argument uses classical matching theory and makes
no novelty claim.

For comparison, on squarefree N the fixed cost is exactly
$\lceil(2^{n-1}-1)/r\rceil$ by independent packing of single questions.
With five slots and the same total exponent two, p² cannot ask 12
and 23 together while pq can. Total exponent alone does not describe
which batches are possible.

## Replay and scope

The host search retained one cheapest median tree per truth table.
For p² it considered all 75 unordered pairs of nested or disjoint
nonempty sets of size at most two. Each query splits the current
candidates into at most three nonempty answer classes. Memoize the
surviving set and remaining depth h, reject more than 3^h survivors,
discard unsplitting queries and merge identical partitions. Try the
smallest worst branch first. Depth five succeeded. The lower bound
above excludes four without search.

For a replay, use the Python block in [the previous note](divisor_median.md)
through the line `if cost==old:break` inclusive, then append the following.
The two threshold selectors are combined into one SK expression with
three free result names. The host chooses follow-up questions. No claim
is made that a black-box call costs one SK contraction.

```python
    return M,code

from paradox import app,T,F
from sk_engine import reduce_both
M,code=solve(5)
def query(t,j):
    if isinstance(t,int):return T if j>>t&1 else F
    return app(M,*(query(z,j) for z in t))

ring=[((1<<i)|(1<<((i+1)%5)), (1<<((i+2)%5))|(1<<((i+4)%5))) for i in range(5)]
def test(f,t):
    path=[]
    def ask(a,b):
        global count,peak
        # b is disjoint from a or contains a as a subset
        assert a&b in (0,a)
        lower=b if a&b else b^31
        q=app(query(t,lower),app(query(t,a),"two","one"),"zero")
        result,steps=reduce_both(q,500000)
        peak=max(peak,steps)
        count+=1
        e=["zero","one","two"].index(result)
        path.append(e)
        x,y=e==2,(e>=1 if a&b else e==0)
        assert (x,y)==(bool(f>>a&1),bool(f>>b&1))
        return x,y
    for turn,(a,b) in enumerate(ring,1):
        x,y=ask(a,b)
        if x or y:break
    else:return tuple(path)
    w=a if x else b
    i,j=[1<<u for u in range(5) if w>>u&1]
    if turn==1:
        rest=[1<<u for u in range(5) if not w>>u&1]
        I=J=True
        for u,v in zip(rest,rest[1:]+rest[:1]):
            x,y=ask(i|u,j|v)
            I&=x; J&=y
        if I or J:ask(i,j)
    elif turn==2:
        prev=ring[0][0]|ring[0][1]
        if w&prev==w:
            for a,b in ring[turn:]:ask(a,b)
            return tuple(path)
        if i&prev:i,j=j,i
        assert not i&prev
        earlier=next(z for z in ring[0] if z&j)
        u=earlier^j
        v,w=[1<<k for k in range(5) if not (i|j|u)>>k&1]
        ask(i|v,j|w);ask(i|w,j|v);ask(i,i|u)
    else:
        for a,b in ring[turn:]:ask(a,b)
    return tuple(path)
count=peak=0
paths=[test(f,t) for f,t in code.items()]
assert len(set(paths))==81 and max(map(len,paths))==5
from collections import Counter
print(Counter(map(len,paths)),count,peak)
```

The adaptive strategy above,The fixed strategy above, with adaptive branches, produced 81 distinct
transcripts. 32 ended in four calls and 49 in five. All 373 calls were
checked by both reducers, with peak 218 contractions and budget 500,000.
The general bounds are external proofs.
