# How many counting cells does a polynomial need?

[Experiment](counting_cells.py) · [Run both machines](https://tertiozhang.github.io/algebra-in-sk/#numbers/counting-cells) · [First lesson](../book/en/primes.md#counting-cells) · [中文入门](../book/zh/primes.md#counting-cells)

Take the polynomial of degree at most four with first five values $1,0,1,0,1$ at $n=0,1,2,3,4$. Its next values are $16,65,176,385$. One program uses eight cells. Another returns exactly the same sequence using six.

| Allowed updates | Minimum for this quartic | Minimum for the family below, even degree $d\ge2$ |
|---|---:|---:|
| Signed integer linear updates and initial values | 5 | $d+1$ |
| Nonnegative integer linear updates, with feedback | 6 | $d+2$ |
| Nonnegative integer linear updates, no cycles between distinct cells | 8 | $2d$ |

## What is being minimized?

A $q$-cell machine has a fixed start vector $v$, a simultaneous update $x\mapsto Ax$ and a fixed readout $u^\top x$. The sequence is $f(n)=u^\top A^n v$. All entries in all three objects are nonnegative integers unless explicitly stated. Multiplicity 16 means 16 copies in one update. Self-loops are allowed in both nonnegative models. The one-way model excludes directed cycles visiting two or more cells. It allows arbitrary forward connections, branching and merging.

We count coordinates. A cell can contain an unbounded natural number. This does not measure bits, SK leaves, contractions or the memory required by an arbitrary program. In particular a large transition weight is charged no additional cells. There is no time-dependent readout or externally supplied input after initialization.

## A compiler and its exact one-way minimum

Let $f$ be a nonzero polynomial of degree $d$ taking nonnegative integer values at all natural numbers, including zero. Write $\Delta f(n)=f(n+1)-f(n)$ and

$$
f(n)=\sum_{j=0}^d c_j\binom{n}{j},\qquad c_j=\Delta^j f(0).
$$

This identity follows from Pascal's rule or by matching the first $d+1$ values. In the compiler a list of $k$ samples specifies the unique polynomial of degree less than $k$. No number of initial samples establishes that an unknown sequence must follow that polynomial.

Let $s$ be the first index where all $d+1$ differences, starting with the value itself, are nonnegative. This happens eventually because each difference has positive leading coefficient. A negative leading coefficient or a negative value before this point rules out any nonnegative machine. Once all entries are nonnegative, adding neighboring entries keeps them that way.

**Construction.** Put the following numbers in a single row.

$$
f(0),\ldots,f(s-1)\quad\mid\quad f(s),\Delta f(s),\ldots,\Delta^d f(s).
$$

Each of the first $s$ cells copies its right neighbor. The remaining cells add their right neighbor to themselves, except the last which holds still. At time $n$, replace every argument in the row by that argument plus $n$. This invariant proves the output and gives $q=s+d+1$. Preparing the row may use signed differences. The subsequent updates do not require subtraction or division.

**Lower bound.** Regard matrix entries as counts of directed edges. Remove cells not on any path from an initial weight to a final weight. A self-loop of multiplicity two or more would force exponential growth. With all self-loops removed, each route is therefore a simple path. Let a route visit $c$ cells with a loop and $w$ cells without one. At time $n$ its contribution, up to a positive multiplicity, for $n\ge w$ is

$$
\binom{n-w}{c-1}\quad(c\ge1).
$$

Indeed the route uses $c+w-1$ forward edges and distributes the remaining steps among $c$ loops. If $c=0$ it contributes only at time $w-1$. Because contributions are nonnegative, the largest $c$ is $d+1$. At least $d+1$ cells in the whole graph carry loops. Hence every $w\le q-d-1$. At $n=q-d-1$ all loop-free routes have stopped, and every other route has nonnegative differences of every order by Pascal's rule. Thus $s\le q-d-1$. This proves optimality among **all** one-way machines.

Allowing signed values, start with $c_0,\ldots,c_d$ and use the addition rule alone. The generating function has a pole of order $d+1$ at 1, whereas $u^\top(I-zA)^{-1}v$ has denominator of degree at most $q$. So $d+1$ is exact in the signed model.

## A bound even with feedback

For $d\ge1$ let $a=c_d>0$ and $b=c_{d-1}$. Every nonnegative integer machine, including those with cycles, satisfies

$$
q\ \ge\ d+1+\max(0,\lceil-b/a\rceil).
$$

**Why arbitrary cycles are covered.** In the trimmed graph any strongly connected component containing an edge on a cycle must be a simple cycle with unit edge weights. Otherwise some vertex has two choices inside that component, counting parallel edges. Following each choice back to the vertex gives two closed walks with different first edges. Repeat each to a common length. Concatenating either block independently gives exponential growth on an arithmetic progression of lengths. This contradicts polynomial growth. This argument uses nonnegative **integer** multiplicities.

For each route through components fix its entry and exit vertices and its transitions between components. Remove whole turns around the cycles. The remaining path has length $\ell\le q-1$ with no repeated vertex. If the visited cycles have lengths $L_1,\ldots,L_c$, arbitrary whole turns contribute

$$
\frac{w z^\ell}{\prod_i(1-z^{L_i})},\qquad w>0.
$$

The largest $c$ is $d+1$ by the pole order at 1, since all leading coefficients there are positive. Put $x=1-z$. The sequence generating function has first two Laurent coefficients $a$ and $b-da$ at orders $x^{-d-1}$ and $x^{-d}$, by $\sum_n\binom{n}{j}z^n=z^j/(1-z)^{j+1}$. A route of maximum order has expansion

$$
\frac{w}{\prod_i L_i}\,x^{-d-1}
\left(1+\left(-\ell+\tfrac12\sum_i(L_i-1)\right)x+O(x^2)\right).
$$

Its second coefficient is at least $-(q-1)$ times its first. The routes with $c=d$ add only nonnegative contributions to the second coefficient. Therefore $b-da\ge-(q-1)a$, proving the bound together with $q\ge d+1$.

**Every quadratic is settled.** Write $f(n)=c+bn+a\binom n2$ with $a>0$. Since $\Delta f(n)=b+an$ and $f$ is nonnegative, the first usable index is exactly $s=\max(0,\lceil-b/a\rceil)$. The one-way construction meets the feedback lower bound. For example $(n-r)(n-r-1)/2$, $r\ge0$ an integer, requires $r+3$ cells although three signed cells always suffice. The same lower bound is sharp for $\binom{n-r}{d}$ for positive even $d$, using polynomial evaluation at negative arguments. Here $b/a=-r$ by the binomial shift identity, and the differences at $r$ are all nonnegative.

## A two-cell loop saves arbitrarily many cells

For even $d\ge2$ interpolate the alternating samples $1,0,1,0,\ldots,1$ at indices 0 through $d$. Their forward differences give

$$
F_d(n)=1+\sum_{k=1}^d(-1)^k2^{k-1}\binom nk.
$$

A signed expansion obscures nonnegativity. Pascal's rule gives a simpler identity. In $(2\Delta+\Delta^2)F_d$ every coefficient below order $d-1$ cancels. Consequently

$$
F_d(n+2)=F_d(n)+2^d\binom n{d-1},\qquad F_d(0)=1,\quad F_d(1)=0.
$$

This also explains the end of the alternating prefix. The first nonzero addition occurs at $n=d-1$. The recurrence proves nonnegativity and yields a $d+2$ cell program.

* Keep $F_d(n),F_d(n+1)$ and a row $\binom n{d-1},\ldots,\binom n0$ of length $d$.
* Copy the second cell into the first. Send the old first cell plus $2^d$ copies of the old third cell into the second. Update the remaining row by Pascal's rule.

Here $b/a=-1/2$, so the feedback bound gives $d+2$ exactly.

**Why the one-way program needs $2d$.** For even $s<d-1$ the first difference is negative. For odd $s<d-1$ the second difference is negative. At $s=d-1$ the value is zero. For $1\le k\le d$, put $i=d-k$ and $h=d-1$. The difference formula gives

$$
\Delta^k F_d(h)=2^{k-1}[z^i]\frac{(1+2z)^h}{1+z}.
$$

To see the sign, write $1+2z=(1+z)+z$ and expand its $h$th power. After division all terms have nonnegative coefficients except potentially $z^h/(1+z)$, which contributes only a positive coefficient at degree $h$ and zero below. We need only $i\le h$. Thus $s=d-1$ works and is the first such index.

For $d\ge4$ **every** minimum machine must contain a two-cycle. A route through $d+1$ cyclic components uses at least $d+1$ of the $d+2$ cells. A longer cycle anywhere in the trimmed graph would exceed the available dimension. Having only self-loops would contradict the one-way bound. The saving $d-2$ is therefore caused by feedback even though the output is exactly polynomial for every input.

### Is the saving just an expensive multiplier?

At the minimum dimension $d+2$, for even $d\ge4$, **the smallest possible largest entry across the matrix and both boundary vectors is 2**.

For the upper bound, store $2^j\binom nj$ instead of $\binom nj$ in each Pascal cell of index $j$. The seed is unchanged. Each Pascal addition takes two copies of the right neighbor instead of one. The second output cell now needs only twice the third cell. In this way the factor $2^d$ is distributed over $d$ links, with no extra cells. The switch `feedback(d,distributed=True)` emits this version.

For the lower bound suppose that all entries were 0 or 1. A route of maximum pole order must pass through the unique two-cycle and all $d$ self-loops. Collapsing components gives a directed acyclic graph, and a route visiting every component fixes their order. Every maximal-order route therefore visits them in that same order. Once the entry and exit vertices of the two-cycle are specified, there is at most one such route after stripping whole turns. This remains true for a two-cycle at either end because the starting and ending multiplicities are at most one. There are at most four choices. Each contributes $1/2$ to the leading Laurent coefficient, so $a\le2$. But $a=2^{d-1}\ge8$. This rules out binary weights at the minimum dimension. It does not rule out a larger binary-weight machine.

## SK implementation and checks

The host computes a seed and writes a fixed simultaneous update using bracket abstraction. The generated term `Run n h` iterates that update using the Church numeral $n$. A reader $h$ selects any requested cell. The feedback multiplier is itself an application of numerals, `d 2`, which represents $2^d$. The [lesson](../book/en/primes.md#counting-cells) gives both closed constructions in abbreviated form. There is no division or subtraction during execution.

```sh
python3 -B research/counting_cells.py --full
SK_ENGINE=python python3 -B research/counting_cells.py
```

* For triples in $0,\ldots,32$ with positive second difference, 17,322 describe nonnegative quadratics. The other 374 eventually go negative. A direct check through index 35 suffices here because $b\ge-32$ and $a\ge1$. For example $(6,3,1)$ works. The triple $(14,9,5)$ continues with $2,0,-1$ and must be rejected.
* Independent arithmetic checks compare the two recurrences with binomial evaluation at steps 0 through $3d$ for every even degree through 60. The SK runs read all 403 one-way cells across five examples and steps 0 through 12, as well as the feedback rows for degrees 2 and 4. The extended run compares both outputs through steps 7 and 9 for degrees 6 and 8.
* At degree 4 and step 12 both return 3,201. The chain takes 25,118 contractions and the loop 156,031 with these terms and leftmost outermost reduction. The distributed version takes 132,977. At degree 8 and step 9 the direct loop takes 1,010,704 and distributing the doublings takes 125,668. The chain takes 17,229. The initial 500,000 budget left the direct loop result unknown. The test allows 2,000,000. Building large constants as long successor chains also hit a host recursion limit, so the compiler uses repeated doubling above 32.

The polynomial and the feedback construction were selected by hand. The compiler computes the earliest feasible shift and the SK programs. The lower bounds and the family identities are external proofs. A smaller linear dimension need not mean faster reduction. For broader context on nonnegative polynomial computations see [Lopez, Theorem 19 and the discussion of one variable](https://arxiv.org/pdf/2404.02232#page=15). For a related question involving real nonnegative systems see [Benvenuti on lower bounds for positive realizations](https://iris.uniroma1.it/retrieve/handle/11573/1355765/1343828/Benvenuti_Preprint_Alower-bound_2020.pdf). The simple-cycle argument here depends on integrality. No claim of priority is made.
