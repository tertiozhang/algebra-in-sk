# How close can two equal sums be?

[English lesson](../book/en/primes.md#prime-spacing) · [中文教材](../book/zh/primes.md#prime-spacing) · [Swap the cuts](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-spacing) · [Code](prime_spacing.py)

Take nonempty blocks of successive terms. A representation consists of its two cuts, so two different blocks remain two representations even when their sums agree. A gap counts the terms **strictly between** two disjoint blocks. Touching and overlapping blocks both have gap zero.

**Consequence for the primes.** Among all consecutive prime blocks of sum at most $X$, the lower limit of the fraction having no other representation of the same sum within a gap of $\lfloor X^{1/3}\rfloor$ is at least

$$
\frac{\log(3/2)}{\log 2}=0.5849625\ldots
$$

Competing blocks can have any length. The unit of distance is a position in the prime sequence. The same proof works for every strictly increasing positive integer sequence $a_j\sim j\log j$. In particular it applies even to [the sequence with zero coverage density](prime_blocks.md#a-sequence-close-to-the-primes-with-zero-coverage-density). A distant partner is still possible. We obtain no positive proportion of uniquely represented targets.

**A stronger warning about uniqueness.** On that modified sequence, fix any positive integer $J$. Targets with at most $J$ representations account for at most $J C(X)=o(X)$ blocks, where $C$ counts represented targets. Remove all those blocks. The same lower limit still holds for the fraction of **all** blocks having at least $J$ other representations of their sum, every one of them farther than $\lfloor X^{1/3}\rfloor$. Thus a growing empty neighborhood can coexist with arbitrarily high multiplicity. This last conclusion uses the constructed sequence, not the primes.

The arithmetic arguments are external. The SK experiment changes the reader of two blocks. The host enumerates collisions, evaluates numeric sums, and checks local bounds. The proofs use elementary counting with the prime number theorem for the prime application. No claim of priority is made.

## What exchanging two cuts counts

Write $P_j$ for the sum of the first $j$ terms, with $P_0=0$. For any positive sequence, two distinct blocks of equal sum can be ordered as $[a,b),[c,d)$ with $a<c$ and $b<d$ using zero-based positions. Otherwise one contains the other. The identity

$$
P_b-P_a=P_d-P_c \quad\Longleftrightarrow\quad P_c-P_a=P_d-P_b
$$

exchanges the two inner cuts. If $b<c$, the shared value grows by $P_c-P_b$. If $b>c$, it shrinks by $P_b-P_c$. Touching blocks stay fixed.

Let $f(n)$ count the representations. For a cutoff $X$, denote by $T$ the number of touching pairs, $O$ the number of overlapping pairs with a nonempty common block, and $B$ the number of separated pairs with a **positive gap** whose new shared value would exceed $X$. Count unordered pairs at values up to and including $X$. Then

$$
\sum_{n\le X}\binom{f(n)}2=T+2O+B.
$$

Every overlap has a separated partner below it. A separated pair with a positive gap has just one larger partner under this rule. Ignoring $B$ can lose most of the answer. At $X=10^6$ for the primes we get $204961=73+2\cdot11969+180950$. On a fixed finite list with the cutoff at its total sum, $B=0$ and the parity of the pair count is the parity of the number of three-term progressions among its prefix sums. Indeed $b=c$ means $P_a+P_d=2P_b$.

In SK take $B_{\rm comp}=S(KS)K$, $C=[f\,u\,v]\,f\,v\,u$. The 14-leaf term `Turn99` is $B_{\rm comp}\,C$. It changes a reader $R$ to $C(R\,a)$ after the first cut $a$. This gives $R\,a\,c\,b\,d$ on the four cuts, so two applications restore the original reading. The equality is after supplying the arguments. The cuts may be arbitrary SK terms. In the replay a free reader and four inert cut names expose the order.

## A sharp test for a whole family of lists

Choose any strictly increasing sublist from the progression

$$
m,m+d,\ldots,m+wd,\qquad m,d,h\ge1,\quad w\ge0
$$

with integer parameters. Blocks are consecutive **in that sublist**. We ask whether some such list admits two distinct equal-sum blocks with the shorter length at most $h$. Define

$$
e=\frac d{\gcd(m,d)},\quad Q=\frac{em}{d}+\binom e2,\quad W=w+1-e.
$$

The answer is yes exactly when there exists an integer $1\le r\le h$ with

$$
r(W-r)\ge Q.
$$

One multiplication suffices after computing the parameters. Test $r=\min(h,\max(0,\lfloor W/2\rfloor))$. The zero case fails because $Q>0$. The first successful positive $r$ is the least possible shorter length, and a witness can be made of **adjacent** blocks.

**Necessity.** Equal-length blocks at different starts have different sums by strict increase. The earlier of two equal-sum blocks must be longer. Reducing modulo $d$ forces the length difference to be a positive multiple of $e$. Compare the first $r+e$ possible terms with the last $r$ possible terms. Necessarily

$$
(r+e)m+d\binom{r+e}{2}
\ \le\ r(m+wd)-d\binom r2.
$$

Rearranging gives the test.

**Sufficiency, including the rounding step.** Take the least successful $r$, which is at most $W/2$. Since $(r-1)(W-r+1)<Q$ and $W\ge2r$, integrality gives $Q\ge r^2$. Write $Q=qr+s$ with $0\le s<r$. Use progression indices $0,\ldots,r+e-1$ for the left block. For the right block take

$$
e+q+i+\mathbf 1_{\{i\ge r-s\}},\qquad 0\le i<r.
$$

They increase strictly. As $q\ge r$ the two blocks do not intersect. The largest index is $e+r-1+\lceil Q/r\rceil\le w$. The right index sum exceeds the left by $Q-\binom e2=em/d$, giving equal totals. Keep just these two blocks to obtain the required sublist.

**Example.** In the interval 7 through 13, $7+8+9=11+13$ is possible. With only odd entries the permitted grid has $d=2,w=3,e=2,Q=8,W=2$. Its largest product is 1. No sublist works. Conversely a successful test for a grid need not supply a match in a particular sublist such as the primes. Only failure licenses pruning.

## One local check can rule out partners of every length

Take the terms up to $X$ in a strictly increasing sequence of positive integers. Every eligible block is present. For a fixed starting index $i$, inspect a window of radius $R=2h+g$ around $i$, clipped to the ends of this finite list. Let $m_i,M_i$ be the first and last values seen. Use the grid of **all integers** in $[m_i,M_i]$.

If the grid test fails, every block starting at $i$ of length at most $h$ has no distinct equal-sum partner with gap at most $g$. This includes partners extending far beyond the inspected window.

To see this, let the block have length $r\le h$. A later partner must be shorter, start no later than $i+r+g$ and fit in the window. An earlier partner must be longer. Its exclusive end lies between $i-g$ and $i+r-1$, so its last $r+1$ terms lie in the window. Comparing **only these terms** with the whole length-$r$ block already gives the necessary extremal inequality. In particular, we did not assume a bound on the longer length.

For the prime list one may use radius $2h+g+1$ and step 2 when the window excludes the first prime. If both blocks fit, the length difference must be even. If an earlier partner protrudes on the left, there are at least $r+2$ terms from that partner within the inspected window, by the increased radius. Its last $r+2$ terms are odd even if the full block begins at 2. This extra case makes the parity check sound. The code falls back to step 1 whenever the window includes the initial position.

## Bounding the exceptions by adding logarithmic changes

Use the integer version with $R=2h+g$. Set $\rho_i=M_i/m_i$. If the test allows a solution, then $h(M_i-m_i)\ge m_i$, hence $\rho_i\ge1+1/h$. The identity $\log\rho_i=\sum_j(\log a_{j+1}-\log a_j)$ over adjacent steps in the window gives

$$
\sum_i\log\rho_i\le2R\log(a_{\rm last}/a_{\rm first})\le2R\log X.
$$

Each adjacent step belongs to at most $2R$ windows. The number of starts without a certificate is at most $2R\log X/\log(1+1/h)$. Even if each contributes $h$ blocks, at most $O(h^2(h+g)\log X)$ short blocks are left undecided.

**The prime proportion.** Take $g=\lfloor X^{1/3}\rfloor$, $h=\lfloor g/\log X\rfloor$ for sufficiently large $X$. This leaves $O(X/\log X)$ undecided short blocks. The number of eligible blocks of length through $h$ is

$$
\sum_{r\le h} A_r(X)=
\sum_{r\le h}\pi(X/r)+O(h^2)
\sim X\int_1^h\frac{dt}{t\log(X/t)}
\sim X\log(3/2).
$$

The first equality bounds the loss per row by $r-1$, as in [Moser's argument](https://doi.org/10.4153/CMB-1963-013-1). The prime number theorem holds uniformly here since $X/h$ tends to infinity. The decreasing integrand has sum-integral error at most $1/\log X$, and the integral is $\log(\log X/\log(X/h))$. The same row count holds with $h$ replaced by $g$. Thus even with the literal cube-root cutoff on length, only $o(X)$ such blocks can have a nearby partner.

The total count of eligible prime blocks is asymptotic to $X\log 2$ by Moser's theorem. This proves the lower limit at the beginning of this note. For $a_j\sim j\log j$, the counting function is also asymptotic to $y/\log y$ by inversion. The maximum possible length is asymptotic to $2\sqrt{X/\log X}$ by summing $a_j$. The same integral argument through that maximum, with total loss $O(X/\log X)$, gives the same denominator.

### Counting pairs instead of blocks

Counting exceptional blocks alone could miss many partners at a single start. A second estimate controls pairs. For each eligible length $r\le h$ starting at $i$, count all distinct partners with gap at most $g$.

* When $\rho_i\le2$, a longer partner cannot have more than $2r$ terms. Its last $2r$ terms would already cost at least $2r m_i\ge r M_i$ and they lie inside the window. Any additional term is positive. Hence any actual partner fits, with length between $r/\rho_i$ and $r\rho_i$. Excluding length $r$, there are at most $r(\rho_i-1)+r(1-1/\rho_i)\le 4r\log\rho_i$ possibilities. At each length strict increase allows at most one partner.
* When $\rho_i>2$, count earlier ends and later starts instead. There are at most $r+g$ positions of each kind, each determining at most one partner by positivity. This is $O((r+g)\log\rho_i)$ as well.

Summing over $r$ and $i$ gives $O(h(h+g)^2\log X)$ unordered near pairs having at least one length at most $h$. Choosing $h=\lfloor g/(\log X)^2\rfloor$ makes this $O(X/\log X)$, while the short rows still contribute asymptotically $X\log(3/2)$ blocks. This stronger pair estimate uses a smaller length cutoff. It does not bound pairs of two long blocks or the far-apart part of the second moment.

## Reproduction

Run `python3 -B research/prime_spacing.py`. The examples below count all unordered pairs, including all three pairs when one number has three representations.

| Inclusive cutoff | All pairs | Touching | Overlapping | Partner above cutoff |
| ---: | ---: | ---: | ---: | ---: |
| 17 | 2 | 1 | 0 | 1 |
| 40 | 5 | 2 | 0 | 3 |
| 41 | 8 | 2 | 1 | 4 |
| 1,000 | 244 | 5 | 33 | 173 |
| 100,000 | 20,817 | 25 | 1,695 | 17,402 |
| 1,000,000 | 204,961 | 73 | 11,969 | 180,950 |

At one million, $g=100$ and $h=7$. Of 650,999 total representations, 217,199 use at most seven primes. The integer windows certify 203,514, the parity-aware windows 209,898. These are sufficient tests, not exact counts of isolated representations. A finite certified fraction below the asymptotic lower limit is consistent with the theorem.

A separate full scan at the same cutoff distinguishes three outcomes within the 217,199 short blocks.

| Other representations of the same target | Short blocks |
| --- | ---: |
| None anywhere | 117,914 |
| Present, but all gaps exceed 100 | 98,665 |
| At least one with gap at most 100 | 620 |

Thus 216,579 short blocks are actually isolated at this distance. Of those, almost half still have a distant partner. This comparison counts **blocks**. Two short blocks can appear as two rows of the same target's group. Replay from `research/` with the following independent grouping check.

```python
from collections import defaultdict
from prime_spacing import primes, safe

x, h, gap = 10**6, 7, 100
ps = primes(x)
positions = defaultdict(list)
for i in range(len(ps)):
    total = 0
    for j in range(i,len(ps)):
        total += ps[j]
        if total > x:
            break
        positions[total].append((i,j+1))
short = unique = close = far_only = incidences = 0
for group in positions.values():
    for i,j in group:
        if j-i > h:
            continue
        short += 1
        if len(group)==1:
            unique += 1
            continue
        nearby = sum(max(i-b, a-j) <= gap for a,b in group if (i,j)!=(a,b))
        incidences += nearby
        if nearby:
            assert not safe(ps,i,h,gap) and not safe(ps,i,h,gap,True)
            close += 1
        else:
            far_only += 1
assert short==unique+close+far_only
print(short,unique,close,far_only,incidences)
```

The pair identity is checked on 6,558 list-cutoff combinations including repeated entries. The grid test and its adjacent witness are compared with all sublists of 4,950 parameter choices (first value 1–18, step 1–5, index span 0–9, maximum shorter length 1 through span plus one). The isolation check examines 1,022 increasing lists, with a further 511 odd tails following 2. The first group includes 10,389 incidences with a competitor longer than the short-length budget. Strict increase matters. The constant list 3,3 defeats the grid pruning rule while still obeying the pair identity.

The SK code replays one and two turns for every pair at sums through 1,000. The two reducers agree on 488 calls, using 14 and 28 steps for the open readings. No case reached the 2,000-step cap. The term was composed by hand from [the rotation experiment](prime_rotations.py). The page regenerates the four touching or separated examples with both readings through 72 on the primes up to 23.

For context, [Sorenson and Waiss](https://arxiv.org/abs/2509.00236) study the multiplicity histogram. [Beker](https://arxiv.org/abs/2311.10087) studies the extremal number of distinct consecutive sums in increasing sequences. The local separation question here keeps a distance between blocks and counts representations with multiplicity.
