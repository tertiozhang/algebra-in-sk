# Which multipliers can produce a partner?

[Python checks](prime_reverse.py) · [Optional C search](prime_reverse.c) · [Earlier direct census](prime_partners.md)

Write $R(x)$ for the set of prime divisors of $x(x+1)$. For $x\ge2$, $k\ge2$ and $s=\pm1$ compare

$$
R(x)\quad\text{with the prime divisors of}\quad kx(kx+s).
$$

Thus the other number on the card is $n=\min(kx,kx+s)$. If x is prime and has a partner, x must divide one of the partner's two consecutive numbers, so the multiplier is natural. We study $k\ge2$ and do not assume x is prime in the first theorem.

## Classification when k − s is a prime power

Assume $h=k-s=q^e$ with q prime and $e\ge1$. Equality of the two sets holds **exactly** in the following cases.

| k | s | x | Partner n |
|---:|---:|---:|---:|
| 2 | −1 | 2 | 3 |
| 2 | −1 | 5 | 9 |
| 3 | −1 | 3 | 8 |
| 3 | −1 | 11 | 32 |
| 3 | +1 | 5 | 15 |
| $2^j$ | +1 | $2^j-2$ | $2^j(2^j-2)$ |

In the last row $j\ge2$ and $2^j-1$ must be prime. In particular for **prime** $x>k$ there are exactly three pairs, $(5,9),(5,15),(11,32)$. No finite cutoff on x or k is used. Neither the classification nor the three-pair conclusion covers h having multiple distinct prime divisors.

The last row is a restriction of a classical family discussed in [Waldschmidt's survey, p. 256](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/odp.pdf#page=12) and [our earlier study](prime_branches.md). In that family corresponding entries separately have equal supports. Here only their pooled supports must agree. We give an elementary proof for this restricted problem without asserting novelty.

### Why one prime forces a power

Let $m=kx+s$. A prime dividing m cannot divide kx. Hence it must divide $x+1$ and also $k(x+1)-m=h$. Thus $m=q^d$ for some $d\ge1$. We have $m\ge 2k-1\ge k+1\ge h$. Equality requires $k=x=2,s=-1$, giving the first row.

For $m>h$, put $j'=d-e>0$. From $k(x+1)=m+h$ and $\gcd(k,h)=1$ we obtain

$$
x+1=h u,\qquad k u=q^{j'}+1.
$$

Every prime dividing u divides k. Indeed it divides $x+1$, is different from q by the second equation, and hence must occur in kx, where it cannot divide x. This step uses **both directions** of equality of the prime sets.

### A short divisibility lemma

For $z\ge2$ and odd $t>1$, if every prime of $z^t+1$ already divides $z+1$, then $z=2,t=3$.

Take a prime $\ell\mid t$. It is odd. The integer $T=(z^\ell+1)/(z+1)$ divides $z^t+1$. Modulo any prime of $z+1$ its alternating sum equals $\ell$. Only $\ell$ can divide T, and since $T>1$ this forces $\ell\mid z+1$. Writing $z=-1+w$ with $\ell\mid w$ and expanding gives $T\equiv\ell\bmod\ell^2$. Thus $T=\ell$.

For $\ell=3$, $T=z^2-z+1\ge3$ with equality precisely at 2. For $\ell\ge5$, pairing adjacent terms gives $T\ge1+(z-1)z^{\ell-2}>\ell$. Consequently $z=2$ and every prime factor of t is 3. If $9\mid t$, then $2^9+1=513$ divides $2^t+1$ and supplies 19. This leaves just $t=3$. The equality case is essential.

### Finish the two signs

**Positive sign.** Now $k=q^e+1$ divides $q^{j'}+1$. Write $j'=le+r$, $0\le r<e$. Modulo k the latter number is $(-1)^l q^r+1$, forcing $r=0$ and l odd. Put $z=q^e$. If $l>1$, the lemma and the restriction on the primes of u give $z=2,l=3$. Hence $k=3,u=3,x=5$, the fifth row.

For $l=1$ we have $u=1$, so $x=k-2$. The primes of k must appear among those of x and $x+1=k-1$, so they all divide $\gcd(k,k-2)=2$. Hence $k=2^j$. For $j\ge2$, if $2^j-1=q^e$, then e is 1. An even e would give $q^e+1\equiv2\bmod 8$ for odd q. An odd $e>1$ would give a nontrivial odd factor of $q^e+1$ after dividing by $q+1$. This proves the last row.

**Negative sign.** Here $k=q^e-1$ divides $q^{j'}+1$. Reducing $j'$ modulo e gives $k\mid q^r+1$ for $0\le r<e$. Thus $q^{e-1}(q-1)\le2$. Since $k\ge2$, the only possibilities are $q^e=3$ and $q^e=4$.

* For $k=2$ all primes of $3^{j'}+1$ must be 2. An even exponent gives 2 modulo 8, and an odd exponent greater than one leaves a nontrivial odd quotient upon division by 4. Thus $j'=1$, giving $x=5$.
* For $k=3$ all primes of $2^{j'}+1$ must be 3, hence $j'$ is odd. The lemma leaves $j'=1$ or 3, giving $x=3$ or 11.

The five small rows check directly. In the infinite-form row $x$ is even and $kx+1=(x+1)^2$, and all primes of k already divide x. This proves the converse. Infinitely many choices of j under the prime-power condition are **not** asserted.

### A consequence for Mersenne primes

Independently of the restriction on h, a Mersenne prime $p=2^r-1>3$ has **no other card with the same set**. Indeed the set is $\{2,p\}$. Coprimality forces the consecutive numbers on any matching card to be $2^i$ and $p^j$ with $i,j\ge1$. Since $p-1$ has an odd divisor, $p^j-1$ cannot be a power of 2. For $p^j+1$, an even j gives 2 modulo 8 and an odd $j>1$ gives a nontrivial odd quotient after dividing by $p+1$. Only $j=1$ works. The exception 3 shares its set with 2 and 8. In contrast, if an odd prime p has **predecessor** a power of two, $p^2-1$ always shares its set because $(p^2-1)p^2=p(p+1)p(p-1)$.

## A different search when h has many primes

For prime $p>k$, require that the prime divisors of $p+1$ be exactly those of $km$, where $m=kp+s$. This condition is equivalent to the pooled equality since neither k nor m contains p. It works as a preliminary filter before testing primality. All primes of m divide h by the first paragraph of the proof. If $R_k$ is the product of distinct primes of k then $R_k\mid p+1$. The useful congruence is

$$
m\equiv-h\pmod{kR_k}.
$$

Replacing $R_k$ by k is unsafe. For $p=4409,k=125,s=-1$, $p+1=4410$ contains only one factor 5.

The C code factors h using a smallest-factor sieve. For its smallest prime q, write $m=vq^i$ where v uses only the other primes of h. Tabulate the admissible residues $-h q^{-i}$ modulo $kR_k$ for every i allowed by the size bound. The inverse exists since $\gcd(k,h)=1$. For each v visit only matching exponents, retaining all collisions and checking the final bound. The remaining tests compare the two supports exactly. There is no search over arbitrary primes p. The final primality check is external trial division on the small list of survivors.

The factor restrictions and the classification above are ordinary mathematical arguments. The [typed SK transport proofs](prime_transport.md) handle implications between products after their factors are known. They do not formalize this whole classification.

## Finite results for the reverse search

We bounded $2\le k\le 50,000,000$, $k<p$ and $m=kp+s\le 2^{62}$. Both signs were tried, without any restriction on the number of prime factors of h.

The 46 candidates passing the support test before primality are especially simple to store. Forty are $k=2^j-s,\ p=k(k-s)-1$ for $0\le j\le20$ with $k\ge2$. The other six are listed here.

| k | s | Candidate p | m | Prime p? |
|---:|---:|---:|---:|---|
| 9 | −1 | 14 | 125 | No |
| 16 | +1 | 39 | 625 | No |
| 56 | +1 | 279 | 15,625 | No |
| 125 | −1 | 4,409 | 551,124 | Yes |
| 441 | −1 | 713 | 314,432 | No |
| 1,291 | +1 | 116,189 | 150,000,000 | Yes |

There are **18 prime rows and 17 distinct primes**. The prime 5 occurs twice. The five rows beyond the earlier two-million cutoff are

| p | n |
|---:|---:|
| 4,188,161 | 8,573,165,567 |
| 67,084,289 | 549,487,411,199 |
| 1,073,643,521 | 35,180,077,252,607 |
| 17,180,262,401 | 2,251,868,533,686,272 |
| 274,876,334,081 | 144,114,088,566,325,247 |

All five belong to the existing parametric construction. The multiplier cap and $k<p$ make this a different question from scanning every prime up to a bound with unlimited partners. For instance $p=17,n=288$ needs $k=p$, outside this search. The six additional rows are a finite observation. No conclusion about all larger k is implied.

## Reproduce

```sh
python3 -B research/prime_reverse.py
mkdir -p build
cc -std=c11 -O3 -Wall -Wextra -Werror research/prime_reverse.c -o build/prime_reverse
python3 -B research/prime_reverse.py --check-c
python3 -B research/prime_reverse.py --full
```

The default checks test the one-prime classification for $2\le k,x\le500$ on 113,273 admissible triples including nine matches. They recheck the saved 46 candidates. Small full loops over p check a direct smooth-number search. The C check also compares these rows with the optimized search. The optional last command reruns the entire multiplier census. It can take tens of minutes.

The recorded run used intervals 2–5,000, 5,001–250,000 and 250,001–50,000,000 with the common bound $2^{62}$. The three lists were combined and matched against `reference()`. A separate uncomplicated enumeration of smooth m checked the first two intervals. Across all intervals the optimized run visited 79,009,636,990 partial products v and 696 completed products satisfying the bound, congruence and $p>k$ before the final support test. At most 63 powers of q occur. The hash chains retain repeated residues. The sieve has one extra place for $k+1$. The arithmetic uses 64-bit unsigned integers for $m+h$, $kR_k$ and the radicals, with 128-bit intermediates for the modular update and Euclidean coefficients. Only the stated finite ranges are covered.
