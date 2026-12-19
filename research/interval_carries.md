# A carry scan for four prime intervals

[Lesson 46](../book/en/primes.md#interval-carries) · [Inspect the rows](https://tertiozhang.github.io/algebra-in-sk/#numbers/interval-carries) · [Program](interval_carries.py)

**Claim.** For every integer $n\ge3$, each of the four open intervals

$$
(n,2n),\qquad(2n,3n),\qquad(3n,4n),\qquad(4n,5n)
$$

contains a prime. Put $d=2,3,4,5$ respectively and $X=dn$. For $X\ge2^{24}$ the number of primes in the corresponding interval exceeds $X/(160\log_2 X)$.

These existence theorems are known. See [Bertrand's postulate, following Erdős](https://math.stanford.edu/~ksound/Math155Spr12/Bertrand.pdf), [El Bachraoui](https://www.m-hikari.com/ijcms-password/ijcms-password13-16-2006/elbachraouiIJCMS13-16-2006.pdf), [Loo](https://arxiv.org/abs/1110.2377) and [Balliet, Theorem 3.3](https://arxiv.org/pdf/1511.04571). In particular Balliet uses the half and third scales for $(4n,5n)$. Here the same finite SK scan replaces a case list for all four families. We also identify an obstruction to extending this specific estimate with any number of smaller integer scales. No priority claim is intended.

## The part that becomes an SK search

Use logarithms to base 2 throughout. Define

$$
F_m=\frac{\lfloor X/m\rfloor!}
{\lfloor n/m\rfloor!\,\lfloor(d-1)n/m\rfloor!},\qquad
C(t)=\lfloor t\rfloor-\lfloor t/d\rfloor-\lfloor(d-1)t/d\rfloor.
$$

Counting multiples of each prime power $q=p^s$, $s\ge1$, in the factorials gives

$$
\log F_m=\sum_{p^s\le X} C(X/(mp^s))\log p .
$$

Each summand has coefficient 0 or 1. The coefficient records whether two fractional parts produce a carry. Group the terms of $F_1$ by row $j=\lfloor X/q\rfloor$. Write $X/q=j+u$ with $0\le u<1$, and $j=da+r$ with $0\le r<d$.

1. The first coefficient $C(j+u)$ equals 1 exactly when $u<(r+u)/d$, or $(d-1)u<r$. Thus multiples of $d$ give empty rows. The contributing part of row 1 is exactly $(d-1)n<q\le dn$.
2. **On the contributing part of a row**, the copy $C((j+u)/m)$ equals 1 precisely when
   $$
   j\bmod m \le a\bmod m .
   $$
   Indeed a carry occurs when the fractional part of $(j+u)/m$ is smaller than that of $(j+u)/(dm)$. Multiply both fractional parts by $m$ to compare $(j\bmod m)+u$ with $(a\bmod m)+(r+u)/d$. The latter fractional addend is strictly larger than $u$ and below 1. The comparison is therefore constant on the entire contributing part, including its left endpoint.

The test concerns all real points of a row. No assumption is made that every row contains a prime power for a given input.

Take copies at $m=2,3$. The [lesson](../book/en/primes.md#interval-carries) defines `Open d j yes no`, which returns `yes` just when the row is nonempty and both comparisons fail. `Limit d h` scans from 2 for up to $h$ rows. It returns the first such row $J$, or 0 if the scan is too short. Internally the remainders act as iterators and the decision chooses between the current row and the remaining search. The program has no table of stopping points.

| d | First uncovered row J | SK contractions with h = 24 | $H_d/6-2/J$ (approx.) |
|---|---|---|---|
| 2 | 13 | 11,652 | 0.01282 |
| 3 | 19 | 20,763 | 0.04779 |
| 4 | 17 | 18,885 | 0.01757 |
| 5 | 23 | 30,842 | 0.03336 |
| 6 | 5 | 4,211 | −0.29166 |

For example, at $d=5$ the row $j=23$ has $a=4,r=3$. Modulo 2 we compare 1 with 0, and modulo 3 we compare 2 with 1. Both fail. Any contribution left outside the target after subtracting the two copies must come from $q\le X/23$.

## Why the stopping point proves something about primes

Write $\psi(y)=\sum_{p^s\le y}\log p$. We need only $\psi(y)\le 2y$. For integer $N\ge2$, every prime power in $(\lceil N/2\rceil,N]$ contributes to $\log\binom{N}{\lfloor N/2\rfloor}$. This logarithm is at most $N$ for even $N$ and $N-1$ for odd $N$, since the two middle coefficients coincide in the odd case. Induct from $\psi(1)=0$ and round real arguments down.

Let $P$ be the number of target primes and let

$$
H_d=\log d-\frac{d-1}{d}\log(d-1).
$$

* The binomial probability of exactly $n$ successes in $X$ trials of probability $1/d$ is $F_1\,2^{-XH_d}$. It is a largest term by the ratio of successive probabilities. Thus $\log F_1\ge XH_d-\log(X+1)$.
* For $m=2,3$, let $A,B$ be the two denominator factorial arguments. Their sum is either the numerator argument or one less. Hence $F_m\le X\binom{A+B}{A}$. The binomial probability at $A$ is at most one, giving $\log F_m\le\log X + A\log d+B\log(d/(d-1))\le\log X+XH_d/m$.
* Subtracting both scaled sums leaves coefficients at most zero in rows 2 through $J-1$. In the tail the positive contribution is at most $\psi(X/J)$. In row 1 primes contribute at most $P\log X$. Higher powers have base at most $\sqrt X$ and each base contributes at most $\log X$ across all its powers.

Combining the lower and upper bounds for $\log F_1-\log F_2-\log F_3$ gives

$$
P\log X \ge X(H_d/6-2/J)-\sqrt X\log X-2\log X-\log(X+1).
$$

For each of the first four rows of the table, $H_d/6-2/J>1/80$. The program checks this without rounding by testing

$$
(d^d)^{80J} > ((d-1)^{d-1})^{80J} 2^{6d(J+160)}.
$$

For $X\ge2^{24}$, the errors divided by $X$ are at most $(1+4/\sqrt X)\log(X)/\sqrt X$, decreasing there and already below $1/160$ at the endpoint. This proves the quantitative claim. The upper endpoint $dn$ is composite in the stated domain.

## A short finite certificate

For $n\ge3$ with $dn<2^{24}$ there are 21,530,750 pairs $(d,n)$ to settle. A prime $p$ covers all integers

$$
\lceil p/d\rceil\le n\le\lfloor(p-1)/(d-1)\rfloor .
$$

At the first uncovered $n$, choose the largest prime at most $dn$, checking that it exceeds $(d-1)n$. This maximizes the right endpoint among primes covering that input. Replacing any other choice there cannot shorten the covered prefix, so the greedy rule minimizes the number of witnesses for each family separately.

`python3 -B research/interval_carries.py --full` prints the lists. Their lengths are 23, 37, 50 and 63, totaling 173 entries and 156 distinct primes. A separate pass checks primality by trial division, the start, every overlap or adjacency and the final endpoint. These finite checks plus the argument above cover every input.

<details>
<summary>All four lists, in order of use</summary>

```text
d = 2
5 7 13 23 43 83 163 317 631 1259
2503 5003 9973 19937 39869 79699 159389 318751 637499 1274989
2549951 5099893 10199767
d = 3
7 11 17 23 31 47 71 107 157 233
349 523 773 1153 1723 2579 3863 5791 8681 13009
19507 29251 43867 65789 98669 147997 221989 332951 499423 749129
1123693 1685527 2528269 3792391 5688577 8532833 12799231
d = 4
11 13 19 23 31 43 59 79 107 139
181 241 317 421 563 751 997 1327 1759 2347
3121 4159 5531 7369 9817 13063 17419 23227 30971 41281
55021 73363 97813 130411 173867 231823 309091 412123 549481 732631
976823 1302397 1736531 2315371 3087113 4116143 5488181 7317553 9756727 13008971
d = 5
13 19 23 29 37 47 59 73 89 113
139 173 211 263 317 397 499 619 773 967
1201 1499 1873 2341 2927 3659 4567 5701 7129 8893
11119 13883 17351 21683 27103 33871 42337 52919 66137 82657
103319 129127 161407 201757 252193 315223 394019 492523 615623 769487
961853 1202317 1502887 1878593 2348239 2935279 3669097 4586347 5732933 7166167
8957693 11197117 13996391
```

</details>

## Why adding more copies alone cannot reach d = 6

Consider precisely this proof template. Subtract nonnegative multiples $w_m$ of $\log F_m$ for integer $m\ge2$, require coverage of every contributing real point of rows $2,\ldots,J-1$, and charge the remaining tail $2X/J$. A positive linear margin requires

$$
H_d(1-\sum_m w_m/m)-2/J>0.
$$

For $d\ge6$, rows 2, 3 and 5 all have $a=0$. Only scales dividing the row index can cover such a row. Since the three indices are prime, each forces its own weight to be at least one when included. For $J>5$ this costs at least $1/2+1/3+1/5=31/30$. For $J=4,5$ the first two already leave at most $1/6$ before charging the tail. For $J=3$ only $1/2$ is left. For $J=2$ even the full $H_d$ is below 1, since binary entropy is maximized at equal probabilities. None works.

This obstruction is specific to the stated coverage and tail bounds. It says nothing against the existence of primes in shorter intervals. A next question is whether a different shape of carry can cover several forced rows simultaneously.

**Scope.** The proof template, translation to residues and inequalities were supplied by hand. Python propagates forced choices, constructs finite certificates and checks floor functions on every constant piece of a full period for scales 2 and 3 (all breakpoints lie on the grid of spacing $1/(d-1)$). The closed SK terms find the stopping points and test individual rows. The SK computation does not establish the analytic estimates or check the entire proof.
