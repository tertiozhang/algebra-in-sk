# Reversing a digit string and counting its remainders

[Experiment](digit_weights.py) · [First lesson](../book/en/primes.md#digit-weights) · [Swap the digits](https://tertiozhang.github.io/algebra-in-sk/#numbers/digit-neighbors)

Let $r\ge2$ be an integer, $p\ge4r-1$ a prime, and $C(t)=\binom{2t}{t}$.
Set $Q(n)=C(n)C(2rn)$. Call a nonnegative integer **live** if $p$ does
not divide $Q(n)$. We prove two statements for this family.

1. **Reversal.** Reversing the base-$p$ digits preserves $Q(n)$ modulo
   $p$ for every $n$ exactly when $p=4r-1$. Otherwise two digits suffice
   to witness a change.
2. **Distribution.** Every nonzero residue occurs. Among live inputs
   $0\le n<X$, the fraction giving any specified nonzero residue tends to
   $1/(p-1)$ as $X$ tends to infinity. Both $r$ and $p$ are fixed in
   this limit. The proof includes a reproducible finite check of 68
   parameter pairs for $p<53$.

For $r=3$, reversing the digits 4 and 2 in base 11 interchanges 46 and
26. Both give remainder 7. Reversing 1 and 3 in base 13 interchanges
16 and 40. Their remainders are 0 and 10.

## A carry with a multiplicative contribution

[Lucas's congruence](https://www.cecm.sfu.ca/organics/papers/granville/paper/binomial/html/node2.html)
gives $C(n)\equiv\prod_d C(d)\pmod p$ over the digits of $n$, with
a zero factor if doubling a digit carries. Indeed, in the latter case the
first such carry makes the corresponding digit of $2n$ smaller than
that of $n$. Apply the same rule to $2rn$.

Put $m=2r$ and $h=(p-1)/2$. From the units place, let $j$ be the
incoming carry when multiplying by $m$. For digit $d$ write

$$
md+j=pi+b,\qquad 0\le b<p.
$$

Start at $j=0$. The step is live exactly if $d,b\le h$, and then $i<r$
since $mh+r-1=rp-1$. The next carry is $i$. If the word ends, the
remaining carry contributes $C(i)$ from the last digit of $mn$.
Include it immediately and cancel the previous one. The step weight is

$$
w(j,d)=C(d)C(b)\frac{C(i)}{C(j)}\pmod p.
$$

All denominators are units. Multiplying these weights telescopes to the
full answer. An invalid step makes the answer zero. A digit 0 **resets**
any live carry to 0 with weight 1. Consequently $Q(pn)\equiv Q(n)$,
and any two words separated by a zero have multiplicative residues.
This also handles zeros lost in reversing an integer.

Each carry $i<r$ is accessible by the single digit
$e_i=\lceil pi/m\rceil$. Indeed $e_i\le h$ follows from $pi\le mh$,
and the new digit $me_i-pi$ lies between 0 and $m-1\le h$.
For a fixed $d$, all live transitions have the same outgoing carry.
The range of $md+j$ has span $r-1$ and cannot meet two distinct intervals
$[pi,pi+h]$. This is the [neighbor rule](digit_neighbors.md).
It allows a local weight to depend on the current digit and its right
neighbor, with an extra 0 at the right edge.

## Reversal is exact at just one prime

If $p=4r-1$, the live digits from every state are precisely $2i$
for $0\le i<r$. Indeed $m(2i)+j=pi+i+j$, with $i+j\le2r-2$.
For an odd digit $2i+1\le h$ the remainder $i+j+m$ exceeds $h$
and is below $p$. So words containing an odd or oversized digit
give zero in either direction.

For a live word with digits $2i_1,\ldots,2i_s$ from low to high, put
$i_0=i_{s+1}=0$. The formula becomes

$$
Q(n)\equiv\prod_{k=1}^s C(2i_k)
          \prod_{k=0}^s C(i_k+i_{k+1})\pmod p.
$$

Reversal preserves both products. This explains why a symmetric
answer can come from individually asymmetric weights.

Otherwise $p\ge4r+1$. From state 0 the digit 1 stays at 0 with weight
$2C(m)$. From state 1 it goes to 0 with weight $C(m+1)$, interpreted
as zero on failure. Compare the two orders of 1 and $e_1$. Their
common factor $w(0,e_1)$ is nonzero. The remaining factors differ since

$$
\frac{C(m+1)}{2C(m)}=\frac{2m+1}{m+1}\not\equiv1\pmod p.
$$

In particular, when $p=4r+1$ the numerator on the right vanishes.

## Why all nonzero residues occur

Let $G$ be the set of live word residues. This is a subgroup of
the nonzero residues under multiplication. It contains 1, is closed by
the zero separator, and is finite. For every live edge, the two words
with digit lists $(e_j,d)$ and $(e_j)$, written low first, have ratio
$w(j,d)$. Thus every weight is in $G$, and conversely the weights
generate $G$. It suffices to prove that these weights generate all
nonzero residues. Counting live inputs alone would not prove this.

### Small primes

Here is the full finite part for $7\le p<53$. Take every
$2\le r\le\lfloor(p+1)/4\rfloor$ and let $W$ be the set of weights.
The table gives the largest, over these $r$, of the first exponents
$k$ at which the set of products of $k$ elements of $W$ has size
$p-1$. The sizes cannot decrease because $1\in W$.

| $p$ | 7 | 11 | 13 | 17 | 19 | 23 | 29 | 31 | 37 | 41 | 43 | 47 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $k$ | 5 | 4 | 3 | 3 | 3 | 3 | 3 | 2 | 2 | 2 | 2 | 2 |

The function `small_certificate` in [the script](digit_weights.py)
also recomputes $W$ using Lucas on whole words, independently of the
carry calculation. A standalone version of the finite proof follows.

```python
from math import comb
for p in (7,11,13,17,19,23,29,31,37,41,43,47):
    for r in range(2,(p+1)//4+1):
        def C(t):
            return comb(2*t,t) % p
        W = set()
        for j in range(r):
            for d in range((p+1)//2):
                i,b = divmod(2*r*d+j,p)
                if b <= p//2:
                    W.add(C(d)*C(b)*C(i)*pow(C(j),-1,p) % p)
        A = {1}
        for _ in range(5):
            A = {x*y % p for x in A for y in W}
        assert len(A) == p-1
```

### Adjacent carries for $p\ge53$

Write $R_t=(2t-1)/t$ for $1\le t\le h$. We have
$C(t)/C(t-1)=2R_t$. Suppose

$$
t\equiv j-pi\pmod m,\qquad 1\le j<r,\quad 0\le i<r.
$$

Then $d=(t+pi-j)/m$ is an integer in $[0,h]$. Indeed the numerator
is greater than $-m$ and less than $rp=mh+r$. Compare the two
incoming carries $j-1,j$ at this same digit. They give $t-1,t$ with
the same outgoing carry $i$, hence $R_t/R_j\in G$.

Put $S=\{-pi\bmod m:0\le i<r\}$. Consecutive translates $S+j$
overlap. Otherwise a set of $r$ points on a cycle of size $2r$ with
no adjacent pair would alternate, whereas $S$ contains both parities.
The overlaps have representatives in $[1,h]$. In fact $h\ge m$
except at $p=2m-1$, when the translates used here avoid 0.
Starting at $R_1=1$, this proves that $R_t\in G$ whenever $t\bmod m$
lies in the union of $S+j$ for $1\le j<r$.

The exact exceptions to this coverage are

| $p\bmod m$ | Possibly missing $t\bmod m$ |
|---|---|
| $1$ | $r,r+1$ |
| $-1$ | $m-1,0$ |
| other | none |

For the first two lines, list the translates. For the last line, a
miss would leave $r-1$ consecutive positions free of $S$. The remaining
$r+1$ consecutive positions contain $S$ but cannot have both endpoints
in $S$, since they differ by $r$ and $S$ has no antipodal pair. Thus $S$
is a block of $r$ consecutive points. Its overlap with $S+p$ has size
$r-1$ by construction. A block this long on a cycle of size $2r$ has
that overlap only for a shift of $\pm1$.

### Getting the small multipliers

First $2,3,5\in G$. The table gives identities for 2. In each row the
indices used are covered above and at most 25.

| Case | Expression equal to 2 |
|---|---|
| $r\ge6$, or $r=4,5$ with $p\not\equiv1\bmod m$ | $R_5 R_3/R_2$ |
| $r=4,5$ with $p\equiv1\bmod m$, or $r=3$ with $p\equiv-1\bmod m$ | $R_3 R_2^2/R_8$ |
| $r=3$, $p\equiv1\bmod m$ | $R_{14}R_{11}R_6/R_2^3$ |
| $r=2$, $p\equiv-1\bmod m$ | $R_{17}R_9/R_6$ |
| $r=2$, $p\equiv1\bmod m$ | $R_{20}R_{13}/R_8$ |

For 3 use $R_2=3/2$. In the last row, where $R_2$ may be absent,
divide $R_8R_5=27/8$ by $R_8^2R_{25}/R_4^2=9/4$ to get $3/2$.
For 5 use either $R_3=5/3$ or $R_5=9/5$. At least one is covered.

### Filling the gaps for $p\equiv-1\bmod m$

The reflection $t'=h+1-t$ satisfies $R_t R_{t'}=4$ modulo $p$.
For $p\equiv-1\bmod 2m$ it fills the missing class $m-1$ from class
1. The only remaining gaps are multiples of $m$. For any such $ms\le h$,
the digit $s$ from state 0 gives $C(s)C(ms)\in G$.
Induct on $u=1,\ldots,h$ to get $C(u)\in G$. At a multiple $u=ms$
use $s<u$, and elsewhere use $C(u)=2R_u C(u-1)$. Hence every $R_t$
belongs to $G$ in this case.

For $p\equiv m-1\bmod 2m$, reflection sends 0 and $m-1$ to
$r$ and $r+1$ modulo $m$. Both are covered for $r\ge3$. For $r=2$
only $t\equiv3\bmod4$ can remain missing.

### The least omitted integer

Suppose $\ell$ is the least integer in $[1,p-1]$ outside $G$. It is
prime by minimality and exceeds 5. Whenever $z$ is odd, $1\le z<p$ and
$R_{(z+1)/2}\in G$, membership of $z$ is equivalent to membership of
$(z+1)/2$. We can therefore finish immediately with $z=\ell$ if all
the ratios are covered.

In the remaining cases write $E$ for the possible exceptional odd
arguments $z$ of this halving rule.

* For $p\equiv1\bmod m$, $E$ consists of $z\equiv 2r\pm1\bmod 4r$.
* For the leftover $r=2$, $p\equiv3\bmod8$ case, only
  $z\equiv5\bmod8$ is exceptional.

We must have $\ell\in E$. Moreover $\ell<p/5$. If $\ell>p/2$,
then $0<2\ell-p<\ell$ is in $G$, impossible since $2\in G$.
If $p/3<\ell<p/2$, use $(3\ell-p)/2$ in the same way. If
$p/5<\ell<p/3$, use $(5\ell-p)/2$. These are positive integers
smaller than $\ell$, and equality at a boundary is excluded by primality.

Now $3\ell$ is outside $E$ in both cases. Thus $y=(3\ell+1)/2$ is
outside $G$. If $y$ is even, $y/2<\ell$ gives a contradiction.
If $y$ is odd and outside $E$, then $(y+1)/2<\ell$ also works.
The leftover case with $\ell\equiv5\bmod8$ has even $y$.

It remains to consider $p\equiv1\bmod m$ and odd $y\in E$. Since
$y\equiv r-1$ or $r+2\bmod 2r$, and membership in $E$ requires
$y\equiv\pm1\bmod 2r$, we must have $r=2$ or $3$.
For $r=2$, odd $y$ forces $\ell\equiv3\bmod8$.
For $r=3$, checking $\ell\equiv5,7,17,19\bmod24$ leaves only
$\ell\equiv19\bmod24$. In both cases $\ell\equiv3\bmod8$ and
$5\ell$ is outside $E$. But $(5\ell+1)/2$ is four times the integer
$(5\ell+1)/8<\ell$, hence is in $G$. Halving $5\ell$ now gives a
contradiction too. This proves that $G$ contains every nonzero residue.

## Why the frequencies converge

Fix $r,p$. There exists a common length $b$ such that from **any**
live carry $j$ to **any** live carry $i$, each nonzero weight is
realized by some live block of length $b$. Start with a reset zero.
Use a word with the required weight divided by $w(0,e_i)$, reset again,
then append $e_i$. Pad with zeros at the start to equalize lengths
over this finite set of choices. This is an existence proof. It does
not prescribe an efficient length.

For uniformly chosen strings of length $s$, condition on survival and
the final carry. Let $D_s$ be the largest absolute deviation of any
residue probability from $1/(p-1)$, over reachable final carries and
nonzero residues. On adding $b$ digits, first fix the old and new
carries. The distribution of the new block weight gives each nonzero
weight probability at least $p^{-b}$, since there are at most $p^b$
blocks. It is independent of the old residue given the old carry and
the selected new carry. It contains a uniform component of mass
$(p-1)p^{-b}$. The rest averages permutations of the old distribution.
Finally mix over old carries. Hence

$$
D_{s+b}\le (1-(p-1)p^{-b})D_s.
$$

In particular $D_s$ tends to zero. The same bound $D_s$ controls
the deviation if any fixed high prefix follows $s$ free low digits.
For each intermediate carry the high prefix either rules out the
whole group or multiplies its residues by a fixed nonzero factor.

To pass from complete digit ranges to arbitrary $X$, put
$k=\lfloor\log_p X\rfloor$. There are at least $2^{\lfloor k/2\rfloor}$
live integers below $X$, using independent low-first pairs $(0,0)$
or $(e_1,0)$ padded by zeros. Divide $[0,X)$ into complete consecutive
blocks of length $p^s$ with $s=\lfloor\sqrt{k}\rfloor$, and a final
partial block. Complete blocks have fixed high digits and deviation
at most $D_s$ whenever nonempty after filtering. The last block adds
at most $p^s$ integers, negligible against the lower bound. This proves
the claimed limit among live inputs for all initial segments.

The zero class behaves differently. At each position at least the
digits greater than $h$ are forbidden. Live integers therefore have
density zero among **all** integers.

## What runs in SK

For $r=3$ and $p=11,13$, the host builds a three-entry row for each
digit $d$ containing its weights for incoming carries 0, 1, 2, with
zero on failure. The host also supplies a selector $V_d$ for the unique
successful destination. A completely forbidden digit can use any
selector because its contribution already vanishes.

```text
U_d    = [g v t] v w0 w1 w2
A_d    = [f] f U_d V_d
A_d A_e →* U_d U_e V_e V_d →* V_e w0 w1 w2

B      = S (K S) K
Roll   = [d f e] B (d e) (f d)
End    = K I
Finish = [z] Rem (z A_0) p
```

The weights are Church numerals. Composition `B` multiplies them
when observed as iterators. A word written with high digit $a$ and
low digit $b$ is evaluated by `Finish (Roll A_b (Roll A_a End))`.
The final remainder uses the existing [SK remainder term](number_remainder.py).
Because $A_0$ selects carry 0, the start needs no special instruction.
Each term serves as an operator and as the input to a neighboring operator.
If a test fails, the zero multiplier makes the choice of its outgoing tag
irrelevant. The finite words terminate by the behavior of these selectors,
iteration and the positive divisor remainder program.

The program builds the table arithmetically. It does not synthesize
the general proof in SK. Multiplying before reducing modulo $p$ can be
expensive for long words. The frequency calculation uses host counters,
without expanding all the corresponding SK products.

## Reproduction

Run `python3 -B research/digit_weights.py` in the repository root.

* 400 parameter pairs with $7\le p<128$ and $2\le r\le(p+1)/4$
  check reachability, weight generation, the ratio coverage calculation
  and the two-digit reversal criterion. The 68 cases for $p<53$ form
  the finite part of the proof. The remaining checks support debugging.
* For bases 11 and 13 the script compares direct binomial products
  at all lengths through two with the weighted calculation. The two
  SK reducers replay those lengths and every live word of length three.
  The 160 and 247 calls use at most 5,428 and 13,584 contractions
  respectively under a 100,000-step budget. No timeouts occurred.
  The independent browser replay `node research/check_symbols.js`
  checks all 290 two-digit cases by exact integer products.
* Length-three nonzero counts in order of increasing residue are
  $(5,7,1,1,3,2,5,1,0,2)$ for 11 and
  $(7,8,2,6,7,4,5,2,9,7,4,3)$ for 13. At length 24 the smallest
  and largest nonzero class sizes for 11 are 28,224,171,479 and
  28,262,019,271 among $3^{24}$ live words. These finite figures alone
  would not prove convergence.

For broader context see [Barat and Grabner on the distribution of
binomial coefficients](https://www.math.tugraz.at/~grabner/Publications/Binomial.pdf).
The two central binomial coefficients here share one input. Treating
their residues as independent would require justification. The argument
above works with their joint transitions. No historical priority is claimed.
