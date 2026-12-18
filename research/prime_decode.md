# Keeping three states per prime recovers the whole number

[Interactive reader](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-streams) · [Lesson](../book/en/natural-numbers.md#prime-streams) · [Arithmetic check](prime_decode.py) · [SK programs](prime_streams.py) · [Two-state obstruction](prime_colors.md)

## The alphabet and the gap

Fix a known positive gap d. For n positive, pool all the prime factors of $n(n+d)$. For each prime keep its name and one local state. Zero copies give state 0, an odd count gives 1, and a positive even count gives 2. Omit zero entries. With $e_p=v_p(n(n+d))$, put

$$
C=\prod_p p^{s(e_p)},\qquad s(0)=0,\quad s(e)=2-(e\bmod 2)\quad(e>0).
$$

We lose the side supplying each prime and the exact multiplicities. The state sequence is $0,1,2,1,2,\ldots$. In particular $n(n+d)=C y^2$ with **every prime dividing y already in C**. That last condition is what makes recovery work.

**The gap theorem.** The report determines n for every positive n exactly for $d=1$ and $d=2$. In these two cases n is the *first* positive m such that $m(m+d)=Cz^2$ for some positive z. At gap one three states are optimal even just to decide primality, by the [binary impossibility proof](prime_colors.md). This counts the alphabet per labeled prime. It does not count the space for the prime names or for factoring the inputs.

**There is also a uniqueness statement about the counter.** Require a common deterministic update, starting at the absent state and applied once per occurrence, with at most three states. Two reachable states cannot suffice. With three, the first three states must be distinct. At the next step the possible destinations are the first, second or third state. Returning to the first counts modulo three. Staying in the third caps at two. Both fail even on prime versus composite comparisons.

| Rule | Prime n | Composite n | Products |
|---|---:|---:|---|
| Count modulo three | 5 | 15 | $30=2\cdot3\cdot5$ and $240=2^4\cdot3\cdot5$ |
| Cap at two | 11 | 32 | $132=2^2\cdot3\cdot11$ and $1056=2^5\cdot3\cdot11$ |

Only returning to the second state works, up to renaming. This uniqueness assumes the **same** update at all primes. The lower bound against two states permits arbitrary separate binary functions, a wider model.

## Why only the first solution can be the input

Take $h=2/d$ for d equal to 1 or 2. Completing the square gives

$$
m(m+d)=C z^2
\quad\Longleftrightarrow\quad
(1+h m)^2-h^2 C z^2=1.
$$

Set $D=h^2 C$. The right side has the known solution $(1+h n,y)$, so D cannot be a square. Every positive solution of $x^2-Dz^2=1$ gives an m, since x is odd when h equals 2. Let $\epsilon$ be the least such $x+z\sqrt D$ with $x,z>0$. Every positive solution is a power of $\epsilon$. Indeed, divide by the largest power not exceeding the solution. The quotient has integer coefficients since the inverse is the conjugate. Its norm is 1 and it lies in $[1,\epsilon)$, so its coefficients are nonnegative and minimality forces it to be 1. This needs no squarefreeness of D.

The key step is [Størmer's 1897 theorem](https://upload.wikimedia.org/wikipedia/commons/1/16/Skrifter_udgivne_af_Videnskabsselskabet_i_Christiania_%28IA_skrifterudgivnea1897chri%29.pdf#page=93), also stated explicitly as [Theorem 2 in Klazar's exposition](https://kam.mff.cuni.cz/~klazar/stormer.pdf#page=2). The same exposition uses three exponent classes for gaps one and two. Here is our derivation. **Every proper power acquires a prime outside D in its second coefficient.** It suffices to take the last powering by a prime $\ell$. Write the preceding unit as $a+b\sqrt D$, where $a\ge2$ and $b\ge1$.

* For $\ell=2$ the coefficient is $2ab$. Any prime of a is coprime to D.
* For odd $\ell=2r+1$, define $U_0=0$, $U_1=1$, $U_{i+1}=2aU_i-U_{i-1}$. The second coefficient in power i is $bU_i$, by the quadratic equation of the unit. Subtracting inverse powers gives
  $$
  U_{2r+1}=(U_{r+1}-U_r)(U_{r+1}+U_r).
  $$
  Consecutive U's are coprime by the recurrence and alternate parity. Both factors are odd, coprime and bigger than one since $a\ge2$ and $r\ge1$. But for every prime q of D the binomial expansion gives $U_\ell\equiv\ell a^{\ell-1}\pmod q$, with $a^2\equiv1\pmod q$. Only $\ell$ itself could divide both D and $U_\ell$. Two coprime nontrivial factors cannot both be powers of this one prime.

Every prime of y divides C, hence D. The unit for n must therefore be the first. This proves the assertion. For a candidate report outside the promised carrier, one must check that the recovered number actually has the same report. The integer routine does so. The SK stream below expects a valid report.

## Counterexamples at every larger gap

For odd $d\ge3$ set

$$
a=\frac{(3d-1)(d-1)}8,\qquad b=\frac{(3d+1)(d-1)}4.
$$

These are positive integers with $a<b$. For the first denominator, if $d\equiv1\pmod4$ then $4\mid d-1$, and otherwise $4\mid3d-1$. Direct multiplication gives $b(b+d)=4a(a+d)$. The smaller product is even, so multiplying by four preserves the report. At $d=3$ the two numbers are 2 and 5. The formula comes from factoring the difference of squares $(2(2a+d))^2-(2b+d)^2=3d^2$ using factors 1 and $3d^2$.

For any gap twice an odd gap at least three, double both numbers as well. Every gap divisible by four is a scaling of $d=4$, where 2 and 12 give 12 and 192, differing by a factor of 16. Scaling preserves equality of reports by adding identical prime counts to both products. These collisions concern recovery. They need not mix primes with composites.

## A primality test that can skip reconstruction

Use d equal to 1. For **any** prime p present in the report,

$$
n=p\quad\Longleftrightarrow\quad p+1=(C/p)k^2\quad\text{for some positive integer }k.
$$

The forward implication is immediate. Conversely, p would be a solution of the recovery equation, so $n\le p$. Since p divides $n(n+1)$, the only alternative is $n=p-1$. That would require both $p-1$ and $p+1$ to be $C/p$ times positive squares. Two such distinct numbers differ by at least three.

For an odd prime n the neighbor $n+1$ is even and exceeds 2. Its largest prime factor is at most $(n+1)/2$. Thus n itself is the largest prime in the report. With p chosen largest it suffices to check the equation above and the single exception $n=2$ (equivalently $p=3,\ C/p=2$). The rule rejects 1 correctly. In particular the two inputs that [broke the binary rule](prime_colors.md) now have the same largest prime 109 but different quotients, 110 and 10890. Only the former passes.

## What runs in SK

All application associates left. Square brackets mean [abstraction](clock_bit.py). The [arithmetic library](natural_numbers.py) supplies Church zero $Z=K I$, one $I=S K K$, successor $N=S B$ with $B=S(K S)K$, two $T=N I$, addition Plus and [predecessor P](number_steps.py).

```text
H       = S I K
Tick n  = n H I Z T
Color n = n Tick Z
Merge a b = b Tick a
```

H exchanges Z and I. Tick therefore takes Z to I, I to T and T to I, with these exact normal forms. Merge adds the counts in the three-state quotient. The states are also operators. Applying Z, I or T to a Church prime q gives an iterator of length 1, q or q² respectively. Composition multiplies the counts. Take one copy out of the largest prime using `P state` before applying it to p. This builds the residual iterator c of length $C/p$.

To read the prime test, produce a stream with hits at $c,4c,9c,\ldots$. Its successive spacings are $c,3c,5c,\ldots$. Here `gap(j,a) = j·a + (a−1)` counts the blanks before a marker. All recursion in the code is explicit self-application.

```text
Miss t u v = u t                         Hit t u v = v t
Squares c j = gap(j,c) Miss (Hit (Squares c (j+2)))
Drop t = t I I                           At j t = (j Drop t) (K Z) (K K)
Right c = Squares c 0
```

At j asks whether position $j+1$ is marked. Check `At p (Right c)` and, only if p equals 3 and that check failed, `At I (Right c)`. The program never asks for a square root.

For reconstruction skip all m except $pt-1,pt$ for $t=1,2,\ldots$. Their products divided by p are $t(pt-1),t(pt+1)$. The differences from the previous position, starting at zero, are $1(p-1),2,3(p-1),4,\ldots$. Carry the candidate itself by adding $p-1,1,p-1,1,\ldots$.

```text
Blank t r = r t t
Mark n t r = r t (K n)
Walk a b j n = gap(j,a) Blank (Mark (n+a) (Walk b a (j+1) (n+a)))
Restore p c = Walk (p−1) I Z Z (Right c)
```

Whenever either side is blank the two tails run against each other. Two marks return the candidate and discard the rest. Infinite streams give a finite answer for every valid record.

## Evidence and scope

```sh
python3 -B research/prime_decode.py
python3 -B research/prime_streams.py
python3 -B research/prime_streams.py --recover 703 1089
SK_ENGINE=native python3 -B research/prime_streams.py --through 32768
```

The last command assumes the [native backend](../native/README.md) and prints independent blocks of 1024. Resume with `--start`. Two reduction paths agreed with an independent sieve on 1 through 32768, including 3512 primes. The direct reader took 9,513,753,805 contractions in total. The table counts each contraction once, with both native traversals checking the same computation and the prime states supplied. Full reading includes applying the result to two free markers.

| n | Direct prime decision | Full reading |
|---:|---:|---:|
| 8 | 758 | 3695 |
| 109 | 6465 | 14317 |
| 703 | 2442 | 963182 |
| 1089 | 6693 | 954724 |

The integer check covers 10000 inversions across the two gaps and collisions at every gap from 3 through 2002. The program that factors the two starting numbers, selects the largest label and supplies the inputs is external. The test assumes a valid report. Its point is information retained, not a faster primality test on unprocessed integers.

The interface and proof were chosen by hand. The Pell method for smooth neighbors has a long history, including [Lehmer's paper on Størmer's problem](https://doi.org/10.1215/ijm/1256067456). The [continued fraction computation](https://www.math.ntnu.no/emner/MA1301/2007h/pell.pdf) is standard. Our elementary lemma only asks for a prime outside D, a weaker requirement than a primitive divisor. The report pools the neighbors and keeps parity information. This differs from [Erdős–Woods](https://mathworld.wolfram.com/Erdos-WoodsConjecture.html), which retains separate sets and no multiplicities. No claim of priority or solution of that problem is intended.
