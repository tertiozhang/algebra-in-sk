# How many ways can the same minimum win?

[Interactive example](https://tertiozhang.github.io/algebra-in-sk/#numbers/product-sum) · [First lesson](../book/en/natural-numbers.md#how-many-ways-can-the-same-minimum-win) · [Code](product_sum.py) · [Chinese notebook](../研究日志.md#product-sum)

For $k\ge2$, let $M(k)$ be the smallest common sum and product of a multiset of $k$ positive integers. Count repeated entries, ignore order. For $k=61$ there are exactly three ways to attain 72. Here and below the missing entries are ones.

| Factors above one | Ones | Sum | Product |
|---|---:|---:|---:|
| 2, 2, 2, 9 | 57 | 72 | 72 |
| 2, 6, 6 | 58 | 72 | 72 |
| 3, 3, 8 | 58 | 72 | 72 |

**Two results.** Starting from any fixed nonempty list of factors above one, append twos and fill the gap with ones. Eventually the resulting value is minimal at every subsequent length in this construction, and the whole set of minimizers persists under the same operation. By choosing different starting lists, the number of ties can be made arbitrarily large.

The minimum problem is [Project Euler 88](https://projecteuler.net/problem=88). For the related problem of distinct multisets with equal sums, products and sizes, see [Cha et al.](https://arxiv.org/abs/1811.07451) and the earlier [triple experiment](triple_products.md). Here the sum must also equal the product, and any ties counted must attain the minimum at that length. The arguments below were derived for this project. No priority claim is made.

## Remove the ones before searching

For factors $x_i\ge2$, set

$$
p=\prod x_i,\qquad d=\sum(x_i-1),\qquad k=p-d.
$$

The number of ones required is $p-\sum x_i$. This is nonnegative for at least two factors since $ab\ge a+b$ for $a,b\ge2$, and combining two entries only increases the sum. A single factor gives length one. Thus for $k\ge2$ this encoding and padding are inverse.

The list $2,k$ with $k-2$ ones gives $M(k)\le2k$. To solve all lengths through $L$, we only need products up to $2L$. Keep factors in nondecreasing order. Appending $x$ gives length $(p-1)x-d+1$ so after the first factor the exact upper limit on the next candidate is

$$
\min\left(\left\lfloor 2L/p\right\rfloor,
          \left\lfloor(L+d-1)/(p-1)\right\rfloor\right).
$$

Length rises by $(p-1)(x-1)$, so no continuation of a rejected prefix can bring it back. The first factor cannot exceed $\sqrt{2L}$.

A separate exclusion test uses $w(q)=\sum_{\ell\mid q}\nu_\ell(q)(\ell-1)$ over prime divisors. Combining factors $a,b$ raises $d$ by $(a-1)(b-1)$, so $w(q)$ is its minimum over all factorizations. If $w(q)>q-k$, value $q$ is impossible at length $k$. The converse can fail. For instance $q=8,k=3$ gives $w=3\le5$, but the possible costs are 3, 4 and 7.

## A certificate for every smaller value at once

Write $p=u2^t$ with $u$ odd and suppose we have a feasible witness at length $k$, with $d=p-k$. A sufficient condition for minimality is

$$
2^t\ge d,\qquad k^2>3^{d-1}.
$$

Suppose a smaller value $q=p-g$ works. Since $q>k$ we have $1\le g<d\le2^t$. Therefore $\nu_2(q)=\nu_2(g)$. Even if all available twos stand alone, the number $b$ of entries equal to 2 is at most $\nu_2(g)\le g-1$. Every integer $x\ge3$ satisfies $x^2\le3^{x-1}$ by induction from 3. The total cost of the competitor is $q-k=d-g$, so

$$
q^2\le 4^b 3^{d-g-b}=3^{d-g}(4/3)^b\le 3^{d-1}<k^2.
$$

This contradicts $q>k$. The key is that any nearby smaller product loses almost all the twos. A failed certificate alone says nothing about optimality.

## Why the whole set of winners stabilizes

One step appends a 2 and adjusts the number of ones, taking $(p,k)$ to $(2p,k+p-1)$. A winner can lose at the next step. At length 20 the minimum is 28 from $2,2,7$. At length 47 the proposed 56 loses to 54 from $2,3,3,3$.

Two quantities are unchanged by every step, the odd part $u$ of $p$ and $c=d-t$. Keep only factors $x\ge3$ in a template. Let $v(x)=\nu_2(x)$ and $h(x)=x-1-v(x)$. The exact requirements are

$$
\prod_{x\text{ in template}} x/2^{v(x)}=u,\qquad
\sum h(x)=c,\qquad j=\sum v(x)\le t.
$$

Fill the template with $t-j$ separate twos, then the required ones. Conversely stripping the ones and twos recovers exactly that template. This description is for lengths $k\ge2$.

Each $h(x)$ is positive and $v(x)\le2h(x)$. Indeed $3v(x)\le2(x-1)$ is immediate for $v=0,1$ and follows from $3v\le2(2^v-1)$ for $v\ge2$. Consequently $x\le 3h(x)+1$ and $j\le2c$. This gives a finite template search independent of $t$. The recursion divides the remaining odd part and subtracts the cost, rejecting a factor as soon as either constraint fails. Once $t\ge2c$ all templates are present.

**For every $t\ge\max(4,4c)$ every template is optimal.** Here $d=t+c\le5t/4$, so $2^t\ge d$ and $k\ge 2^t-5t/4\ge(11/16)2^t$. Since $3^5<4^4$,

$$
3^{d-1}\le 3^{5t/4}/3 < 4^t/3 < k^2.
$$

Apply the certificate. At each further step one new 2 and $p-2$ new ones give a bijection on the optimal multisets, because all templates are already present. This is a sufficient threshold. It need not be the earliest one.

## Exactly five lasting forms from the first ambiguous triples

The triples $(1,6,6)$ and $(2,2,9)$ both have sum 13 and product 36. After adding $r$ twos and padding with ones, $p=36\cdot2^r$ and $k=p-10-r$. Here $u=9$, $c=8$, $t=r+2$. The odd divisibility and cost tests allow only 3, 4, 6, 8 and 9. The odd part 9 is supplied by one 9 or two factors from 3 and 6. The remaining cost is filled by fours and eights.

| Template | $j$ | First $r\ge0$ |
|---|---:|---:|
| 9 | 0 | 0 |
| 6, 6 | 2 | 0 |
| 3, 3, 8 | 3 | 1 |
| 3, 4, 4, 6 | 5 | 3 |
| 3, 3, 4, 4, 4, 4 | 8 | 6 |

At $r=0$ both initial witnesses lose to 32 at length 26. For $r=1,\ldots,9$ the smallest margins $w(q)-(q-k)$ over $k\le q<p$ are respectively **2, 4, 8, 9, 18, 19, 24, 32, 46**. They exclude every smaller product. For $r=10$ the certificate holds at $p=36864,k=36844,d=20$. At the next step the power of two doubles, $d$ rises by one and $k$ more than doubles. Hence both inequalities persist. There are exactly three minimizers for $r=1,2$, four for $r=3,4,5$ and five for all $r\ge6$.

## Arbitrarily many minimizers

For $m\ge1$, choose independently at each scale $a=m+1,\ldots,2m$ between

$$
(a,6a,6a)\quad\text{and}\quad(2a,2a,9a).
$$

Both choices contribute sum $13a$ and product $36a^3$. All $2^m$ unions are distinct even after forgetting order. Only the first choice leaves a marker at $a$ in the interval $[m+1,2m]$. Adding the same multiset to all lists preserves their distinctness.

The starting cost is $D=\sum(13a-3)=(39m^2+7m)/2$. Append $4D$ twos. Now $t\ge4D$, $c\le D$ and all lists have cost $d=5D$. Pad with ones. The stability theorem makes all $2^m$ lists minimal at the **same** length. There may be other winners too.

**How fast can the worst tie grow with excess?** Let $W(L)$ be the maximum number of minimizers over lengths with $M(k)-k\le L$. It exists for $L\ge2$ since $x\le2^{x-1}$ implies $M(k)\le 2^L$. Then

$$
\log W(L)=\Theta(\sqrt L).
$$

For the lower bound take $m=\lfloor\sqrt{L/115}\rfloor$ for large $L$, since $5D\le115m^2$. For the upper bound, subtract one from every entry and discard zeros. At fixed $k$ this injects the minimizers into partitions of $d$. If $p_d$ counts those partitions and $s>0$, choosing each part's multiplicity independently gives

$$
\log p_d \le sd + \log\prod_{i\ge1}(1-e^{-si})^{-1}
= sd + \sum_{r\ge1}\frac{1}{r(e^{sr}-1)}
\le sd+2/s.
$$

Use $e^x-1\ge x$ and $\sum 1/r^2\le2$, then $s=1/\sqrt d$. This is a worst case over a budget on the excess, with no assertion about typical lengths.

## What SK computes

The host searches for the templates and proves the bounds. The closed SK terms build the lists, filter out unavailable choices and calculate the product and padded length. The [lesson with all definitions](../book/en/natural-numbers.md#how-many-ways-can-the-same-minimum-win) uses Church numerals and Scott lists. Encode each factor as its value minus one.

```text
Top      := [w] w K Nil
Pop      := [w] w 0 Nil
Push     := [w] Cons (Cons 1 (Top w)) w
Open     := [t j l] Top (j Pop (t Push (Cons l Nil)))
Factors  := FoldList ([x t] Cons (N x) t) Nil
Put      := [x w] w ([a n] Pair (Add x (B (N x) a)) (Add n (B x a)))
State    := FoldList Put (Pair 0 1)
Report   := [l] State l ([a n] Cons (N a) (Cons n Nil))
```

The stack begins with one encoded list. Each push keeps the old list and puts a copy prefixed by the code of 2 above it. Applying the numeral $j$ to Pop removes $j$ levels, leaving $t-j$ extra twos, or an empty stack if $j>t$. A missing template returns an empty list. We only report nonempty answers at lengths of at least two.

Put acts on the state $(a,n)=(p-1,k)$. For a code $x$ the state becomes

$$
\big(x+(1+x)a,\quad n+xa\big).
$$

The initial state is $(0,1)$. This realizes the exact product and length recurrence using only addition and multiplication. The resulting state is independent of factor order even though the list reader preserves order. The code for a separate 2 is the same term `I` that performs one iteration. No intermediate numerical decoding is required when connecting Open to Report.

## Reproduction and limits

Run [`python3 -B research/product_sum.py`](product_sum.py) from the repository root.

- The length search visits 309,744 nonempty prefixes through length 18,413. A second enumeration directly tries increasing sums and sorted positive lists for lengths 2 through 18. The sum of distinct minima through length 12,000 is 7,587,457.
- Direct factorizations with products through 512, lengths at least 2 and $c\le16$ produce 570 groups. Compare every group to the template expansion, check the sufficient certificate on 53 qualifying groups against the minima table, and test the stable bijection on 195 profiles.
- For eight independent choices all 256 resulting multisets are distinct, feasible and certified. The common length takes 5,233 binary digits. This host check uses compressed ones.
- Two reducers check 355 SK observations including 115 reports. Read numerals by applying them to fresh symbols and compare lists in order. For the five templates, check factors for $2\le t\le32$ and active reports through $t=9$. Also check all winners through length 80. The maximum is 226,056 contractions with a 500,000 limit and no unknown cases.
- [`node research/check_symbols.js`](check_symbols.js) independently enumerates every decomposition at each of the eleven displayed values. It checks 45 displayed witnesses including the two nonminimal ones at the starting level. The browser checks lower candidates by factoring them and uses SK for the witness lists throughout, plus the numerical reports through $r=4$.

The search and the threshold proofs were designed by hand. The program does not synthesize the theorem or establish the smallest possible SK terms.
