# Reading one cyclotomic coefficient

The monic polynomial $\Phi_n(t)$ has as its roots exactly the complex numbers of multiplicative order $n$, each taken once. Grouping the roots of $t^n-1$ by order gives $t^n-1=\prod_{d\mid n}\Phi_d(t)$. Dividing by the earlier monic factors defines the same polynomials recursively over the integers. We use formal power series around zero and number coefficients starting at degree zero.

## A factor and its inverse as actions

Put $H_1=1-t$ and $H_n=\Phi_n$ for $n>1$. All these series have constant term one. A descriptor takes a scale $d$ and two actions, multiplication and division by $1-t^d$. Interchanging the actions inverts the whole product of factors. Acting on the constant series one produces $H_n(t^d)$.

For a new prime $p$ use $H_{pn}(t)=H_n(t^p)/H_n(t)$; for a prime already dividing $n$ use $H_{pn}(t)=H_n(t^p)$. Indeed, if a root has order $m$, its $p$th power has order $m/\gcd(m,p)$. The possible orders above a root of order $n$ are $pn$, and also $n$ exactly when $p$ does not divide $n$. The sign choice at $n=1$ cancels in the ratio. Applying the new-prime identity at scale $d$ gives the SK construction `Fresh p g d a b = B (g (B p d) a b) (g d b a)`. Here the inner `B p d` multiplies Church numerals and the outer `B` composes actions. The repeated-prime construction `Lift p g d = g (B p d)` only changes scale. Starting from a supplied prime factorization, this builds a closed term for the entire coefficient stream before a degree is chosen. For index one the final sign is reversed.

Two streams $P,N$ of natural counts represent the signed series $P-N$. Multiplication by $1-t^d$ sends this pair to $(P+t^dN,N+t^dP)$. Division by $1-t^d$ applies the existing unbounded-step operator separately to each stream. Its output $V$ obeys $V=U+t^dV$, which determines each coefficient from earlier ones because $d>0$. Two representations agree at degree $j$ if the differences read there agree. Reading a natural applies its Church numeral to two fresh symbols. Equal signed series agree at every degree. The implementation supplies the factorization from Python and uses bracket abstraction for the operators. It does not claim to synthesize the prime rules from examples.

An alternative compiler specializes to a desired degree $j$. Expanding the descriptor gives $H_n=\prod_{d\mid n}(1-t^d)^{\mu(n/d)}$, where $\mu$ is zero for a repeated prime factor and otherwise is $(-1)^r$ for $r$ distinct factors. Start at $d=n/\operatorname{rad}(n)$ and include each distinct prime at most once. Each inclusion flips the sign. Once $d>j$, every extension also exceeds $j$, and all such factors and their inverses are one through degree $j$. This pruning preserves the requested coefficient. The full descriptor can be queried again at a higher degree; a specialized prefix has a stated cutoff.

## Why 105 is first

Repeated primes only insert zeros between coefficients. For odd $m>1$, $\Phi_{2m}(t)=\Phi_m(-t)$, because negating a primitive $m$th root gives one of order $2m$ and the degree is even. Thus reducing to the squarefree odd part preserves coefficient magnitudes. Pure powers of two give $1+t^{2^{a-1}}$ for $a\ge1$; index one gives $t-1$. A prime index gives a row of ones. For distinct odd primes $p,q$ we have
$$
\Phi_{pq}(t)=\frac{(1-t)(1-t^{pq})}{(1-t^p)(1-t^q)}.
$$
Its degree is $(p-1)(q-1)<pq$. At degrees below $pq$, the reciprocal denominator counts nonnegative solutions of $ap+bq=j$. There is at most one: two different representations differ by a nonzero multiple of $(q,-p)$, so one of them already has value at least $pq$. The coefficient of $\Phi_{pq}$ is the difference of the counts at $j$ and $j-1$, taking the count at $-1$ as zero. Its magnitude is at most one. Below $3\cdot5\cdot7=105$, an index cannot have three distinct odd prime factors.

At $n=105$, through degree seven the only effective factors give
$$
\Phi_{105}(t)\equiv\frac{(1-t^3)(1-t^5)(1-t^7)}{1-t}\pmod {t^8}.
$$
The reciprocal supplies one copy at every degree. The three single shifts each subtract one at degree seven. The earliest double shift is at degree $3+5=8$. The seventh coefficient is therefore $1-3=-2$, and every earlier coefficient lies between $-1$ and $1$. At degree eight the double shift contributes one, giving $-1$. In particular replacing this signed count by a yes/no test for reachability loses information. [Migotti's example and the two-prime proof](https://jordanbell.info/LaTeX/mathematics/cyclotomic/#S7)

## Why every integer occurs

Choose an odd number $r\ge3$ of odd primes $p_1<\cdots<p_r$ with $p_r<p_1+p_2$. For $n=\prod_i p_i$, factors involving at least two primes have degrees at least $p_1p_2>p_r$. Through degree $p_r$ the descriptor is therefore $\prod_i(1-t^{p_i})/(1-t)$. No two of the numerator shifts can contribute together at such a degree. The coefficient at any $0\le j\le p_r$ is exactly $1-\#\{i:p_i\le j\}$. In particular the entries at $p_1,\ldots,p_r$ are $0,-1,\ldots,1-r$. For $2n$, all those degrees are odd, so the entries there become $0,1,\ldots,r-1$.

There are arbitrarily large such clusters. If the intervals $[2^h,2^{h+1})$ each contained at most $C$ primes then $\sum_p 1/p$ would converge by comparison with $\sum_h C/2^h$. Euler's divergence follows here directly: the finite product $\prod_{p\le x}(1-1/p)^{-1}$ contains every term $1/m$ with $m\le x$ in its expansion. These partial harmonic sums diverge, whereas the logarithm of the product is bounded above by $2\sum_{p\le x}1/p$. An interval containing at least $r$ odd primes gives $p_r<2p_1<p_1+p_2$. Taking $r$ as large as needed realizes any prescribed integer. The prime-cluster construction for unbounded magnitude is due to Schur, as reported by Emma Lehmer. Suzuki established that every integer occurs. Ji, Li and Moree prove the stronger result with the index required to be a multiple of any fixed positive integer. [Ji, Li and Moree](https://arxiv.org/abs/0711.4898) [Lehmer (1936)](https://doi.org/10.1090/S0002-9904-1936-06309-3) · [Schur's argument](https://jordanbell.info/LaTeX/mathematics/cyclotomic/#S7)

## Reproduce the readings

Run `python3 -B research/cyclotomic_streams.py`. For $1\le n\le420$, independent monic long division checks every coefficient and two trailing zeros against the truncated product, 54,916 comparisons in total. For $n=11\cdot13\cdot17\cdot19\cdot23=1{,}062{,}347$ and its double, the explicit cluster formula checks each degree up to 23. The two SK implementations are compared on ten index/degree choices, including both signs at degree 23. Additional full-polynomial readings test reordered primes and repeated primes. Three additional queries cancel opposite contributions within SK, including $(1,3)$ becoming $(0,2)$ at index 105. Two independent reducers agree on 116 natural readings, with a peak of 231,665 elementary reductions and a budget of 500,000 per reading. The bound for indices with at most two distinct odd primes and the occurrence of all integers follow from the proofs above.

[Executable constructors](cyclotomic_streams.py) · [Beginner's lesson](../book/en/natural-numbers.md#where-does-the-first-large-coefficient-come-from) · [Select a coefficient](https://tertiozhang.github.io/algebra-in-sk/#numbers/cyclotomic)
