# How much does choosing the next divisor help?

[Lesson 83](../book/en/primes.md#adaptive-probe) · [Follow a decision](https://tertiozhang.github.io/algebra-in-sk/#numbers/adaptive-probe) · [Solver and SK replay](adaptive_probe.py)

Use the [one-rule experiment](peak_probe.md). Both strategies know
the LCM $M$ and the initial coefficient $c_M$ before selecting any
tests. Each test independently adds a divisor to the original list
and returns the change in $c_M$. We identify the class determining
all future coefficients at this **same** $M$. For squarefree $M$
the class determines the original irredundant list. With repeated
primes several lists can be equivalent.

We measure the maximum number of tests on a path, ignoring the
cost of constructing a policy. A fixed strategy may use the initial
coefficient to choose its entire test set. An adaptive strategy may
also use each answer to choose the next test. Both must always
be correct. Take the worst case over possible initial coefficients.

## Where adaptation first helps

Let $n$ be the number of primes and $r$ the number occurring at
exponent at least two. For $r\le1$ and $n\ge2$ the fixed optimum
is $2^n-2-n$. The adaptive optimum is

* zero for two primes,
* three for three primes,
* seven for four primes, compared with ten fixed tests.

For every $n\ge5$ with $r\le1$ adaptation also strictly improves on
the fixed optimum. We prove the following bounds, leaving the exact
value in this range open here.

$$
2^{n-1}-1\ \le\ D_n\ \le\
2^n-2^{\lfloor(n-1)/2\rfloor}-2^{\lceil(n-1)/2\rceil}.
$$

The bounds hold separately for both choices of $r$. For $r\ge2$
the [zero-answer argument](peak_probe.md#can-choosing-the-next-test-after-each-answer-help)
already gives equality of adaptive and fixed worst cases. Thus the
strict saving occurs **exactly when** $n\ge4$ and $r\le1$.

## A hard family seen as a hidden edge

Recall the notation from the preceding proof. Write $P$ for the
primes in $M$. A rule supplies a set of full prime powers. The
Boolean function $f(X)$ asks whether $X$ meets every such set.
The answer to the test missing full powers $X$ is
$g(X)=\sum_{Y\subseteq X}(-1)^{|Y|}f(Y)$. We know $g(P)=-c_M$
and $g(\varnothing)=0$ for free. For the indicator $[A]$ of the condition $A\subseteq X$,
the transform is supported just at $A$, with value $(-1)^{|A|}$.

Choose two disjoint nonempty sets $U,V\subset P$. Put
$A=P\setminus U$, $B=P\setminus V$. Consider

$$f=[A]\lor[B]=[A]+[B]-[P].$$

This is realizable even with repeated prime powers. Use individual
full powers for primes outside $U\cup V$, and every pair consisting
of one full power from each of $U,V$. To meet every such pair, one
whole side must be included. These rules are irredundant and have
LCM $M$. Their common baseline is $c_M=(-1)^n$. The only nonzero
proper tests are $A$ and $B$, with signs fixed by the question.

Think of vertices indexed by nonempty proper subsets $U$ of $P$.
A hidden edge joins disjoint sets. Asking about vertex $U$ means
testing $P\setminus U$ and detects whether the edge touches $U$.
Distinct edges give distinct classes.

**Fixed lower bound, even after reading the baseline.** If two
omitted test sets $A_1,A_2$ intersect, their complementary vertices
both have an edge to a common singleton vertex in $A_1\cap A_2$.
The two edges agree on every retained answer. Thus at most $n$
tests can be omitted. The earlier disjoint-omissions theorem gives
the matching upper bound. In particular, learning the baseline before
choosing a fixed design does not reduce its worst case.

**Adaptive lower bound for $n\ge3$.** Restrict the hidden edge to
one touching a particular singleton, say $\{p\}$. There are
$2^{n-1}-1$ choices for its other endpoint. This restriction alone
gives one fewer test than we need. Instead, answer zero until the
strategy first asks about **any** singleton vertex. These answers
remain consistent with every edge between two singletons, so an
exact strategy cannot stop. Suppose $t$ questions preceded this
first singleton. Answer that the edge touches it. At least
$2^{n-1}-1-t$ possible neighbours remain, including every other
singleton. A query other than the known endpoint can now single
out at most one neighbour. An adversary can force all but one of
the remaining neighbours to be tested. The total is at least

$$t+1+(2^{n-1}-1-t)-1=2^{n-1}-1.$$

For three primes this meets the fixed upper bound. For four primes
the solver below supplies a matching adaptive tree. With two primes
the fixed bound is already zero.

## An adaptive construction for any number of primes

Choose a prime $p$ that matters to $f$. In the squarefree case all
primes matter, since the irredundant rows are incomparable and
cover $P$. When exactly one prime is repeated, choose that prime.
A row supplying its full power cannot contain another row as a
proper subset of full powers. The other primes are squarefree,
so the corresponding divisor would divide it. Thus some minimal
row contains $p$. To see that $p$ matters, take the complement
of that minimal row. It misses the row but meets all other minimal
rows. Adding $p$ changes the answer.

Write $Q=P\setminus\{p\}$ and $m=n-1$. First obtain every
$g(S\cup\{p\})$ for $S\subseteq Q$, using $2^m-1$ paid questions.
Applying the previous signed transform on $Q$ to their negatives
recovers the whole difference table

$$h(S)=f(S\cup\{p\})-f(S).$$

Indeed the two types of terms in the sum cancel to exactly this
difference under inversion. Every entry is zero or one. At some
$B$ the value is one because $p$ matters.

* Below or at $B$, monotonicity forces $f(S)=0$.
* Strictly above $B$, $f(S\cup\{p\})=1$ forces $f(S)=1-h(S)$.
* On incomparable sets still unknown, ask for $g(S)$ in increasing
  size. All proper subset values are already known, so the last
  summand gives $f(S)$ directly.

Fill the other half by adding $h$. If $|B|=b$, the two forced
regions have $2^b+2^{m-b}-1$ members together. Adding the first
stage gives at most $2^n-2^b-2^{m-b}$ questions. The worst split
is the most balanced one. At $n=5$ the bound is 24 versus 25 fixed.
The sum of the two powers increases by at least four at each further
step, so the saving stays strict. The implementation uses all
positions with $h=1$ to infer more entries where possible.

## Exact small decisions and SK execution

Each cell below gives the number of classes, the best fixed count and
the best adaptive count **at that baseline**. A dash means impossible.

| Initial coefficient | 30 | 60 | 210 | 420 |
|---:|---:|---:|---:|---:|
| −3 | — | — | 1 / 0 / 0 | 1 / 0 / 0 |
| −2 | 1 / 0 / 0 | 1 / 0 / 0 | 10 / 4 / 4 | 10 / 4 / 4 |
| −1 | 6 / 3 / 3 | 6 / 3 / 3 | 38 / 6 / 6 | 38 / 6 / 6 |
| 0 | — | 2 / 1 / 1 | 16 / 5 / 4 | 40 / 9 / 6 |
| +1 | 2 / 1 / 1 | 2 / 1 / 1 | 38 / 10 / 7 | 38 / 10 / 7 |
| +2 | — | — | 10 / 4 / 4 | 10 / 4 / 4 |
| +3 | — | — | 1 / 0 / 0 | 1 / 0 / 0 |

The program obtains exact response tables by merging integer LCMs.
For fixed questions it keeps only inclusion-minimal difference sets
between pairs of candidates. A solution must hit the first uncovered
set. Branch on its members and remove all sets hit, caching repeated
subproblems.

For adaptive questions the state is the remaining pool and unused
depth. A question is feasible if every nonempty answer group can
be solved one level lower. Skip constant questions, merge identical
partitions and try the largest group first. A pool exceeding $4^d$
cannot fit in $d$ levels for these verified four-valued answer tables.
Increasing depth from zero gives a minimum. A depth failure rules out
that depth only. There is no timeout-based pruning.

For 210 and baseline +1, the first test adds 7. The changes −1, 0
and +1 leave 11, 24 and 3 possibilities. The second divisors are
15, 5 and 35 respectively. The 38 paths of this particular optimal
tree have lengths 2 through 7 with frequencies 2, 6, 7, 9, 6, 8.
Optimality concerns the longest path. No average-cost claim is made.

The host searches the policy and provides an oracle as a curried
SK table of the true changes. The closed SK policy takes that oracle
as an argument. An answer selects the continuation, and the policy
emits a list of the questions asked. Each tested oracle is evaluated
without host decisions between queries. The host checks the emitted
path and confirms that the observed answers determine a unique class.
The external proofs and oracle construction are separate from the
execution of the policy.

Run `python3 -B research/adaptive_probe.py`. All 272 class replays
across the four LCMs agree, with at most 889 contractions per trace
under a 100000-step limit. There were no unknowns. Separately, slicing
a monotone table into a lower and an upper half enumerates all 6894
five-variable increasing Boolean functions depending on every input.
The pivot construction recovers all of them. Its maximum of 24 occurs
on 300 tables. This verifies the construction, without proving that
24 is the adaptive optimum.
