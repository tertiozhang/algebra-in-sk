# Consecutive products and an infinite SK inverse

[Try the two tests](https://tertiozhang.github.io/algebra-in-sk/#numbers/product-windows) · [Code](product_windows.py) · [First lesson](../book/en/natural-numbers.md#can-three-consecutive-numbers-multiply-to-12)

**12 is impossible as a product of three consecutive positive integers.** The first two products are 6 and 24. Yet for every positive integer $a$ there is a positive triple whose product agrees with 12 modulo $12^a$. This covers every modulus built solely from 2 and 3. With modulus 5 the five possible remainders of the middle number yield product remainders $0,0,1,4,0$. The target needs 2. A search can discard the entire length at once.

The SK program below computes a compatible family of matches at all precisions from a stream of tree counts. After that we ask which primes cannot help even at other lengths.

## An inverse that can be read a little at a time

Write the product with center $c$ as $P(c)=(c-1)c(c+1)=c^3-c$. To solve $P(-w)=N$ in remainders, rewrite it as $w=N+w^3$. For $N\ge2$, start with $w_0=0$ and iterate $w_{r+1}=N+w_r^3$. Each $w_r$ is a multiple of $N$. The first difference is $N$, and

$$
w_{r+1}-w_r=(w_r-w_{r-1})(w_r^2+w_rw_{r-1}+w_{r-1}^2).
$$

Each step gains a factor of $N^2$. Therefore $P(-w_r)-N=w_{r+1}-w_r$ is divisible by $N^{2r+1}$. For any desired power, choose $r$ large enough and add multiples of the modulus to the center to get a positive triple. On multiples of $N$ the solution at each precision is unique modulo that power. Indeed the difference of $u-u^3$ and $v-v^3$ is $(u-v)(1-u^2-uv-v^2)$ and the second factor is coprime to $N$.

These remainders are compatible as the precision increases. The ordinary integers $w_r$ grow without bound. A fixed integer center would have to give the exact product, since a fixed nonzero error cannot be divisible by arbitrarily high powers.

## A tree as an operation on streams

A stream represents a formal series by listing its coefficients from degree zero. `Unit` represents 1, `Add` adds corresponding entries and `Pad` puts one zero in front, multiplying the series by $X$. The input `f` below is a stream. The numeral 3 applies a program to that stream three times. Brackets compile away using [SK abstraction](clock_bit.py). We use [Church numbers](natural_numbers.py) and the [series primitives](forward_steps.py).

```text
B      := S (K S) K
Plus   := B S (B B)
U      := S K
Tail   := [t] t U
At     := [n t] n Tail t K
Zeros  := [g h] h 0 (g g)
Unit   := [h] h 1 (Zeros Zeros)
Pad    := [t h] h 0 t
Zip    := [g a b h] h (Plus (a K) (b K)) (g g (a U) (b U))
Add    := Zip Zip

Grow   := [g f] Add f (Pad (3 (g g) f))
Tree   := Grow Grow
Coeff  := [d n] At n (d Tree Unit)
```

Substitution gives the following equation on streams.

```text
Tree f  →*  Add f (Pad (Tree (Tree (Tree f))))
```

Every finite prefix is productive. The first entry is that of `f`. For position $j>0$, only position $j-1$ of the three nested calls is required. Induct on the prefix length for **all** input streams with that much readable input, applying the induction hypothesis three times. The same induction gives uniqueness of this action on finite observations. Equality here means agreement of each coefficient read as a Church numeral.

Let $C$ count ordered trees in which every node has either zero or three children, with $X$ marking a branching node. The tree is either a leaf or a branch with three ordered subtrees. Hence $C=1+XC^3$. Multiplication by $C$ satisfies the stream equation above, so `Tree` implements exactly this multiplication. Iterating it $d$ times on `Unit` counts ordered forests of $d$ trees. In particular the third iterate supplies the tail of the first.

```text
Coeff 1 0   ⇓ 1
Coeff 1 1   ⇓ 1
Coeff 1 2   ⇓ 3
Coeff 1 3   ⇓ 12
Coeff 1 4   ⇓ 55
Coeff 1 5   ⇓ 273
Coeff 3 2   ⇓ 12
```

For $d>0$, the closed formula is $[X^j]C^d=d\binom{3j+d}{j}/(3j+d)$. See [Gessel, Lagrange inversion, section 3.3, equation (3.3.3)](https://arxiv.org/pdf/1609.05988#page=17). The host checks it against the recurrence obtained by expanding the first tree of a forest. The SK term uses no binomial coefficients.

## Reading a witness

Set $a_j=[X^j]C$ and retain just the first $r$ terms.

$$
W_r(N)=N\sum_{j=0}^{r-1}a_jN^{2j}.
$$

The identity $C=1+XC^3$ holds through degree $r-1$ for this truncated series. Substituting $N^2$ and multiplying by $N$ proves $W_r-W_r^3\equiv N\pmod{N^{2r+1}}$. Thus $W_r$ and $w_r$ have the same remainder by uniqueness. Only finite sums were evaluated. For related formulas for lifting cubic roots at odd primes see [Birmajer, Gil and Weiner, pp. 7–8](https://arxiv.org/pdf/1308.2987#page=7). The argument here works for composite $N$ as well.

```text
Horner := [m h t] Plus (t K) (B (h (t U)) m)
Eval   := [m r] r (Horner m) (K 0)
Wit    := [n r] B (Eval (B n n) r (Tree Unit)) n

Wit 6 2    ⇓ 222
Wit 12 1   ⇓ 12
Wit 12 2   ⇓ 1740
```

The Church number `r` builds a reader for $r$ successive coefficients. Its base ignores the remaining stream and returns zero. Each step returns the head plus $m$ times the result on the tail. In `Wit` the value of $m$ is $N^2$, and `B` acts as multiplication of Church numerals.

| Terms | $W_r(12)$ | Modulus | Positive center $-W_r$ reduced modulo that modulus |
| --- | ---: | ---: | ---: |
| 1 | 12 | 1,728 | 1,716 |
| 2 | 1,740 | 248,832 | 247,092 |
| 3 | 748,236 | 35,831,808 | 35,083,572 |

At the third reading the direct iteration already reaches 5,268,024,012. The two constructions agree modulo $12^7$ but have different integer values. The coefficients of the series are weights, not necessarily digits smaller than the base.

## Which tests to skip at arbitrary length

Let $k\ge2$ and call the last integer $x\ge k$. The product is $k!\binom{x}{k}$. If $k!$ does not divide $N$, discard this and all greater lengths. Otherwise let $q=N/k!$. The exact test is $\binom{x}{k}=q$. Our host brackets $x$ by doubling and then halves the interval, using strict increase. This allows a leading 1. For example $210=14\cdot15=5\cdot6\cdot7$.

For a prime $p$, write $L=p^h\le k<pL$. **If $k<2L$ or $p$ divides $q$, every power of $p$ admits a match for the normalized target.** Such a modulus alone cannot eliminate this length with the endpoint unrestricted in size. The first case is [Sun and Zhang, Theorem 1.1](https://arxiv.org/pdf/0812.3089#page=3). It always applies to $p=2$. We give a branch construction that also handles the second case.

Select a root $0\le j<k$ of the falling product. Let $D=p^m$ be the smallest power strictly greater than both $j$ and $k-1-j$. In the progression $x=j+Dt$ factor out the term indexed by $j$.

$$
\binom{j+Dt}{k}=
\frac{(-1)^{k-1-j}D}{k\binom{k-1}{j}}\ t
\prod_{\substack{0\le i<k\\i\ne j}}\left(1+\frac{D}{j-i}t\right).
$$

Write $v_p$ for the exponent of $p$. Each $D/(j-i)$ has a numerator divisible by $p$ after cancelling and a denominator coprime to $p$. Put $b=m-v_p(k\binom{k-1}{j})$. This is nonnegative by taking $t=1$. After division by $p^b$ the result is a polynomial $H(t)$ with denominators invertible modulo $p$, equal to $ut+pR(t)$ for a unit $u$ and such a polynomial $R$. It follows that $v_p(H(t)-H(s))=v_p(t-s)$ for distinct inputs. In particular this map permutes the residues modulo every power of $p$.

To construct the inverse, start with $t=0$ modulo 1. If the current match holds modulo $p^a$, adding $d p^a$ to $t$ changes $H$ by $u d p^a$ modulo $p^{a+1}$. Exactly one digit works. The code uses $H(1)$ for $u$ modulo $p$. This branch matches the target to arbitrary precision exactly when $p^b$ divides $q$.

Now pick $j=L-1$. The denominator $k\binom{k-1}{j}=L\binom{k}{L}$ has valuation $h$. Indeed, for each $p^i\le L$ there are exactly $L/p^i$ multiples in the last $L$ consecutive factors of $k!$, just as in $L!$. Higher powers exceed $k$. The step $D$ equals $L$ when $k<2L$, and $pL$ otherwise. Hence the only possible scales on this chosen branch are 1 and $p$, proving the claim. Larger endpoints in the same class give positive products. For several primes, combine the endpoint classes by the Chinese remainder theorem. Failure on one branch does not rule out the other branches.

**A limitation of comparing exponents.** At any finite set of primes, even a demand for the exact prime exponents of $N$ adds no obstruction beyond $k!\mid N$ if there is no size bound or restriction on other primes. For $p\mid q$, match $q$ through one place beyond its valuation. For $p\nmid q$, use the class of $x=k$ at sufficient precision, where the normalized value is 1. Combine those classes as above. Comparing full remainders can impose extra conditions, as the example modulo 5 shows.

**Why the restriction on primes matters.** With six factors and $N=1440=6!\cdot2$, the prime 3 divides $N$ but fails both sufficient conditions. In fact it rules this length out. Each of the 27 residue classes for the endpoint gives either 0 or 18 for the product modulo 27, while the target gives 9. This checks every possible endpoint since the product is an integer polynomial.

```python
from math import prod
assert {prod(range(x-5, x+1)) % 27 for x in range(27)} == {0, 18}
assert 1440 % 27 == 9
```

## Six factors can postpone rejection for arbitrarily long

Define test $A_a(N,k)$ to ask whether **some** block of $k$ consecutive positive integers has product congruent to $N$ modulo $N^a$. The endpoint can depend on $a$. Assume $N\ge2$ and $k!\mid N$. Passing $A_{a+1}$ implies passing $A_a$.

**The first length at which this test can reject is six.** For $2\le k\le5$ every prime $p\le k$ has $k<2L$. Every larger prime dividing $N$ divides $q$. The preceding construction and the Chinese remainder theorem give a match for every $a$. For six factors, $N=1440$ passes $A_1$ by ending the block at $N$ and fails $A_2$ since $27\mid N^2$. This is also the smallest target giving any rejection after the factorial check. The only smaller positive multiple of $6!$ is $6!$ itself, an exact product. Greater lengths require at least $7!$.

**For any prescribed $r\ge1$, some $N$ passes through $A_r(N,6)$ and fails $A_{r+1}(N,6)$.** We have the case $r=1$. For $r\ge2$ put $s=2r-1$. Choose the least positive $q$ satisfying

$$
1024q+5\equiv 3^s\pmod{3^{s+1}},\qquad N=720q .
$$

The inverse of 1024 exists modulo powers of 3. We have $q\equiv7\pmod9$, $v_3(N)=2$, and $v_3(1024q+5)=s$ is odd. All primes dividing $N$ other than 3 already admit matches at every precision by the preceding test. At 3, divide out $720$ from the congruence. Matching the product modulo $3^{2a}$ is equivalent to matching $F(x)=\binom{x}{6}$ with $q$ modulo $3^{2a-2}$.

The crucial identity comes from pairing factors equidistant from the middle. Set $z=2x-5$. Then

$$
45(1024F(x)+5)=z^2(z^4-35z^2+259).
$$

Indeed, $64\cdot720F(x)=(z^2-1)(z^2-9)(z^2-25)$. Whenever $3\mid z$, the last factor in the displayed identity is 1 modulo 3. Hence $v_3(1024F(x)+5)=2v_3(z)-2$, an even number.

- To pass $A_r$, choose $x=(5+3^r)/2$ at 3. The valuation is $2r-2$. Thus $F(x)$ and $q$ agree modulo $3^{2r-2}$. Combine this class with the other primes. One can fix this endpoint modulo $3^{2r}$ because the unnormalized product has integer coefficients.
- To pass $A_{r+1}$ would require $F(x)\equiv q\pmod{3^{2r}}$, in particular $F(x)\equiv7\pmod9$. This forces $x\equiv7\pmod9$ by the finite check below. Checking 81 endpoints suffices because the product is periodic modulo 81 and $v_3(720)=2$. Thus $3\mid z$ and the valuation is even. But agreement with $q$ through $3^{s+1}$ would force that valuation to equal the odd number $s$. This contradiction eliminates every endpoint.

Here are independent positive witnesses followed by exhaustive checks of the obstruction at 3. $x$ is the **last** of the six numbers.

| $r$ | Target $N$ | A working endpoint modulo $N^r$ | First failing test |
| ---: | ---: | ---: | ---: |
| 1 | 1,440 | 1,440 | $N^2$ |
| 2 | 11,520 | 41,317 | $N^3$ |
| 3 | 50,400 | 31,611,929,204,779 | $N^4$ |

```python
from math import comb, prod

def block(x):
    return prod(range(x-5, x+1))

assert {x % 9 for x in range(81) if comb(x, 6) % 9 == 7} == {7}
for r, x in enumerate([1440, 41317, 31611929204779], 1):
    q = 2 if r == 1 else (3**(2*r-1) - 5) * pow(1024, -1, 3**(2*r)) % 3**(2*r)
    n = 720*q
    assert (block(x)-n) % (n**r) == 0
    m = 3**(2*r+2)
    assert (n**(r+1)) % m == 0
    assert all((block(y)-n) % m for y in range(m))
```

Thus no fixed number of successful tests certifies success at all higher powers for six factors. Even success at **every** power would still not certify equality in the positive integers, as the three-factor example shows. This concerns unrestricted endpoints. A finite bound on the endpoint changes the question.

## Checks and scope

Run `python3 -B research/product_windows.py` and `node research/check_symbols.js` at the repository root.

- Independent interval generation checks the complete list of representations for targets 1 through 20,000. The branch tests cover $2\le k\le24$, every root, primes 2, 3, 5, 7 and 11, and 32 targets per branch. They also check the two-place permutation and that the binary branches cover each endpoint once. The latter follows because the interval of length $k$ ending at any endpoint contains a unique multiple of the largest power of two occurring in the interval, treating zero separately. Two equal maxima would enclose a multiple of a higher power. If the unique maximum occurs at $x-j$ with valuation $v$, neither neighbor at distance $2^v$ can lie in the interval, so $2^v$ is at least the branch step. Conversely a branch match forces every other term to have smaller valuation. If the interval contains 0, the index of 0 is the only match.
- For $2\le N\le100$ and $1\le r\le10$ the host compares the iterative construction with the truncated series and checks the congruence. Two independent SK reducers read 17 forest coefficients and five numerical witnesses, allowing 500,000 steps per input. The largest count is 179,505 for `Coeff 1 5`. A budget overrun would remain unknown.
- The [browser](https://tertiozhang.github.io/algebra-in-sk/#numbers/product-windows) reads the six coefficients by SK reduction and combines them with JavaScript big integers. The JavaScript test covers all 36 displayed settings and compares four small witnesses with complete SK evaluations. The general proofs are external to the reducers. We make no claim of priority.
