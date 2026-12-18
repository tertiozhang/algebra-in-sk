# A family that can hide from seven questions

[Python driver](prime_blind.py) · [Optional GMP power test](prime_blind.c) · [Partner construction](prime_partners.md#a-useful-source-of-examples) · [A different counter that does fail](prime_checksum.md)

The seven frozen questions ask for the parities of the multiplicities of $2,3,5,7,17,257,65537$ in $n(n+1)$. Could a known family of prime–composite partners fool all seven at once?

Take $j\ge2$, $s=\pm1$, $k=2^j$, $t=k+s$, and

$$
p=t(t+s)-1=k(k+3s)+1.
$$

Use $n=tp-1$ for positive s and $n=tp$ otherwise. The pooled products have identical prime supports. Their ratio is

$$
\frac{n(n+1)}{p(p+1)}=t^2-1=2^{j+1}(2^{j-1}+s).
$$

The question at 2 eliminates every even j. For each odd watched prime q, compute the valuation by testing $2^{j-1}\equiv -s$ modulo successive powers of q. No factorization of the full ratio is required.

## A single deterministic test on this family

For **these** p the exact equivalence is

$$
p\text{ prime}\quad\Longleftrightarrow\quad 3^{(p-1)/2}\equiv -1\pmod p .
$$

**Necessity.** Here $p\equiv1\bmod4$ and $p\equiv2\bmod3$. For a prime p the nonzero squares are precisely the roots of $X^{(p-1)/2}=1$, by Fermat's little theorem and counting distinct squares. Thus −1 is a square. If 3 were a square, −3 would also be a square. Then $(-1+\sqrt{-3})/2$ would solve $X^2+X+1=0$ and have order three, impossible since 3 does not divide $p-1$. Thus 3 is a nonsquare and the displayed power is −1.

**Sufficiency.** For any prime divisor q of p, the order of 3 modulo q divides $p-1$ but does not divide $(p-1)/2$. Since $k+3s$ is odd, the full factor $2^j=k$ divides that order. Thus $q\equiv1\bmod k$. For negative s we have $\sqrt p<k$. For positive s we have $\sqrt p<k+2$, leaving at most $q=k+1$, yet $p\equiv-1\bmod(k+1)$. There is no possible prime divisor at or below the square root, proving primality.

## Finite result

For **every** $2\le j\le 34,500$ and both signs, at least one question separates the constructed pair whenever p is prime. Of the 68,998 parameter pairs, 2,763 positive-sign and 293 negative-sign cases give no changed parity on the seven labels. A gcd with the product of primes through 55,000 rejects 2,795 of them. This step is used only when p exceeds the sieve limit. The remaining 261 all fail the proved base-3 test. For example at $j=11$ the positive sign is invisible but composite. With the negative sign p is 4,188,161 and the question at 3 distinguishes the pair.

This is a negative search for a counterexample in **one constructed pair per parameter**. It says nothing about other partners of the same prime, other constructions, or all larger j. It also does not protect the four-state checksum, which [already fails at j = 37](prime_checksum.md).

## Reproduction

`python3 -B research/prime_blind.py` needs only the standard library and project code. It checks small primality results by trial division, compares modular valuations with direct division through exponent 599 and searches through 600. To repeat the long run with a local GMP installation, make the build directory if needed and adapt the include and library paths.

```sh
mkdir -p build
cc -O3 -std=c11 -Wall -Wextra -Werror research/prime_blind.c -lgmp -o build/prime_blind
python3 -B research/prime_blind.py --through 34500 --engine build/prime_blind
```

The accelerator reports a bit for every residual row. The driver checks row count, identity, order and allowed values. A previous exploratory multiple-base screen was superseded by this full rerun. Absence of printed positive hits alone would not have been a certificate. The arithmetic proof and large-integer computations here are external to the SK reducers.
