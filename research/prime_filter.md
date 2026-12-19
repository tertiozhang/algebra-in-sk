# Three boundaries and a prime between 5n and 6n

[Lesson 47](../book/en/primes.md#prime-filter) · [Run the SK search](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-filter) · [Code](prime_filter.py)

For integers $n\ge2$ there is a prime in $(5n,6n)$. In fact, for $n\ge2^{20}$ we get more than $n/(12\log_2(6n))$ primes there.

This is a reconstruction of known mathematics. [Nagura's 1952 theorem](https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_pdf) already gives the ratio $6/5$ for general sufficiently large real arguments. See also [Aoki, Higa and Sugawara](https://arxiv.org/abs/2503.06069) for elementary arguments reaching substantially shorter intervals asymptotically. We use the factorial combination from [Chebyshev's memoir](https://www.numdam.org/item/JMPA_1852_1_17__366_0/) and give the details below. We make no priority claim.

## Choosing what to count

The [previous proof](interval_carries.md) counted the prime powers in one binomial coefficient and paid for smaller copies. At $d=6$ rows 2, 3 and 5 forced a cost of at least $31/30$. This time we compare two evaluations of a periodic function, so some prime powers cancel before we bound anything.

Choose the five-term template

$$
f(t)=\lfloor t\rfloor-\lfloor t/a\rfloor-\lfloor t/b\rfloor-\lfloor t/c\rfloor+\lfloor t/z\rfloor,\quad 2\le a<b<c<z.
$$

To be bounded, the linear coefficient must vanish. Thus $1/a+1/b+1/c=1+1/z$. The left side cannot exceed one if $a\ge3$ or $b\ge4$. So $a=2,b=3$ and $c<6$. Only $(c,z)=(4,12),(5,30)$ remain. Both give period $z$ because every denominator divides $z$. Directly checking one period gives only 0 and 1. For period 30 the input floors returning 1 are

$$
1,2,3,4,5,7,8,9,11,13,14,17,19,23,29.
$$

This last check licenses a useful SK shortcut. Modulo 2 the signs in $f$ disappear. Start with false and flip once for every unit of each of the five terms. The resulting selector gives the **exact** value of $f$ because we proved its range first.

## What the SK program searches

For a prime power $q=p^s$, $s\ge1$, consider $f(6n/q)-f(5n/q)$. Put $j=\lfloor30n/q\rfloor$. The difference equals $f(\lfloor j/5\rfloor)-f(\lfloor j/6\rfloor)$, since $f$ only reads the integer part. Row 5 gives the desired interval $(5n,6n]$ and all smaller rows have value zero.

Starting at row 6, look for a positive value, then a nonpositive value, then a positive value again. In the [SK definitions](../book/en/primes.md#prime-filter), `Visit` passes the current index and a suspended search with its test reversed to a handler. `K` returns the current index. `More` sends the next handler into that suspended search. With period 30 the results are

| Closed program | Result | S/K contractions including observation |
|---|---|---|
| `Edge 6 70 0` | 36 | 399,233 |
| `Edge 6 70 1` | 42 | 529,004 |
| `Edge 6 70 2` | 65 | 1,065,835 |

Each call starts afresh. Inside a call, no host code decodes an intermediate boundary. A return of 0 means no requested boundary was found within the row budget. The code also computes the differences directly using integer division. Equivalently, intersect the table of ones above with the two quotient conditions. Through row 65 the only positive rows are 5, 36 through 41 and 65.

## Converting the three numbers to a bound

All logarithms below are base 2. Define

$$
T(x)=\log\frac{\lfloor x\rfloor!\,\lfloor x/30\rfloor!}
{\lfloor x/2\rfloor!\,\lfloor x/3\rfloor!\,\lfloor x/5\rfloor!},
\qquad
\psi(x)=\sum_{p^s\le x}\log p .
$$

Counting multiples in each factorial gives $T(x)=\sum_{p^s\le x} f(x/p^s)\log p$. Since $f$ is binary and equals one throughout $[1,6)$,

$$
T(x)\le\psi(x)\le T(x)+\psi(x/6).
$$

The constants can be bounded by elementary integration. For $0\le u\le x$ and $x\ge1$, the error of approximating $\log(\lfloor u\rfloor!)$ by $u\log u-u\log e$ is at most $2+\log x$, with $0\log0=0$. For $u\ge1$ compare the sum with the integral of $\log t$ from 1 to $\lfloor u\rfloor$, then allow the last fraction of a unit. For smaller $u$ the absolute error is at most $\log e$. The balancing relation cancels both the $x\log x$ and linear integration terms. With

$$
A=\frac12+\frac{\log3}{3}+\frac{\log5}{5}-\frac{\log30}{30}>1,\qquad E(x)=5(2+\log x),
$$

we have $|T(x)-Ax|\le E(x)$. The inequality for $A$ already follows from $3>2$, $5>4$, $30<32$. Iterate the upper estimate for $\psi$ until the argument drops below one. For $x\ge1$ this gives

$$
Ax-E(x)\le\psi(x)\le \tfrac65 Ax+(1+\log x)E(x).
$$

Now $T(6n)-T(5n)$ has a lower bound $An-2E(6n)$. For an upper bound discard negative rows. Rows 36 through 41 mean $30n/42<q\le30n/36$, and rows from 65 onward mean $q\le30n/65$. Thus

$$
T(6n)-T(5n)
\le \psi(6n)-\psi(5n)+\psi(30n/36)-\psi(30n/42)+\psi(30n/65).
$$

The **gap** from 42 through 64 is essential. Charging everything from 36 onward uses up the whole linear term. Subtracting the isolated band and the later tail instead leaves a fraction

$$
1-\frac65\frac{30}{36}+\frac{30}{42}-\frac65\frac{30}{65}=\frac{73}{455}.
$$

Let $L=\log(6n)$ and let $P$ count primes in $(5n,6n)$. Higher powers in the target have bases at most $\sqrt{6n}$, each base contributing at most $L$ in total. The endpoint $6n$ is composite. Combining the bounds for $n\ge2^{20}$ yields

$$
PL\ \ge\ \frac{73}{455}An - (15+10(1+L))(2+L)-\sqrt{6n}\,L .
$$

Each error divided by $n$ decreases in this range by differentiation. At $n=2^{20}$ use $L<23$ and $\sqrt6<5/2$ to bound their sum by $6375+58880<2^{20}/16$. Since $73/455-1/16>1/12$, the claimed quantitative result follows.

## The finite check

A prime $p$ witnesses every integer from $\lfloor p/6\rfloor+1$ through $\lfloor(p-1)/5\rfloor$. Start with the first uncovered input 2. At each step verify the next prime by trial division, check that it lies strictly inside the current interval, then advance past the last input it covers. These 71 entries pass $2^{20}-1$.

```text
11 17 23 29 31 41 53 61 73
89 107 131 157 191 233 281 337 401
479 571 683 821 983 1181 1409 1669 2003
2399 2879 3449 4139 4967 5953 7129 8543 10253
12301 14759 17707 21247 25471 30559 36671 43997 52783
63337 76003 91199 109433 131321 157579 189067 226871 272249
326693 392033 470429 564497 677387 812857 975427 1170511 1404617
1685543 2022649 2427179 2912579 3495077 4194023 5032823 6039373
```

## Controls and scope

The two cases in the template and two choices of right endpoint give the following comparison. Write $h$ for the first zero of the periodic function after row 1, so the upper coefficient for $\psi$ relative to the corresponding factorial slope is $h/(h-1)$. With boundaries $u,v,w$, the margin in this same estimate is $1-d(d-1)((1/u+1/w)h/(h-1)-1/v)$.

| Period | d | u, v, w | Margin |
|---|---|---|---|
| 12 | 6 | 25, 30, 36 | −32/45 |
| 30 | 6 | 36, 42, 65 | 73/455 |
| 12 | 7 | 30, 35, 42 | −1 |
| 30 | 7 | 42, 49, 70 | −11/175 |

Only one margin is positive. A negative entry says this bound is insufficient. It does not rule out primes or other proofs.

Run `python3 -B research/prime_filter.py --full` for all twelve SK searches, budget controls and the prime list. The template, the balancing argument and the conversion of row boundaries to estimates are external mathematics. Python instantiates the two candidates, checks the period tables and computes exact rational margins. SK implements the selectors and searches their boundaries. The rest of the theorem still requires the external argument above.
