# A prime between x and 8x/7

[Lesson 51](../book/en/primes.md#prime-layers) · [Experiment](prime_layers.py) · [Try the earlier estimate](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-cover)

**Result.** For every real $x>259/8$, the open interval $(x,8x/7)$ contains a prime. At $x=259/8$ its only integers are 33, 34, 35 and 36, so the cutoff is sharp. For positive integer $n$, the interval $(7n,8n)$ contains a prime exactly when $n\ge3$. For real $n\ge2^{32}$ the number of such primes exceeds $n/(64\log_2(8n))$.

The existence claim reproduces known mathematics. [Balliet, Corollary 2.2.14](https://arxiv.org/pdf/1706.01009#page=45) gives the integer result. The real version also follows easily from [his Theorem 2.2.10](https://arxiv.org/pdf/1706.01009#page=37) and a small check. For $x\ge504$ put $a=\lfloor x/8\rfloor+1$. Then $x<8a<9a\le8x/7$. Below 504 the first few primes in the chain at the end suffice. We make no priority claim. The experiment asks how much can follow from the project's elementary estimates and the existing SK selector alone.

## What changed

The [previous interval proof](prime_cover.md) compared two scales of the same function. On $(7n,8n)$ even its optimal selection of gaps leaves a negative linear margin. Here we **change the function before selecting gaps**. The positive part of its value can now reach three. Each of the three layers can use the same binary SK program as before.

All logarithms below have base 2. For a prime power $q=p^s$ with $s\ge1$ write its weight as $\log p$. Recall the [factorial identity](prime_filter.md#converting-the-three-numbers-to-a-bound) and the [improved upper bound](linear_check.md). For real $y\ge1$,

$$
\begin{aligned}
 f(t)&=\lfloor t\rfloor-\lfloor t/2\rfloor-\lfloor t/3\rfloor-\lfloor t/5\rfloor+\lfloor t/30\rfloor,\\
 T(y)&=\sum_{q\le y} f(y/q)\log p,\qquad \psi(y)=\sum_{q\le y}\log p,\\
 |T(y)-Ay|&\le E(y)=5(2+\log y),\\
 Ay-E(y)&\le\psi(y)\le UAy+60\sqrt y,\qquad U=90/77,\quad A>1.
\end{aligned}
$$

Here $A=1/2+(\log 3)/3+(\log 5)/5-(\log 30)/30$. The function $f$ is binary and periodic with period 30.

Put $N=56n$ and $j=\lfloor N/q\rfloor$. A signed list of pairs $(i,t)$ defines a sum $H=\sum tT(N/i)$ with row coefficient $z_j=\sum t f(j/i)$. Indeed all divisors are integers, so taking the floor before dividing by $i$ leaves every floor in the formula unchanged. The selected list gives

$$
H=T(N/7)-T(N/8)+T(N/56)-T(N/49)+T(N/104)-T(N/80).
$$

The first two terms give row 7 coefficient one, and rows 0 through 6 coefficient zero. Row 7 is exactly $7n<q\le8n$. Initially there is an unwanted positive block at rows 49 through 55. The terms at divisors 56 and 49 cancel that block while preserving the target. They also change many later rows, so a local cancellation alone cannot justify a proof.

## A finite certificate

For $j\ge8$ use three layers. Layer $k$ counts row $j$ once if $z_j\ge k$ for $k=1,2,3$. Adding them gives $\max(z_j,0)$. The following table overestimates these layers by starting each at its first hit and removing only the displayed gaps. A pair $(b,w)$ removes rows $b$ through $b+w-1$.

| Layer | Start | Gaps selected by SK |
|---|---|---|
| 1 | 120 | (136,25), (168,35), (336,77), (630,119) |
| 2 | 480 | (536,232), (1008,288), (1496,275) |
| 3 | 1776 | none |

The entire certificate can be checked independently of the search. Let $S$ be the three starts and $G$ the seven pairs. Check for $0\le j<1776$ that

$$
z_j\le [j=7]+\sum_{a\in S}[j\ge a]-\sum_{(b,w)\in G}[b\le j<b+w].
$$

Brackets are 1 when true and 0 otherwise. `certificate` does this with the explicit list of residues in [the earlier proof](prime_cover.md#a-better-upper-bound-from-the-second-run). For all larger $j$ the right side is 3, and only three positive terms can contribute. This avoids checking a potentially huge common period.

Multiply by the prime-power weights and sum. The result is

$$
H\le\psi(8n)-\psi(7n)+\sum_{a\in S}\psi(N/a)
-\sum_{(b,w)\in G}\left(\psi(N/b)-\psi(N/(b+w))\right).
$$

## How the list was found

The host starts with divisors 7 and 8. In each of four rounds, try an unused divisor $9\le i<210$ at a jump of the current row table. Add a term of sign opposite to that jump. Retain the candidate with the largest exact rational margin below. This is a heuristic guided by the evolving table. The search bounds, four rounds and cutoff 1776 were chosen after exploratory runs. We claim no global optimum.

For any candidate charge every positive term from the cutoff onward. Below it use the first hit of each layer, then take all beneficial gaps. A start $a$ costs $56U/a$ in units of $An$. A gap saves $56/b-56U/(b+w)$. Its saving is positive exactly when $77w>13b$. Gaps in different layers may overlap because they account for separate units.

| Candidates | Signed term added | Margin after gap selection |
|---|---|---|
| initial | none | −0.13578131 |
| 27 | +56 | −0.08948362 |
| 26 | −49 | −0.02060804 |
| 25 | +104 | 0.00887967 |
| 24 | −80 | 0.02749870 |

Adding −49 directly to the initial pair gives **−0.243513**. Rejecting that divisor permanently on its first score would lose the second move. Rechecking all 16 subsets of these four signed terms gives just two positive margins, the last two rows of the table.

The host scores candidates and constructs the final lists of gaps. [`Plan`](prime_cover.py) selects the gaps in pure SK for the winning list, and we compare with the rational scores. One attempt to pass all 52 original pairs together exhausted the native workspace. That run is unknown. We can exclude $7w<b$ since then $77w<13b$. Divide each remaining pair by its gcd and share identical queries. Nine pairs need eight distinct comparisons because $(1496,275)=11(136,25)$. The resulting SK calculation takes 163,761 contractions including observation. Preprocessing, the proof of the tail bound and the prime checks are external.

## Quantitative conclusion

The six signed terms give $\sum 56t/i=633/910$. Thus the exact linear margin is

$$
m=\frac{633}{910}-\sum_{a\in S}\frac{56U}{a}
+\sum_{(b,w)\in G}\left(\frac{56}{b}-\frac{56U}{b+w}\right)
=\frac{2579094183826687}{93789683737333584}>\frac{27}{1000}.
$$

Without any gaps it is $-4272/185185$. The best single gap still fails. The two at 536 and 168 already suffice for a positive slope.

Let $n\ge2^{32}$, $L=\log(8n)$ and let $P$ count primes strictly inside the interval. Every argument of $T$ and $\psi$ in the estimates is at least one. Six factorial estimates and seven lower bounds cost at most $13E(8n)$. The three starts and seven right boundaries use upper bounds at arguments below $n$, costing at most $600\sqrt n$. Higher powers have bases at most $\sqrt{8n}$, each contributing at most $L$ in total. For real $n$ allow an additional $L$ for a prime at the excluded right endpoint. Consequently

$$
PL\ge mAn-600\sqrt n-13E(8n)-\sqrt{8n}\,L-L .
$$

Each error divided by $n$ decreases from the stated threshold by differentiation. There $L=35$, $13E(8n)+L<2^{16}$ and $\sqrt8<3$. The ratio left after subtracting errors exceeds $27/1000-706/2^{16}>1/64$, as required.

## Covering a continuum with 160 primes

A prime $p$ works for every real $x$ in $(7p/8,p)$. Start with 37. Given $p$, take the largest prime $q$ strictly below $8p/7$ and check $q>p$. The strict inequality $7q<8p$ gives overlap, so even the ends of the individual intervals leave no holes. Trial division verifies the primes independently of the search. The chain covers $(259/8,33811783493)$, reaching past $7\cdot2^{32}$. The quantitative argument covers the rest.

<details>
<summary>Prime witnesses in order</summary>

```text
37 41 43 47 53 59 67 73
83 89 101 113 127 139 157 179
199 227 257 293 331 373 421 479
547 619 701 797 907 1033 1171 1327
1511 1723 1951 2221 2531 2887 3299 3769
4297 4909 5591 6389 7297 8329 9511 10867
12413 14177 16193 18503 21143 24151 27583 31517
36017 41161 47041 53759 61417 70183 80209 91639
104729 119689 136777 156307 178627 204143 233297 266603
304687 348209 397951 454799 519769 593993 678833 775807
886619 1013267 1158011 1323437 1512493 1728547 1975481 2257691
2580203 2948797 3370051 3851459 4401667 5030471 5749091 6570379
7509001 8581693 9807649 11208733 12809969 14639953 16731371 19121551
21853147 24974993 28542821 32620349 37280381 42606127 48692671 55648759
63598573 72684083 83067521 94934309 108496319 123995771 141709367 161953553
185089757 211531139 241749847 276285539 315754877 360862699 412414511 471330859
538663837 615615811 703560919 804069593 918936673 1050213331 1200243787 1371707137
1567665287 1791617449 2047562761 2340071689 2674367627 3056420117 3493051559 3992058911
4562353013 5214117703 5958991651 6810276163 7783172729 8895054491 10165776559 11618030351
13277748931 15174570199 17342365939 19819846759 22651253413 25887146749 29585310569 33811783493
```

</details>

For integers $n\ge5$ use $x=7n$. For $n=3,4$ use 23 and 29. The open intervals for 1 and 2 contain no primes.

Run `python3 -B research/prime_layers.py` to reproduce the search, SK selection, direct row checks, exact margin and finite cover. To repeat the subset check from `research/` use

```python
from itertools import combinations
from prime_layers import BASE, score, search

terms = search()[2:]
assert [sum(score(BASE+s)>0 for s in combinations(terms,k))
        for k in range(5)] == [0,0,0,1,1]
```
