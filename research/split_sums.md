# How many coprime splits determine the gcd of all split sums?

Take $r\ge3$ given, pairwise coprime integers $a_i>1$ with product $N$.
Put whole blocks on two nonempty sides, multiply on each side, and add the
two products. Count a reversal just once. When the blocks are the full
prime powers of $N$, these are exactly the proper coprime factor pairs
(the two sides are complementary [unitary divisors](https://acta.bibl.u-szeged.hu/13936/1/math_022_fasc_003_004_223-233.pdf)).
With coarser blocks only the allowed splits count.

**One short plan.** Leave each of the first $r-1$ blocks alone in turn.
Then put the first two on one side against all the others. The gcd of these
$r$ sums equals the gcd $G$ of all $2^{r-1}-1$ sums. In fact

$$
G=\gcd(N+1,a_1^2-1,\ldots,a_r^2-1).
$$

For $546=2\cdot3\cdot7\cdot13$, the four singleton sums are
275, 185, 85 and 55. Their gcd is 5. Replace 55 by $6+91=97$ and the
gcd drops to 1, the true answer. With just two blocks 2 and 3, the only
proper sum is 5 and the formula gives 1. The third block matters.

## Why it works

Let $d>1$ divide all the selected sums. Either side of any split is
coprime to the other, so even one sum is coprime to $N$. Every block
and every side is thus a unit modulo $d$. For a left product $x$,

$$
x+N/x\equiv0\pmod d\quad\Longleftrightarrow\quad x^2\equiv-N\pmod d .
$$

The left choices $a_1,a_2,a_1a_2$ force $(-N)^2=-N$ modulo $d$.
An invertible idempotent is 1. All the first $r-1$ squares are now 1
and so is the last, since $N^2=1$. Conversely, if $N=-1$ and every
block squares to 1 modulo $d$, every left product squares to 1. This
proves equality of the sets of common divisors, including composite
divisors and trivially 1. For example $255=3\cdot5\cdot17$ gives
88, 56 and 32 with gcd 8. Requiring each block to be $1$ or $-1$
modulo 8 would incorrectly exclude both 3 and 5.

## Exactly which fixed plans work?

Keep the last block on the right. A split is a nonempty subset $A$ of
the first $r-1$ positions. Give it the row
$R_A=(1,[1\in A],\ldots,[r-1\in A])$. For a nonempty family of rows,
take the gcd of the absolute determinants of all square submatrices of
size $r$, with value 0 for no such matrices or only zero determinants.

**Criterion.** The plan gives the correct gcd on every allowed input
exactly when this number is 1. In particular an $r$-row plan works
exactly when its determinant is $\pm1$. Taking all singleton splits
gives absolute determinant $r-2$ (subtract the first $r-1$ rows from
the last). Four singleton splits already fail.

For sufficiency, work modulo a common divisor $d>1$ of the chosen sums.
Use $z_0=-N^{-1}$ and $z_i=a_i^2$ for $1\le i<r$. The test for $A$
says that the product of the $z_j$ raised to their respective row entries
is 1. The same holds for any integer combination of rows, since all
$z_j$ are units. For a square submatrix with determinant $D$, its
adjugate times the submatrix is $D I$. Hence each coordinate vector
multiplied by $D$ is such a combination. Bézout applied to all the
determinants gives every coordinate vector. Thus each $z_j=1$.

For necessity choose a prime $\ell$ dividing every determinant (take
2 if they all vanish or there are too few rows). The rows have rank
less than $r$ over the field modulo $\ell$. Choose a nonzero column
$c$ in their common kernel, represented by entries from 0 to $\ell-1$.
We need a prime $q$ for which the square $\omega=4$ has order $\ell$.
Use $q=5$ for $\ell=2$. For odd $\ell$ take any prime divisor of
$2^\ell-1$. Then 2 has order $\ell$ because this order divides the
prime $\ell$ and cannot be 1. Squaring preserves that odd order.

Prescribe the following nonzero residues modulo $q$.

$$
a_i\equiv 2^{c_i}\ (1\le i<r),\qquad
a_r\equiv-\left(\omega^{c_0}\prod_{i<r}a_i\right)^{-1}.
$$

[Dirichlet's theorem on primes in arithmetic progressions](https://arxiv.org/abs/0808.1408)
lets us choose distinct primes for the blocks even when residues repeat.
Now $z_j=\omega^{c_j}$. Every chosen row passes modulo $q$, but some
coordinate differs from 1. The short plan above implies that some
proper sum must fail. This constructs a counterexample even with prime
blocks.

## Even a choice tailored to the input can require r sums

For $13,17,31$ the sums are 540, 420 and 252. Each pair has gcd
60, 36 or 84, while all three give 12. There is such a hard input
for **every** $r\ge3$.

Consider every possible family of $r-1$ rows. For each family choose a
different odd prime $\ell$. Each family has a nonzero kernel vector
modulo its prime simply by the number of rows. The construction above
gives a separate $q$ for each family. These $q$ are distinct since the
order of 2 modulo each is the assigned $\ell$. For each block position
combine its prescribed residues by the Chinese remainder theorem.
They give a unit modulo the product of the $q$. Use Dirichlet again to
get one list of distinct primes meeting **all** prescriptions at once.

Every family of $r-1$ sums on this same list has an extra common divisor
missing from some other sum. A smaller successful family could be enlarged
to $r-1$ without changing its gcd, which is impossible. The lower bound
concerns certificates formed by taking the gcd of selected sums. Direct
calculation from the blocks can avoid forming any split sums at all.

## A divisibility question as an SK fold

For a specified $m\ge2$, encode a remainder as an $m$-way selector.
An input block is itself a closed SK term acting by multiplication on
these selectors. With `z` the selector for 1, `e` the test for 1 and
`h` the test for $-1$, bracket abstraction gives

```text
Step = [z e a g r] e (a (a z)) (g (a r)) Dark
Test = [z e h l] l (Step z e) h z
```

Here `Dark = S K` selects the second branch. The list `l` folds
actions into a function of the running remainder `r`. A failed square
test discards the rest. Otherwise `g` receives the updated remainder.
The host builds the action tables and supplies valid input lists. SK
checks divisibility by the specified divisor. It neither discovers the
blocks nor computes the gcd in that call. Encoding cost depends on $m$.

**Minimum semantic states.** For fixed $m$ let $U$ be the set of
residues squaring to 1. A deterministic one-pass machine on the promised
lists needs exactly $|U|+1$ states. Store the current product in $U$
(initially 1), or enter an absorbing rejection state if a block fails.
Accept precisely product $-1$. To see necessity, for each $u\in U$
use a three-prime prefix with residues $u,1,1$. Use one further prefix
starting with a prime dividing $m$, followed by two fresh primes of
residue 1. Appending a fresh prime of residue $-u$ accepts exactly the
prefix for $u$. Dirichlet supplies all the primes in unit classes and
we can avoid every previously used prime. All comparisons respect the
promise. Thus the prefixes need different states, five in total for
$m=8$. This counts distinguishable streaming states, not SK syntax
or storage used by the reducer.

## Evidence and scope

Run `python3 -B research/split_sums.py`. For 990 pairwise coprime
tuples of lengths 3 through 6 from the listed twelve blocks the host
compares exhaustive sums, the short plan and the formula. Two reducers
check 3,960 answers at moduli 2, 3, 5 and 8. The largest of those runs
takes 1,432 contractions. A separate list of 64 primes (2 and 63 primes
congruent to 1 modulo 3) passes at modulus 3 in 9,921 contractions,
covering $2^{63}-1$ splits by the proof. No such enumeration was run.

The host also counts 28 of the 35 four-row plans at $r=4$ and 1,837 of
3,003 five-row plans at $r=5$ with absolute determinant 1. These are
labelled plans. The proofs above are mathematical arguments written
outside SK. The program and the choice of questions were designed by
hand. The finite runs check the implementation. No priority claim is
made.

[Lesson](../book/en/primes.md#split-sums) · [Interactive examples](https://tertiozhang.github.io/algebra-in-sk/#numbers/split-sums)
