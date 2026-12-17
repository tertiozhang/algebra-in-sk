# Can one divisor count identify all prime groups?

[Try five examples](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-scan) ·
[Program](prime_scan.py) · [Earlier two-input recovery](shared_primes.md) ·
[What triples alone reveal](prime_recovery.md)

## What can be observed?

Hide r labeled positive integers, with r ≥ 1. Each prime that actually
occurs has a nonzero row a of its exponents across the r positions.
We want the multiset of rows, ignoring only a simultaneous renaming
of primes. For example, in (6, 6, 6) two different primes have row
(1, 1, 1). Both copies must be recovered.

A question chooses nonnegative integer powers w and returns one exact
integer, the number of positive divisors of the powered product.

$$
D(w) = \tau\left(\prod_i x_i^{w_i}\right)
     = \prod_{a\ \text{with repetitions}} (1+a\cdot w).
$$

Each prime offers independent choices of exponent from zero through
its exponent in the product. The model permits no direct inspection of
the inputs. We count distinct questions. A single integer answer may
contain many bits.

| Promise | Worst-case number of questions to recover all rows |
|---|---|
| A finite upper bound on each exponent is given, at least 1 | 1 |
| No bound, second question may depend on the first answer | 2 |
| No bound, entire list of questions must be fixed in advance | No finite list suffices |

The last two statements already differ for **one** hidden integer.
The proofs here are ordinary mathematics. The program searches for
short weights on squarefree inputs, runs the three-input decoder in SK
and checks the general adaptive construction separately in Python.

## When a fixed question works

For a finite list of possible rows use the integer `1 + a·w` as the
marker of row a. The following conditions are equivalent.

1. The answer determines every multiset of the listed rows.
2. The markers are multiplicatively independent.
3. The matrix whose columns are the prime exponent vectors of the
   markers has full column rank over the rationals.

Indeed the vector of prime exponents of the answer equals this matrix
times the vector of row counts. Clear denominators in a nonzero kernel
vector, then separate positive and negative parts. These are two
different legal multisets giving the same answer. Conversely any
collision gives a kernel vector by subtraction. Every finite multiset
is realizable by assigning a fresh prime to each copy of a row.

Distinct markers alone are insufficient. For two squarefree inputs
the weights (1, 2) give markers 2, 3 and 4. One prime in both positions
and two distinct primes in the first position both return 4.

For background on the related number-theoretic problem of multiplicative
dependence of polynomial values, see Marley Young,
[On multiplicatively dependent vectors of polynomial values](https://arxiv.org/abs/2402.13704).
That work concerns counting dependent values. The bounds below concern
this particular divisor-query model. No priority claim is intended.

## Shortest squarefree questions

A row is now a nonempty set of positions. All markers lie between
2 and W+1, where W is the sum of the powers. Thus the number of primes
at most W+1 must be at least $2^r-1$. In particular the amount of
arithmetic is not bounded by the number of questions.

| Inputs | Least W | All minimizers up to permutation | Sorted positive tuples checked through W |
|---:|---:|---|---:|
| 2 | 5 | (1, 4) | 6 |
| 3 | 22 | (4, 6, 12) | 314 |
| 4 | 70 | (2, 10, 18, 40), (12, 16, 18, 24) | 45,237 |

**Search certificate.** A zero weight loses a singleton. Repeated
weights confuse two singletons. Use increasing weights and increasing
total. For every prefix test its nonempty subsets. If two markers
coincide, or the union of their prime factors is smaller than the
number of columns, the current columns are dependent forever.
Appending a weight leaves those columns unchanged. Discard the whole
branch. The loop also leaves enough weight for a strictly increasing
tail. As a control, `shapes` enumerates all sorted positive tuples
including ties and runs the tests only on completed tuples.
The table reports this control count.

At each first surviving total, **every** survivor has a triangular
certificate. Find a prime dividing only one remaining marker. Its
valuation in the answer divided by its valuation in that marker gives
the multiplicity. Divide out that many copies of the whole marker
and continue. Getting stuck would require a rank test. It would not
prove dependence. All survivors here finish. This certifies the exact
minima for arbitrary multiplicities of squarefree rows. Separately,
the program tests every way of using each row zero or one times for
each winning tuple. The cost optimized is W, without a claim of
optimal running time, maximum exponent, answer size or SK term size.

### How the search narrowed down the three-input case

Among the 314 tuples through W = 22, repeated markers eliminate
135. Of those left, 178 use at most six different prime factors
across all seven markers. The single remaining tuple gives seven
different prime markers.

| Positions occupied | x | y | xy | z | xz | yz | xyz |
|---|---:|---:|---:|---:|---:|---:|---:|
| Marker | 5 | 7 | 11 | 13 | 17 | 19 | 23 |

Each column names the **exact** set of positions. For example
(6, 10, 15) has markers 11, 17, 19, whereas (6, 10, 14) has 5, 7,
13, 23. The corresponding answers are 3,553 and 10,465. One can
check these counts without constructing either powered product.

```text
Ask  := [d] d 4 6 12
Scan := [n h] h (Order 5 n) (Order 7 n) (Order 11 n) (Order 13 n)
                (Order 17 n) (Order 19 n) (Order 23 n)
Show := [u v x a b c d e f g] u (a v x) (b v x) (c v x) (d v x)
                                (e v x) (f v x) (g v x)
```

`Order` is the [earlier SK valuation term](common_primes.md).
The host compiles the input rows into a closed divisor-counting term
d. The SK expression `Scan (Ask d) (Show emit f x)` returns seven
Church readings. `Ask` has 113 leaves, `Scan` 3,326 and `Show` 701,
excluding the input. Duplicating the answer expression in a tree
reducer may repeat work. The single query counts one distinct weight
vector. The browser multiplies the recovered markers to display the
answer. Python also checks the answer directly against factorization
of the powered product.

| Input | Answer | SK contractions with readout |
|---|---:|---:|
| (6, 10, 15) | 3,553 | 576,992 |
| (6, 10, 14) | 10,465 | 1,710,441 |
| (6, 6, 6) | 529 | 86,041 |
| (6, 3, 1) | 55 | 13,025 |
| (1, 1, 1) | 1 | 3,667 |

The two largest replays exceed the usual 500,000 steps. This experiment
allows 2,500,000 for the combined term. An exhausted budget is unknown.
The same weights on (8, 1, 1) and (1, 1, 2) give 13 in both cases.
The first input violates the promise.

## One question with bounded exponents

Let B ≥ 2 be strictly greater than every row entry. Give a row its
base-B index d, with the first coordinate least significant, so
$1 \le d \le B^r-1$. Put $M=\operatorname{lcm}(1,\ldots,B^r-2)$,
using 1 for an empty list. Choose $w_i=M B^{i-1}$, indexing from 1.

The markers $1+Md$ are pairwise coprime. A common prime factor for
two indices would be coprime to M and divide their difference, whose
absolute value is at most $B^r-2$ and hence divides M. This is
impossible. Repeated exact division by each **whole** marker recovers
its multiplicity without factoring the answer. Reading the base-B
digits gives the original row. The empty multiset and one nonempty
row show that zero questions do not suffice.

## Two adaptive questions without a bound

Ask for B = D(1,…,1). If B = 1, all inputs are 1. Otherwise every row
entry is less than B because its row contributes one plus the row sum
to this product. Use the preceding bounded construction as the second
question. The least common multiple may be enormous. The earlier
[two-input polynomial encoding](shared_primes.md) offers a different
tradeoff. Neither method permits a fixed upper bound on the second power.

## Why every finite fixed list fails

It suffices to vary only the first input. Write the chosen first
powers as $w_1,\ldots,w_k$ and their maximum as W. Ignore trivial
lists with no positive power. Allow each exponent from 1 through N
to occur any number of times on different primes of the first input.

Stack the prime exponent vectors for all k answers. An unknown
multiplicity for exponent a contributes one column consisting of
the vectors of $1+w_j a$ for all j. The matrix has N columns and
at most $k\,\pi(1+WN)$ rows, where π counts primes. Since
$\pi(x)/x\to 0$, for sufficiently large N there are fewer rows
than columns. The integer-kernel argument above gives two valid
inputs with identical transcripts.

For completeness, fix a cutoff y and take the product of all primes
through y. In each complete period of that length the fraction of
integers coprime to this product is $\prod_{p\le y}(1-1/p)$.
All primes above y must be among those survivors. The reciprocal
of that fraction is at least the harmonic sum through y by expanding
the geometric series. Letting the number of periods tend to infinity
and then y tend to infinity proves the zero-density assertion.

For example, the exponent multisets (1, 8, 12) and (2, 2, 25) both
give 234 and 1,275 at powers 1 and 2. This particular collision
only defeats those two questions. The proof above handles every
fixed finite list, even one chosen by a different strategy.

## Reproduction

Run `python3 -B research/prime_scan.py`. In addition to the search and
five examples, two reducers check all 36 multisets of at most two
three-position rows. The host adaptive test covers every input from
1 through 24 for one position, 1 through 8 for two and 1 through 4
for three, plus both fixed-query witnesses. These checks are finite.
The proofs are external to SK. The decoder was designed explicitly
and compiled by bracket abstraction. The weight tuples are search results.
