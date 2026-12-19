# What the mean of consecutive prime sums misses

[Chinese lesson](../book/zh/primes.md#prime-blocks) · [English lesson](../book/en/primes.md#prime-blocks) · [Row counter and SK replay](prime_blocks.py) · [Independent C counter](prime_blocks_check.c)

Write $p_j$ for the $j$th prime, starting at $p_1=2$. Let $f(n)$ count the nonempty consecutive prime blocks with sum $n$, including singletons. Count by positions. Write $A_r(X)$ for the number of blocks of length $r$ with sum **at most** $X$ and put

$$
S(X)=\sum_r A_r(X)=\sum_{n\le X}f(n),\qquad
C(X)=\#\{n\le X:f(n)>0\},\qquad
U(X)=\#\{n\le X:f(n)=1\}.
$$

All targets are positive integers. [Moser (1963), equations 5–7](https://doi.org/10.4153/CMB-1963-013-1) proves $S(X)/X\to\log 2$. This gives $\limsup C(X)/X\le\log 2$. [Sorenson and Waiss, `4.1](https://arxiv.org/pdf/2509.00236v1#page=21) discuss a Poisson heuristic that predicts $C(X)/X\to 1/2$ and $U(X)/X\to(\log 2)/2$. Those predictions are not assumed here.

We derive a correction to the mean, a parity imbalance and an example showing how little even accurate row totals can guarantee. These are external arguments. We make no priority claim or claim to settle the prime density questions.

## A sequence close to the primes with zero coverage density

**Claim.** There is a strictly increasing integer sequence $b_j$ with $b_j\equiv p_j\bmod 2$ and $|b_j-p_j|\le\log_2 p_j$ for all $j$, such that

* for every length $r$, the two row counts differ by at most $\lfloor\log_2 X\rfloor$ for $X\ge2$,
* the sum over lengths of the absolute differences is $O(\sqrt{X\log X})$,
* the positive integers representable as consecutive sums of the $b_j$ have natural density zero.

**Making room.** Fix $m\ge1$ and put $q_m=3^m$. Choose a strictly increasing sequence of block sizes $M_m$, each divisible by its predecessor and by $2q_m$, with

$$
\frac{\varphi(M_m)}{M_m}=\prod_{p\mid M_m}(1-1/p)\ \le\ \frac1{2q_m}.
$$

Here $\varphi(M)$ counts residues coprime to $M$. The identity follows by removing multiples of its prime divisors. Such block sizes exist because the reciprocal product over the primes up to $y$ expands into a sum containing $\sum_{n\le y}1/n$. Extra prime factors can therefore make the displayed product arbitrarily small.

Choose increasing thresholds $T_m$ divisible by $M_m$ with $T_m\ge2^{M_m}$. Leave primes below $T_1$ unchanged. Split $[T_m,T_{m+1})$ into half-open blocks of $M_m$ consecutive integers. In each block all primes are larger than $M_m$, so there are at most $\varphi(M_m)$ of them. There are exactly $M_m/(2q_m)$ odd multiples of $q_m$. Send the primes, in increasing order, to the first available odd multiples in the same block.

This preserves strict order and parity. The displacement is less than $M_m\le\log_2 p_j$. The construction is effective but its thresholds can be enormous.

**Why the rows hardly change.** In either sequence the acceptable starts of a fixed length form an initial segment. If a block is counted on either side, all entries on that side are at most $X$. Each changed entry lies in a block starting at least at $2^{M_m}$ on both sides. The displacement of that entry is at most $\log_2 X$. Hence the sum changes by at most $r\log_2 X$. Moving the starting index forward by one increases a length-$r$ sum by at least $r$ in either strictly increasing integer sequence. More precisely, if the longer row has $a$ starts, then in the other sequence the block at $a$ costs at most $X+r\lfloor\log_2 X\rfloor$. Moving back $\lfloor\log_2 X\rfloor$ starts, when possible, makes it affordable. This proves the first bound. Since $b_j\sim p_j\sim j\log j$, both maximum lengths are $O(\sqrt{X/\log X})$, giving the second.

**Why almost all targets disappear.** For each fixed $m$, every term from stage $m$ onward is divisible by $3^m$, including all later stages. A sum not divisible by $3^m$ has to begin at one of finitely many earlier positions. Each such start supplies only $O(\sqrt{X/\log X})$ sums up to $X$. The upper density of represented numbers is at most $3^{-m}$ for every $m$, so it is zero.

Consequently the modified sequence retains the mean below to the displayed precision, even though both coverage and uniqueness have density zero. Among its represented numbers the average number of representations tends to infinity. This separates aggregate control from collision control. It does not say whether the original primes have positive coverage density.

## The missing half of each long row

All logs below are natural. Set $L=\log X$, $H=2\sqrt{X/L}$ and let $K$ be the largest $r$ with $P(r)=\sum_{j\le r}p_j\le X$. We get

$$
\boxed{\frac{S(X)}X=\log 2+
\frac{\log 4+\gamma-\log\log X}{\log X}
+o(1/\log X)}
$$

where $\gamma=\lim_{n\to\infty}(\sum_{j\le n}1/j-\log n)$. The negative term eventually dominates the constant correction. This proves eventual approach from below without asserting monotonicity.

**Boundary loss.** Put $Q_r=\pi(X/r)$. A valid start must have first prime at most $X/r$. If its last prime is at most that threshold it certainly works. Thus $0\le Q_r-A_r\le r-1$ for $1\le r\le K$. We need the finer statement

$$
\sum_{r\le K}(Q_r-A_r)=X/L+o(X/L).
$$

By the prime number theorem $P(n)\sim n^2\log n/2$, so $K/H\to1$ and $P(\lfloor uH\rfloor)/X\to u^2$ uniformly for $u$ in any fixed bounded nonnegative interval. Uniformity follows by squeezing the increasing functions between a finite mesh of values of the continuous limit.

For any sequence $r/H\to t>0$ with $r\le K$, we have $t\le1$ and $Q_r/H\to1/(2t)$. The last acceptable start satisfies

$$
P(A_r+r-1)-P(A_r-1)\le X < P(A_r+r)-P(A_r).
$$

Since $0\le A_r\le Q_r$, every subsequential limit $v$ of $A_r/H$ solves $(v+t)^2-v^2=1$. Hence $A_r/H\to(1-t^2)/(2t)$ and $(Q_r-A_r)/H\to t/2$. This convergence to the indicated profile is uniform on $\varepsilon H\le r\le K$ by compactness. The discarded initial range contributes at most $O(\varepsilon^2 H^2)$ by the elementary bound. The loss divided by $H^2$ therefore tends to $\int_0^1 t/2\,dt=1/4$. No estimate for individual short prime gaps is needed.

**Counting the proposed starts.** Use the standard expansion $\pi(y)=y/\log y+y/\log^2 y+O(y/\log^3 y)$, for example [Axler, equation 2](https://math.colgate.edu/~integers/q22/q22.pdf#page=1). Since $\log(X/K)\sim L/2$, the summed remainder after division by $X$ is $O(L^{-2})$. Write $B=L-\log K$. Then

$$
\frac1X\sum_{r\le K}Q_r=
\log(L/B)+\frac{\gamma}{L}+\frac1B-\frac1L+O(L^{-2}).
$$

Indeed the two integrals from 1 to $K$ of $1/[t(L-\log t)^j]$ for $j=1,2$ give the logarithm and the reciprocal difference. For the sum corrections, integrate $g_j(t)=(L-\log t)^{-j}$ against the difference between harmonic partial sums and $\log t$. That difference is $\gamma+O(1/t)$ by integral comparison. Partial summation gives $\gamma g_j(1)+O(g_j(K)/K+\int_1^K |g_j'(t)|/t\,dt)$, hence the stated precision.

Finally $B=(L+\log L-\log4)/2+o(1)$. The reciprocal difference contributes $1/L+o(1/L)$, exactly cancelled to this order by the boundary loss. This yields the formula.

## Odd targets have a measurable excess of representations

Put $D(X)=\sum_{n\le X}(-1)^{n-1}f(n)$. Every length-$r$ row has one block starting at 2 whose parity is opposite to that of $r$. Hence

$$
D(X)=\sum_{r=1}^K(-1)^{r-1}A_r-2(K\bmod 2),
\qquad \frac{D(X)}{\pi(X)}\longrightarrow\log2.
$$

For each fixed $r$, $A_r/\pi(X)\to1/r$. The rows are nonincreasing because shortening a block preserves affordability. The alternating tail after row $R$ is bounded by $A_{R+1}$, whose ratio to $\pi(X)$ tends to $1/(R+1)$. Now let $R$ tend to infinity. The resulting alternating harmonic series sums to $\log2$. This counts representations with multiplicity, not distinct odd and even values.

## Exact checks and an endpoint discrepancy

| Inclusive $X$ | $K$ | $S$ | $\sum_{r\le K}(Q_r-A_r)$ | $D$ | $L(S/X-\log 2)+\log L$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1,000 | 24 | 684 | 143 | 112 | 1.869458 |
| 1,000,000 | 546 | 650,999 | 75,292 | 53,389 | 2.043493 |
| 100,000,000 | 4,691 | 64,581,536 | 5,554,544 | 3,939,090 | 2.041590 |
| 1,000,000,000 | 13,940 | 645,089,175 | 48,995,513 | 34,821,469 | 2.035338 |
| 10,000,000,000 | 41,709 | 6,450,334,707 | 438,269,479 | 312,035,795 | 2.028758 |

The last column tends to $\gamma+\log 4\approx1.96351$. Its early rise and later fall are finite observations. At one million the direct histogram gives $C=481999$ and $U=344100$.

We compared $\sum_k k h(k)$ from [Sorenson and Waiss, version 1, Table 1](https://arxiv.org/pdf/2509.00236v1#page=19) with our row totals. The powers $10^2$ through $10^9$ agree. At $10^{10}$ the displayed frequencies add to the endpoint, but their weighted total is 6,450,334,706. Our two counters agree on all 41,709 rows. With endpoint reduced by one, exactly row 30,430 loses one entry. In fact

$$
\sum_{139303\le p\le524123,\ p\ \mathrm{prime}}p=10^{10}
$$

with 30,430 terms. Thus the tabulated weighted value agrees with the strict cutoff at this endpoint. This is an arithmetic check on an aggregate. It cannot identify the cause, reconstruct the individual frequencies or establish an endpoint convention throughout the paper. At 100 the inclusive total agrees even though 100 itself has two representations.

### Two independent routes

1. The Python program retains all quotient counts in the sieve from [prime_census](prime_census.py). The update for prime $p$ removes composites with least factor $p$ by counting the permitted cofactors at $\lfloor v/p\rfloor$ starting at $p$. Descending updates preserve the old counts. Floor quotients are closed under this operation. For a short row there are $\max(0,Q_r-r+1)$ automatic successes. Only the last at most $r-1$ possible starts can straddle the cutoff. A local sieve grows until it contains the needed primes on each side. For long rows use one prefix table. Its size is increased until the last block of length $h+1$ already exceeds $X$, or all primes up to $X$ are present. Any longer or later omitted block also exceeds $X$. Binary search then locates the last successful start. The split near $h=X^{1/3}$ only affects work.
2. The C program streams all primes through $X$ using an odd-only segmented sieve. Keep the longest affordable suffix ending at the current prime. An earlier discarded start can never return because all terms are positive. If the suffix has length $s$, this end contributes one to each row from 1 through $s$. Record only the histogram of $s$ and take cumulative counts backwards. Equality with the endpoint can occur only for that longest suffix. The ring buffer is sufficient up to the enforced cutoff because even the first 262,143 positive integers already exceed the allowed budget in sum.

From the repository root, the short run compares all row counts with direct addition at endpoints 1 through 300 and four larger powers of ten. The optional full run also checks every row at each displayed power against the C stream, and checks the adjacent cutoff at ten billion.

```sh
python3 -B research/prime_blocks.py
build=$(mktemp -d)
cc -O3 -std=c11 -Wall -Wextra -Werror research/prime_blocks_check.c -o "$build/check"
python3 -B research/prime_blocks.py --full --oracle "$build/check"
```

### What happens in SK

The host supplies the list and brackets each possible slice. The already published [addition](natural_numbers.py) and [comparison](circle_order.py) terms compute each sum, test it and add the indicators, including one combined expression with no intermediate decoding. Two reducers agree for endpoints 1 through 20. The 500,000-step cap was never reached. The large counts and all distinct-value histograms are host computations. No new primitive is needed.

For the lesson, run this additional check from `research/`. Both rows of input have the same counts by length and the same termwise parities. Replacing 13 by 15 changes coverage from 10 to 9 and uniqueness from 9 to 7. The two combined expressions take 7,529 and 7,574 SK steps. This finite substitution illustrates a collision and is separate from the infinite construction above.

```python
from prime_blocks import direct, sk_rows
for last in (13, 15):
    a = [2,3,5,7,11,last]
    r,h = direct(a,15)
    assert r == [6,3,2]
    run = sk_rows(a,15)
    assert [n for n,_ in run] == [6,3,2,0,0,0,11]
    print(last,len(h),sum(v==1 for v in h.values()),run)
```
