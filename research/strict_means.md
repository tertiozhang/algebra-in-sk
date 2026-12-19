# When a loop still permits a counterexample

[Run four systems](https://tertiozhang.github.io/algebra-in-sk/#numbers/strict-means) · [Code and tests](strict_means.py) · [Previous single-copy rule](proof_words.md) · [First double exponential](hidden_proof.md)

Previously one extra factor had to cover the sum of some other prime counts plus one. A dependency cycle made that impossible. Now add **k copies** and take away at most k factors, counting repetitions. A counterexample requires beating an average. Even a loop through every variable can allow it.

Three conclusions are useful together.

- A closed set of dependencies decides universal divisibility.
- Among systems admitting a counterexample, the largest possible value of the smallest maximum input is $2^{1+k+\cdots+k^{n-1}}$. We characterize equality below.
- In every extremal system, rounding at most one original inequality suffices to prove the entire least vector. Away from the extreme, even rounding every original inequality separately can fail.

## From monomials to strict averages

Take $n,k\ge1$ and a target $G=\prod x_i^{g_i}$, with each $g_i\ge1$. Each premise has a head v and a list of k slots. Add k copies of $x_v$ to G and remove the factors listed in the slots. Slot 0 removes nothing. Allow repetitions and self-dependence, requiring the final exponents to be nonnegative. This specifies a monomial directly, including at zero. For example, starting from $G=x^2y^2z^2$, head x with slots $(0,z)$ gives $x^4y^2z$.

Ask whether every positive common divisor of the premises divides G. A zero input cannot refute this, since it makes G zero. Otherwise some prime must occur more often in the divisor than in G. Write $w_i$ for its count in $x_i$, with $w_0=0$. For each row $r=(v;p_1,\ldots,p_k)$ we need

$$
k w_v\ \ge\ 1+\sum_j w_{p_j}.
$$

Conversely, for any nonnegative integral solution take $x_i=2^{w_i}$ and $d=2G(x)$. These realize a counterexample. Every original input was at least $2^{w_i}$. Thus a least count vector simultaneously minimizes all inputs. All exponent arithmetic and the prime translation here are external mathematical arguments.

## A trap is the exact obstruction

Call a nonempty set T of variables a trap if **each** variable in T has **some** rule whose **every** slot belongs to T. Slot 0 is always outside. At a smallest count in T the selected rule asks that count to beat an average no smaller than itself. This proves universal divisibility.

To find the greatest trap, start with every vertex. Keep a vertex if some row at it has all its slots still present. The sets decrease and stabilize within n rounds. Every trap survives every round. Equivalently, remove one vertex at a time if each row at it has an already removed slot, counting 0 as removed at the outset. A head with no rules can be removed immediately. If every vertex is removed the order is a certificate.

The alternating “every row, some slot” operation is the reachability attractor on a graph with a node for each variable and a node for each rule. See the [attractor definition in `3 of *Symbolic Algorithms for Qualitative Analysis of Markov Decision Processes with Büchi Objectives*](https://arxiv.org/pdf/1104.3348#page=5). We give the arithmetic argument independently and make no priority claim.

## An explicit ceiling and a least solution

Number the variables in any successful removal order. Write $M_j=1+k+\cdots+k^{j-1}$ with $M_0=0$. Set $B_0=0$ and $B_i=M_n-M_{n-i}$. Every rule at i has one slot at most $i-1$, and every other slot is at most n. Consequently

$$
kB_i-B_{i-1}-(k-1)B_n=1.
$$

So B meets all requirements, proving sufficiency. To get the least vector W start at all zeros and simultaneously update each head to the maximum of

$$
1+\left\lfloor\frac{\sum_j w_{p_j}}k\right\rfloor
$$

over its rules, with zero for an empty set of rules. This map is monotone. Iteration from zero increases weakly and stays below every feasible vector, including B. Every strict round increases the integer sum by at least one. Hence the process stabilizes after at most $\sum_i B_i$ strict rounds and the result is the least feasible vector. A fixed number of n rounds only suffices for the Boolean trap test. The three-variable reset example takes 12 strict numerical rounds.

## Which systems attain the ceiling?

For a trap-free system the maximum of W reaches $M_n$ **if and only if** the following rows occur in removal order. Extra rows are allowed.

1. For each $i<n$, one row has one slot $i-1$ and all other slots n.
2. At n one row uses only $n-1$ and n, with at least one copy of $n-1$.

**Sufficiency.** For any feasible w set $q_i=w_n-w_i$. The last row with m copies of $n-1$ gives $m q_{n-1}\ge1$, hence $q_{n-1}\ge1$ by integrality. The earlier selected rows give $q_{i-1}\ge kq_i+1$. Running backwards yields $w_n=q_0\ge M_n$. At equality all intermediate bounds must be equalities, so $W=B$.

**Necessity.** Suppose a required row is missing at i. Subtract one from every $B_j$ with $j\ge i$, obtaining a nondecreasing vector b. Heads below i remain feasible. For each $j>i$ the three relevant entries all fell by one, so $kb_j-b_{j-1}-(k-1)b_n=1$ still covers every row.

At i itself $kb_i-b_{i-1}-(k-1)b_n=0$. A violation now requires a row attaining that entire right-hand sum. If $i<n$, the largest earlier entry is uniquely $b_{i-1}$ among earlier entries, and the overall largest is uniquely $b_n$. Only the missing row could do it. If $i=n$, the maximum is shared by $n-1$ and n, including index 0 when $n=1$. A violating row would use just those indices with at least one earlier slot, again precisely the excluded possibility. Thus b is feasible with maximum $M_n-1$.

For **one rule per head** with unordered slots there are exactly $n!\,k$ labeled extremal systems. Each template forces its own removal order, since only the first remaining head can leave. The last multiplicity m can be any integer from 1 through k. For $k=1$ the formula gives $M_n=n$. For $k=2$ we recover $M_n=2^n-1$ from an entirely different dependency pattern than the earlier doubling chain.

### All smallest counterexamples at equality

If the largest input is $2^{M_n}$, the missing prime must be two. A larger prime would already require an input of size at least $3^{M_n}$. The backward gap proof forces the counts B. The remaining freedom is an independent odd multiplier at each coordinate. There is one choice at the maximum coordinate. At coordinate $i<n$ we can use any positive odd number up to $2^{M_{n-i}}$, giving $2^{M_{n-i}-1}$ choices. Every choice works using the power of two one step above the multiplicity in G.

Thus every extremal system on the same n and k has exactly $2^{\sum_{j=1}^{n-1}(M_j-1)}$ minimizing input tuples. In the two sharp three-variable browser examples they are $(16u,64,128)$ with $u=1,3,5,7$.

## Locating the rounding step

With k=2 and n=3 take $2X>Z$, $2Y>X+Z$ and $2Z>Y+Z$. These have cycles but no trap. The least counts are $(4,6,7)$, giving inputs $(16,64,128)$. Change the last row to $2Z>2Y$. Express each strict inequality with an additive margin of one and allow real counts. Now $(3,9/2,5)$ works. Rounding the three answers up to $(3,5,5)$ fails the last row. Strengthen $2(Z-Y)\ge1$ to $Z-Y\ge1$ first. The same sharp bound seven follows.

Here is the exact scope of `plan`. For a row $a_r\cdot w\ge1$, compute $g_r$, the gcd of its signed coefficients after collecting equal variables. The row cannot vanish in a trap-free system. Integrality permits replacing one by $g_r$ on the right. Which **fewest individual rows** should be strengthened so the resulting real inequalities already prove all integer minima?

At each nonempty head seek a row tight at W with the original right side. If none exists, choose a row tight with the strengthened right side. If neither exists, no selection of these individual cuts suffices.

- **Necessity.** With no tight row at a nonempty head, its positive count can be decreased by a small real amount. This can only help the other heads.
- **Sufficiency.** If another real solution y has a positive largest deficit $W_i-y_i$, the tight row at i forces every slot to have that same largest deficit. The same holds at every maximizing head. Those heads form a trap. An empty head or slot 0 cannot have a positive deficit.

Thus the minimum number of cuts is the number of heads needing the second choice, when all choices exist. For the extremal family the earlier rows are tight with margin one. At the last row, use the displayed m-fold difference. If $m>1$, that one cut suffices. Another row at the last head might already give margin one.

### Why combining rows matters

Take $2X-Y\ge1$, $2Y-Z\ge1$, $2Z-X-Y\ge1$. Every gcd is one. The real solution $(6/5,7/5,9/5)$ rounds up to $(2,2,2)$, violating the last row. Exact elimination finds the following positive combinations.

| Copies of the three rows | Result | Integral lower bound |
|---|---|---|
| 3, 2, 1 | $5X\ge6$ | $X\ge2$ |
| 1, 4, 2 | $5Y\ge7$ | $Y\ge2$ |

The final row then forces $2Z\ge5$, hence $Z\ge3$. Substitution shows $(2,2,3)$ works. Rounding combined inequalities is an established integer programming idea. See [Chvátal, *Edmonds polytopes and a hierarchy of combinatorial problems*](https://www.sciencedirect.com/science/article/pii/0012365X73901672). This example does not claim that a single round of all such cuts always suffices.

## What runs in SK

The host encodes each head by a projection. The same closed network receives three operations. It combines the k slots, transforms the result, then combines competing rows. Empty groups and absent factors use `Zero = K I`. Here `K` and `Zero` also represent true and false.

```text
And    = [x y] x y Zero
Or     = [x y] x K y
Strict = [k t] Next (Div t k K)
Trap   = [n p] n (p And Or I) (K K)
Raise  = [k p] p Add Max (Strict k)
Limit  = [k n] n ([w] Next (B k w)) Zero
```

[Div](number_division.py) returns a quotient and remainder pair. [Max](number_choice.py) uses the three-way comparison. [Abstraction](clock_bit.py) eliminates the bracketed variables.

SK computes the whole Boolean pass, each numerical round and the geometric bound. Python or the browser reads Church counts by applying them to distinct free symbols and re-encodes them between numerical rounds. The host tests equality of successive vectors. In `plan` Python supplies gcds and the order of candidate rows. SK picks a tight row by comparison, or returns a failure code for that proof language. In the mixed example Python solves two exact linear systems and checks the resulting column sums. SK rounds the combined inequalities. The general proofs and choice of proof languages are external. An exhausted reduction budget is unknown.

## Reproduction

```sh
python3 -B research/strict_means.py --full
node research/check_symbols.js
```

Each slot multiset uses labels 0 through n. “All subsets” means an arbitrary subset of the six possible rows independently at each head, including the empty subset. The first three numerical columns partition all systems. The last three partition just the feasible systems by the scope of the individual-row proof test. “Insufficient” leaves proof by other methods open.

| k | n | Rows per head | Trap | Below bound | Sharp | Plain | Individual cuts needed | Insufficient |
|---|---|---|---:|---:|---:|---:|---:|---:|
| 1 | 3 | One | 48 | 10 | 6 | 16 | 0 | 0 |
| 2 | 2 | One | 15 | 17 | 4 | 8 | 13 | 0 |
| 2 | 2 | All subsets | 3648 | 256 | 192 | 277 | 169 | 2 |
| 2 | 3 | One | 444 | 544 | 12 | 135 | 325 | 96 |
| 3 | 3 | One | 2140 | 5842 | 18 | 750 | 2366 | 2744 |

The one-row binary two-variable cases are also included in the subset run. Each check compares SK with a sequential removal order, each numerical step with direct arithmetic, the final solution with exhaustive substitution on $[0,M_n]^n$, and the equality case with the template. The box control builds a bit set of satisfying vectors per rule to intersect across problems. This storage choice makes no assumption on the representation of the mathematical objects in SK.

### Direct check on the original monomials

The following control uses all 2,097,152 positive triples up to 128. It checks the four browser systems in order, with target G and actual greatest common divisors. It reports the first height and its frequency. The output is `[(16, 4), (128, 4), (128, 4), None]`. Only the trap argument rules out counterexamples beyond this box for the last system.

```python
from collections import Counter
from itertools import product
from math import gcd

hits = [Counter() for _ in range(4)]
for x,y,z in product(range(1,129),repeat=3):
    g = (x*y*z)**2
    a = x**4*y*y*z
    b = x*y**4*z
    c = x*x*y*z**3
    d = x*x*z**4
    e = x**4*y*z
    for j,h in enumerate((gcd(g*x*x,b,c),gcd(a,b,c),gcd(a,b,d),gcd(a,b,c,e))):
        if g%h:
            hits[j][max(x,y,z)] += 1
print([(min(q),q[min(q)]) if q else None for q in hits])
```
