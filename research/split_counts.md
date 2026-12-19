# Counting coprime splits and the price of excluding one choice

Suppose $N$ is supplied as $r\ge2$ pairwise coprime blocks $a_i>1$.
Allow each block to go to either side and multiply within each side to get
$L,R$. A hit means $m\mid L+R$ for a fixed divisor candidate $m\ge2$.
Identify a split with its reversal. When the blocks are the full prime powers
these are exactly the coprime factor pairs of $N$.

* $F$ counts hits among $2^{r-1}$ splits, including $1+N$.
* $P$ counts hits among $2^{r-1}-1$ proper splits, with both sides nonempty.

The answer changes by at most one. The minimum number of rational linear
counters can more than double.

| $m$ | Units $h$ | Solutions $s$ to $x^2=1$ | Counters for $F$ | Counters for $P$ |
| --- | ---: | ---: | ---: | ---: |
| 3 | 2 | 2 | 2 | 4 |
| 5 | 4 | 2 | 3 | 7 |
| 7 | 6 | 2 | 4 | 10 |
| 8 | 4 | 4 | 4 | 8 |

For $m=5$ the blocks of 66 and 154 have residues $(2,3,1)$ and $(2,2,1)$.
Replacing 3 by its inverse 2 preserves $F=2$. But $1+66$ fails and
$1+154$ passes, so the proper counts are 2 and 1.

## A block acts on a counting function

A nonunit block forces both counts to vanish. A prime dividing that block
and $m$ divides exactly one side, by pairwise coprimality. Otherwise
work in the multiplicative group $U$ of units modulo $m$. A hit means
$R/L=-1$ in $U$. Put the last block on the right. Each earlier block
can multiply the running ratio by $a$ or by $a^{-1}$.

The [SK program](split_counts.py) uses a selector for each unit.
Each multiplication is a closed SK term that permutes the selectors.
`Lit` and `Dark` select their first and second arguments respectively.
`ViewAdd` is Church addition. Brackets denote the project's SK abstraction.

```text
ForkSum = [a b g x t] ViewAdd (g (a x) t) (g (b x) Lit)
```

Here `a` acts by the block, `b` by its inverse. The first branch places
the block on the right. The second puts it on the left and turns the flag
on. The final function returns one if the flag is on and the ratio is
$-1$, zero otherwise. By induction on the remaining blocks, summing these
two disjoint choices counts all permitted completions. Starting at `Lit`
gives $F$. Starting at `Dark` gives $P$ because at least one block must
then go left. The [lesson](../book/en/primes.md#split-counts) expands
the two cases for modulus 5.

## A scan without listing splits

Count **oriented** assignments temporarily, starting with one way at
ratio 1. If $v(x)$ counts ways to reach ratio $x$, a new block updates

$$
v'(x)=v(xa)+v(xa^{-1}).
$$

Swapping sides proves $v(x)=v(x^{-1})$ after every full update.
Keep one count **per individual ratio** for each inverse pair, not
the sum over the pair. If the two lookups coincide, add that entry twice.
There are $t=(h+s)/2$ coordinates, where $h=|U|$ and $s$ counts the
fixed points of inversion. The inclusive result is $v(-1)/2$, since
each assignment and its reversal are distinct. In code we instead stop
one block early and read $v(-a_r)$ to fix the last block on the right.

Now $P=F-[N=-1\bmod m]$. The host tracks the product as a residue.
With fixed transition tables this takes $O(rt)$ count additions and
$O(t)$ integer counters, whose entries can grow to $r+1$ bits. This is
an arithmetic operation bound. The direct SK term above branches and
uses unary output. It does not cache this table.

## Exact linear dimension

A linear counter algorithm starts at a fixed rational column vector,
applies one fixed rational matrix per input residue and finishes with
a fixed linear functional. No extra mutable control is free in this
model. The minimum dimensions for $F$ and $P$ are respectively

$$
t\quad\text{and}\quad t+h.
$$

For the upper bounds use the full scan above. To track the product
linearly, add $h$ coordinates storing a single 1 in the current product
position. Each unit permutes them. A nonunit sends the whole vector to
zero. Read half the hit coordinate, subtracting the product coordinate
for $-1$ when proper splits are requested. This model counts neither
bits nor SK contractions. A residue variable with a nonlinear equality
test in ordinary code need not use $h$ physical counters.

For the lower bounds consider a table of answers indexed by prefixes
and suffixes. Any dimension-$d$ representation factors this table
through $d$ coordinates, so its rational rank is at most $d$. This is
the finite-rank approach to weighted automata, as in
[Carlyle and Paz](https://www.sciencedirect.com/science/article/pii/S0022000071800053).
The following small table suffices.

Index prefixes by $(a,i)$ and suffixes by $(b,j)$ with $a,b\in U$ and
$i,j\in\{0,1\}$. Write $a$ followed by $1+i$ copies of residue 1 and
similarly for $b$. Every word can use distinct prime blocks, by
[Dirichlet's theorem](https://arxiv.org/abs/0808.1408). Reserve disjoint
primes for the two sides of the table. The lower bound therefore holds
even under the promise of distinct prime blocks.

For just two residues the inclusive answer is

$$
C_{ab}=[ab=-1]+[a=-b].
$$

Each new residue 1 doubles this count. The correction
$D_{ab}=[ab=-1]$ stays fixed. Thus the proper table has entries

$$
4\cdot 2^{i+j} C_{ab}-D_{ab}.
$$

$D$ is a permutation matrix of rank $h$. Row $a$ of $C$ has its two
marks at $-a$ and $-a^{-1}$, possibly the same column. Inverse pairs
give equal rows and distinct pairs have disjoint support, so its rank
is $t$. In the two padding positions the vectors $(1,2)$ and $(1,1)$
are independent. Changing basis on both axes to send these vectors to
the two coordinate vectors splits the table into diagonal blocks
$4C$ and $-D$, with ranks adding to $t+h$. Omitting the correction
leaves rank $t$. This proves both minima.

## A gap in the possible hit rates

**For the inclusive count, the share $F/2^{r-1}$ is at most $3/8$,
exactly $1/2$, or exactly 1.** Here is an elementary concentration
argument. The broader setting is the
[Littlewood–Offord problem in groups](https://arxiv.org/abs/1707.01085).

Choose sides by independent fair choices. Reversal preserves a hit,
so this gives the same share. Ignore the nonunit case, where it is
zero. The ratio is a fixed unit times a product of independent choices
between 1 and $b_i=a_i^2$. Drop factors $b_i=1$.

* If all remaining $b_i$ square to 1, their product with random
  exponents 0 or 1 is uniform on the subgroup they generate. Indeed
  the map from binary choices to products is a homomorphism and all
  nonempty fibers have the same size. The subgroup size is a power of
  two. This includes the empty list.
* Otherwise take $b$ with $b^2\ne1$. With just one or two remaining
  factors the masses are multiples of $1/4$ and at most $1/2$, since
  toggling $b$ changes the product. With at least three factors take
  two others $c,d$. Among $1,b,c,bc$ a repeat requires $c=b$ or
  $c=b^{-1}$. Both cannot occur. Thus at most one value has multiplicity
  two and all others have multiplicity at most one. Allowing $d$ adds
  a translated copy of these four choices. The double entries cannot
  coincide since $d\ne1$. No value appears more than three times out
  of eight. Conditioning on every further choice keeps this bound.

For modulus 7 take four blocks $2,23,37,79$ of residue 2 and one block
13 of residue $-1$. Fix 13 on the right. If $k$ of the four go right,
the ratio is $-2^{2k-4}$. Since 2 has order 3, a hit requires $k=2$.
Exactly six of sixteen choices pass, attaining $3/8$. Without the
empty side the share is $6/15$, strictly between $3/8$ and $1/2$.
The gap cannot be transferred unchanged to the proper denominator.

## Reproduce

Run `python3 -B research/split_counts.py`. The host checks the two table
ranks by integer elimination for moduli 2 through 20. It compares the
scan and the gap with exhaustive proper sums in 7,462 cases (2 to 6
blocks, moduli 2 to 15). Two SK reducers replay 1,284 smaller calls,
plus the six interactive examples in both modes. `ForkSum` uses 80
S/K leaves before its arguments. For 100 distinct primes congruent to 2
modulo 5 the host scan gives $2^{98}$ proper hits. The squared residue
is $-1$ so half the choices pass, and $N=1$ modulo 5 excludes the empty
split from the hits. This large run uses the host scan alone.

The operators were designed by hand. The proofs are external mathematical
arguments. Neither the sample counts nor the rank experiments establish
priority or replace the proofs.

[Try the counter](https://tertiozhang.github.io/algebra-in-sk/#numbers/split-counts) · [Earlier common-divisor test](split_sums.md)
