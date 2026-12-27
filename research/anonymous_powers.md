# Divisibility without matching the prime names

[Worked example](../book/en/primes.md#anonymous-powers) · [Search and SK replay](anonymous_powers.py) · [Squarefree intervals](anonymous_windows.md)

Given positive integers $x,y$, a reading of $x^u y^v$ returns the sorted list
of its **positive** prime exponents. The values of the primes and the product
are withheld. Every reading forgets the names independently. A prime in the
union of the two supports has a hidden column $(a,b)$, its exponents in
$x,y$. A repeated column can represent several distinct primes. The target
for full recovery is this multiset of columns, up to a single simultaneous
renaming.

Always read $x,y$. Also read a nonempty finite set $D$ of distinct positive
directions $(u,v)$, reduced to coprime terms. A multiple of a direction
only scales the answer. Assume $0\le a,b\le B$ for every prime. The two
individual readings let us check this promise. Write
$U=\sum_D u$ and $V=\sum_D v$.

| First possible ambiguity | Smallest cap $B$ |
|---|---:|
| Two different multisets have identical readings | $1+\max(U,V)$ |
| One satisfies $x\mid y$ and the other does not | $1+U+V$ |
| Two different multisets both satisfy $x\mid y$ | $2+U+V$ |

In particular, at $B\le U+V$, every **yes** instance is uniquely specified
by its readings even among all candidates. Some **no** instances can be
indistinguishable. The number of distinct primes is unrestricted.

For $D=\{(1,1),(2,1)\}$ these thresholds are 4, 6 and 7. At cap 5 we
synthesize a small integer test and compile it to a closed SK operator.
It consumes four lists independently. No guessed matching or bound on
the length of a list enters the test.

## A swap that preserves all the readings

One hidden column contributes the monomial $X^aY^b$. Subtract the two
multiset polynomials to get $F$. Then all readings agree exactly when

$$
F=G H,\qquad G=(1-X)(1-Y)\prod_{(u,v)\in D}(X^v-Y^u),
\qquad H\in\mathbb Z[X,Y].
$$

This kernel description is a two-dimensional instance of
[Hajdu and Tijdeman, *Algebraic aspects of discrete tomography*, Theorem 1](https://math.unideb.hu/sites/default/files/inline-files/disctom8.pdf#page=4).
Here the lines of constant $ua+vb$ have direction $(v,-u)$. We give
the short argument to clarify zero exponents and derive the two
divisibility thresholds. No priority claim is made.

* Any positive direction sees every prime in the union. Its list length
  fixes the number of columns. Thus the missing zeros in the two single
  readings can be restored. This argument would fail with only the axes.
* Equality on the axes gives $F(X,1)=F(1,Y)=0$. A positive direction
  gives $F(t^u,t^v)=0$. On dividing by the monic polynomial $X^v-Y^u$
  in $X$, the remainder has $X$-degree below $v$. Its monomials give
  distinct powers $ui+vj$ because $0\le i<v$ and $\gcd(u,v)=1$.
  Hence the remainder vanishes. Conversely the factor forces equality.
* The same substitution identifies the quotient by each factor with a
  subring of an integral domain, so each factor is prime. The factors are
  pairwise nonassociate and therefore divide together.

The degrees of $G$ in $X,Y$ are $V+1,U+1$. Degrees add under nonzero
multiplication, proving the first lower bound. Split the positive and
negative coefficients of $G$ into two multisets to attain it. There is
no constant term, and cancellation at $(1,1)$ gives equal cardinalities.
Assign a fresh prime to each copy in a multiset to realize it by integers.

## Why every divisible input remains identifiable longer

Orient a nonzero difference so a divisible input is the positive side.
Thus no coefficient with $a>b$ can be positive. Let $j$ be the lowest
power of $Y$ in $H$, with nonzero coefficient polynomial $h(X)$.
The entire first nonzero row of $F$ is

$$
[Y^j]F=X^V(1-X)h(X).
$$

Every entry lies at $a\ge V$, and the row sums to zero. If $j<V$,
every entry would be in the forbidden region $a>b$. A nonzero row
summing to zero must have a positive entry. This forces $j\ge V$.
Consequently $\deg_Y F\ge U+1+V$.

If both sides are divisible, this first row must fit entirely in $a\le j$.
It has at least two distinct entries, so $j\ge V+1$. This gives the
third lower bound.

For sharpness, take $F=Y^V G$. Among all its terms, the only one with
$a>b$ is $-X^{V+1}Y^V$. Its positive side divides and its negative side
fails at exactly one prime by one exponent. Multiplying once more by
$Y$ makes both sides divisible. This also shows that no fixed finite
menu of these products can decide divisibility at *unbounded* exponents.

For the four readings, the following pairs of hidden rows agree.

| Shift | Left | Right | Verdicts |
|---|---|---|---|
| 0 | (0,3) (1,4) (2,0) (3,1) | (0,4) (1,1) (2,3) (3,0) | no, no |
| 2 | (0,5) (1,6) (2,2) (3,3) | (0,6) (1,3) (2,5) (3,2) | yes, no |
| 3 | (0,6) (1,7) (2,3) (3,4) | (0,7) (1,4) (2,6) (3,3) | yes, yes |

The first row already hides the exponent list of the gcd. It is
$[1,1]$ on the left and $[1,2]$ on the right. A weighted overlap
survives even here. With $M(L)=\sum_{e\in L}\binom e2$, the value
$M(xy)-M(x)-M(y)=\sum ab$ detects coprimality for every cap.
Repeated occurrences change what the [earlier pair count](anonymous_windows.md)
measures.

## Synthesis from inequalities

For a list of local weights $w$, put $w(0)=0$ and let $T_w$ sum the
weights of its entries. We ask for an integer score per prime

$$
f(a,b)=A(a)+B'(b)+C(a+b)+D'(2a+b).
$$

The test requires zero for $a\le b$ and an integer in $[1,p]$ for $a>b$.
Summing over primes gives a zero test for the whole input. No positive
score can be cancelled by a legal column.

**Why a peak of five is necessary at cap five.** Abbreviate $f(i,j)$ by
$f_{ij}$. The score is orthogonal to the coefficients of each translate
of $G$ that fits the square, since the readings agree. Apply this to
$G,YG,XG,XYG$, setting every legal entry to zero. This yields

$$
f_{30}=f_{20}+f_{31},\quad f_{31}=f_{21}+f_{32},\quad
f_{40}=f_{30}+f_{41}-f_{21},\quad f_{41}=f_{31}+f_{42}.
$$

Therefore $f_{40}=f_{20}+f_{21}+2f_{32}+f_{42}\ge 5$. In particular
the number of violating primes, which would require all penalties to
be one, cannot itself be obtained by adding independent list weights.
This argument concerns the stated score model.

**Search.** For $p=5$, the 35 table entries are simultaneous unknowns.
Each of the 35 nonempty column types constrains a sum of at most four.
For any variable, subtract the largest and smallest possible totals of
the others from the required bounds. Intersect with its current range
and repeat to stability. Empty intersections reject a whole box.
Branch on a narrowest remaining interval, preferring a frequently used
entry. The sum of distances of the intervals to zero bounds the eventual
sum of absolute weights from below. No rounding or time cutoff is used.

Bounds 1 and 2 on the absolute entries fail after 52 and 2,390 visited
boxes. Bound 3 succeeds after 41,981 boxes, including optimization of the
sum of absolute entries within that box. Its minimum is 32. These are
finite search results for this grammar and order. They say nothing about
the shortest arbitrary SK program.

Weights, indexed from **1**, followed by the resulting single-prime scores
with rows and columns indexed from **0**:

    x      0  0  1  3  2
    y      0 -2 -1 -2 -1
    xy     0  0  1  1  1  1  2  0 -2  0
    x²y    0  2  0  1  0  1  0  1 -1 -1  0 -1  0  3 -1

           b=0  1  2  3  4  5
    a=0      0  0  0  0  0  0
      1      2  0  0  0  0  0
      2      1  1  0  0  0  0
      3      3  2  1  0  0  0
      4      5  3  1  4  0  0
      5      2  3  1  1  1  0

## Execution and checks

The host chose the directions, the additive grammar and the cap.
It searches the weights and compiles bracket abstractions. A reported
exponent is a Church numeral. It iterates Tail on a Scott list whose
first element is the weight of zero. The SK term sums positive and
negative magnitudes separately and applies saturating subtraction only
once. Nonnegativity above makes that subtraction exact. A final zero
test selects one of two arguments. The operator assumes consistent
readings satisfying the cap. Outside those premises its answer is
unspecified.

Run from the repository root:

    python3 -B research/anonymous_powers.py
    SK_ENGINE=python python3 -B research/anonymous_powers.py

The independent host enumeration groups all 270,724 nonempty multisets
of up to four columns at cap six. The first ambiguity has cap four and
the first opposite verdicts have cap six. The empty pair is tested
separately. The program also constructs the three types of switches for
five sets of directions.

Both SK evaluators agree on 98 calls, with a maximum of 28,055 single
contractions at a 500,000-step budget. These include separate checks
of the numeric score and the verdict, all single columns, and composite
examples. In the nested checks, SK forms all four readings from exponent
pairs with independent rotations before folding them, without intermediate
decoding. Aggregation ignores list order. The pure Python replay gives
the same figures. The general bounds above are external proofs. The SK
run checks the compiled test and does not search for those proofs.
