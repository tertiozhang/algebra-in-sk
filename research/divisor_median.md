# Learning a divisor operation after the arrows disappear

[Try the median](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-median) · [First example](../book/en/primes.md#divisor-median) · [SK abstraction](clock_bit.py) · [Dual reduction](sk_engine.py)

Take all positive divisors of a fixed integer N > 1. Keep the undirected
edges joining divisors whose quotient in one direction is prime. Erase
names, numbers and arrows. The hidden operation is a formula built only
from inputs, gcd and lcm, without constants. Two formulas agree if they
return the same vertex on every input. We want operations whose answers
are independent of every compatible labeling of this graph.

## A ternary operation survives

For analysis write each divisor as its vector of prime exponents. The
graph is a product of paths. Distance is the sum of absolute coordinate
differences. Marking 1 would orient every edge away from it by distance,
recovering divisibility by reachability. Without that mark one can reflect
each coordinate independently. In fact there are exactly $2^r$ orders
for r distinct prime factors. Minimum-degree vertices are precisely the
corners, each can play 1 by reflection, and that choice fixes the order.

For three vertices take the intersection of the three pairwise shortest
path intervals. An interval contains every vertex lying on *some*
shortest path for that pair. It is the coordinate box between the two
endpoints. The intersection is one vertex, the coordinatewise median.
Thus the graph alone gives

$$M(a,b,c)=\operatorname{lcm}(\gcd(a,b),\gcd(a,c),\gcd(b,c)).$$

It need not be an input. On divisors of 30, M(6,10,15) = 30.

## Why this generates every surviving formula

For each prime and each positive level up to its exponent in N, ask
whether an input reaches that level. Gcd acts by AND, lcm by OR.
The **same** monotone Boolean function f therefore acts at every cut.
Every edge alone realizes the entire truth table using its two endpoints.
Reversing the order exchanges the two labels, so survival requires
$f(\neg x)=\neg f(x)$, called self-duality.

Conversely every monotone self-dual f is a composition of ternary
majorities and projections. Here is a constructive proof. On any two
rows of the truth table, some one input column gives both desired
answers. For answers 1,0 this follows from monotonicity, and 0,1 is
symmetric. Two winning rows must share a 1, since disjoint winners
would force the complement of a winner to win. Complement for two zeros.
One row alone is immediate from the endpoint values. For three or more
rows choose three different rows. Recursively match the table with
one of these rows deleted, once for each deletion. The majority of
the three answers is correct everywhere. This construction is finite
but need not be small. At every exponent cut a graph median gives the
majority. Hence the construction works on the full graph without
choosing any orientation. In particular, binary formulas leave just
the projections. This classification is restricted to the stated
grammar, not all graph-invariant operations.

## What can be learned by trying one edge?

Pick one edge and name its endpoints 0 and 1 arbitrarily. An experiment
assigns each of n input slots one endpoint and observes the output vertex.
The same formula is used throughout. The cost counts experiments on
this edge, with no bound on offline deduction. It does not cover queries
using many different vertices at once.

**Fixed questions.** Exactly $2^{n-1}-1$ experiments are necessary and
sufficient. Complementary inputs tell the same story and the two constant
rows are forced. For necessity fix any nontrivial subset A of slots.
Give its members equal positive weights totaling 1 and do the same
separately for the complement. Declare sets of weight above 1 winners,
those below losers. At ties choose the side containing slot one.
Now reverse only the tie between A and its complement. Both versions
are monotone since strict inclusion strictly increases weight, and both
are self-dual. They disagree only on that pair, which therefore must be
tested. This argument works separately for every pair.

**Adaptive questions, odd arity.** For $n=2k+1\ge3$ the optimal worst
case is $\binom{2k+1}{k}$. On ordinary majority every k-set loses.
Changing one such set to win and its complement to lose preserves
monotonicity (the two sets are incomparable) and self-duality. Thus
even an adaptive strategy must touch every such pair on this run.

For the upper bound fix the last input at 0. Complementation will give
the rest. Learn the remaining monotone table on 2k inputs by the
following chain argument. Partition subsets into ordered chains with
consecutive sizes symmetric about k. For every three successive members
A,B,C of one chain, an earlier chain contains some other intermediate
set between A and C.

To construct this order start with the single empty set in dimension
zero. On adding a new element, process old chains in their existing
order. For each chain $A_0,\ldots,A_s$ first list the shorter chain
$A_0^+,\ldots,A_{s-1}^+$ when nonempty, then the longer chain
$A_0,\ldots,A_s,A_s^+$, where plus inserts the new element.
Symmetry and coverage follow directly. Triples inherited from an old
chain have their witnesses in earlier chains, with the same new bit.
The final mixed triple has witness $A_{s-1}^+$.

Learn chains in this order, propagating known values by monotonicity.
No three consecutive entries can remain unknown. Their earlier witness
would force the lower endpoint to 0 or the upper endpoint to 1.
Unknown entries form an interval, so each chain needs at most two
queries, and singletons at most one. Count one query per chain through
level k and one more for those reaching level k+1. The sum is
$\binom{2k}{k}+\binom{2k}{k+1}=\binom{2k+1}{k}$. This matches the
lower bound. No general even-arity optimality claim is needed.

The ingredients are classical. See [Bowditch on median algebras, §20](https://bhbowditch.com/papers/median-algebras.pdf#page=206)
and [the account of Hansel's chain method](https://csc.lsu.edu/trianta/EditedBook_CHAPTERS/MonotoneBooleanFunctionsBriefByTRIANTA1.pdf#page=3).
The proofs here specialize them to the edge experiment. No priority
claim is made.

## Finite synthesis and replay

Search by whole truth tables, keeping a cheapest **tree** per table.
Composing equivalent subtrees has identical effects on all larger
tables. Repeated operands of a majority return the repeated operand
and cannot improve cost. Iterate to a fixed point including cost
improvements. Costs count median nodes, not SK leaves, shared gates or
contractions. The adaptive search memoizes the surviving set and remaining
depth. A question must permit both answer branches to finish.

| Slots | Tables | Fixed | Adaptive |
|---:|---:|---:|---:|
| 2 | 2 | 1 | 1 |
| 3 | 4 | 3 | 3 |
| 4 | 12 | 7 | 4 |
| 5 | 81 | 15 | 10 |

For five slots the counts by minimum cost 0 through 4 are 5, 10, 30,
35 and 1. One four-node solution for majority is
$M(a,M(b,c,d),M(b,e,M(a,c,d)))$.

The host finds the trees. On one edge, choose K and S K as the two
endpoints. For the hand-written selector expression
`M x y z = x (y y z) (y z y)`, true x selects OR and false x selects
AND. Bracket abstraction converts it into a closed SK term. This
uses the inputs themselves as operators. Two reducers checked all
2,592 five-slot evaluations, including unreduced nested calls. The
maximum was 108 contractions within 500,000. The lifting from one edge
to the graph is a mathematical proof, not an automatic SK proof.

Run the following from research/ with Python. The first two outputs
per arity give the cost histogram and minimum adaptive depth.

```python
from functools import cache
from itertools import combinations
def solve(n):
    mask=(1<<n)-1
    xs=[sum(1<<j for j in range(mask+1) if j>>i&1) for i in range(n)]
    cost=dict.fromkeys(xs,0)
    from clock_bit import abstract
    from paradox import app,T,F
    from sk_engine import reduce_both
    M=abstract("xyz",app("x",app("y","y","z"),app("y","z","y")))
    code={x:i for i,x in enumerate(xs)}
    while True:
        old=cost.copy()
        for a,b,c in combinations(old,3):
            f=(a&b)|(b&c)|(a&c)
            w=1+old[a]+old[b]+old[c]
            if w<cost.get(f,999):
                cost[f]=w
                code[f]=tuple(code[i] for i in (a,b,c))
        if cost==old:break
    cols=[sum(1<<i for i,f in enumerate(cost) if f>>j&1) for j in range(1,1<<(n-1))]
    allf=(1<<len(cost))-1
    @cache
    def can(s,h):
        size=s.bit_count()
        if size<=1:return True
        if size>2**h:return False
        cuts={s&x for x in cols}-{0,s}
        for t in sorted(cuts,key=lambda t:abs(size-2*t.bit_count())):
            if can(t,h-1) and can(s^t,h-1):return True
        return False
    from collections import Counter
    print(n,len(cost),Counter(cost.values()))
    for h in range((len(cost)-1).bit_length(),len(cols)+1):
        if can(allf,h):
            print(h)
            break
    if n!=5:return
    def term(t,j):
        if isinstance(t,int):return T if j>>t&1 else F
        return app(M,*(term(z,j) for z in t))
    peak=0
    for f,t in code.items():
        for j in range(mask+1):
            ans,steps=reduce_both(term(t,j),500000)
            assert ans==(T if f>>j&1 else F)
            peak=max(peak,steps)
    winner=max(cost,key=cost.get)
    assert winner==sum(1<<j for j in range(32) if j.bit_count()>=3)
    print(len(code)*(mask+1),peak,code[max(cost,key=cost.get)])
for n in range(2,6):solve(n)
```
