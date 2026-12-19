# When do two rational clocks become one?

[SK implementation](prime_clocks.py) · [First example](../book/en/primes.md#prime-clocks) · [Compare the programs](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-clocks)

Count completed ticks after $n$ input steps. Write

$$
R_{u,v,h}(n)=\left\lfloor\frac{un+h}{v}\right\rfloor,\qquad 0<u<v,\quad 0\le h<v.
$$

Take a prime period $p$, integers $1<b<d<p$ with $\gcd(b,d)=1$, and an unshifted first clock. Can the following replacement be made for **every** integer $n\ge0$?

$$
R_{b,d,e}(R_{d,p,0}(n))=R_{b,p,h}(n).
$$

The two sides always add $b$ after another $p$ steps. Agreement at the end of each period therefore says very little. We require pointwise equality of counts, equivalently identical tick times. Both sides start at zero and increase by at most one per step.

## The sparse case

Suppose $p\ge2d$. The complete number of phase pairs $(e,h)$ is

$$
\begin{cases}
\max(0,d-(b-1)c),&p-d=bc\text{ for an integer }c,\\
0,&b\nmid(p-d).
\end{cases}
$$

If any pair works, **the same phase $e=h=b-1$ works on both sides**. In particular the two-step clock with this prescribed phase has a constant-size arithmetic test for replacement. The bit cost of the arithmetic depends on the inputs.

A sharp consequence is $p\le3d-2$ whenever replacement is possible. Indeed $(b-1)c\le d-1$ gives $p=d+bc\le d+2(d-1)$. The choice $b=2$, $p=3d-2$ attains the bound when $d$ is odd and $p$ prime, for example $(p,d,b)=(13,5,2)$.

| $p,d,b$ | All pairs $(e,h)$ |
|---|---|
| 11, 5, 2 | (1, 1), (3, 5) |
| 13, 5, 2 | (1, 1) |
| 17, 7, 3 | None |
| 31, 13, 3 | (2, 2) |
| 101, 37, 2 | (1, 1), (8, 20), (15, 39), (23, 61), (30, 80) |

## A test for all densities

The final single clock ticks at exactly the $b$ positions $1\le n\le p$ for which

$$
r=(bn+h)\bmod p\ \in\{0,\ldots,b-1\}.
$$

Each $r$ labels one such position $n_r$ because $b$ is invertible modulo $p$. These labels need not appear in time order. Write $j_r=(bn_r+h-r)/p$ for the final tick number. For the first clock put $X_r=\lfloor dn_r/p\rfloor$ and $s_r=dn_r-pX_r$. Two conditions determine whether these ticks can be produced.

1. **Time.** The first clock must also tick there, so $s_r<d$ for all $r$.
2. **Rank.** The second clock must issue its $j_r$-th tick at input $X_r$. This means $0\le bX_r+e-dj_r<b$. Define

$$
E_r=dj_r-bX_r=\frac{b s_r+d h-d r}{p}.
$$

Thus $E_r\le e\le E_r+b-1$ for each $r$. The $E_r$ are distinct modulo $b$ because $j_r$ runs through $1,\ldots,b$ and $\gcd(b,d)=1$. The intervals intersect exactly when $\max E_r-\min E_r=b-1$. The unique phase is $e=\max E_r$. It lies between 0 and $d-1$ because the first tick has $X_r\ge1$ and the last has $X_r\le d$, giving an upper and a lower bound respectively.

These two tests suffice. They put every required tick at the correct time and the composition has only $b$ ticks per period. To enumerate candidates choose $0\le s_0<d$, compute $h\equiv-bd^{-1}s_0\pmod p$, and walk

$$
s_r\equiv s_0+db^{-1}r\pmod p.
$$

Stop on any timing failure or as soon as the error range reaches $b$. This tests at most $db$ positions with early rejection. It does not iterate over all $dp$ phase pairs and their entire periods.

**Why zero phase fails even for a dense first clock.** If $e=0$ then $0\ge E_0=(b s_0+d h)/p$ forces $s_0=h=0$. Now $E_1=(b s_1-d)/p$ is an integer greater than $-1$ and at most zero. This would require $b\mid d$, excluded by hypothesis.

**A failed shortcut.** Mere inclusion of the tick sets loses the ranks. With $(p,d,b)=(17,13,8)$ the phases $h=6,7,8$ all pass the time test, yet none passes the rank test. There is no replacement for any phase pair. The pulse sets here are rational Beatty sequences up to a shift, since the $j$-th pulse is at $\lceil(jp-h)/b\rceil$. For related disjointness results see [Jamie Simpson, Disjoint Beatty Sequences (2004)](https://www.emis.de/journals/INTEGERS/papers/e12/e12.pdf). Inclusion can be tested by disjointness from a complement. The rank condition additionally prescribes how to select ticks inside the first clock. No priority claim is made.

## Proof of the sparse formula

If all $s_r$ lie in $[0,d-1]$ and $p\ge2d$, each difference $s_{r+1}-s_r$ lies in $[-(d-1),d-1]$. All have the same residue modulo $p$, and this interval has width less than $p$. They therefore equal a single integer $a$ with $ba\equiv d\pmod p$ and $(b-1)|a|\le d-1$.

The step cannot be zero. A positive step would give $0<ba\le2(d-1)<p$, hence $ba=d$, impossible. Write $a=-c$. Then $bc$ is positive and less than $p$, so $bc=p-d$. The necessary and sufficient timing constraint is now

$$
(b-1)c\le s_0\le d-1,\qquad h\equiv c^{-1}s_0\pmod p.
$$

For each such choice $E_r=E_0-r$, so the rank condition follows automatically. Counting choices of $s_0$ proves the formula, with $e=(b s_0+d h)/p$. Choosing the smallest $s_0=(b-1)c$ yields $h=e=b-1$. The proof uses invertibility of $b$ and $d$ modulo $p$, so the same argument applies to composite periods coprime to both. Primality is a convenient sufficient condition.

## Where SK takes over

The host supplies admissible parameters, including $p\ge2d$ for the optimization. `Count` divides $p-d$ by $b$. It returns zero for a nonzero remainder, otherwise it performs truncated subtraction to compute the formula. `Compile p d b` uses that numeral as an iterator to **return a program**. A positive count selects the single clock and zero preserves the composition. This term is applied directly to $n$ without inspecting an intermediate numeral in Python. It is valid on the stated parameter domain with canonical phase $b-1$. It does not attempt arbitrary phases or test its own preconditions.

For $(101,37,2)$ at $n=100$, the composition takes 142,753 S/K contractions. The guarded version takes 81,859, including the decision and final numeral readout. For $(17,7,3)$ at $n=10$ the original takes 6,505 and the guarded version takes 9,017. The test correctly keeps the two stages in this case. Equality is on numerical inputs, with outputs read on fresh `f,x`. It does not assert equality on arbitrary SK inputs or a universal speedup.

Run `python3 -B research/prime_clocks.py --full`. An independent check intersects the possible one-stage phase intervals directly over a full period, for every permitted second phase and every admissible triple with prime $p\le101$. It matches the rank test on 21,398 triples with 65,956 phase pairs, and the sparse formula on 5,210 triples with 1,215 pairs. Seven selected triples also run through pure SK at every position from zero through the period. The proof and choice of the algorithm are external. The enumeration finds the actual pairs. A reduction over budget interrupts verification.
