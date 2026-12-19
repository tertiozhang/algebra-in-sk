# How many binomial valuations identify a two-digit start?

Choose all lengths before receiving any answers. The same integer $0\le n<p^2$ is used each time. For prime $p$, a question of length $1\le k<p^2$ asks for

$$
Q_k(n)=\nu_p\left(\prod_{i=1}^k(n+i)\right)-\nu_p(k!)=\nu_p\binom{n+k}{k}.
$$

Here $\nu_p$ counts copies of the prime. The subtraction removes a known constant, so the original product exponents give exactly the same information. [Kummer's theorem, as presented by Granville](https://www.cecm.sfu.ca/organics/papers/granville/paper/binomial/html/node3.html) gives the total number of carries in $n+k$.

**Fixed-query theorem.** The minimum number is $p$. Exactly $p+1$ unordered sets of lengths attain it. In increasing order, with cut $h=0,\ldots,p$, they are

$$
k_j=(p-1)j+[j>h],\qquad 1\le j\le p.
$$

Brackets give 1 for true and 0 for false. In base 3 the complete list is $(2,4,6),(2,4,7),(2,5,7),(3,5,7)$. Every set recovers all nine starts. The theorem about carries works in any integer base $p\ge2$. The interpretation using prime exponents requires a prime. We make no priority claim for the classification.

## Why fewer questions fail

Write $n=ap+b$ and $k=tp+l$, with digits from 0 through $p-1$. For a single question put

$$
L=[b+l\ge p],\qquad E=t+L,\qquad Q=L+[a+E\ge p].
$$

Indeed, the excess count of multiples of $p$ is $\lfloor(n+k)/p\rfloor-\lfloor n/p\rfloor-\lfloor k/p\rfloor=L$. The excess count for $p^2$ gives the second bracket. Higher powers contribute nothing since $n+k<p^3$.

Fix $b$. To distinguish each consecutive pair $a-1,a$ for $1\le a<p$, some question must have $E=p-a$. Thus the multiset $E_b$ over all the questions must contain $1,\ldots,p-1$ for **every** $b$.

Now hold $a$ fixed. At each step from $b-1$ to $b$, some low carry must switch on or every answer would stay the same. Each effective digit can only stay or increase by one. Consequently the sum of $E_b$ strictly increases. With only $p-1$ questions all the effective digits are already prescribed and the sum cannot increase. With fewer questions the required values do not fit.

## Why every optimal set has the stated form

With $p$ questions there is exactly one spare entry $u_b$ beyond the required multiset, even when it duplicates a required value. The strictly increasing list $u_0,\ldots,u_{p-1}$ lies in $0,\ldots,p$. It omits exactly one number $h$, so $u_b=b+[b\ge h]$.

At the transition to $b$ let the spare change from $u$ to $v$. For each $t$ the number of entries at most $t$ drops by one precisely when $u\le t<v$. Only a change from $t$ to $t+1$ can cause that drop. Thus exactly one question moves at each such $t$ and no others move. A low carry flips only once, so this $t$ is its original high digit and its low digit must be $p-b$.

* For $h=p$, each transition moves $t=b-1$. These give the first $p-1$ multiples of $p-1$. The initial multiset leaves $t=p-1$ for the only question that never moves, with low digit 0.
* For $h=0$, each transition moves $t=b$. The initial multiset contains two copies of 1. The stationary question has $t=1,l=0$, giving the first length $p$. Each moving length is $(p-1)(b+1)+1$.
* For $0<h<p$, the transitions before $h$ move $t=b-1$, the transition at $h$ moves both $h-1$ and $h$, and later ones move $t=b$. These account for all $p$ lengths.

This forces the displayed sets. The two necessary tests by themselves do not yet prove that starts differing in both digits separate.

## A constructive inverse

Set $c=b+[b\ge h]$ and $r=p-a$. For cut zero only, **add one to the first answer**. The first length then behaves like the formal digit pair $(0,p)$ in place of $(1,0)$, with the same effective high digit 1. All other lengths already have high digit $j-1$ and low digit $p-j+[j>h]$. In the adjusted row the low carry is $[j\le c]$. Thus

$$
A_j=[j\le c]+[j-1+[j\le c]\ge r].
$$

For $j\le c$ this is $1+[j\ge r]$. For $j>c$ it is $[j>r]$. There is always a nonempty block different from 1. Let $u,v$ be the numbers of leading and trailing ones.

| Condition | Exceptional block, inclusive | $a$ | $c$ |
|---|---|---|---|
| $c<r$ | zeros from $c+1$ to $r$ | $v$ | $u$ |
| $c\ge r$ | twos from $r$ to $c$ | $p-1-u$ | $p-v$ |

Finally $b=c-[c>h]$ since $c$ skips $h$. This recovers $ap+b$ and proves sufficiency. It also characterizes the possible observations. After adjustment a row must have the stated one-block form with $c\ne h$. Conversely each such row decodes to valid digits and the formula reproduces it.

For $p=5,h=5$ ask lengths $4,8,12,16,20$. The answers $1,2,2,1,1$ give $u=1,v=2$, then $a=3,c=b=3$ and $n=18$. The answers $1,0,0,0,1$ instead give $a=b=1$ and $n=6$.

## What runs in SK

[Code](carry_queries.py) · [Beginner example](../book/en/primes.md#carry-queries) · [Interactive decoder](https://tertiozhang.github.io/algebra-in-sk/#numbers/carry-queries)

The lengths and input digits are supplied by the host. `Probe` composes two [digit operations](kummer_blocks.md). `Decode` receives only the base, cut and a Church list of probe expressions, with no access to the hidden number. It adjusts the first entry when necessary, counts the runs from opposite ends by folds and uses the table above. The calculation for 18 takes 22,875 S/K contractions including the readout on `f,x`, with no intermediate conversion to host integers. The decoder assumes a valid row. It does not check malformed inputs. The terms were constructed by hand using bracket abstraction. The classification proof is external to SK.

Run `python3 -B research/carry_queries.py --full`. The host checks every cut and start in bases 2 through 11 and directly evaluates binomial valuations for prime bases. A separate enumeration tries 55,040 subsets of sizes $p-1,p$ in bases 2 through 5, using direct valuations except for base 4, which uses digit carries. It compares the entire family of separating sets with the formula. All 198 triples of prime base 2, 3 or 5, cut and start also run through the composed SK calculation. A budget overrun interrupts the check and gives no evidence of an incorrect answer.

The classification assumes two digits, fixed questions and exact answers. If later lengths can depend on earlier answers, a single multiset need no longer separate all starts at once.

## A third digit breaks every one of these designs

For $0\le n<p^3$, with fixed lengths $1\le k<p^3$, the minimum lies between $p+1$ and $2p-1$. Here a question counts all three outgoing carries. The product interpretation still holds for primes by the same count, now including $p^3$.

Suppose $p$ questions sufficed. Look first at the two low digits of each length. Both necessary tests above still apply. When changing only the middle digit, equal middle carries and equal low carries would force equal top carries as well. When changing only the bottom digit, some low carry must change. Thus the projections must be exactly the displayed $k_j$ for one cut $h$. The necessity argument allowed repeated effective digits, and even a zero projection cannot escape it.

Now fix the low two digits of the start and vary its top digit. The same argument forces the effective top digits to contain $1,\ldots,p-1$ plus one spare. As the low part of the start runs from 0 through $p^2-1$, each projected length $k_j$ supplies one incoming carry at threshold $p^2-k_j$. These are $p$ distinct jumps, in decreasing order of $j$. The spare goes from 0 to $p$ in unit steps. The threshold-count argument forces the top digit of question $j$ to equal $p-j$. Thus only the lengths

$$
K_j=(p-j)p^2+k_j
$$

remain possible.

For $p\ge3$, choose distinct $x,y$ in $\{0,\ldots,p-1\}$ avoiding $h$. Give the start top digit $x$, middle digit zero and bottom digit $b=y-[y>h]$. The adjusted low carry row is a prefix of $y$ ones. There are no middle carries since even the last effective middle digit is $p-1$. The top carries form a prefix of $x$ ones. Swapping $x$ and $y$ leaves every total unchanged, including after undoing the common adjustment at cut zero. Two different starts are therefore indistinguishable.

For $p=2$ the forced pairs and witnesses are small enough to list directly.

| Cut | Lengths | Indistinguishable starts | Totals |
|---|---|---|---|
| 0 | 6, 3 | 3 and 6 | 2, 2 |
| 1 | 5, 3 | 1 and 6 | 1, 2 |
| 2 | 5, 2 | 1 and 4 | 1, 0 |

For the upper bound ask the $p-1$ lengths $ip^2$ for $1\le i<p$ to determine the top digit, and the $p$ two-digit lengths for any one cut. All are fixed in advance. If the top digit is below $p-1$ the latter answers need no correction. Otherwise each answer is $L+2M$ for low and middle carries $L,M$. Recover $L+M$ by mapping $0,1,2,3$ to $0,1,1,2$ respectively. Now use the two-digit inverse. In particular three questions are necessary and sufficient in base two.

A finite check of the obstruction, run from `research/`, uses carries at powers of the base directly.

```python
from carry_queries import lengths

for p in range(2, 9):
    for h in range(p+1):
        ks = [(p-j)*p*p+k for j,k in enumerate(lengths(p,h),1)]
        def row(n):
            return tuple(sum(n%q + k%q >= q for q in (p,p*p,p**3)) for k in ks)
        assert len({row(n) for n in range(p**3)}) < p**3
        if p == 2:
            a,b = [(3,6),(1,6),(1,4)][h]
            assert row(a) == row(b)
        else:
            x,y = [d for d in range(p) if d != h][:2]
            assert row(x*p*p+y-(y>h)) == row(y*p*p+x-(x>h))
```

[Follow-up for three digits](three_carries.md) narrows the two bounds to consecutive integers for every base at least 5 and establishes exact answers for bases 5 and 7.
