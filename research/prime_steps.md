# Truth tables on one arithmetic progression

[Interactive three-input gates](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-steps) · [Experiment](prime_steps.py) · [Introductory lesson](../book/en/primes.md#prime-steps)

Fix a length $m\ge2$. Read the primality of

$$n,\ n+D,\ \ldots,\ n+(m-1)D.$$

How often can the **same** step give all $2^m$ words by changing only the start? Write $W$ for the product of all primes at most $m$.

**Density theorem.** As $X$ grows, the fraction of positive integer steps $X\le D<2X$ that realize all words with starts $X\le n<2X$ tends to **$1/W$**. In fact, almost every multiple of $W$ in the interval works. The length is fixed before taking the limit.

**Prime scales.** For almost every prime $q$ in $[X,2X)$, $D=Wq$ works with starts in that same interval. For each nonempty set $S$ of positions required to be prime, put $s=|S|$. Require all remaining positions to be composite. The number of starts is asymptotic in probability over these primes to

$$C_s\,\frac{X}{(\log X)^s},\qquad
C_s=\prod_{p\le m}(1-1/p)^{1-s}
\prod_{p>m}(1-s/p)(1-1/p)^{-s}.$$

The constant depends only on the number of ones. The all-zero word has $(1+o(1))X$ starts when both parities are allowed. If restricting to odd starts it has $(1/2+o(1))X$, and counts for nonempty sets do not change. All statements hold simultaneously for the finitely many words. Here “almost every” means that the exceptional proportion tends to zero. Neither statement gives infinitely many starts for a prescribed fixed step.

For $m=2^r$ positions, give each of the $r$ inputs an independent contribution of either zero or its own weight $D,2D,\ldots,2^{r-1}D$. The subset sums run through the entire progression of offsets exactly once. Thus a single set of additive input weights suffices for every Boolean function of $r$ arguments at each good scale. This narrows the allowed layouts in the [previous construction](prime_tables.md) while allowing the scale to grow.

## The counting argument

If $p\le m$ does not divide $D$, the first $p$ positions include a multiple of $p$. For starts above $m$ it is composite. Hence a step producing the all-prime word must be divisible by $W$. We prove that this necessary test is asymptotically sufficient.

We use the finite-complexity linear forms theorem in [Tao and Teräväinen, Theorem 1.6](https://arxiv.org/pdf/2107.02158#page=5), building on [Green and Tao](https://arxiv.org/abs/math/0606088). In a growing box, a fixed system of positive affine forms of size comparable with $X$ and pairwise independent linear parts has a simultaneous prime count given by the volume times the product of the local factors, divided by one $\log X$ per form, with a lower-order additive error. At $p$ the local factor is the proportion of parameter tuples avoiding zero in every form, divided by $(1-1/p)$ for each form. In passing from von Mangoldt weights to primes, a proper prime power in one form costs at most $O(X^{d-1/2}\log^{t+1} X)$ in dimension $d$ with $t$ forms, by fixing one value and all but one variable. On prime values each weight is $(1+o(1))\log X$.

For nonempty $S\subseteq\{0,\ldots,m-1\}$, first count starts with hits at least on $S$, ignoring the other entries. Let $Y_S(D)$ be this count divided by $X/(\log X)^s$. The local factor conditional on the step residue $\delta$ is

$$b_p(\delta)=\left(1-\frac{|\{i\delta\bmod p:i\in S\}|}{p}\right)(1-1/p)^{-s}.$$

The point of keeping the step variable is that two copies of the experiment, with distinct start variables, still have pairwise independent linear parts. This permits a second moment without assuming any prime tuple conjecture for fixed differences.

### First restrict to prime scales

For moment $j=1,2$ use the forms

$$q,\qquad n_a+iWq\quad(1\le a\le j,\ i\in S)$$

in variables $q,n_1,\ldots,n_j$ in the given interval. They are pairwise nonproportional, including the forms for $i=0$. The requirement that $q$ be prime restricts its residue to nonzero classes at each $p$. Its normalizing factor cancels the probability of that restriction. For $p\le m$ the step is zero modulo $p$. For $p>m$ the step is nonzero and the $s$ forbidden start residues are all distinct. In either case the local factor for the $j$ starts is the $j$-th power of the same constant. The factors at large primes are $1+O_m(p^{-2})$, so the product is finite and positive.

Divide the count by the number of primes in $[X,2X)$ and normalize the starts. The two moments tend to $C_s$ and $C_s^2$. Thus $Y_S(Wq)$ converges in mean square to $C_s$. Requiring exactly the hits in $S$ removes at most the sum of the counts for $S\cup\{i\}$ over $i\notin S$. Each loses another factor of $\log X$ on average, so Markov's inequality makes the correction negligible in probability. For the empty set subtract the union of all single hits from the entire interval.

### Now allow all multiples of W

Unlike a prime scale, a general step may have other small prime factors. Fix $y\ge m$ and condition on $D=c\bmod R$ where $R=\prod_{p\le y}p$ and $W\mid c$. Write $D=c+Ru$ and use the forms $n_a+i(c+Ru)$ with $u$ in the corresponding interval. The box volume includes a factor $1/R$, canceled when dividing by the number of steps in that class. For $j=1,2$ we get

$$\mathbb E[Y_S(D)^j\mid c]\ \longrightarrow\
B(c)^j\prod_{p>y}\mathbb E_{\delta\bmod p} b_p(\delta)^j,
\qquad B(c)=\prod_{p\le y} b_p(c).$$

The class factor $B(c)$ is at least $C_s>0$, because for $p>m$ divisibility of $D$ only reduces the number of forbidden residues. In the tail, $b_p(0)=1+O_m(1/p)$ on one residue, and all other values are $1+O_m(1/p^2)$. Both tail products tend to 1 as $y$ increases. Consequently the limiting second moment of $Y_S/B(c)-1$ tends to zero uniformly over the classes. For each fixed $y$ there are only finitely many classes. Average over them, take the limit superior in $X$, then send $y$ to infinity. The fraction of multiples with $Y_S<C_s/2$ vanishes. No uniform estimate for growing coefficients is needed.

The first moment with $y=m$ bounds the cost of the additional hits as before. Almost all multiples therefore realize every exact word. Since the multiples themselves have density $1/W$ and other steps fail the all-prime word, the density follows. These are external deductions from existing theory. No priority claim is made.

## A small exact optimization

For eight positions require odd starts at least 3, positive even step and one occurrence per word. Minimize the largest integer inspected. The unique optimal step is **210**, and the smallest possible ceiling is **10,961**.

The large-start obstruction needs care for this finite problem since a multiple of $p$ can equal $p$. For each $p=3,5,7$ we need two different starts giving an all-prime prefix of length $p$, since the next output must take both values. If $p$ does not divide the step, one of those prefix terms must equal $p$. For $p=3$ only the first term can be 3. After forcing $3\mid D$, the step is at least 6, so again only the first term can equal 5 or 7. Each failure of divisibility thus allows at most one start. This forces $2\cdot3\cdot5\cdot7\mid D$.

| Step | Distinct words by 10,961 |
|---:|---:|
| 210 | 256 |
| 420 | 255 |
| 630 | 253 |
| 840 | 250 |
| 1050 | 236 |
| 1260 | 204 |
| 1470 | 109 |

The next multiple is too large even for one row of eight. At step 210, the last new word is 10001000 at start 9491. An independent scan of all positive even steps without this pruning confirms no solution by 10,959 and only 210 at 10,961. This step is $W$ itself, outside the prime-scale theorem.

## The SK calculation

The host picks a start for each word in the slightly smaller range $105\le n\le9491$, which still covers all words. For each prime $r\le104$ it supplies a cell $(r,n\bmod r,210\bmod r)$ as Church numerals. There are 27 cells. The input selectors choose $i=4a+2b+c$. The closed SK program computes the test

$$r\mid (n\bmod r)+i(210\bmod r)$$

by addition, multiplication and the existing divisibility gate. A hit returns false and discards the remaining list. Reaching the end returns true. Every sum exceeds all trial primes and $104^2\le10961<105^2$, so the test is exact throughout the stated interval. The input representation contains no primality flags for the eight targets. Neither speed nor description length is implied by using a single scalar to select a table.

Run `python3 -B research/prime_steps.py --full` for the two independent searches, 2,048 SK decisions and direct local-factor checks for lengths 2 through 8 at primes through 17. Equality is selection of the same fresh symbol. Resource exhaustion stops the replay as unknown. The web page replays the same SK terms. These checks certify the finite example only.
