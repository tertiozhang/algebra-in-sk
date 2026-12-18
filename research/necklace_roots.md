# Three digit comparisons for a full-period necklace count

[Program](necklace_roots.py) · [Interactive example](https://tertiozhang.github.io/algebra-in-sk/#numbers/necklace-roots) · [First lesson](../book/en/primes.md#necklace-roots) · [中文入门](../book/zh/primes.md#necklace-roots)

Keep **ten black beads**. Add white beads so that the length is $10m$, with integer $m>1$. Count binary necklaces up to rotation, with no reflection quotient, and require all rotations to be distinct. The number of factors of 5 in the count can be **any integer from 2 upward**. Even with $m$ and $m-1$ both prime to 5, there is no upper bound.

| $m$ | Length | Factors of 5 in the count | Low digits of $m$ in base 5, units first |
|---:|---:|---:|---|
| 2 | 20 | 2 | 2,0,0,0,0 |
| 4 | 40 | 3 | 4,0,0,0,0 |
| 39 | 390 | 4 | 4,2,1,0,0 |
| 14 | 140 | 5 | 4,2,0,0,0 |
| 514 | 5,140 | 6 | 4,2,0,4,0 |

Each extra factor here is a matching digit against **4,2,0,4,2,…**. This is the start of a root of a polynomial over the 5-adic integers. A reader only needs compatible residues modulo successively higher powers of 5.

## A short independent proof for ten black beads

For this example one can compute the reference without any harmonic sums. Take the polynomial $Q$ in the code below. Direct expansion gives

$$
4536L_1(m)=25m(m-1)Q(m).
$$

A way to certify every coefficient at once is to multiply by $10m$ and check the resulting polynomial identity for $m=0,\ldots,10$. Both sides have degree at most ten, so eleven distinct agreements prove it identically. At 0 and 1 we only evaluate the cleared polynomials. The counting interpretation needs $m>1$.

```python
from math import comb

def Q(m):
    return (-666+5859*m-31270*m**2+103865*m**3-212500*m**4
            +260000*m**5-175000*m**6+50000*m**7)

for m in range(11):
    rows = comb(10*m,10)-comb(5*m,5)-comb(2*m,2)+m
    assert 4536*rows == 250*m*m*(m-1)*Q(m)

a = 4
for r in range(1,31):
    assert Q(a)%5**r == 0
    d = (Q(a)//5**r)%5
    a += d*5**r
assert Q(a)%5**31 == 0
```

Neither 4536 nor its inverse contributes a factor of 5. Modulo 5 the polynomial is $4+4m$, so only the digit 4 starts a solution. Its derivative is always $-1$ modulo 5. If $Q(a)$ is a multiple of $5^r$ with $r\ge1$, then

$$
Q(a+d5^r)\equiv Q(a)-d5^r\pmod {5^{r+1}}.
$$

Thus the next digit is the remainder of $Q(a)/5^r$ on division by 5. For instance $Q(4)=320409810$ gives the next digit 2. Then $Q(14)=4084956198000$ is divisible by 125 but not 625, giving first 0 and then 4. This proves both the three comparisons and the construction of arbitrarily many extra factors in the opening example. The first 31 digits agree with the modular product algorithm below.

## Exact rule for a family of mixed lengths

Fix a prime $p\ge5$ and an integer $s\ge1$. Use $2p^s$ black beads in a ring of length $2mp^s$. Write $L_s(m)$ for the count. There is no restriction on $p$ dividing $m$ or $m-1$. Let

$$
h_p=\frac{1}{2p}\sum_{i=1}^{p-1}i^{-2}.
$$

Use the [previous two-digit test](necklace_layers.md). Take $w=0$ if $h_p$ is a unit, or $w=1$ if it is divisible by $p$ exactly once and $p\ge7$. Put $h=h_p/p^w\bmod p$. The result below assumes one of those cases. For 5 we have $h=2$ and $w=0$. Two zero digits leave the method unresolved.

There is a unique reference $\alpha_s$ constructed below, starting with $9/16\bmod p$, such that

$$
v_p(L_s(m))=2s+w+v_p(m)+v_p(m-1)+v_p(m-\alpha_s).
$$

The last three terms count matching low digits against **0, 1 and the reference**. At 7 the last two references start with 1. Matching both earns two factors, even though only one digit has been read. For instance $m=8,s=1$ has exponent 4 and $m=22,s=1$ has exponent 5.

For $p=5,s=1$ choose $m=2$ for zero matches. For exactly $r\ge1$ matches, copy the first $r$ digits of the reference and change the next one. Any higher digits work. The first digit 4 excludes the other two references. This proves the assertion for ten black beads.

## From rotations to a polynomial

A repeating row consists of either two copies or $p$ copies of a block, possibly both, since $\gcd(2mp^s,2p^s)=2p^s$. A row belongs to both sets exactly when it consists of $2p$ copies. For $j=1,2$, write $C_{j,s}=\binom{jmp^s}{jp^s}$. Removing the shorter periods and dividing by the orbit size gives

$$
L_s(m)=\frac{(C_{2,s}-C_{2,s-1})-(C_{1,s}-C_{1,s-1})}{2mp^s}.
$$

This is the fixed-density Lyndon word count, see [Heckenberger and Sawada, pp. 1–2](https://www.cis.uoguelph.ca/~sawada/papers/lyn-bound.pdf). The [previous rotation experiment](necklace_layers.md#a-more-general-rotation-count) accounts for the first difference alone when removing order-$p$ symmetry. Here the second difference can cancel it to many places.

Set $N=jp^s$, $x=m(m-1)$. In the binomial product cancel the factors at multiples of $p$, then pair $i$ with $N-i$. There is no unpaired unit. With one representative $i<N/2$ per pair, $p\nmid i$, define

$$
A_{j,s}=\frac{C_{j,s-1}}m=\prod_{1\le i<N/p}\left(\frac{mN}{pi}-1\right),\qquad
R_N=\prod_{\rm pairs}\left(1+\frac{xN^2}{i(N-i)}\right).
$$

Then $C_{j,s}=C_{j,s-1}R_N$. All coefficients of $A$ are integral at $p$ because $j<p$ and $v_p(i)\le s-1$ in its product. Define

$$
D_{j,s}=\frac{R_N-1}{xp^{3s}},\quad
G_s=\frac{A_{2,s}D_{2,s}-A_{1,s}D_{1,s}}2,\qquad
L_s(m)=p^{2s}m(m-1)G_s(m).
$$

These are polynomial identities. The implementation divides out $x$ symbolically, including at $m=0,1$. One factor of $m$ cancels the length divisor. The other survives inside $x$. Dropping it gave an incorrect integer check even at $p=5,s=1,m=2$.

### The first two digits

Congruences below hold coefficient by coefficient. Write $H_r(N)=\sum_{1\le i<N,\ p\nmid i}i^{-r}$, $S_N=\sum_{\rm pairs}1/(i(N-i))$ and $\epsilon=0$ at 5, $1$ at larger primes. By [the reciprocal block estimate](necklace_layers.md#why-the-reciprocal-sums-lift),

$$
H_2(N)\equiv jp^{s-1}H_2(p)\pmod {p^{s+1+\epsilon}}.
$$

Expanding $2S_N$ gives $-H_2(N)-NH_3(N)-N^2H_4(N)-\cdots$. The terms after the first vanish to the same precision. For $p=5$, $H_3(N)$ vanishes modulo 5. At larger primes $H_4(N)$ vanishes modulo $p$ and pairing gives $H_3(N)=0\bmod p^2$. Thus $S_N/p^s\equiv-jh_p\bmod p^{1+\epsilon}$.

The linear contribution to $D_{j,s}$ is $j^2S_N/p^s$. Terms of degree at least two in $x$ before division carry at least $p^{4s}$. When $s=1$ and $p\ge7$ the quadratic coefficient needs one extra factor. Twice the second elementary symmetric sum of the pair reciprocals is $S_N^2-\sum_{\rm pairs}1/(i(N-i))^2$, zero modulo $p$ by $H_4(N)$. This proves integrality and

$$
D_{j,s}\equiv -j^3h_p,\qquad
A_{j,s}\equiv A_{j,1},\qquad
G_s(m)\equiv -h_p(16m-9)/2\pmod{p^{1+\epsilon}}.
$$

Indeed $A_{j,s+1}=A_{j,s}R_N$ and $A_{1,1}=1$, $A_{2,1}=2m-1$.

### One digit at a time

The integral polynomial $F_s=G_s/p^w$ is linear modulo $p$, with slope $-8h$ and one root $9/16$. If $a$ solves it modulo $p^r$, the next digit is

$$
d=(F_s(a)/p^r)(8h)^{-1}\bmod p,\qquad a'=a+dp^r.
$$

Indeed $F_s(a')\equiv F_s(a)-8hdp^r\bmod p^{r+1}$ for $r\ge1$. This is the simple-root case of [Hensel lifting](https://math.mit.edu/classes/18.782/2013fa/LectureNotes8.pdf#page=4). Every level has exactly one residue, so the number of matching places gives $v_p(F_s(m))$ exactly. It is finite for $m>1$ because a consecutive block of all the black beads has full period and the count is positive.

## How long can the reference be reused?

Increase $s$ by one, multiplying both length and black count by $p$. Put

$$
e=2s-1+\epsilon,\qquad U=H_4(p)/p^\epsilon\bmod p.
$$

For $w=0$ the references agree through at least $e$ low places. More precisely,

$$
\frac{\alpha_{s+1}-\alpha_s}{p^e}\equiv
\frac{3\cdot193}{256\cdot64h}\,U\pmod p.
$$

At 5 this guarantees exactly $2s-1$ common digits. At 7 it guarantees exactly $2s$. At 37 and 193 there is at least one more common digit for **every** $s$. The reasons differ. At 37, $U=0$. At 193, $U=97$ but the displayed numerator vanishes. At $s=1$ the two references for 37 start with (26,34,6,4) and (26,34,6,36). For 193 they start with (85,84,84,2) and (85,84,84,29). These examples have exactly three common digits. We do not extrapolate equality to every scale.

For $w=1$ the general comparison below gives at least $e-1$ common digits. In either case, for fixed $p$, a desired finite prefix eventually stops changing. This concerns the reference, not the whole exponent, which also includes $2s+w$.

### Proof of the change in the first available digit

Write $O(p^b)$ for coefficients divisible by $p^b$ in the rationals integral at $p$. First,

$$
H_4(N)=jp^{s-1}H_4(p)+O(p^{s+\epsilon}).
$$

For $P=p^a$, $a\ge1$, translating a block by $bP$ changes its sum by $-4bP H_5(P)+O(p^{2a})$. The inverse fifth powers sum to zero modulo $p$ since $p-1$ does not divide 5. For a full group of $p$ blocks the linear and quadratic terms both gain a factor $p$ on summing $b,b^2$, and $3a\ge a+2$. Thus $H_4(pP)=pH_4(P)+O(p^{a+2})$. Iterate and use $j$ final blocks. The same nonzero-residue sum gives $H_4(p)=0\bmod p$ for $p\ge7$.

Pairing inverse cubes at $i$ and $N-i$ gives
$2H_3(N)=-3NH_4(N)+O(p^{2s+1})$ since the term with $N^2$ contains $H_5(N)$. Use this in $2S_N$ and in the expansion of inverse squares over $p$ blocks of size $N$. This gives

$$
S_N=-H_2(N)/2+N^2H_4(N)/4+O(p^{3s+1}),
$$

$$
H_2(pN)/p=H_2(N)+(p^2-1)N^2H_4(N)+O(p^{3s+1}).
$$

For the latter, the linear and quadratic terms combine using $3\sum_{b=0}^{p-1}(b+b^2)=p(p^2-1)$. The cubic term after division by $p$ contains $H_5(N)$ and a sum of cubes divisible by $p$. For degree four and higher, $4s-1\ge3s+1$ when $s\ge2$. At $s=1$ the fourth term still has the required factor. The coefficient is 5 if $p=5$, and at larger primes the sum of fourth powers of the block indices vanishes modulo $p$. Terms of degree five or higher already suffice.

It follows that

$$
S_{pN}/p-S_N=(1-p^2)N^2H_4(N)/4+O(p^{3s+1}).
$$

Now expand $D_{j,s}$ through the quadratic term in the original product. The second elementary symmetric sum of the pair reciprocals equals $-H_4(N)/4+O(p^{s+\epsilon})$. Indeed $S_N^2$ is divisible by $p^{2s}$, and the sum of reciprocal squares over pairs is $(H_4(N)+2NH_5(N)+O(p^{2s}))/2$. Consequently

$$
D_{j,s}=j^2S_N/p^s-xj^4p^sH_4(N)/4+O(p^{e+1}).
$$

Cubic and higher contributions are divisible by $p^{3s}$. At the next scale the quadratic term is already zero to this precision. Subtracting yields

$$
D_{j,s+1}-D_{j,s}=p^e j^5 U(1+x)/4+O(p^{e+1}).
$$

Since $A_{j,s+1}-A_{j,s}=O(p^{3s})$, the resulting change in $G_s$ divided by $p^e$ is
$U(1+x)(32(2m-1)-1)/8$ modulo $p$. At $m=9/16$ the two factors after $U$ are $193/256$ and $3$ before dividing by 8. For $w=0$ the root correction divides this change by $8h$ as in the one-digit rule. For $w=1$ dividing both polynomials by $p$ loses one place of guaranteed agreement. This proves the claims.

## What runs in SK

[The lesson](../book/en/primes.md#necklace-roots) defines the stream comparator and the final counter. They are hand-built from S and K. The host evaluates $G_s$ by modular products with $x$ factored out and supplies a finite prefix of the reference. It also encodes the low digits of $m,0,1$. The SK reader returns the exponent only after seeing a mismatch on every comparison. An exhausted prefix gives the unknown continuation. The program checks the digit correction separately in SK with `Lift = [p c r] DivMod (B c r) p 0`, using the inverse slope magnitude $c=(8h)^{-1}\bmod p$ and the supplied residual digit $r$. The Church zero here selects the remainder. Modular products, digit preparation and the general proof remain external. No claim about wall-clock speed or priority is made.

```sh
python3 -B research/necklace_roots.py --full
SK_ENGINE=python python3 -B research/necklace_roots.py
```

* For 11 choices of prime and scale, compare all $2\le m\le300$ against direct binomial counts. The 3,289 SK readings take at most 2,546 contractions each with these twelve-digit inputs. The test also checks the normalized polynomial modulo twelve places and compares each lift against all one-digit extensions.
* Independently force 1 through 30 matches at 5, then compute the exact counts as integers. The last multiplier is 4,442,399,956,991,786,886,139. The exponent is 32. This construction uses only the required low digits. It does not scan shorter rings.
* Check 22 changes of scale and one $w=1$ example at $p=16843,s=1,m=2$. The default suite uses 160 counts. An intentionally truncated prefix at $p=5,m=14$ returns unknown after three matching places. Four digits suffice for the exact answer.

For each of the two extra-digit cases, take the first four digits of the scale-one reference as a multiplier, setting higher digits to zero. This gives four matches at scale one and three at scale two. From `research/` the following independent integer comparison uses five supplied digits. The last count occupies 1,900,057 bits, while the SK reader uses 8,139 contractions after its inputs are prepared.

```python
from necklace_roots import count, observe, root_digits, valuation
for p,m in [(37,212110),(193,17523327)]:
    for s,expected in [(1,6),(2,7)]:
        ds = list(root_digits(p,s,5))
        answer,steps = observe(p,s,m,ds)
        value = count(p,s,m)
        assert answer == valuation(value,p) == expected
        print(p,s,value.bit_length(),answer,steps)
```

The fixed-density count and the root-lifting method are classical. For the connection to binomial congruences and Wolstenholme primes see the [sources in the previous note](necklace_layers.md#background-and-exceptional-primes). The specific family, cancellation calculation and reference comparison here are derived above.
