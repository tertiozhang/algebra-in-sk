# When one factorial ratio value decides all the others

For any integers $c_1,\ldots,c_7$ satisfying $\sum k c_k=0$, put
$Q(n)=\prod_{k=1}^7 ((kn)!)^{c_k}$. Then

$$
Q(n)\in\mathbb Z\ \text{for every positive integer }n
\quad\Longleftrightarrow\quad Q(30)\in\mathbb Z.
$$

**30 is the smallest such universal input.** This allows arbitrarily many
copies of each factorial. The proof of sufficiency below is short enough
to check by hand. Three counterexample ratios rule out all 29 smaller inputs.

A different cost gives a different answer. A question of the form
“does prime $p$ occur at least as often upstairs as downstairs at input
$n$?” costs one sign check. A universal list fixed before seeing $c$
needs exactly **eleven** such checks. We can keep either $n=30$ or $p=43$
fixed. The general minimum for every bound $M$ is proved below.

[Experiment](factorial_tests.py) · [First lesson](../book/en/primes.md#factorial-tests) · [Try the eleven checks](https://tertiozhang.github.io/algebra-in-sk/#numbers/factorial-tests)

## The certificate for seven

For general $M\ge2$ use integer exponents with $\sum_{k=1}^M k c_k=0$.
For $0\le x<1$ write $v(x)=(\lfloor kx\rfloor)_{k=1}^M$.
The sum $F(x)=\sum c_k\lfloor kx\rfloor$ has period one by balance.
Counting once for each multiple of $p$, once more for each multiple of
$p^2$, and so on gives

$$
\nu_p(Q(n))=\sum_{h\ge1} F(n/p^h).
$$

Only powers at most $Mn$ matter. Thus nonnegative row values $c\cdot v(x)$
suffice. This is the easy direction of
[Landau's criterion, stated in Bober, section 3](https://arxiv.org/pdf/0709.1977#page=7).
We give explicit witnesses for the other direction.

Rows are constant from one reduced fraction of denominator at most $M$
to the next, including the left endpoint only. The first row is zero.
For $M=7$ the following table gives eleven left endpoints. Each column
of tests realizes exactly that row. In the last column use the fractional
part of $30/p$. For example, $30/17=1+13/17$ lands in $[3/4,4/5)$.
Every $p^2$ exceeds $7n$ in its own test, so no higher power contributes.

| Row | $n$ at $p=43$ | $p$ at $n=30$ |
|---|---:|---:|
| 1/7 | 7 | 199 |
| 1/6 | 8 | 179 |
| 1/5 | 9 | 149 |
| 1/4 | 11 | 113 |
| 1/3 | 15 | 89 |
| 2/5 | 18 | 73 |
| 1/2 | 22 | 59 |
| 3/5 | 26 | 47 |
| 2/3 | 29 | 43 |
| 3/4 | 33 | 17 |
| 4/5 | 35 | 37 |

Six rows remain. At $a/7$ for $2\le a\le6$, only the seventh coordinate
jumps, so add $v(1/7)$ to the preceding row. The last identity is

$$
v(5/6)=v(1/4)+v(2/3)=(0,1,2,3,4,5,5).
$$

This accounts for all 17 nonzero rows. If $Q(30)$ is integral, all eleven
prime counts in the last column are nonnegative, hence every row is
nonnegative, hence every $Q(n)$ is integral.

## General minimum for fixed sign checks

List the reduced fractions strictly between zero and one of denominator
at most $M$. Keep every row except

1. $a/M$ with $a>1$,
2. $(M-2)/(M-1)$ if some $2\le j\le M-2$ is coprime to $M$.

The second deletion applies at 5 and every $M\ge7$. For odd $M\ge5$ use
2, for multiples of four at least 8 use $M/2-1$, and for $M\equiv2\bmod4$
at least 10 use $M/2-2$. Inspect 2, 3, 4 and 6 directly.
Writing $\varphi(d)$ for the count of reduced proper fractions of
denominator $d\ge2$, the minimum is $\sum_{d=2}^{M-1}\varphi(d)$ plus
one precisely when the second deletion does **not** apply.

One prime $p>M(M-1)$ works for every kept endpoint $x$. Take
$n=\lceil px\rceil$. Different consecutive denominators give a gap of
at least $1/(M(M-1))$ by cross multiplication, and equal denominators
give at least $1/M$. Hence $n/p$ stays inside the cell, $n<p$, and
$Mn<p^2$. This also shows how a negative row forces a genuine denominator.

### Carries detect exactly which rows split

For each pair $1\le i\le j$, $i+j\le M$, record the carry
$C_{ij}(v)=v_{i+j}-v_i-v_j$. It is zero or one. The pairs with $i=1$
recover the row since $v_1=0$.

Conversely, an integer vector $D$ with $D_1=0$ and all carries zero
or one is a row. For all $a,b$ we have $bD_a<a(D_b+1)$ by induction
on $a+b$. Equality of the indices is immediate. For $a>b$ substitute
$D_a\le D_{a-b}+D_b+1$ and apply induction to $(a-b,b)$. For $b>a$ use
$D_b\ge D_{b-a}+D_a$ and apply induction to $(a,b-a)$. Thus
$\max_a D_a/a<\min_b(D_b+1)/b$. The maximum lies in $[0,1)$ and
realizes $D$.

A row splits as a sum of two nonzero rows exactly when its set of
carries strictly contains another nonempty row's set. Subtraction then
leaves a nonzero vector satisfying the converse. In the other direction,
the two sets partition the carries. Repeated splitting terminates as
the number of carries decreases.

### A lower bound even for mixed prime powers

Let $P$ be a minimal nonempty carry set. Choose $\alpha\in P$ and use

$$
L(v)=W\sum_{\beta\notin P}C_\beta(v)-C_\alpha(v).
$$

These are balanced integer coefficients since $(i+j)-i-j=0$. On the
row with set $P$ the value is $-1$. Every other nonzero row has a carry
outside $P$, giving at least $W-1$. The zero row gives zero.

For a fixed finite list of prime checks choose $W$ larger than the
largest number of contributing powers in any one check. Unless a
check contains only copies of the chosen row after zeros are removed,
it passes for this $L$. Indeed, even one outside carry pays for all
possible losses. Yet $L$ fails globally by the large-prime construction.
Each indispensable row therefore needs its own check. Conversely the
minimum rows suffice by splitting. This counts fixed yes/no prime tests
for unrestricted balanced exponents, with all tests required to pass.
No bound on arbitrary proof methods or coefficient-dependent searches follows.

### Which rows split? A proof for all orders

Use the Farey partition, including 0 and 1 as boundaries. Two neighbors
$a/b<c/d$ have $bc-ad=1$ and $b+d$ exceeds the order. To see both facts,
start with $0/1,1/1$. The determinant makes each strictly intervening
reduced numerator-denominator pair a positive integer combination of
the two pairs. The least possible denominator is $b+d$, attained only
by the mediant $(a+c)/(b+d)$. Inserting it preserves the determinant
on both sides. This proves the assertions inductively.
See also [the UCSD notes on Farey fractions](https://mathweb.ucsd.edu/~jmckerna/Teaching/17-18/Spring/104C/l_15.pdf).

We induct on $M$, starting with the only nonzero row at order two.

**New endpoints.** At $a/M$ only coordinate $M$ jumps. Its increment
is the row at $1/M$, itself indecomposable since its coordinate sum is
one. When $a>1$ the preceding row is nonzero. This proves deletion 1.

**Old endpoints.** At $x=a/b$ with $b<M$, any splitting must still
have two nonzero parts after restriction to order $M-1$. Otherwise
one part is the row at $1/M$ and contributes a carry at $(b,M-b)$.
The target has no such carry since $bx$ is integral. By induction the
only possibilities are $b=M-1$ with $a>1$, or $b=M-2$ with $a=b-1$.

**Exclude $2\le a<b-1$ when $M=b+1$.** Both parts survive through
order $b$. They must also survive through $b-1$. Indeed, a part
restricting to the row of $1/b$ at order $b$ would contribute a carry
at every $(i,b+1-i)$ with $2\le i\le b-1$ because both smaller
coordinates vanish. Choose $i$ with $ia\equiv1\pmod b$ in this range.
The target residues are $1$ and $a-1$, with sum less than $b$.

The restricted row at order $b-1$ would therefore split. Its endpoint
is the predecessor of $a/b$ at order $b$. That predecessor cannot have
denominator $b-1$, since then the other parent of the mediant has
denominator one and is $1/1$, forcing $a=b-1$. Nor can the predecessor
be $(b-3)/(b-2)$, since $a/b\le(b-2)/b\le(b-3)/(b-2)$ for $b\ge4$.
The induction hypothesis excludes every possibility.

**The top endpoint $(b-1)/b$.** Here $M=b+1$ or $b+2$, with $b\ge2$.
The old-endpoint argument, repeated if necessary, gives two nonzero
parts through order $b$. Choose irrational points $y,z$ inside their
respective order-$M$ cells. For $k\le b$ the target has entry $k-1$.
Thus $\lfloor ky\rfloor=\lfloor k(1-z)\rfloor$ for each such $k$.
The points $y,1-z$ belong to the same open order-$b$ interval $(u,v)$.
Neither end is 0 or 1, since then one part would vanish at order $b$.

At $k=b+1$ the target is $k-2$. This requires exactly one fraction
$j/k$ strictly between $y$ and $1-z$ in that order. It must be the
new mediant. Conversely any reduced $j/(b+1)$ with $2\le j\le b-1$
lies in a non-edge interval and works at order $b+1$. Choose $y$ just
above $u$ and $1-z$ just below $v$, giving the two rows at $u$ and
$1-v$. This proves deletion 2.

At order $b+2$ the same condition must hold for $k=b+2$. Both parent
denominators are at least two, so the next possible insertion on either
side has denominator at least $b+3$. The mediant itself cannot be a
fraction of denominator $b+2$. Thus no split survives, completing
the induction.

## One whole input

For a proposed $n$ consider all primes up to $Mn$. For each prime
discard zero rows in the power sum. A required row is isolated if at
least one prime has exactly that row, possibly repeated, left over.
By the separating argument, $n$ works exactly when it isolates every
required row. For each $1\le n<30$ at order seven, `single_input` takes
a missing row and uses $W=\lfloor\log_2(7n)\rfloor+1$. It checks
$Q(n)$ by exact factorial arithmetic and the negative row by a dot
product. The table proves sufficiency at 30.

For **every fixed order** all sufficiently large inputs work. For
each required cell $[u,v)$ choose a prime in $(n/v,n/u]$. By the
[prime number theorem](https://math.mit.edu/research/highschool/primes/materials/2019/December/Chen-Tang-PrimeNumberTheorem.pdf#page=9)
the number of choices is asymptotic to $(1/u-1/v)n/\log n$.
There are finitely many cells. For $n>M$ each chosen prime exceeds
$n$ and has square above $Mn$. This existence argument gives no
specific least input. In particular, the success of 30 alone does
not imply that 31 works.

### A short certificate for minimality

Three ratios suffice to rule out every smaller positive input. Abbreviate
$(kn)!$ by $T_k$. The last column is the denominator after cancellation.

| Ratio | Expression | At 30 |
|---|---|---:|
| A | $T_1 T_7/(T_2 T_3^2)$ | 43 |
| B | $T_5 T_6/(T_3 T_4^2)$ | 17 |
| C | $T_6^2/(T_3 T_4 T_5)$ | 37 |

Start with 1 through 29. Whenever one of these ratios gives an integer,
cross that input off. It cannot certify integrality for all inputs
because the same ratio fails at 30.

* After A the remaining inputs are 9, 12, 13, 16, 17, 20, 21, 22, 25, 26, 28, 29.
* After B only 13, 21, 22, 28, 29 remain.
* C gives integers at all five.

The following standalone check uses just integer multiplication and
division. It also shows that 31 and 32 both fail as universal inputs.

```python
from math import factorial, gcd
def denominators(n):
    a,b,c,d,e,f,g = (factorial(k*n) for k in range(1,8))
    return [v//gcd(u,v) for u,v in
            [(a*g,b*c*c), (e*f,c*d*d), (f*f,c*d*e)]]
assert denominators(30) == [43,17,37]
assert all(1 in denominators(n) for n in [*range(1,30),31,32])
```

**Two ratios cannot do this.** For the three inputs below, each prime
shown realizes its column's row on its own. All listed primes exceed
$n$ and their squares exceed $7n$.

| $n$ | 1/7 | 1/6 | 1/5 | 1/4 | 1/3 | 2/5 | 1/2 | 3/5 | 2/3 | 3/4 | 4/5 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 24 | 167 | 139 | 113 | 89 | 71 | 59 | 47 | 37 | – | 31 | 29 |
| 25 | 173 | 149 | 113 | 97 | 73 | 61 | 47 | 41 | 37 | – | 31 |
| 29 | 199 | 173 | 139 | 113 | 83 | 71 | 53 | 47 | 43 | 37 | – |

Any two rows of this table jointly cover every column. A balanced
ratio integral at any two of these inputs must be integral everywhere.
Thus one counterexample ratio can cross off at most one of the three
inputs. This lower bound even allows unbounded integer exponents.

The three short ratios were selected by a host search. It varied
$c_2,\ldots,c_7$ from $-4$ to $4$, filled $c_1$ by balance, and kept
negative total exponent with $\sum |c_i|\le10$. For each of the three
missing columns it looked for a negative value there with integrality
at the corresponding input, then combined the sets of crossed-off
inputs. The script checks the resulting certificate directly. The
proof of minimality is independent of the search box.

## Reproduction and boundaries

Run `python3 -B research/factorial_tests.py` from the repository root.

* The host compares the classification with inclusion-minimal carry
  sets at orders 2 through 32. It verifies 3,617 nonzero rows, 3,298
  individual separating forms with $W=1$, and all stated splits. At
  orders through 10 it independently enumerates all pair sums.
* The host searches the 16 choices $n!(mn)!/((in)!(jn)!(kn)!)$ with
  $2\le m\le7$, $1\le i\le j\le k<m$ and $i+j+k=m+1$. Three fail.
  The latest first failure is at 9 for $(m,i,j,k)=(7,2,3,3)$.
  Its negative cell is exactly $[2/3,5/7)$. The reduced denominators
  at 9 and 30 are 13 and 43, respectively.
* For that example the hand-composed 633-leaf SK term compares
  $\lfloor2r/p\rfloor+2\lfloor3r/p\rfloor$ with $\lfloor7r/p\rfloor$
  for $0\le r<p$. The host supplies $r=n\bmod p$. Both columns of
  the table replay in SK, as do 84 exhaustive residue checks at
  primes 2, 3, 5, 7, 11, 13 and 43. The latter take at most 16,034
  contractions each. The term checks one row. For example, $(r,p)=(2,3)$
  gives a negative row, but $Q(2)=14014$ because the next power
  contributes $+1$. The single-row inference needs its hypotheses.

The proof and the search for tests are external mathematics and host
code. The SK term performs the selected comparison. This work builds
on known mathematics and makes no priority claim for the minimization.
