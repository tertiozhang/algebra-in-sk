# Rejecting impossible prime partners before the full computation

[First enumeration](prime_partners.md) · [Python driver](prime_screen.py) · [C filter](prime_screen.c) · [Reference](prime_crosscheck.py)

Given a list of prime divisors of $n(n+1)$ we want **every** positive n with exactly that list. This filter speeds up the continued-fraction part of the second search in the [partner study](prime_partners.md#a-second-route). The search remains optional. The SK operators consume the resulting factorizations separately.

## Why a negative result is safe

Let R be the product of the listed primes. For every squarefree divisor $d>1$ of R we seek a positive solution of $x^2-4dy^2=1$ with y containing no other primes. At the end of the first continued-fraction period of the square root of d, let c be the denominator of the convergent giving norm +1 or −1. The reference proof shows that c divides the second coefficient $2y$ of each relevant Pell solution. Since 2 belongs to the list, any prime outside the list in c disqualifies this entire d.

The existing search already tests large coefficients with residues. Here we use a smaller modulus to fit the hot loop in C and **defer** ambiguous cases. Let M be a product of positive powers of all the listed primes with $M<2^{64}$. The denominator recurrence begins with 1 and 0. Each new denominator is the current partial quotient times the previous denominator, plus its predecessor. After the initial 1 the denominators never decrease. Track the two residues and a flag recording whether any denominator has reached M.

* Before reaching M the value is exact. Repeatedly divide by the gcd with R. A remainder above one after all such factors have been stripped proves an outside prime.
* After reaching M compute $g=\gcd(c\bmod M,M)$. If $\gcd(M/g,R)=R$, every watched prime has valuation in c strictly below its valuation in M. Hence the entire watched part of c equals $g<M\le c$. At least one outside prime occurs.
* In every other case run the original arbitrary-precision path. No successful branch can be certified by the filter.

When allocating M, raise the smallest current prime power until the next increase would exceed the word size. This is a heuristic for reducing deferrals. Correctness holds for any allowed M. A radical above the implementation limit bypasses C. The native entry is internal and assumes the driver has validated the relation between d, R and M. For $\lfloor\sqrt d\rfloor<2^{31}$, the continued-fraction update has $0\le u\le\lfloor\sqrt d\rfloor$ and $a v\le\lfloor\sqrt d\rfloor+u$, so the 64-bit updates fit. The residue multiplication and addition use a 128-bit unsigned intermediate.

## Reproduce

At the repository root, with Clang or GCC supporting unsigned 128-bit arithmetic, run

```sh
mkdir -p build
cc -O3 -std=c11 -Wall -Wextra -Werror -fPIC -shared research/prime_screen.c -o build/libprime_screen.so
python3 -B research/prime_screen.py --check
python3 -B research/prime_screen.py --check --through 6000
python3 -B research/prime_screen.py --check --from-prime 4187900 --through 4188300
```

Without `--through`, check the denominator rule on 660 cases with different moduli, including deliberately small caps. Exactly 182 exclusions were made. With `--check` the C decisions are also compared to an unbounded integer oracle. With both options each rejected d is rechecked by the original Python routine. Omit `--check` for timed scans. The default verification suite needs no C build for this experiment.

**Timing sample.** Compare `sorted(partners(primes))` with `screened(primes)` on the 27 lists obtained from the primes between 4,187,900 and 4,188,300. Construct the lists before timing. Use Python `process_time()`, alternating which search goes first, with the reference first in rounds one and three. The three calls per method took 4.831, 4.937, 4.830 seconds and 0.422, 0.431, 0.453 seconds respectively. Ratio of medians about 11.2 on this sample. Both methods give identical lists including the pair 4,188,161 and 8,573,165,567. This is an implementation check on the same mathematics. No general speed factor follows.
