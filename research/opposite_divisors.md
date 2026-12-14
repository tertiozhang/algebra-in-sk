# Two reciprocals from opposite divisor residues

[Try a fraction](https://tertiozhang.github.io/algebra-in-sk/#numbers/opposite-divisors) · [SK definitions](../book/en/natural-numbers.md#if-3-and-5-work-does-15-work-too) · [Experiment](opposite_divisors.py) · [Notebook](../研究日志.md#opposite-divisors)

We ask when $a/n=1/x+1/y$ has positive integer solutions. Take $a,n$ positive and coprime. Equal denominators are allowed. For numerators 1 and 2 equal halves always work. Below, $a\ge3$.

For the same denominator 16, the numerators 3 and 5 work separately. Their product 15 fails. The problem is that the two tests can require **different pairs of divisors**. We characterize when testing the prime powers of the numerator separately always suffices. We also bound how much of a factored denominator an existence test needs. A single closed SK expression accepts either the full input or a shorter list and can return a decision or two denominators.

## Reconstructing a pair

[Huang and Vaughan, Lemma 2.2](https://arxiv.org/pdf/1111.2574#page=3) give the criterion using coprime divisors of $n$. For computation we can drop coprimality between the chosen divisors. Write

$$
D_a(n)=\{d\bmod a: d\mid n\}.
$$

A solution exists exactly when $D_a(n)$ contains a residue and its negative.

* Necessity. Put $x=hd$, $y=he$ with $\gcd(d,e)=1$. Then $ahde=n(d+e)$. Since $\gcd(de,d+e)=1$, we have $de\mid n$. Since $\gcd(a,n)=1$, we have $a\mid d+e$.
* Sufficiency. For **any** two divisors $d,e$ with $a\mid d+e$, put $q=(d+e)/a$, $x=q(n/e)$ and $y=q(n/d)$. Adding the reciprocals gives $(e+d)/(qn)=a/n$. This argument does not require $de\mid n$.

For example, $a=5,n=16,d=2,e=8$ gives $q=2$ and $(x,y)=(4,16)$ despite the common factor 2. The simpler pair $1,4$ gives the same output. This freedom permits us to discard duplicate residues when looking for **one** answer. Counting solutions would require extra information.

## A bounded list and a bound on the number of factors

Let $G$ be the group of invertible residues modulo $a$ and $m=|G|/2=\varphi(a)/2$. Negation pairs its members without fixed points, since a unit satisfying $r=-r$ would force $a\mid2$.

Start with the divisor 1. On receiving a prime factor $p$, including each copy of a repeated prime, update the set by

$$
D\longmapsto D\cup pD.
$$

Every new divisor either uses the extra copy or does not. Retain one actual divisor for each residue. The original divisor and its replacement have identical successors under multiplication by future factors. Two stopping rules follow.

1. If the set does not grow, this copy may be dropped and further copies of the same prime can be skipped. The updates commute, so an unchanged step stays redundant after other factors arrive.
2. Once $m+1$ distinct residues have appeared, an opposite pair is certain. Stop even in the middle of a step. Keep the divisors found so far and supply their complementary factors using the **original** $n$.

The input to the compact SK search has at most $m+1$ rows. A failed test has examined all distinct divisor residues. An early stop still leaves enough rows for the SK term to find a pair itself.

There is a related bound on the denominator. Retain only factors that grow the set and stop after at most $m$ growth steps, counting the step that crosses the threshold. Their product $b\mid n$ has at most $m$ prime factors with multiplicity. For every $t$ coprime to $a$, **$a/(bt)$ and $a/(nt)$ have the same solvability**. If the threshold was crossed, both already have opposite divisors. Otherwise the sets agree and multiplication by $t$ applies identical updates. This argument bounds information for the decision. A solution for $a/b$ still has to be scaled by $n/b$ to solve the original problem.

### When all m factors are necessary

Call $n$ minimal if $a/n$ splits but $a/d$ fails for every proper divisor $d$ of $n$. For $m\ge3$, a minimal denominator with exactly $m$ prime factors exists **if and only if $G$ is cyclic**.

Take the prime factors in any order. Every step must strictly increase the residue set since otherwise that factor could be deleted. Every proper prefix has at most $m$ residues. Starting at size 1, the first $m-1$ steps must therefore add exactly one residue each. In particular any two factors with residues $r,s$ give exactly three distinct values among $1,r,s,rs$. Neither is 1, so $s=r$ or $s=r^{-1}$. All factors are copies of one residue $g$ up to inversion.

A ratio of two divisors now gives $g^j$ with $|j|\le m$. Some such ratio is $-1$. If $|j|<m$, choose any $|j|$ factors, putting each on the side that contributes the required sign to the exponent. Their product is a proper divisor already giving a split. Hence the smallest positive exponent producing $-1$ is $m$, and $g$ has order $2m$. This generates $G$.

Conversely, in a cyclic group of order $2m$ a generator reaches the unique element of order two, $-1$, first at exponent $m$. Take a prime $p$ in the generator class by [Dirichlet's theorem on arithmetic progressions](https://arxiv.org/abs/0808.1408). Then $p^m$ is minimal. For example, $a=11$ and $p=2$ require all five copies. At $32$ the pair of divisors $1,32$ gives $11/32=1/3+1/96$.

For $m=1$ the group is cyclic. For $m=2$ the noncyclic group of order four also attains the bound. Take primes in the two classes other than $1,-1$. Their product represents $-1$ and neither factor suffices. Examples are $3\cdot5$ modulo 8 and $5\cdot7$ modulo 12.

## When local tests suffice

Factor $a$ into its full, pairwise coprime prime powers. Ignore a factor equal to 2, since every unit modulo 2 equals its negative. Call the remaining powers the blocks. Each local test asks whether $q/n$ splits for one block $q$. A global solution always passes these tests.

**Criterion.** For every $n$ coprime to $a$, the conjunction of the local tests guarantees a solution for $a/n$ exactly when there is at most one block or $a=12$.

One block suffices because the ignored parity condition holds for every pair of divisors of an odd $n$. With several blocks, suppose all have only two units. The totient of a prime power $p^e$ is $p^{e-1}(p-1)$, so the only possibilities are 3 and 4. Together they give 12. In each block a split requires some prime factor of $n$ to be $-1$ there, because the only units are $1,-1$. A factor negative in both blocks works by itself. Otherwise multiply a factor of signs $(-,+)$ and one of signs $(+,-)$. Their product is $-1$ in both blocks. In particular $12/35=1/5+1/7$.

In every other case choose a block $C$ having a unit $u$ different from $1,-1$. Let $B$ be the product of all the other blocks, so $B>2$. Use the Chinese remainder theorem and [Dirichlet's theorem](https://arxiv.org/abs/0808.1408) to choose distinct primes $r,s$ in the following classes, taking odd classes also modulo 2 if needed.

| Prime | Modulo $B$ | Modulo $C$ |
|---|---:|---:|
| $r$ | $-1$ | $u$ |
| $s$ | $1$ | $-1$ |

Put $n=rs$. Each block has a successful pair using 1 and one prime. But any ratio of divisors is $r^i s^j$ with $i,j$ in $\{-1,0,1\}$. To be $-1$ modulo $B$ it needs $i=\pm1$. Modulo $C$ its value is then $\pm u^{\pm1}$, never $-1$. This supplies arbitrarily large counterexamples.

The first failing numerator is 15. For $n=16$, $3/16=1/8+1/16$ and $5/16=1/4+1/16$. Powers of 2 have residues $1,2,4,8$ cyclically modulo 15, with no negative pair. Consequently $15/2^j$ fails for **all** $j\ge0$. Local success begins at $j=2$ for both tests together. A prime denominator cannot give such a counterexample. Its only two divisors would have to work together for every block.

## What runs in SK

The [textbook](../book/en/natural-numbers.md#if-3-and-5-work-does-15-work-too) expands the terms including division. A denominator is a function that offers rows $(d,n/d)$ to a reader, with an argument for the remaining computation. The host supplies the prime factorization. The full encoding uses **Atom** for a prime and **Join** for multiplication. Join takes the Cartesian product of two streams and multiplies corresponding columns. This gives all divisors by induction, possibly with duplicates. The compact encoding uses the host residue update above and **Offer** to supply selected rows. The host makes no choice of the winning pair in either input.

```text
Offer := [d f n h z] h d f (n h z)
Test  := [a b d f e g z] DivMod (Plus d e) a ([q r] r (K z) (b (B q g) (B q f)))
Run   := [a n b z] n ([d f] n (Test a b d f)) z
```

Run tries the same stream in both positions. A positive remainder selects the remaining search z. A zero remainder gives the successful reader b two Church numerals. One reader discards both and returns true. The other builds a two-entry list. The supplied defaults are false and the empty list. Compare booleans on fresh alternatives and numbers by iteration on fresh symbols. Any valid ordered pair is acceptable. The choice can differ between encodings. In the browser the highlighted rows are reconstructed separately for explanation.

Run has 351 S and K leaves before supplying inputs or readers. The terms were constructed by hand with bracket abstraction. The proofs above are outside SK. The group criterion in the cited literature is established mathematics. The bounds and local test classification are derived here without a claim of research priority.

## Reproduction and limits

```sh
python3 -B research/opposite_divisors.py
node research/check_symbols.js
```

* The independent arithmetic check orders $x\le y$, scans $n/a<x\le 2n/a$ and tests $y=nx/(ax-n)$ for integrality. It agrees on all 71,555 coprime inputs with $3\le a\le120$ and $1\le n\le1000$, including 12,338 successful inputs. Among these numerators 58 have a counterexample with $n>a$ within the sample, exactly those predicted.
* Both Python and the browser evaluator read decisions and pairs for all 135 full inputs with $3\le a\le16$ and $1\le n\le16$, and all 1,087 compact inputs with $3\le a\le30$ and $1\le n\le64$, always coprime. The maximum Python counts per observation were 233,474 and 133,010 contractions respectively. Both ranges completed under 500,000 steps.
* Outside those ranges the full divisor stream for $15/32$ exhausted 500,000 steps. That run is unknown. With the compact encoding, $15/32$ and $15/2^{10000}$ both offer divisors $1,2,4,8$. Their complementary factors differ, but every pair fails before those factors are used. The empty-list observation takes 11,292 contractions for each. For $5/2^{10000}$ the decision alone returns true in 1,289 contractions. We did not expand the two huge output numerals. Neither the fixed number of rows nor these counts bound the total cost of factoring, encoding, arithmetic or printing.
