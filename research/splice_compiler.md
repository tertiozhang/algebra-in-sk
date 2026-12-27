# A fixed SK term compiles a splice operation to a canonical program

[An example in three steps](../book/en/compiling-a-splice.md) · [中文教材](../book/zh/compiling-a-splice.md) · [Executable definitions](splice_compiler.py) · [Cost proof](splice_costs.md)

Start with a positive arity n and a curried program H on a countably infinite rectangular band. Assume we know that H behaves like a term in the splice, with no constants. A single fixed closed SK expression `DIRECT` takes n and H and normalizes to **another curried SK program of the same arity**. It does this by applying H to specially chosen points. There is no syntax inspector and no intermediate decoding in Python.

For a given arity two promised inputs compute the same operation exactly when the resulting program normal forms are identical. Recompiling a result returns that exact normal form. This is equality on the specified points. Original programs need not agree in every SK context, and changing the representation, cost model or permitted inputs needs a separate argument.

## The promise

Use the square's splice on all pairs of nonnegative integers. Let $F((r,c),(s,d))=(r,d)$. As in the [four-point case](rectangle_tests.md), every splice term of positive arity n has the behavior $F(x_i,x_j)$ for some fixed pair $0\le i,j<n$. The two positions are unique as soon as there are at least two choices for each axis. Repeating a position gives a projection.

For arbitrary SK programs we require a common total operation on the two presentations below. A necessary and sufficient extra condition for this operation to be a splice term is commutation with the coordinatewise operation

$$
d(a,b,c) =
\begin{cases}
a & a=b,\\
c & a\ne b.
\end{cases}
$$

This is the standard **dual discriminator** on one axis. See [R. J. Bignall, *Decompositions of dual discriminator varieties*, §1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/275851A08D3131220685297B167ABAA2/S0004972700029749a.pdf/div-class-title-decompositions-of-dual-discriminator-varieties-div.pdf#page=1). On two values d is majority. On a larger set its third argument breaks a three-way tie.

To prove the criterion, splice terms obviously commute with d applied separately to both axes. For the converse, no output can introduce a row or column absent from the inputs, by the marker argument below. With columns fixed, start with rows all 0 and switch to rows all 1, changing one input at a time. On some adjacent input lists U and V the output row changes from 0 to 1. Let i be the changed position. Apply the commutation equation to the three lists U, V and W, with W arbitrary. On the side applying H first the resulting row is the row of H(W). On the other side all components are fixed except the row at i, which comes from W. Thus the output row depends only on the row of $W_i$. To identify the function of this one value, take all rows of W equal to any chosen r. The output row must then equal r. This proves the claim even on labels never encountered in U or V. The column proof is identical.

This characterization is a universally quantified law. A finite sample is not enough to certify it on the infinite grid. For example, the coordinatewise test itself on three distinct diagonal inputs returns the third point. Both compilers therefore turn it into a last projection. On (a,a,b) with distinct a,b, the test returns a and that projection returns b. This negative control is executable. More generally, for arity at least two, a program could agree with the first projection except on a single previously unseen tuple of distinct points, where it returns the second. Equality checks on the readable coordinates suffice to implement such an exception. No total finite black-box sampling procedure decides the promise.

<a id="definitions"></a>

## Exact definitions

Applications associate to the left. The notation `[xy] t` abstracts the variables x,y, binding y first. The rules in [clock_bit.abstract](clock_bit.py) in order are identity, constant, removal of a final unused application (`[x] a x = a` if x is absent from a), and `[x] a b = S ([x] a) ([x] b)`. These specify a translation before execution. The only execution rules remain S and K.

Pairs and arithmetic use the following abbreviations. The brackets in `C[a,b]` and `Choose(i,j,a,b,c)` denote literal expansion, with no additional abstraction. Z is zero, N is successor, P is predecessor truncated at zero.

```text
I = S K K
R = S K
C[a,b] = S (S I (K a)) (K b)
B = S (K S) K
Z = K I
N = S B
T = S (K (S I)) K
D = K Z
H0 = S (K T) (T N)
P = [n] n H0 D I
V6 = S (S S) (K R)
Choose(i,j,a,b,c) = i T (S V6 (K (K (K a)))) (j T D) (K b) c
Equal = [ij] Choose(i,j,Z,K,Z)
```

Use $N^i Z$ for the exact i-th coordinate label, including $N Z$ for one. The arity argument uses the project's ordinary [numeral](natural_numbers.py), which shortens one to I. Both representations act by repeating a function the requested number of times. We need one precise normal form for each coordinate. The arity is only used as an iterator.

The earlier [predecessor](number_steps.py) and [three-way choice](number_choice.py) have short proofs. We have `H0 p g →* g (p N)`, giving `P n` by expanding the iteration. Also `T a g →* g a`. Consequently `(T x) (T y) →* x y`. The two counts of T cancel in pairs. Write `E = S V6 (K u)`, so `E D →* I` and `E (T y) →* u`. A positive excess of T on the left reaches D applied to an argument and returns Z. With u = K (K a), applying the result to `K b` and c selects a, b or c for less, equal or greater. Thus Equal gives the two selectors K and Z.

### Two unbounded presentations

Let $b_0=S$, $b_1=K$ and $T_{k,w}=R(K^{k+1} b_w)$, with K iterated as a unary constructor. Write $L_i=N^i Z$. Use the point

$$
E_w(i,j)=C[C[L_i,T_{2i,w}], C[L_j,T_{2j+1,w}]] .
$$

Each is a closed SK normal form. The label and pair skeleton contains no subtree of the shape `R (K t)`. Row and column markers have different indices even when the coordinate values agree. For a successful common computation the [marker survival proof](closure_presentations.md) applies unchanged. Each finite input and reduction path has only finitely many marks. A surviving output marker must have come from an input marker of the same index, or the second presentation would return the wrong normal form. This proves the generation restriction. We make no assertion that every arbitrary table on an infinite set can be computed.

```text
F = [xy] C[x K,y R]
G = [xy] C[y K,x R]
Part(h) = Equal (x h K) (y h K) (x h) (z h)
TEST = [xyz] C[Part(K),Part(R)]
```

Here `Part` is a local abbreviation in the definition of TEST. These terms implement the two orientations of the splice and the coordinatewise test in both presentations. A point is passed whole, with no extra presentation parameter.

### Extract the two positions

```text
Double = [u] K (K u)
Base(i) = i Double S
Diag = [i] C[C[i,R (K Base(i))],C[i,R (K (K Base(i)))]]
Scan = [p] C[N (p K),p R (Diag (p K))]
Read = [p] C[p K K,p R K]
EXTRACT = [nh] Read (n Scan C[Z,h] R)
```

The expression `Diag` constructs the point with matching row and column in presentation 0. After k iterations, the state has label $L_k$ and the partial application of H to diagonal points 0 through k−1. This follows by the two projections of C and substitution. At k = n the second component is H applied to all n diagonal points. By the promise it reduces to $E_0(i,j)$. Read strips the markers, producing exactly $C[L_i,L_j]$. In particular the fixed arity-independent extractor works without an operation table or a bound on the size of the grid.

The observation uses a single input tuple in the mathematical sense. SK substitution may duplicate the computation. The step counts below include that duplication.

### Produce a canonical curried program

Here is the simpler of two constructions. In the equations for Build the name n in `Combine(n)` is supplied by Build.

```text
U = S (K K)
Gap(i,j) = i P (P j)
Proj = [ni] i K (Gap(i,n) U I)
Lift = [tfgx] t (f x) (g x)
Combine(n) = [ij] n Lift F (Proj n i) (Proj n j)
Build = [np] p Combine(n)
COMPILE = [nh] Build n (EXTRACT n h)
```

Use parentheses around any substituted abbreviation. For $i<j$, Gap counts positions strictly between i and j. Each application of U to a function inserts an ignored argument after its first input. Prefixing K inserts an ignored argument before any inputs. Proj therefore selects position i of n. Lift adds one common argument to two functions and passes the two results to t. After n iterations this feeds the two selectors on the same n inputs to F.

The normal form is particularly simple. Write $P_i=K^i(U^{n-1-i}I)$ and let $A(t)=S(K S)(S(K t))$. Then

$$
\text{COMPILE}\ n\ H\ \longrightarrow^*\ S(S(K(A^{n-1} F))P_i)P_j .
$$

Indeed `Lift t` reduces to A(t), and `A(t) f g` reduces to `S (S (K t) f) g`. This form has $34+11n-2(i+j)$ S and K leaves. Its contractions on normal points are one fewer. For the size count, F has 36 leaves, each A adds 5, each selector has $3n-2i$ or $3n-2j$ leaves and the outer skeleton adds 3. For the step count the outer skeleton consumes its first shared argument in 3 steps, the remaining shared arguments cost 5 each and applying F costs 37 excluding its two argument computations. The two selectors cost one less than their sizes. These counts sum to the stated expression.

### A direct construction with fewer instructions in the result

```text
W = S (K U)
Route = [nfij] i K (Gap(i,j) U (Gap(j,n) W f))
First = [t] t (K (P t U K)) I
Pick = [ni] i K (First Gap(i,n))
Switch = [nij] Choose(i,j,Route n F i j,Pick n i,Route n G j i)
DIRECT = [nh] EXTRACT n h (Switch n)
```

Both compilers receive H as an ordinary SK argument. In the second construction the extracted pair receives its handler directly. When $i\ne j$, set $a=\min(i,j)$, $b=\max(i,j)$ and choose $Q=F$ if $i<j$ and $Q=G$ otherwise. The result is

$$K^a\big(U^{b-a-1}(W^{n-b-1}Q)\big).$$

The three constructors ignore a parameter before, between or after the two selected ones. Each K adds one leaf and one contraction. Each U adds three of each. Each W adds five of each since `W f x →* U (f x)` takes two steps. F and G have 36 and 34 leaves and take 37 and 35 steps respectively on normal points. Hence the length is

$$|Q| + a+3(b-a-1)+5(n-b-1),$$

and application takes one more step than the length.

For $i=j$ the answer is a selector alone. With $t=n-i-1$ trailing parameters it is $K^i I$ if t is zero and $K^i(U^{t-1}K)$ otherwise. The first case costs $i+3$ leaves and $i+2$ steps, the second $i+3t-2$ of each.

These explicit normal forms depend only on n,i,j. They have the right behavior in either presentation, so one can substitute the result into the same compiler and recover the identical tree. Conversely different position pairs give different outputs on the diagonal, so their resulting normal forms differ. If the original program is not promised to be a splice operation, normalization of a compiled term alone gives no such guarantee about its source.

## Cost of learning the program

For the [worked example](../book/en/compiling-a-splice.md) use H = `[xyz] F (F x y) z`. The first and last arguments are selected. The term `DIRECT 3 H` reaches `U F` in 1,643 steps. The old program takes 64 steps per call and the new one 40. At 68 calls the new total is still 11 steps greater. At 69 calls it is 13 lower. The [cost proof](splice_costs.md) explains why the savings of 37 leaves and 24 steps in this example are the smallest possible for the stated translation of splice trees with at least three variable occurrences.

We also tested every ordered binary expression tree with one through six occurrences of x, y or z and with F at every internal node. Bind all three variables with the same `abstract` implementation. Give every source tree equal weight, **before** merging equivalent programs. There are $3^m\binom{2m-2}{m-1}/m$ trees of size m. The two compilers each produce nine different normal forms over the whole collection. Here are sums over source trees, counting the output once per source, without storage sharing.

| Quantity | Source | COMPILE | DIRECT |
|---|---:|---:|---:|
| Programs | 34,491 | 34,491 | 34,491 |
| S/K leaves | 7,391,216 | 2,172,933 | 915,859 |
| Contractions for one call per program | 4,124,275 | 2,138,442 | 935,018 |
| One-time compilation contractions | 0 | 47,493,762 | 59,207,052 |
| Programs both smaller and faster per call | — | 34,479 | 34,485 |
| First net saving, uses per program | — | 24 | 19 |
| Programs individually saving by use 100 | — | 33,930 | 34,482 |

The first net saving for a batch with uniform reuse is the least integer k with $\mathrm{prep}+k\cdot\mathrm{new}<k\cdot\mathrm{old}$. We retain each normalized program after one compilation. We count each S or K contraction equally, using leftmost outermost reduction of trees with no extra shortcuts. We count neither elapsed time nor shared graph work. One call uses (7,10), (8,11), (9,12) on each presentation. Costs match on the two, and are counted once. The cost proof shows why the actual label values make no difference on normal points.

These are results for this distribution of syntax and this translation. The six-occurrence expressions contribute 30,618 of the 34,491 trees. COMPILE makes the 12 shortest source trees slower. DIRECT ties six cases. An already specialized program can be much cheaper than compilation. If one has the original syntax tree, directly reading its endpoints is simpler than running either compiler. Here the compiler receives only a curried SK value and the arity. We separately establish the promise from the source grammar. The cost of establishing it for arbitrary input programs is outside this measurement.

## Checks

```sh
python3 -B research/splice_compiler.py
python3 -B research/splice_compiler.py --all
python3 -B research/splice_costs.py --all
```

The compiler test reads both textbook editions. It checks 162 splices and 1,458 applications of the three-input test on a three-by-three grid, including the case of three distinct values. It checks every ordered position pair for arities 1 through 12, 650 in total, comparing entire SK normal forms against independently constructed trees, repeating compilation and applying the result in both presentations. The input H in those 650 checks is the direct translation of a single splice of the specified positions. The default tree census stops at three occurrences. Full replay includes all 34,491 source trees and selected examples at arities 16, 32, 64 and 128. For arity 128 with i = 127 and j = 64, DIRECT uses 328,653 steps to produce a 284-leaf program. These wide examples have a two-million-step compilation budget. No exhausted call is classified as a negative answer.

The proof here is an external argument about the two SK reduction rules. Extraction, selection and production of the executable result occur in SK. There is no claim that the compiler can synthesize the proof of its own promise.
