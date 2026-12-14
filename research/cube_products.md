# Why a count of cube products can jump from eight to ten

[Try the eight hands](https://tertiozhang.github.io/algebra-in-sk/#numbers/cube-products) · [SK and checks](cube_products.py) · [First lesson](../book/en/natural-numbers.md#cube-products)

Choose a subset of the **positions** in a list of positive integers.
Use each at most once. Count the empty selection, whose product is 1.
Write $C$ for the number of choices with a perfect cube as product.

| Cards | How the choices work | $C$ |
|---|---|---:|
| 2, 16, 54, 8, 27 | Take all or none of the first three. Choose each of 8 and 27 freely. | 8 |
| 2, 16, 54, 128, 8 | Among the first four, take none or any three. Choose 8 freely. | 10 |
| 2, 16, 54, 128, 250 | Take none or any three. | 11 |

All three hands have five cards and just one independent check. Each
card is a cube or twice a cube. **Nine is impossible for any five cards
with one independent check**, even if their prime factors look quite
different. Excluding the empty selection subtracts one from every count
and from both ends of every gap.

## Statement and background

For every prime occurring in the list, record its exponent in each
card modulo 3. Let $r$ be the rank of this matrix over $\mathbb F_3$.
It counts independent checks, which can be fewer than the primes.
A selection is a vector $x\in\{0,1\}^n$. A product is a cube exactly
when the selected columns sum to zero. The coefficients of a general
linear relation modulo 3 might include 2, which would use a card twice.
This is where [the square method](square_subsets.md#generate-the-selections-once-each)
stops working.

For $n\ge 2r$ put $m=n-2r$ and $L=2^m$. We obtain the following.

1. $C\ge L$. In particular $2r+1$ cards force a nonempty cube.
   Two copies of each of $r$ distinct primes show sharpness.
2. Either $C=L$ or $C\ge 5L/4$. For $r\ge1$ and $m\ge2$ both
   endpoints are attained.
3. At $C=L$ every successful selection is a union of some of $m$
   disjoint **odd-sized** blocks of positions. Every such union works.
   Positions outside the blocks are always skipped.
4. If no card is a cube and $n>3r$, only the second alternative
   survives. In particular for $n=3r+1$, $r\ge1$, the exact minimum
   without cube cards is $5\cdot 2^{r-1}$.

The first statement is classical zero-sum theory. See
[Olson (1969)](https://doi.org/10.1016/0022-314X(69)90021-3) and the
restricted-variable polynomial approach of
[Clark, Forrow and Schmitt, section 4.1](https://arxiv.org/pdf/1404.7793#page=10).
[Chang, Chen, Qu, Wang and Zhang, Theorem 8](https://arxiv.org/pdf/1101.4492#page=5)
already prove the disjointness and number of minimal zero-sum
subsequences at equality for odd-order groups without zero terms.
Cube cards are zero terms and each doubles the count independently.
Our argument below extracts the gap and the parity of the blocks from
the same calculation. Treat this as a proof draft for review. We make
no claim of priority.

## A Boolean support lemma

Let $F$ be a function on $\{0,1\}^n$ with values in $\{0,1\}$, with
$F(0)=1$, represented by a polynomial of degree at most $d\le n$
over a field of odd characteristic. Put $L=2^{n-d}$. We prove that
if fewer than $5L/4$ inputs give 1, then exactly $L$ do, with the
block structure in statement 3, using $n-d$ blocks.

**First, a lower bound for any nonzero function of degree at most $d$.**
Replace positive powers of each variable by its first power. In the
resulting multilinear polynomial choose a monomial of highest degree
$e$ with nonzero coefficient. Fix all variables outside it. Its
coefficient stays unchanged, since no larger monomial can contain it.
For each fixing, the alternating sum over the remaining $e$ variables
equals that coefficient. Indeed, a term missing any of these variables
cancels in pairs. Each fixing therefore has at least one nonzero
evaluation. This gives at least $2^{n-e}\ge L$ nonzero inputs. The
argument also applies to differences of functions.

**Nearly all slices have just one solution.** Assume the support has
size $L+E<5L/4$. The highest degree must equal $d$, since a smaller
degree would give at least $2L$ solutions. Split the variables into the
chosen monomial's $d$ positions $a$ and the other $n-d$ positions $b$.
Every fixed $b$ gives the same nonzero field element

$$
K_0=\sum_{a\in\{0,1\}^d}(-1)^{d-|a|}F(a,b).
$$

Here $|a|$ counts the selected positions. At most $E$ of the $L$
slices have more than one solution. On the remaining **more than
three quarters** of the slices write $a(b)$ for the unique solution.
The sign $(-1)^{d-|a(b)|}$ is the same on all of them.

**A unique output must copy an input or be constant.** For each $i$
among the first $d$ positions define

$$
h_i(b)=K_0^{-1}\sum_a(-1)^{d-|a|}a_iF(a,b).
$$

It equals $a_i(b)$ on every unique slice. The sum extracts the
coefficient of the full $a$ monomial in the multilinearization of
$a_iF$, whose degree is at most $d+1$. Hence $h_i$ is affine in $b$.
If two coefficients were nonzero, then fixing all other inputs and
varying those two would give at least three distinct values among
$u,u+v,u+w,u+v+w$. For $v\ne w$ use the first three, and for $v=w$
use the first, second and fourth since $2v\ne0$. At least a quarter
of the inputs would have a value outside $\{0,1\}$. This contradicts
uniqueness on more than three quarters. With at most one nonzero
coefficient, both possible outputs must be Boolean. Each $h_i$ is
therefore constant, a copy $b_j$ or a complement $1-b_j$.

**The graph has low degree.** Let $G$ be the indicator of $a=h(b)$.
The parity of $|h(b)|$ is constant on more than half the inputs. If a
variable $b_j$ controlled an odd number of output positions, flipping
it would pair opposite parities. So it controls an even number $k_j$.
For each such group replace complemented outputs by $z_i=1-a_i$
and ordinary copies by $z_i=a_i$. The indicator of all the required
equalities in that group is

$$
(1-b_j)\prod_i(1-z_i)+b_j\prod_i z_i .
$$

The degree $k_j+1$ part cancels since $k_j$ is even. When $k_j=0$
the expression is 1. A fixed output costs one linear factor. Taking
the product over all groups and fixed outputs gives $\deg G\le d$.

**No exceptions remain.** Write $B$ for the number of slices with
multiple solutions. The two indicators agree on every other slice.
Those $B$ exceptional slices contain $B+E$ solutions of $F$ and $B$
points of the graph. Thus the support of $F-G$ has size at most
$E+2B\le3E<L$. The initial bound forces $F=G$ everywhere.
Since $F(0)=1$, the graph passes through the origin, ruling out
complements and fixed ones. Each free input controls itself and an
even number of copies. These are the required odd blocks.

## Applying the lemma

Choose $r$ independent rows of the exponent matrix and call the
associated linear forms $\ell_1,\ldots,\ell_r$. Over $\mathbb F_3$
the indicator of a cube product is

$$
F(x)=\prod_{i=1}^r(1-\ell_i(x)^2).
$$

It has degree at most $2r$ and takes value 1 at zero. The lemma proves
statements 1–3. Two copies of each basis vector together with $m$
zero columns attain $L$. To attain $5L/4$, use four copies of the
first basis vector, two of each remaining one and $m-2$ zero columns.
The first four contribute five choices and the remaining zero columns
contribute $2^{m-2}$.

If no card is a cube, no singleton can be a block. Equality requires
$n\ge3m=3(n-2r)$, or $n\le3r$. At $n=3r+1$ take four copies of the
first basis vector and **three** of each remaining one. There are
$5\cdot 2^{r-1}$ choices, meeting the improved bound. Multiplying
individual cards by distinct suitable cubes makes the cards distinct
without changing their exponent columns. For example the seven
noncubes $2,16,54,128,3,24,81$ have ten choices, including the empty
one. The first four give five and the last three give two.

The lemma also applies to an odd prime exponent $p$ by replacing
squares in the indicator by powers $p-1$ and $d$ by $(p-1)r$.
The finite experiments below concern cubes. The proof uses odd
characteristic in both the affine and the parity arguments.

## SK implementation

The host supplies the exponent residues. The examples require only
two dials, for 2 and 3, after cube factors are removed. A dial selects
one of three arguments. Each turn advances that selection cyclically.
Use left association and eliminate brackets by SK abstraction.

```text
I := S K K       B := S (K S) K      N := S B
0 := K I         1 := I              Add := B S (B B)
Home := [a b c] a
Turn := [u a b c] u b c a
X := [f x y] f (Turn x) y
Y := [f x y] f x (Turn y)
Move a b := B (a X) (b Y)
Start := [x y] x (y 1 0 0) 0 0
Either := [v f x y] Add (f x y) (v f x y)
```

`Start` reads 1 only at the two home positions. A card with coordinates
$a,b$ acts on a reader by `Move a b`. For a fixed subset, apply its
moves to `Start`. For a count, fold `Either v` for every card instead.
Finally supply `Home Home` and read the Church numeral. The same SK
term for the card can thus take an operation as input and return an
operation. The reference SK count branches over the choices. We do not
assume that ordinary tree reduction shares repeated subcomputations.

**Finding the switches without enumerating the successful choices.**
The host keeps a count and one least mask for every reachable residual
sum. Process positions from low to high. A new column $v$ translates
all current sums by $v$ for the take branch and preserves them for
the skip branch. This needs at most $3^r$ states per layer. Earlier
witnesses are smaller than all new masks, and translation is injective.
If $-v$ was reachable, adjoining the new position to its least witness
gives the least zero-sum mask ending there.

At equality, a block is found precisely at its last position. Indeed,
any valid selection ending there contains the entire block, and adding
unrelated blocks only increases its mask. Every other position either
belongs to an unfinished block or is always skipped. The host compiles
these blocks into a pure SK selector. For the first hand it reduces to
the following interface, with `K` for take and `K I` for skip.

```text
Pick := [u v w h] h u u u v w
```

There are no tests inside this generator. Every choice of its inputs
works exactly once. The positions used for the switches may change if
the cards are reordered. The disjoint blocks themselves are the
inclusion-minimal nonempty solutions.

## Reproduction

Run `python3 -B research/cube_products.py` from the project root.

- All 24,309 nonempty multisets of at most eight columns in
  $\mathbb F_3^2$ are checked up to permutation. Direct multiplication
  of the representatives $2^a3^b$ checks the count and, at equality,
  the entire set of unions. Among cases with $n\ge2r$, 1,136 attain
  $L$ and 1,824 attain $5L/4$. These counts are over column multisets.
- Explicit constructions for ranks one through five check the two
  bounds with and without cube cards. Cases with 32 free choices use
  the host counts and witnesses, without generating billions of masks.
- For eight hands the SK tests check all 496 individual selections,
  eight counts and 15 switch settings. Both the native and Python
  paths give 519 results, with at most 25,372 contractions per call.
  Budget exhaustion at 500,000 would remain unknown.
- `node research/check_symbols.js` replays the public examples. The
  operators and mathematical argument were constructed by hand.
  The program computes the counts and discovers the concrete switches.
  Its finite tests do not prove the support lemma.
