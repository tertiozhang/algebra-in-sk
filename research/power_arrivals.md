# Which powers reach an idempotent?

Fix a modulus $n\ge1$, a base $0\le a<n$ and positive ordinary exponents. Residue equality means equality of canonical remainders. Compare the ordinary powers $a,a^2,a^3,\ldots$ with the orbit that begins at $a$ and raises its current value to the $d$-th power at every step, $d\ge2$.

## Find the target without raising the base to a power

Start with $b_0=n$ and set $b_{j+1}=b_j/\gcd(b_j,a)$. Let $h$ be the number of strict divisions, $u=b_h$ the surviving factor, and $v=n/u$. At every prime the exponent in $b_j$ is exactly what remains after removing the contribution of $a^j$. Thus $b_j=n/\gcd(n,a^j)$ (starting with $a^0=1$). The divisions stop at the largest divisor $u$ of $n$ coprime to $a$. All other prime powers go entirely into $v$, and $h$ is the least nonnegative exponent for which $v\mid a^h$. This includes $a=0$: for $n>1$ the sole strict division removes all of $n$. Each strict division at least halves the modulus. Computing this split requires neither a factorization nor a list of powers.

Put $L=\operatorname{ord}_u(a)$, with $\operatorname{ord}_1(a)=1$. On a prime power an idempotent is zero or one, since a modulus dividing $x(x-1)$ must allocate each prime power wholly to one factor. On $v$, a positive power of $a$ can be idempotent only by becoming zero on every component. On $u$ it must become one. Hence exactly the exponents

$$k\ge\max(1,h),\qquad L\mid k$$

give an idempotent. They all give the same element $e$, zero modulo $v$ and one modulo $u$. The previous experiment's `Make v u` constructs it directly. The first exponent is $L(1+\lfloor\max(0,h-1)/L\rfloor)$. For $a=2,n=56$, the divisions give $56,28,14,7$. Here $h=L=3$, $v=8$, and the target is 8.

More generally, for $1\le i<j$, $a^i=a^j$ modulo $n$ exactly when $i\ge h$ and $L\mid(j-i)$. If $i<h$, on some prime-power component of $v$ the power $a^i$ has positive unsaturated valuation, which increases strictly at the next exponent until saturation. On $u$, cancellation of $a^i$ gives the period condition. Thus ordinary powers enter their cycle at exponent $\max(1,h)$.

## An orbit can skip its unique idempotent

At step $t\ge0$ repeated $d$-th powering has exponent $d^t$. Apply the same divisions again, now to $L$ using base $d$. Write $r$ for the number of strict divisions and $c$ for the surviving divisor of $L$ coprime to $d$. The remaining factor $L/c$ first divides $d^r$. Let $w$ be the least $t\ge0$ with $d^t\ge h$. The exact cycle entry and length are

$$T=\max(w,r),\qquad P=\operatorname{ord}_c(d).$$

Indeed, equality at steps $t$ and $t+j$, $j>0$, first requires $d^t\ge h$. The other condition is $L\mid d^t(d^j-1)$. Every prime dividing $d$ is coprime to $d^j-1$. Therefore $L/c$ must divide $d^t$, while $c$ must divide $d^j-1$. These are respectively the conditions $t\ge r$ and $P\mid j$. This proves minimality of both quantities. The two successive multiplicative orders giving the period also appear in Martin and Pomerance's treatment of the power generator. [Martin and Pomerance, §6 (2005)](https://personal.math.ubc.ca/~gerg/papers/downloads/ICFNCPG.pdf#page=24)

The orbit hits $e$ exactly when $c=1$, and then the first hit is $T$. Otherwise no exponent $d^t$ is a multiple of $L$. Modulo 56 at base 2, squaring misses 8 and eventually alternates 16 and 32. Cubing reaches 8 in one step. A length-one cycle alone does not imply a hit: modulo 3, cubing fixes 2 although $2^2\equiv1$.

## One exponent for all bases, with just two exceptions to the unit-group exponent

Write $H=\max_{p^b\parallel n} b$ (zero for $n=1$) and $\lambda=\lambda(n)$, the exponent of the unit group (one for $n=1$). A positive exponent $k$ sends **every** residue to an idempotent exactly when $k\ge H$ and $\lambda\mid k$.

* The units must all land on one, forcing the multiple of $\lambda$. For each $p^b\parallel n$ with $b>1$, the base $p$ needs at least $b$ factors of $p$ to reach zero on that component. A component with $b=1$ already has its lower bound from positivity.
* Conversely, $k\ge H$ kills every nonunit prime-power component, and a multiple of $\lambda$ sends every unit component to one. The latter follows from the CRT decomposition of the unit group, or by extending a local unit to a global unit.

The least exponent $E$ is therefore the first positive multiple of $\lambda$ at least $H$. Its power map is a multiplicative retraction onto all idempotents: $(ab)^E=a^E b^E$, and every idempotent stays fixed. It makes the same selection of prime-power components as `Make`. For a common stride $d$, applying the timing criterion to $H,\lambda$ gives the exact common first step or proves there is none, since the exponents sampled are exactly $d^t$.

**Only $n=8$ and $n=24$ have $E\ne\lambda(n)$.** On an odd prime power $p^b$ the unit-group exponent is $p^{b-1}(p-1)\ge b$. For $2^b$ the exponents are 1, 2 and then $2^{b-2}$ for $b\ge3$. Only $b=3$ gives less than $b$. Since $\lambda(n)$ is the least common multiple of the local exponents, an exception requires $8\parallel n$ and $\lambda(n)=2$. Every odd prime-power component must then have unit-group exponent dividing 2. The odd prime-power formula leaves only 3. This gives exactly 8 and 24, and in both cases $H=3$, $\lambda=2$, $E=4$. At modulus 24, $2^2=4$ is still moving under squaring, whereas $2^4\equiv16$ and $16^2\equiv16$. [Prime-power formulas for the Carmichael function, §1](https://personal.math.ubc.ca/~gerg/papers/downloads/ICFNCPG.pdf#page=1)

## What the experiment executes

The questions, proofs and constructions were chosen by hand. Bracket abstraction produces closed SK terms. `Peel` passes the number of divisions and remaining modulus to a supplied receiver. `Profile` adds the order on the coprime part. `Unit` reuses the earlier modular-order loop with a special branch for modulus one. `First` serves both single-base and all-base questions. `Timing` calls `Peel` on the exponent and returns the entry step, remaining divisor and cycle length. `Power` iterates modular multiplication as an independent SK reading. Natural numbers are compared by iteration on two fresh symbols.

Run `python3 -B research/power_arrivals.py`. Recording actual residues until the first repetition verifies the ordinary cycle, first idempotent and target for all 7,260 base/modulus pairs with $n\le120$. All 50,820 corresponding stride orbits for $2\le d\le8$ check the exact tail, period and hit criterion. There are 35,784 misses, including 7,712 that eventually settle at a nonidempotent fixed point. A second check tries each candidate common exponent in increasing order and checks each modulus through 256, then compares the global stride criterion with individual trajectories for strides 2, 3 and 6. Both SK reducers agree on 134 readings with a peak of 61,843 steps under a 500,000-step limit. The general assertions follow from the proofs. We make no claim to literature priority.

The atlas reads each `Layer` result before passing the resulting numeral to the next division. It evaluates `Unit`, `First`, `Target` and the three outputs of `Timing` with the SK reducer. For the universal comparison the generator supplies $H$ and $\lambda$ from the modulus factorization. The displayed residue trace uses direct arithmetic, independently checked against the predicted cycle.

[Executable terms](power_arrivals.py) · [Beginner's lesson](../book/en/natural-numbers.md#can-squaring-skip-a-power) · [Compare the orbits](https://tertiozhang.github.io/algebra-in-sk/#numbers/power-arrivals)
