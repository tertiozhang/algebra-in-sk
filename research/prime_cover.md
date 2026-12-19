# Choosing gaps in a proof about primes

[Lesson 48](../book/en/primes.md#prime-cover) · [Try competing choices](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-cover) · [Code](prime_cover.py)

**Result.** For positive integers $n$, the open interval $(6n,7n)$ contains a prime exactly when $n\notin\{1,4\}$. For $n\ge2^{36}$ it contains more than $n/(2000\log_2(7n))$ primes.

The existence result is known. See [Balliet, Corollary 2.2.13](https://arxiv.org/pdf/1706.01009#page=45) for $n>4$ and [Aoki, Higa and Sugawara](https://arxiv.org/abs/2503.06069) for elementary estimates for several families. Our question is how a program can choose the intervals used in a proof. We make no priority claim.

The [previous experiment](prime_filter.md) searched for three boundaries. It stopped with a negative margin for this family. Two things must change here. We improve an upper bound by reading more of the same periodic pattern, then let SK choose the gaps to remove. Either change alone leaves the estimate too weak.

## A better upper bound from the second run

Use the previous proof's base-2 logarithms and write

$$
f(t)=\lfloor t\rfloor-\lfloor t/2\rfloor-\lfloor t/3\rfloor-\lfloor t/5\rfloor+\lfloor t/30\rfloor .
$$

This is binary, of period 30, with ones at integer parts congruent to
$1,2,3,4,5,7,8,9,11,13,14,17,19,23,29$.
For prime powers $q=p^s$ with $s\ge1$, put

$$
\psi(x)=\sum_{q\le x}\log p,\qquad T(x)=\sum_{q\le x}f(x/q)\log p.
$$

By the [factorial estimate](prime_filter.md#converting-the-three-numbers-to-a-bound),

$$
|T(x)-Ax|\le E(x)=5(2+\log x),\quad
A=\tfrac12+\tfrac13\log3+\tfrac15\log5-\tfrac1{30}\log30>16/15
$$

for $x\ge1$. In particular $\psi(x)\ge Ax-E(x)$. The old upper bound used just the first run $[1,6)$. The second run $[7,10)$ is also present. The missing mass therefore obeys

$$
\psi(x)\le T(x)+\psi(x/6)-\psi(x/7)+\psi(x/10).
$$

**Claim.** $\psi(x)\le UAx+80\sqrt x$ for $x\ge1$, where $U=90/77$. Below 10 even the bound $\psi(x)\le2x$ from the [carry proof](interval_carries.md#why-the-stopping-point-proves-something-about-primes) suffices. For $x\ge10$ apply the claimed bound at $x/6,x/10$ and the lower bound at $x/7$. The linear coefficient closes because

$$
1-\tfrac17+U(\tfrac16+\tfrac1{10})=U.
$$

The error is at most $2E(x)+80\sqrt x(1/\sqrt6+1/\sqrt{10})<80\sqrt x$, using $E(x)\le10\sqrt x$ from 10 onward. This proves the claim by induction on successive ranges.

## From arbitrary covers to independent decisions

Group $T(7n)-T(6n)$ by $j=\lfloor42n/q\rfloor$. The row coefficient is $f(j/6)-f(j/7)$. Row 6 contributes the desired $\psi(7n)-\psi(6n)$. Discard negative coefficients when taking an upper bound. The first later positive row is 42. Initially charge everything from there onward, i.e. $\psi(n)$.

Suppose rows $b,\ldots,b+w-1$ form a maximal gap between positive runs. We can remove exactly

$$
\psi(42n/b)-\psi(42n/(b+w))
$$

from the charge. Each gap has its own endpoints. The **linear saving** in units of $An$ is $42(1/b-U/(b+w))$. Thus the rule is

$$
\boxed{77w>13b.}
$$

Choosing a smaller piece of a gap cannot improve the saving. Splitting a gap into pieces only adds boundary costs. Distinct gaps are disjoint, so the maximizing choice takes every positive saving. This optimizes the linear coefficient, before the lower-order errors.

**Sharpness for this information.** Consider the relaxed problem with just a nondecreasing cumulative mass $M(y)$ and bounds $y\le M(y)\le Uy$, after removing the factor $A$ and the errors. At the top set $M(n)=Un$. In every gap $(l,h]$ set $M(l)=Ul$ and $M(h)=\max(h,Ul)$. These endpoint values are nondecreasing in order of their arguments and stay between the two lines. Linear interpolation across gaps and intervening positive bands, with $M(0)=0$, achieves all the minimum gap masses simultaneously. This also works for infinitely many endpoints tending to zero. So this estimate is best possible with those bounds alone once nonpositive rows are discarded. The extremizer need not describe actual primes.

## What the SK program returns

The sign pattern repeats every 1,260 rows. Enumerating one period gives 48 gaps, none wider than 82 rows. A translated gap can only become less attractive. All $b\ge486$ fail even with width 82, so 19 candidates remain. The check also runs the full period without that pruning.

`Plan` receives a Church list of pairs $(b,w)$. The [lesson's `Split`](../book/en/primes.md#prime-cover) compares two products using a [synthesized comparison combinator](number_choice.py). Its two continuations either retain the pair or carry on with the rest of the result. The host supplies candidates and observes the returned list. It does not select between the two continuations.

| Start b | Width w | Rows skipped | 77w − 13b |
|---|---|---|---|
| 49 | 21 | 49–69 | 980 |
| 119 | 21 | 119–139 | 70 |
| 144 | 30 | 144–173 | 438 |
| 216 | 42 | 216–257 | 426 |

For this set $S$ the linear margin is

$$
m=1-U+42\sum_{(b,w)\in S}(1/b-U/(b+w))
=\frac{50527}{16789608}>\frac3{1000}.
$$

The first three in row order leave $-151/130152$. The three **largest savings** start at 49, 144 and 216. They already give $451/628488>0$ and no two suffice. Thus the shortest list giving a positive slope differs from the best margin. The finite threshold below uses all four.

Optimizing all gaps with the previous $U=6/5$ still yields $-7411/121800$. Keeping only the first gap with the improved bound gives $-1/77$. For $(7n,8n)$ even the optimized linear margin with the improved bound is negative. None of these failures excludes primes.

As a separate control, exactly 6 of the 524,288 subsets of the 19 retained candidates have positive margin. Only one maximizes the margin. This small replay from the `research` directory uses a common denominator, adding the option to take each gap to every existing subset.

```python
from fractions import Fraction as F
from math import lcm
from prime_cover import U, pattern, prune

_, gaps = pattern(7)
gains = [42*(F(1,b)-U/(b+w)) for b,w in prune(gaps)]
den = lcm(77, *(v.denominator for v in gains))
scores = [int((1-U)*den)]
for gain in gains:
    scores += [x+int(gain*den) for x in scores]
assert len(scores) == 524288
assert sum(x>0 for x in scores) == 6
assert scores.count(max(scores)) == 1
assert F(max(scores),den) == F(50527,16789608)
assert min(i.bit_count() for i,x in enumerate(scores) if x>0) == 3
```

## Error budget and finite witnesses

For $n\ge2^{36}$, all arguments used in the bounds are at least 10. We have

$$
T(7n)-T(6n)\le\psi(7n)-\psi(6n)+\psi(n)-
\sum_{(b,w)\in S}(\psi(42n/b)-\psi(42n/(b+w))).
$$

The two $T$ errors cost less than $60\sqrt n$. There are five upper estimates for $\psi$ at arguments at most $n$ and four lower estimates, together costing at most $(5\cdot80+4\cdot10)\sqrt n$. Higher powers in the target cost at most $\sqrt{7n}\log(7n)$. The endpoint $7n$ is composite. Writing $P$ for the count of primes, we obtain

$$
P\log(7n)\ge mAn-(500+3\log(7n))\sqrt n.
$$

The correction divided by $n$ decreases in this range and is at most $617/2^{18}$ at the start. Since $(3/1000)(16/15)-617/2^{18}>1/2000$, the quantitative claim follows.

For $n=1,4$ the intervals are empty of primes. For $n=2,3$ use 13 and 19. Starting at $n=5$, check each witness $p$ below by trial division, require $6n<p<7n$, then advance to $\lfloor(p-1)/6\rfloor+1$. Each witness works throughout the intervening inputs. The last covered input is 70,211,015,511, past $2^{36}-1$.

<details>
<summary>152 witnesses for the remaining finite range</summary>

```text
31 41 47 53 61 73 89
103 113 131 151 181 211 251
293 337 397 467 541 631 739
863 997 1163 1327 1553 1811 2113
2467 2879 3359 3919 4567 5333 6221
7253 8461 9871 11519 13421 15649 18257
21283 24821 28949 33773 39397 45959 53617
62549 72973 85133 99317 115861 135173 157679
183959 214607 250361 292081 340757 397549 463807
541097 631273 736471 859213 1002403 1169473 1364381
1591753 1857049 2166557 2527643 2948917 3440399 4013783
4682737 5463197 6373709 7435979 8675309 10121183 11808031
13776031 16072039 18750713 21875827 25521761 29775367 34737893
40527533 47282077 55162427 64356137 75082157 87595841 102195113
119227601 139098863 162282007 189329009 220883843 257697793 300647411
350755303 409214521 477416941 556986433 649817501 758120413 884473817
1031886113 1203867107 1404511573 1638596779 1911696239 2230312247 2602030927
3035702749 3541653211 4131928751 4820583527 5624014111 6561349777 7654908077
8930726083 10419180419 12155710471 14181662221 16545272567 19302817981 22519954291
26273279951 30652159933 35760853243 41720995403 48674494577 56786910331 66251395391
77293294577 90175510339 105204762067 122738889083 143195370583 167061265681 194904809917
227388944899 265287102361 309501619411 361085222647 421266093067
```

</details>

Run `python3 -B research/prime_cover.py --full`. Python constructs the gap lists, checks the SK outputs independently using the period table, evaluates exact fractions, and verifies the prime certificates. The 19-pair SK run uses 653,102 contractions against 1,709,309 for 48 pairs, including reading the selected list. Neither figure includes host preprocessing. The analytic argument, gap rule and optimality proof were derived externally.
