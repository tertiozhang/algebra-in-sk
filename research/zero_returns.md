# What can a single equality test tell us about a cycle?

[Try the lights](https://tertiozhang.github.io/algebra-in-sk/#numbers/zero-returns) · [Beginner lesson](../book/en/natural-numbers.md#can-one-light-reveal-a-whole-cycle) · [Reproduce the audit](zero_returns.py)

Start at `(0,1)`. Work modulo an integer `m ≥ 2` and update the pair by

```text
(x,y) ↦ (y, a y + b x).
```

Write `Xₙ` for the first coordinate at time `n`. A light for `c` tells us only whether `Xₙ = c` modulo `m`. Its period means the least positive shift that preserves the entire light sequence from step zero. The pair period is defined the same way. A transient followed by a cycle does not count as a return to the start.

**Two different readings.** For any finite nonempty list of positive multiples of 3 we can choose one modulus and a rule for each requested pair period, with exactly the same light for 0 in every case. The light for 1 retains the full period of each rule. It need not identify the rule or reconstruct its states.

## The first zero and the missing multiplier

The starting point is the standard rank, multiplier and period relation for generalized Fibonacci sequences. See [Marc Renault, *Mathematics Magazine* 86 (2013), 372–380](https://webspace.ship.edu/msrenault/fibonacci/RenaultPeriodRankOrderMathMag.pdf). We derive the relation here and then study the inverse construction and the choice of light. No priority claim is intended.

Assume `gcd(b,m)=1`. The update permutes the finite set of pairs, so there is a first positive return time `T`. Let `z` be the first positive index with `X_z=0` and write `s=X(z+1)`. The state at `z` is `s` times the starting state. A linear update preserves multiplication by a scalar. Hence

```text
X(kz+i) = s^k Xᵢ  (mod m)    for k,i ≥ 0.
```

The multiplier is a unit. Otherwise some prime dividing both `s` and `m` would divide both coordinates forever after step `z`, precluding a return. The zeros therefore occur exactly at multiples of `z`, and `T=z ordₘ(s)`, where the order is the first positive exponent giving 1 modulo `m`.

The invertibility condition is necessary for a return here. If a prime divides both `m` and `b`, reduction modulo that prime gives `Xₙ=a^(n−1)` for `n ≥ 1`. For nonzero `a` there is no positive zero, and for zero `a` the pair falls into `(0,0)`. Neither returns to `(0,1)`.

## When the light for 1 has the full period

**Proposition.** Suppose `z` is prime. For every unit `c` that actually occurs, the light for `c` has least period `T`. In particular this applies to 1.

Let `Xᵢ=c` and let `w` be a period of that light. Every position `i+jw` for `j ≥ 0` must also carry `c`. If `z` does not divide `w`, these positions cover all residue classes modulo the prime `z`, including zero. That is impossible. Write `w=kz`. Then `s^k c=c`, so the inverse of `c` gives `s^k=1`. Thus `T` divides `w`. Conversely the pair period preserves the light. For `c=1` the proof can end even sooner. Once `z` divides `w`, positions `w,w+1` are exactly the starting pair.

A composite gap can fail. Modulo 4 choose `a=2,b=1`. The repeating word is `0,1,2,1`. Its gap and pair period are both 4, but the light for 1 has period 2. Primality is sufficient. We do not assert necessity.

## Classify all pure cycles with a zero every three steps

Since `X₂=a` and `X₃=a²+b`, a first positive zero at 3 forces `b=−a²`. A return requires `a` to be a unit by the preceding argument. Conversely choose any unit `u` and take `a=−u, b=−u²`. Then

```text
X(3j) = 0,     X(3j+1) = u^(3j),     X(3j+2) = −u^(3j+1)   (mod m).
```

This follows by direct substitution, even for nonunits. For units the last two entries never vanish. The pair returns exactly at positive multiples of 3 that are also multiples of `d=ordₘ(u)`. Equivalently,

```text
T = 3 ordₘ(u³) = lcm(3,d).
```

**For a fixed modulus**, let `λ` be the least common multiple of all unit orders. The set of possible pair periods is exactly

```text
{ 3t : t divides λ/gcd(λ,3) }.
```

Indeed the cubes form a finite abelian group with exponent `λ/gcd(λ,3)`. To see this, cubing changes each order `d` to `d/gcd(d,3)`. Taking their least common multiple removes exactly one factor of 3 if present. In a finite abelian group of exponent `E`, each maximal prime power dividing `E` occurs as the order of an element after taking a suitable power of one that contains it. Multiply these elements. They commute and their orders are pairwise coprime, so the product has order `E`. Its powers realize every divisor. Applying this to the cubes proves both directions, including for noncyclic unit groups.

For `m=7` the exponent is 6, so only 3 and 6 occur. For `m=11` the units `u=1,10,3,2` have orders `1,2,5,10`, yielding `3,6,15,30`. This is the smallest common modulus for these four periods. Period 30 needs ten distinct powers of the unit `u³`, and only `m−1` residues can be units.

## A single modulus for any finite list

Given target periods `T₁,…,Tₖ` divisible by 3, set `L=lcm(T₁,…,Tₖ)`, `m=2^L−1` and `uᵢ=2^(L/Tᵢ)`. The order of 2 modulo `m` is exactly `L` because `0 < 2^j−1 < m` for `0 < j < L`. Thus `ordₘ(uᵢ)=Tᵢ` and the pair period is `lcm(3,Tᵢ)=Tᵢ`. All rules have the same zero positions. The construction gives a sufficient modulus, which can be much larger than necessary.

The pair may also never return with the same zero light. Take `m=6,u=2`, so `a=4,b=2`. After the two initial entries `0,1`, the block `4,0,2,2,0,4` repeats. The light for 0 still has period 3. The light for 1 flashes only once.

## Computation and scope

The [SK definitions](../book/en/natural-numbers.md#can-one-light-reveal-a-whole-cycle) are hand-built. For `m ≥ 2` and `0 ≤ u < m`, `Period m u z` checks coprimality before evaluating the multiplicative order. On a nonunit it returns the fallback `z`. Calling the internal `Order` alone on a nonunit is outside its domain. On a unit, `DivMod` hands each new residue to the next step. `Join` either keeps the order or triples it. This implements the three-step family. It does not search arbitrary recurrences. The browser walks the pair directly, evaluates the SK equality test on its entries, and compares the SK period with the first return. It measures light periods over the full orbit, even when only 30 positions are shown.

Run `python3 -B research/zero_returns.py` and `node research/check_symbols.js`. For moduli 2 through 24 the independent check examines all 4,899 residue coefficient pairs across those moduli. On the 648 invertible cases of prime rank it tests every visited unit marker. The three-step check through modulus 64 covers 2,079 parameter pairs and rejects 820 without a return. The construction is checked on three lists, including 21, 33 and 39 under one 3,003-bit modulus. Two SK reducers check the 77 inputs through modulus 12 under a limit of 500,000 steps per observation. Exhaustion would be unknown. The finite checks support the implementation. The general conclusions follow from the proofs above.
