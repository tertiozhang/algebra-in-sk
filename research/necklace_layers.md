# How many factors of a prime survive rotation?

[Program](necklace_layers.py) · [Try the rings](https://tertiozhang.github.io/algebra-in-sk/#numbers/necklace-layers) · [English lesson](../book/en/primes.md#necklace-layers) · [中文入门](../book/zh/primes.md#necklace-layers)

Use two colors, exactly $k$ black beads in $n$ positions, with $0<k<n$. Rotations identify necklaces. Reflections impose no further equivalence. A full-period necklace has $n$ different rotations. Write $v_p(x)$ for the number of factors of the prime $p$ in a nonzero integer, extended to rational numbers by subtraction on numerator and denominator.

## Prime-power rings

Let $n=p^s$, $s\ge1$, and $t=v_p(k)$. A row with a nonidentity rotational symmetry is fixed by the unique subgroup of order $p$, since every nontrivial subgroup of the cyclic rotation group contains it. Such a row consists of $p$ copies of one block. Remove these rows and divide by the size of each remaining orbit. The number of full-period necklaces is

$$
L=\frac{\binom nk-\mathbf 1_{p\mid k}\binom{n/p}{k/p}}{n},
$$

where the subtracted term is omitted if $p\nmid k$. The block of $k$ consecutive black beads gives a full-period example, so $L>0$.

| Condition | Exponent $v_p(L)$ |
|---|---:|
| $t=0$ | 0 |
| $p=2,\ t=1$ | 0 |
| $p=2,\ t\ge2$ | $s+t-2$ |
| $p=3,\ t\ge1$ | $s+t-1$ |
| $p\ge5,\ t\ge1$ | $s+t$ plus the correction below |

For $p\ge5$ compute one residue for the prime, reusable at **every** length $p^s$ and black count. Denominators in modular sums are inverted modulo the indicated power.

$$
h_p=\frac{1}{2p}\sum_{i=1}^{p-1}\frac{1}{i^2}.
$$

The numerator before dividing by $p$ is zero modulo $p$ by permutation of nonzero residues under inversion and the sum of squares. Read $h_p$ modulo $p$ for $p=5$ and modulo $p^2$ for $p\ge7$.

* If the low digit is nonzero, the correction is 0. This includes 5 and 7.
* If the low digit vanishes and the next is nonzero, the correction is 1.
* Two zero digits yield the lower bound $s+t+2$. The two-digit test then leaves the exact exponent unknown.

For odd $p$ the proof gives more. Put $k_0=k/p^t$. With $t=0$ the residue of $L$ modulo $p$ is $(-1)^{k-1}/k$. With $t>0$ and a resolved exponent, the first nonzero digit is

$$
L/p^{v_p(L)}\equiv (-1)^{k-1}k_0\,h_* \pmod p,
$$

where $h_*=1$ for 3, and otherwise $h_*$ is the first nonzero digit of $h_p$.

For instance $n=25,k=5$ gives $(53130-5)/25=2125=5^3\cdot17$. For $n=8$, the counts at weights 2 and 4 are 3 and 8. Ignoring the unpaired middle factor would predict the wrong exponent at weight 2.

## Background and exceptional primes

The divisibility here is related to the classical Jacobsthal congruence. See [Granville on binomial coefficients, page 3](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/granville.pdf#page=3) and [Zhao on higher prime powers](https://arxiv.org/abs/math/0303332). The zero low digit is the reciprocal-square criterion for Wolstenholme primes, discussed by [McIntosh, page 385](https://matwbn.icm.edu.pl/ksiazki/aa/aa71/aa7144.pdf#page=5). We chose [two documented examples](https://arxiv.org/pdf/0907.2577#page=6) and computed their digits. We make no priority claim.

| $p$ | Low digit | Next digit | Extra exponent when $p\mid k$ |
|---:|---:|---:|---:|
| 16,843 | 0 | 6,760 | 1 |
| 2,124,679 | 0 | 1,312,492 | 1 |

At $p=16843$, $s=2$, $k=p$, the experiment also forms the entire 260,736-bit count. It verifies $L/p^4\equiv6760\bmod p$. For 2,124,679 we ran only modular calculations. From `research/` the two digits can be reproduced with `python3 -B -c 'from necklace_layers import prime_digits; print(prime_digits(2124679))'`.

A second check for **both** primes bypasses the harmonic sum. At $n=p^2$, $k=p$, write $R=\binom{p^2-1}{p-1}$. Then $L=(R-1)/p$. Compute the numerator and denominator of the defining product separately modulo $p^6$. All denominator factors are units. The following replay checks $L/p^4$ modulo $p$ directly.

```python
for p,digit in [(16843,6760),(2124679,1312492)]:
 m=p**6
 a=b=1
 for i in range(1,p):
    a=a*(p*p-i)%m
    b=b*i%m
 R=a*pow(b,-1,m)%m
 assert R==1+p**5*digit
 print(p,(R-1)//p**5)
```

## A more general rotation count

Let $p\mid n$, $s=v_p(n)$, and use only rotations by multiples of $n/p^s$. This subgroup has $p^s$ elements. Let $M$ count its orbits of size $p^s$. The formula for $L$ still works with divisor $p^s$ in place of $n$, by the same order-$p$ subgroup argument. For mixed lengths $M$ need not count full-period necklaces under **all** rotations. For example at $n=6,k=2,p=2$ there are six free orbits under half-turns but only two full-period necklaces under all rotations.

If $p\nmid k$, $v_p(M)=v_p\binom nk-s$. Otherwise swap colors if necessary so that

$$
t=v_p(k)\le u=v_p(l),\quad l=n-k,\quad
B=\binom{n/p}{k/p},\quad b=v_p(B).
$$

Both binomial valuations can be obtained by counting base-$p$ carries, as in [the Kummer experiment](kummer_blocks.md). Here $s\ge t\ge1$. The exact rules for $p=2$ are $b+u-s$ if $t=1$ and $b+t+u-2$ otherwise. For odd primes let $\delta=1$ for 3 and 0 otherwise, $h_3=1$, and $m=1$ for 3 or 5 and 2 for $p\ge7$. Then

$$
\frac{M}{p^{b+t+u-\delta}}\equiv
-\frac B{p^b}\frac n{p^s}\frac k{p^t}\frac l{p^u}\,h_p
\pmod {p^m}.
$$

This congruence includes divisibility by the power on the left. Each fraction on the right before $h_p$ is a unit. It gives the same extra-digit rule as above.

## Proof by pairing

Cancel the factors with indices divisible by $p$ in the binomial product. With $R=\binom nk/B$, this gives

$$
R=(-1)^{k-k/p}\prod_{1\le i<k,\ p\nmid i}(1-n/i),\qquad
(1-n/i)(1-n/(k-i))=1+\frac{nl}{i(k-i)}.
$$

For 2 with $t=1$, the middle index $k/2$ is odd and the overall sign is negative. Together they give $-(1-2n/k)=1+2l/k$, differing from 1 by a quantity of valuation $u$. Each remaining pair agrees with 1 modulo $2^{s+u}$, proving the first binary rule after multiplying by $B/2^s$.

In all other cases the sign is positive and every index is paired. Put $S=\sum_{\rm pairs} 1/(i(k-i))$, using one term per pair, and $H_j(K)=\sum_{1\le i<K,\ p\nmid i} i^{-j}$. We will need

$$
H_2(k)\equiv(k/p)H_2(p)\pmod {p^{t+c}},
\qquad
c=\begin{cases}
0 & p=2,3,\\
1 & p=5,\\
2 & p\ge7.
\end{cases}
$$

### Why the reciprocal sums lift

For $P=p^a$, $a\ge1$, split a longer interval into blocks of size $P$. The difference between block $j$ and the first block is

$$
-2jP H_3(P)+3j^2P^2 H_4(P)-4j^3P^3 H_5(P)
\pmod {p^{4a}}.
$$

This is the expansion of $(i+jP)^{-2}$ through the cubic term. Each block difference vanishes modulo $p^{a+c}$. For 2 and 3 this is immediate. For 5 use $H_3(P)=0\bmod p$. For $p\ge7$ use $H_4(P)=0\bmod p$ and $H_3(P)=0\bmod p^2$. Indeed nonzero residues occur equally often, and the sum of inverse powers with exponent not divisible by $p-1$ vanishes modulo $p$ by multiplying the summation set by a suitable unit. Pairing $i$ with $P-i$ gives $2H_3(P)\equiv-3P H_4(P)\bmod p^2$.

For exactly $p$ blocks the difference from $pH_2(P)$ vanishes one power deeper, modulo $p^{a+c+1}$. For $p\ge5$ the sums of $j,j^2,j^3$ over $0\le j<p$ are all zero modulo $p$. For 3 only the linear term needs this gain, and for 2 its coefficient already contains 2. The discarded terms satisfy $4a\ge a+c+1$. Iterating this stronger step up to $p^t$ and then using $k/p^t$ blocks proves the displayed lift.

### Returning to the pairs

Expanding in powers of $k/i$ gives
$2S=-H_2(k)-kH_3(k)-k^2 H_4(k)-\cdots$.
For 2, $2S\equiv-k/2\bmod 2^t$, so $v_2(S)=t-2$. The linear contribution $nlS$ to $R-1$ has valuation $s+u+t-2$ and all higher terms are divisible by $2^{2(s+u)}$. This proves the second binary rule.

For odd primes the terms after $-H_2(k)$ vanish modulo $p^{t+c}$ by the same power sums and pairing with $k-i$. Thus

$$
R-1\equiv -nl\,\frac{k}{p}\frac{H_2(p)}2\pmod {p^{s+u+t+c}}.
$$

Indeed the quadratic and higher terms are divisible by $p^{2(s+u)}$, sufficient unless $p\ge7$ and $s=u=t=1$. In that case the quadratic coefficient also vanishes modulo $p$. Twice that coefficient is $S^2-\sum_{\rm pairs}(i(k-i))^{-2}$, and the sum equals $H_4(k)/2$ modulo $p$. Cubic terms already have sufficient valuation. Multiplying by $B/p^s$ now gives the formula for $M$, using $H_2(3)/2\equiv1\bmod3$.

Finally if $n=p^s$, $t=u<s$ for $p\mid k$, and $b=s-t$. In fact $\binom{p^r}{j}=(p^r/j)\binom{p^r-1}{j-1}$ and the last factor is $(-1)^{j-1}$ modulo $p$, since each $p^r/i$ for $0<i<j$ vanishes modulo $p$. This proves the valuation and the unit formula for $B$. Substituting $l/p^t\equiv-k_0\bmod p$ yields the claimed first digit. The same binomial identity treats $t=0$.

## What the SK program proves and computes

Use the [lesson's definitions](../book/en/primes.md#necklace-layers) of `Order`, `Weight` and `Layer`. The exponent `e` denotes $s$ and `x` denotes $k$. `Layer` computes the table before any exceptional correction. `Exact` takes two more inputs, then two continuations for a known answer and an unresolved one.

```text
Select = [p e t a b y z] t (K (a (K (y (Weight p e t))) (b (K (y (Next (Weight p e t)))) z))) (y 0)
Exact = [p e x] Select p e (Order p x)
```

Supply the digits `a,b` low first. For 2 and 3 use the control pair (1,0) because `Weight` already includes their special cases. For 5 use (2,0), with the second slot unused. For larger primes the host computes the inverse-square sum modulo $p^3$ before dividing by $p$. With $t>0$ the first nonzero digit selects either the base answer or its successor. Two zero digits select `z`. When $t=0$ no digits are needed. The SK program assumes valid inputs and does not certify the supplied digits. Zero black beads would make `Order` recurse indefinitely.

The orbit argument, reciprocal sums and general proof above are external mathematics. The SK [polynomial checker](sk_matching.md) verifies the cleared pairing identity $(i-n)(k-i-n)-i(k-i)=n(n-k)$ in 13,823 steps and rejects the version with $n(n+k)$. The formula and operators were designed by hand. The executable SK part reads numbers by their action on two fresh symbols. It needs neither a list of necklaces nor a binomial coefficient.

## Replay

```sh
python3 -B research/necklace_layers.py --full
SK_ENGINE=python python3 -B research/necklace_layers.py
```

* Through $n=512$, compare 275,643 triples $(n,k,p)$ with integer binomial counts, including 25,293 prime-power cases. Through $n=14$, independently group rows by rotation in 129 cases.
* At lengths 8, 9, 16, 25, 27, 32, 49, 256, 243 and 125, test all 780 interior weights in SK. The largest reduction among `Layer` and `Exact` took 42,034 steps in this batch. Synthetic zero digits at 7 test the unresolved branch separately.
* With [compact numerals](counting_cells.py) and the computed digits, `Exact 16843 2 16843 0 6760` returns 4 through its success continuation in 2,450,118 steps, within a 3,000,000-step budget. The integer count above is an independent check. A budget overrun would leave a computation unknown.
* The default run checks 159 SK weights. Native and Python replay gave identical output. The [interactive lesson](https://tertiozhang.github.io/algebra-in-sk/#numbers/necklace-layers) uses only 2, 3, 5 and 7, where `Layer` is exact.
