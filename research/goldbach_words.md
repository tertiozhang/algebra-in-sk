# Prescribing the least prime in a Goldbach partition

For even $N\ge4$, let $g(N)$ be the smallest prime $p\le N/2$ with $N-p$ prime. Leave $g(N)$ undefined if this set is empty. We never assume Goldbach's conjecture.

Take a nonempty word $P=(p_0,\ldots,p_{m-1})$ of odd primes, allowing repetitions. Can we get $g(A+iD)=p_i$ for **all** $i$, with positive even start and step as large as we please?

* Every word on any two odd primes occurs infinitely often.
* On the alphabet $\{3,5,7\}$, all words of length four occur. At length five, exactly 207 of 243 occur arbitrarily far out. The other 36 have a modular obstruction.
* For example $32,44,56,68,80$ give $3,3,3,7,7$. Change the final label to 5. The first three complements force $D=0\bmod 3$ and $A\ne0\bmod 3$. The last two labels rule out 1 and 2 for $A$. No start above 14 works.

[Run the five positions](https://tertiozhang.github.io/algebra-in-sk/#numbers/goldbach-words) · [SK and host checks](goldbach_words.py) · [First lesson](../book/en/primes.md#goldbach-words)

## A finite decision for words of arbitrary length

For each odd prime $r\le (m+1)/2$, try $d=0,\ldots,r-1$. The test at $r$ passes if some $d$ leaves at least one possible start $a$ outside

$$\{p_i-i d\bmod r:0\le i<m\}.$$

**The word occurs arbitrarily far out if and only if every test passes.** A failing test forbids even one occurrence once $A>\max P+r$. At a small start, divisibility by $r$ may mean equality to $r$. For example $6,12,18,24,30$ give $3,5,5,5,7$, blocked modulo 3 for large starts. Here the first complement is 3 itself.

Necessity follows by taking $a=A\bmod r$ and $d=D\bmod r$. For $r=2$ take both residues zero. For any two odd labels, $d=0$ and a start avoiding both residues work for every odd $r$. For the general cutoff we need a geometric fact.

### Why the first possible obstruction at r has length 2r − 1

When $m<r$ even $d=0$ leaves a start. Otherwise plot $(i,p_i)$ in the affine plane over the field of $r$ elements. Every vertical line meets the plot since the positions are consecutive. Failing the test means that **every** line $y=a+dx$ meets it too. Such a set has at least $2r-1$ distinct points by the affine blocking set bound of [Brouwer and Schrijver](https://ir.cwi.nl/pub/9858/9858D.pdf) and independently Jamison. Duplicates cannot help.

Here is a short proof specific to these positions. Write $m=r+s$ with $0\le s\le r-2$. If the test fails, the polynomial

$$F(a,d)=\prod_{i=0}^{m-1}(a+i d-p_i)$$

vanishes on the whole field grid. Its top homogeneous part is

$$(a^r-a d^{r-1})\prod_{j=0}^{s-1}(a+j d).$$

This follows from $\prod_{i\in\mathbb F_r}(X+i)=X^r-X$. The coefficient of $a^{s+1}d^{r-1}$ is $-1$. Both exponents are below $r$. Reducing by $a^r=a$ and $d^r=d$ leaves that coefficient unchanged since each replacement lowers total degree. A polynomial of degree below $r$ in each variable vanishing on the whole grid must be zero, by applying the one-variable root bound twice. Contradiction.

The bound is sharp. Repeat the prime $r$ in the first $r$ positions. This forces $d=0$ and $a\ne0$. Then list odd primes representing residues $1,\ldots,r-1$ in turn. Each removes one start. These labels exist by [Dirichlet's theorem](https://arxiv.org/abs/0808.1408). If desired, choose each also congruent to $r$ modulo every smaller prime, using the Chinese remainder theorem before applying Dirichlet. Then no smaller prime obstructs. At $r=3$ this gives precisely $3,3,3,7,5$.

## Why a passing word really occurs

The deep input is the finite-complexity theorem on [linear equations in primes](https://arxiv.org/abs/math/0606088). We use the unconditional statement in [Tao and Teräväinen, Theorem 1.6](https://arxiv.org/pdf/2107.02158#page=5). All words and congruence moduli below are fixed as the box grows.

Set $L_i=A+iD-p_i$. The linear parts $(1,i)$ are pairwise independent. The criterion above gives a local solution for every prime. There is still an issue. Even if all $L_i$ are prime, a smaller label $q<p_i$ might also work at position $i$.

**Force the smaller alternatives out first.** For each unwanted pair $(i,q)$ with $q$ an odd prime below $p_i$, take a different auxiliary prime $s>\max(m,\max P)$. Impose $A+iD=q\bmod s$. On this line $L_i=q-p_i\ne0\bmod s$. Each other $L_j$ excludes just one step residue since $0<|j-i|<s$. Choose a remaining step and the corresponding start. Thus $A+iD-q$ will be composite for large starts, without forcing a divisor of any desired complement. The alternative 2 already fails by parity.

Combine all these choices and even parity by the Chinese remainder theorem. Write $A=a_0+Mu,\ D=d_0+Mv$ where $M$ is twice the product of the auxiliary primes. At primes dividing $M$ the desired forms are now nonzero constants modulo that prime. Elsewhere this change of variables is invertible locally. The new linear parts $M(1,i)$ are still pairwise independent.

On $X\le u,v<2X$ every form is positive and comparable to $X$ for large $X$. The local factors are positive, and for sufficiently large primes $s$ equal $1+O_m(s^{-2})$ since the $m$ excluded lines each contain $s$ points and each pair meets in one point. Their product therefore converges to a positive constant. The cited theorem gives a positive main term of order $X^2$ with von Mangoldt weights. Proper prime powers contribute at most $O_{P,M}(X^{3/2}\log^{m+1}X)$ by fixing the form's value and one variable. Hence there are simultaneous prime values, with both start and step arbitrarily large. The imposed divisors ensure minimality.

**Scope.** We can choose both the start and the step. Prescribing the step as well makes the remaining forms parallel. In particular a label 3 at both $A$ and $A+2$ infinitely often is equivalent to the twin prime conjecture, since $A-3$ and $A-1$ must be prime, and 2 is unavailable for large even targets. No claim about every individual even number follows.

## A counting refinement

In the original box $X\le A,D<2X$, take $m\ge2$ and a passing word. With $c_s$ the number of allowed pairs modulo $s$, the number of occurrences is asymptotic to

$$\frac{X^2}{(\log X)^m}\prod_{s\ \mathrm{prime}}\frac{c_s}{s^2}(1-1/s)^{-m}.$$

Here $c_2=1$ because the first two positions force even start and step. For $m=1$ include an extra factor $1/2$ for the otherwise unconstrained even step. The theorem just used gives this count for the desired prime complements alone after removing prime powers and dividing by the uniform weight $(1+o(1))(\log X)^m$.

Why does minimality leave the leading constant intact? Fix one competing odd prime $q<p_i$. At every sufficiently large prime $s$ at least $s-(m-1)$ allowed pairs have $A+iD=q\bmod s$, by the same line argument. For any **fixed finite** collection of such primes, simultaneous prime values of the desired forms are asymptotically equidistributed over allowed residue pairs modulo their product. Indeed, on each allowed class the change of variables above gives identical local factors and the same scaled area, and the Chinese remainder theorem factors the set of classes. If the competing complement is also prime, it must avoid those lines once $X$ is large. Its limiting upper proportion is at most

$$\prod_s\left(1-\frac{s-m+1}{c_s}\right)\le\prod_s(1-1/(2s))$$

over the chosen primes. This tends to zero as we enlarge the collection, since the reciprocal primes have divergent sum. There are only finitely many competitors. This two-stage limit requires no uniform prime theorem for growing moduli.

## What ran in SK

`Local r u v w` tries a Church list of steps `v` and starts `w` against the label word `u`. The starts run from $1+\max P$ through $r+\max P$ so predecessor subtraction never truncates. `Follow` passes the next start to the rest of the word, stopping at the first forbidden complement. `Any` implements existential choice over a list. The two nested choices return Church 1 for a surviving pair or 0 if all fail.

`First b w u n` checks a concrete even target $N=n+b>2b$, with odd primes through $b$ in increasing order in `u`, and odd trial primes through $\lfloor\sqrt N\rfloor$ in `w`. Require $N-b>\lfloor\sqrt N\rfloor$. A zero answer means no label **through b**. This uses the same divisibility gate, now returning the next candidate on failure. The original expression repeatedly decremented $N$. Computing $(N-b)+(b-p)$ moves this work to the small bound. The host supplies the lists, searches for concrete progressions and compares answers. The mathematical proof above is external. Neither the analytic theorem nor its proof was synthesized by SK. We claim no priority for these deductions.

Run `python3 -B research/goldbach_words.py --full`. The check compares all 243 SK decisions at 3 with independently found progressions, replays `First` at all 763 even targets from 16 through 1540, and checks the sharp obstruction examples at 3, 5 and 7 in SK. It also tries all $5^8$ residue words below the cutoff at 5 in Python. Equality is equality of decoded Church numerals on fresh arguments. Budget exhaustion is unknown and stops validation. The example table scans increasing final terms starting with starts at least 16. The last new word, $3,7,7,7,7$, first finishes at 1540 with start 722 and step 204. The table demonstrates these finite cases only.
