# The first multiplier that separates two factorial readings

[Program](factorial_fiber.py) · [Interactive example](https://tertiozhang.github.io/algebra-in-sk/#numbers/factorial-fiber) · [中文](../book/zh/natural-numbers.md#factorial-fiber) · [English](../book/en/natural-numbers.md#factorial-fiber)

Let F(a) be the least positive m for which a divides m!. This is the
[Kempner function](https://oeis.org/A002034). For a ≥ 2 it is exactly
the [first trailing-zero threshold](factorial_zeros.md) at target 1.
See [Hemer, section III](https://archive.ymsc.tsinghua.edu.cn/pacm_download/116/6860-11512_2007_Article_BF02591375.pdf#page=5)
for the prime-power inversion. Here we study which inputs a common
multiplication can distinguish. The arguments below are mathematical
derivations outside SK. No priority claim is intended.

Take all a with F(a)=m, called layer m. A test t ≥ 1 reports F(at).
Every test starts with the original input. The binary version only asks
whether F(at)=m. Layers 1 and 2 are singletons. Assume m ≥ 3 below.

## The first difference is a prime power

Represent a by the leftover c=m!/a. This gives a bijection onto divisors
c of m! for which m does not divide c. Indeed a divides (m−1)! exactly
when m divides c. The binary test now asks whether t divides c.

For distinct inputs a,b in this layer let Eₚ be the exponent of p in
m!, and uₚ,vₚ its exponents in a,b. The **least** multiplier giving
different answers is

```text
min  p^(Eₚ + 1 − max(uₚ,vₚ)),  over p with uₚ ≠ vₚ.
```

At this power one product still divides m! and the other has exceeded
its supply of p. Before the minimum, for every prime on which the
inputs differ, both products still meet the corresponding constraint
at m and hence at every larger index. All remaining prime requirements
are identical. The two products may both move past m, but then they
move to the same first index. Neither index can decrease.

Thus **all tests through any bound T give exactly the same partition**
with full or binary answers. The statement requires the whole prefix.
A single test can convey more with full answers. For instance 5 and
10 tested at 16 both leave layer 5, giving indices 6 and 8 respectively.

## Counting the groups and the indispensable tests

For p ≤ m prime, let hₚ be the largest j ≤ Eₚ with p^j ≤ T and let
dₚ be the exponent of p in m. Binary answers through T reveal precisely
the exponents of c capped at hₚ. There are

```text
∏ (hₚ + 1) − ∏ max(0, hₚ + 1 − dₚ)
```

different answers as vectors. The second product removes exactly the
vectors already forcing m to divide c. Every remaining vector has a
witness obtained by using its displayed exponents without increasing
them. For m=5 the counts at T=1,…,8 are 1,2,4,6,6,6,6,8.

For a **fixed list of binary tests** the unique minimum list, ignoring
order, consists of all prime powers q ≥ 2 dividing m! for which m does
not divide q. They suffice to reconstruct every allowable c. Each
q=p^j is forced by the two possible leftovers q and q/p. The only
positive integer dividing exactly one of them is q itself. This
necessity does not apply to arbitrary lists of full-index tests.

## Why the largest required multiplier switches from two to three

Let L(m) be the maximum first difference over distinct pairs. It equals
the largest power on the preceding list, by the same two leftovers and
the first-difference formula. In particular the maximum is attained.

```text
m a power of 2       L(m) = 3^v₃(m!)
all other m ≥ 3      L(m) = 2^v₂(m!)
```

Here are details of the comparison. Counting multiples of p, p², …
gives Eₚ = Σ floor(m/p^i) = (m−sₚ(m))/(p−1), where sₚ is the sum of
the base-p digits. The second equality follows by summing each digit's
contribution. Since log(x)/(x−1) decreases for x>1, every odd prime
power dividing m! is at most 3^(m/2). In contrast 2^E₂ ≥ 2^m/(2m),
using the binary digit count. For m ≥ 32 this exceeds 3^(m/2) because
(4/3)^m > (2m)^2. Check at 32 and compare successive ratios.
For 4 ≤ m < 32 the same strict ordering follows by the finite
floor sums (see the check below). At m=3 only the power 2 is allowed.
Unless m is a power of two the full power of two is eligible.

If m=2^a, powers of two stop at m/2. For m ≥ 32,
3^E₃ ≥ 3^(m/2)/(3m) by the ternary digit count. This exceeds both
m/2 and the bound 5^(m/4) for primes at least five. For the latter
compare (9/5)^m with (3m)^4 at 32 and then their successive ratios.
For m=4,8,16 the largest allowed powers of 2 are 2,4,8, the largest
powers of 3 are 3,9,729, and the largest contributions from primes
at least five are 1 (empty), 7,125. Thus three wins in every case.

The drop can be arbitrarily large even as a ratio. At m=2^a ≥ 4,
L(m−1)=2^(m−1−a), while L(m) ≤ 3^(m/2). Their ratio is at least
(4/3)^(m/2)/(2m), which tends to infinity.

| m | Members | Required binary tests | L(m) |
|---:|---:|---:|---:|
| 7 | 30 | 7 | 16 |
| 8 | 36 | 6 | 9 |
| 15 | 1,440 | 24 | 2,048 |
| 16 | 1,344 | 16 | 729 |
| 17 | 5,376 | 28 | 32,768 |

## Reproduction

`python3 -B research/factorial_fiber.py` tests all pairs in layers 3
through 10. It obtains the full index by literal factorial multiplication
for every input and every multiplier through L(m), comparing both
partitions with the formula and each first difference with the prediction.
It checks the maximal eligible power through m=256. The following small
additional check gives the ordering used for 4 through 31, including
ineligible powers.

```python
from math import factorial
for m in range(4, 32):
    f = factorial(m)
    two = f & -f
    for p in range(3, m+1, 2):
        if any(p % d == 0 for d in range(2, p)):
            continue
        q = p
        while f % q == 0:
            assert q < two
            q *= p
```

The host supplies a shared factorization record for each pair. SK
computes the valuations of m!, compares exponents and selects the
smallest separating multiplier. In a separate term `Last` receives
only m. It uses m=1+E₂ to detect a power of two, since this says the
binary digit sum is one. Its continuation can retain the prime and
exponent or apply the resulting number as an iterator. No host test
chooses the winning prime. The general formula was derived by hand
and the closed terms constructed by bracket abstraction.

Both the native path and `SK_ENGINE=python` checked 157 observations
at 500,000 contractions each, at most 433,889 used. These cover all
distinct pairs in layers 3–6 and one tie per layer, the symbolic
answers for 3–17 and 24,31,32,33,63,64, plus the expanded answers
for 3–8. The browser checks pairs in layer 5, and displays the symbolic
answers for 3–33 using exact integer exponentiation after the SK read.
