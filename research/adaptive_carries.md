# Carry counts that choose the next question

[Search and SK execution](adaptive_carries.py) · [Worked binary tree](../book/en/primes.md#adaptive-carries) · [Interactive replay](https://tertiozhang.github.io/algebra-in-sk/#numbers/adaptive-carries)

Keep the same hidden $0\le n<p^3$ throughout. At each step choose $1\le k<p^3$ and learn the number of carries in $n+k$, including the last carry out. For prime $p$ this is $\nu_p\binom{n+k}{k}$ by [Kummer's theorem](https://doi.org/10.1515/crll.1852.44.93), also [proved here by Granville](https://www.cecm.sfu.ca/organics/papers/granville/paper/binomial/html/node3.html). The count for the product of the next $k$ integers differs by the known $\nu_p(k!)$.

We count queries in the worst case, allow the next length to depend on earlier answers, and require exact recovery. A legal strategy only obtains information about the input through these answers. This is a restriction on the mathematical game. Untyped SK alone does not enforce access restrictions.

## What changes when we can branch?

| Prime | Starts | [Fixed optimum](carry_bound.md) | Adaptive optimum | First length in one optimal tree |
|---:|---:|---:|---:|---:|
| 2 | 8 | 3 | 2 | 3 |
| 3 | 27 | 4 | 3 | 13 |
| 5 | 125 | 7 | 5 | 38 |
| 7 | 343 | 9 | 6 | 123 |

For arbitrary $p$ let $A(p)$ be the optimal adaptive depth. Then

$$
\left\lceil\log_4(p^3)\right\rceil
\le A(p)\le
\left\lceil\log_2 p\right\rceil+
\left\lceil\log_2(2p-1)\right\rceil.
$$

Four possible answers give the lower bound by counting leaves. The upper bound below uses the top digit as a way to read the other two. For example, in base 101 there are 1,030,301 starts. The fixed optimum is 135 questions. The adaptive strategy uses at most 15. The unrestricted adaptive optimum there is between 10 and 15.

## Knowing one digit makes two carries visible

Write the digits of the start as $(a,m,b)$ and of the length as $(t,u,l)$, most significant first. Then

$$
L=[b+l\ge p],\quad M=[m+u+L\ge p],\quad T=[a+t+M\ge p].
$$

First use lengths $tp^2$ to compare $a$ against arbitrary interior thresholds $p-t$. Ordinary bisection finds $a$ in at most $\lceil\log_2 p\rceil$ questions. At every subsequent step choose $t=p-1-a$. Now $T=M$, so the answer is

$$
Q=L+2M.
$$

The values 0, 1, 2, 3 tell us exactly which of the two lower positions carried. We can ask about both remaining digits in one addition. There is still a dependency because a low carry changes the middle threshold by one.

## Exact depth for the remaining rectangle

Suppose $a$ is known and every combination of $w$ consecutive middle digits and $v$ consecutive low digits is possible. The exact remaining worst-case depth is

$$
\left\lceil\log_2(w+v-1)\right\rceil.
$$

In particular a two-by-two square takes two questions even though there are four possible answers to a question.

**Construction.** Write the intervals as $[m_0,m_0+w)$ and $[b_0,b_0+v)$. For a nonsingleton rectangle take

$$
H=m_0+\lceil w/2\rceil,\quad X=b_0+\lceil v/2\rceil,\quad u=p-H,\quad l=p-X.
$$

Both thresholds lie between 1 and $p$. They cannot both equal $p$ unless both intervals are singletons, so the length is positive. Read $L=[b\ge X]$ and $M=[m\ge H-L]$ from the answer. Intersect each interval with the corresponding half. Let $D=w+v-1$. Every resulting nonempty rectangle has $D'\le\lceil D/2\rceil$.

* If $w=2r+1$, either middle cut leaves at most $r+1$ values, and the low part has at most $\lceil v/2\rceil$.
* If $w=2r$, the larger low half ($L=0$) gets a balanced middle cut with $r$ values on each side. The smaller low half ($L=1$) can keep $r+1$ middle values. Thus $D'\le r+\lfloor v/2\rfloor$.

Iteration ends at $D=1$. Substituting $w=v=p$ gives the second term of the upper bound.

**Necessity.** Even grant the two separate answers $L,M$ at every step. Given $a$ they determine the total for any legal length. If both low outcomes occur, let their widths be $v_0,v_1$ and let $w_0,w_1$ be the larger remaining middle widths under the two thresholds. We have $w_0+w_1\ge w+1$. For odd $w$ this follows by rounding. For even $w$, the two thresholds one unit apart cannot both bisect the interval exactly. Consequently the two larger children have combined size parameter at least

$$
(w_0+v_0-1)+(w_1+v_1-1)\ge w+v-1.
$$

One retains at least $\lceil D/2\rceil$. If only one low outcome occurs the low width stays $v$ and at least $\lceil w/2\rceil$ middle values survive on one branch, giving the same bound. An adversary can keep choosing such a branch. The stronger observation model cannot finish sooner, proving optimality on the rectangle. This result does not require that learning the top digit first be optimal in the unrestricted game.

## Exact small trees

The host recursively tests a remaining set $U$ and depth $d$. A singleton or empty set needs no question. Otherwise a feasible length must make **every** answer class feasible at depth $d-1$. Each nonconstant query strictly shrinks all nonempty children, so the recursion is finite.

The search discards a candidate immediately if any class has more than $4^{d-1}$ starts. It merges lengths inducing the same unordered partition on $U$, retains the actual order of the representative's four branches for execution, tests the hardest-looking child first by size, and caches subproblems. The order affects which witness tree is found. It cannot discard a solution. The bit masks represent finite candidate sets in the host search and impose no binary encoding on SK numerals.

Depths one below the table fail for bases 2 and 3 by leaf count. In bases 5 and 7 even the counting bounds of four and five questions cannot be attained. The complete feasibility recurrence rejects both. Run `python3 -B research/adaptive_carries.py --full` for both negative and positive checks, including base 7. There is no search timeout interpreted as a negative answer.

## SK execution and scope

In [lesson 43](../book/en/primes.md#adaptive-carries), `Turn` rotates four possible results. A Church numeral $r$ applied to `Turn` and `PickFirst` selects branch $r$ when given the four continuations, numbering them from zero. Each internal node passes the same input function to the selected continuation. At a leaf `K n` discards that function and returns the discovered numeral. Empty branches have a dummy leaf that no legal input reaches.

The host supplies the rules, the tree skeleton used to compile each decision and the closed input function built from three [digit operations](kummer_blocks.md). The small trees' actual lengths and continuations come from search. The compiled tree makes every branch decision by S/K reduction without host decoding in the middle. For all 503 starts in the table we independently trace the chosen questions with binomial valuations and check the final numeral by complete SK execution. A reduction budget failure stops the test. The number of queries measures decision depth and does not count SK contractions, tree size or synthesis cost.

The general rectangle proof is external mathematics. The host tests the constructive strategy on all starts in bases 2 through 23 in the full run. The carry analysis also applies to composite bases. We make no claim of priority or of a general exact formula for the unrestricted adaptive optimum.
