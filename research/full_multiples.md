# When an internal least common multiple is missing

[Introductory lesson](../book/en/natural-numbers.md#can-we-keep-just-the-smallest-multiple) · [Interactive calculation](https://tertiozhang.github.io/algebra-in-sk/#numbers/full-multiples) · [Executable checks](full_multiples.py)

Fix an integer $k\ge 2$. In a **$k$-full** positive integer each prime that appears has exponent at least $k$. Include 1. These numbers form a multiplicative monoid $M_k$. Use the terminology of [Ivić and Shiu, introduction](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-26/issue-4/The-distribution-of-powerful-integers/10.1215/ijm/1256046597.pdf#page=1). Change the divisibility relation by requiring the quotient to belong to the same monoid.

$$
x\mid_k y \quad\Longleftrightarrow\quad y=xq\text{ for some }q\in M_k.
$$

The ordinary lcm of any two elements is still $k$-full. It can fail to be a common multiple for $\mid_k$. For instance, $4,8\in M_2$, yet $8/4=2\notin M_2$.

For a finite nonempty input family $F$ in $M_k$, let $U(F)$ denote its set of common multiples for $\mid_k$. This is nonempty since it contains the product of the inputs. Three questions now have different meanings.

* The **numerically smallest** element $T(F)=\min U(F)$ always exists.
* A **minimal** element has no distinct divisor in $U(F)$ under $\mid_k$.
* A **least** element must divide every member of $U(F)$ under $\mid_k$.

## One prime at a time

For each prime $p$, let $E$ be the list of its exponents in the inputs, including zeros. Write $H=\{0\}\cup\{k,k+1,\ldots\}$. The possible exponents of $p$ in a common multiple form the intersection of $e+H$ over $e\in E$. These are principal ideals of the additive numerical semigroup $H$. For the terminology and the general minimal-generator bound, see [Casabella, D’Anna and García-Sánchez, §2](https://link.springer.com/article/10.1007/s00009-023-02550-8). We use literal intersections and keep absolute exponents, including their offsets.

Let $h=\max E$. No exponent below $h$ can work. For a larger exponent the input with exponent $h$ already forces at least $h+k$, and every exponent from there onward works. The only remaining test is whether $h$ itself works.

| Condition | Allowed exponents | Pair | Minimal exponents |
| --- | --- | --- | --- |
| No $e$ has $0<h-e<k$ | $h$ and all $n\ge h+k$ | $(h,h+k)$ | $h$ |
| Some $e$ has $0<h-e<k$ | All $n\ge h+k$ | $(h+k,h+k)$ | $h+k,\ldots,h+2k-1$ |

In the second row, the first $k$ consecutive exponents are mutually incomparable because their positive differences are less than $k$. The first power divides every later power beyond this block.

A pair $(a,b)$ always means $\{a\}\cup\{n:n\ge b\}$. Call the second row a *ray*. A ray $(t,t)$ can occur only for $t\ge 2k+1$, since its two conflicting exponents must both be positive and distinct. In fact every such ray occurs, as shown below. A prime absent from all inputs has pair $(0,k)$.

**Global count.** If $r$ primes give rays, there are exactly $k^r$ minimal common multiples. Pick one minimal exponent independently at each prime. If any exponent is nonminimal, replacing it by a strictly smaller allowed divisor gives a proper divisor of that candidate which still belongs to $U(F)$. Conversely, a strictly smaller common divisor must reduce at least one coordinate. Primes absent from all inputs have unique minimal exponent zero. Hence the independent choices give precisely the full minimal set, and every common multiple is above one of its members. A least element exists exactly when $r=0$.

## An associative operation that keeps the choices

For pairs $(a,b),(c,d)$, set $m=\max(a,c)$ and $n=\max(b,d)$. The intersection is

$$
\begin{cases}
(m,n) & \text{if both rows admit }m,\\
(n,n) & \text{otherwise}.
\end{cases}
$$

Anything larger than $m$ has passed the two exceptional points and must lie in both tails. In the accepting case the pair is already canonical. If the row starting at $m$ has a gap, then $n=m+k$. Otherwise any lower row admitting $m$ has already reached its tail, so $n=m$ unless a tied row has a gap. In the rejecting case $n>m$. Equivalently, the classification above applied to the combined inputs gives exactly the same pair.

Thus $U(F\cup G)=U(F)\cap U(G)$ is computed coordinatewise by a closed, commutative, associative and idempotent operation. The two forms are uniquely readable from the smallest exponent and whether its successor is allowed. Equality of states means equality of the admitted exponents, or equivalently equality of canonical pairs at all primes. Written in SK, the results need only give the same two Church readings. Syntactic equality of programs is not required.

## Two inputs suffice and one can fail

A single requirement with exponent $a$ realizes $(a,a+k)$. Use that exponent twice. To realize a ray $(t,t)$, choose exponents $t-k$ and $t-k-1$. Both are at least $k$. Their difference is 1, so their intersection starts at $t$ with no gap. Assemble the first choices into one integer and the second choices into another, using exponent zero outside the finite support. This constructs $x,y\in M_k$ with

$$
U(F)=U(\{x,y\}).
$$

One input suffices precisely when a least element exists. With even one ray, every one-input representation fails. This counts the number of new integers, with no fixed bound on their bit lengths. The two integers can be synthesized from the summary and need not occur in the original family. For example no two of $4,9,25$ preserve all three requirements for $k=2$, but the single input 900 does.

The size gap can be large even with small exponents. Take $N$ to be a product of 64 distinct primes. At $k=2$, the inputs $N^2,N^3,N^4$ have the same common multiples as $N^4,N^3$. Each prime allows every exponent from 6 onward and supplies two minimal choices. The program counts $2^{64}$ minimal answers without writing them out. The stored exponents and the prime labels still occupy space.

## What information must a computation retain?

Suppose a procedure processes inputs incrementally and is asked only for the **numerically smallest** common multiple, after any further inputs. Two histories have identical future answers exactly when their $U$ sets agree.

* Equal sets stay equal under intersection with every new requirement.
* If they differ, pick $z$ in their symmetric difference and append $z$ to both histories. Every multiple of $z$ is at least $z$ in ordinary size. The new numeric answer is $z$ exactly on the side that already admitted it.

This gives a lower bound even if the procedure never prints all minimal answers. Fix the current numeric answer $T$. Its exponents give all first entries. At each prime with exponent $t\ge 2k+1$ either $(t,t+k)$ or $(t,t)$ is possible. All other entries are forced. If there are $s$ such primes, **exactly $2^s$ distinguishable states** have this same $T$. Every combination is attainable by the two-input construction. To probe a single prime $p$, append $p^{t+1}$. The ray accepts exponent $t+1$, whereas the gapped row forces $t+1+k$. Other primes are unchanged.

Consequently $s$ extra bits are necessary and sufficient for a fixed-width record given factored $T$ and $k$. Here $s$ counts eligible primes and $r$ counts actual rays. This is a statement about distinguishable information. It does not include the cost of factoring, reading $T$, or encoding these bits in SK.

## What regrouping alone misses

Define $x\diamond y=T(\{x,y\})$. For $k=2$,

$$
(4\diamond8)\diamond16=32\diamond16=128,\qquad
4\diamond(8\diamond16)=4\diamond64=64.
$$

Both answers are minimal. A separate failure occurs if we replace 16 by 64. Then 64 is itself a common multiple of 4 and 8 and is the least answer for all three inputs. Starting with 32 yields 256, which is not even minimal.

For any squarefree $N>1$ with $r$ prime factors, take $N^k,N^{k+1},N^{k+2}$. All primes give rays starting at $2k+2$. Each supplies the exponents $2k+2$ through $3k+1$. Scalar regrouping gives only the two endpoints simultaneously at every prime.

| First exponents paired | First numeric answer, as exponent | Final exponent |
| --- | --- | --- |
| $k,k+1$ | $2k+1$ | $3k+1$ |
| $k+1,k+2$ | $2k+2$ | $2k+2$ |
| $k,k+2$ | $k+2$ if $k=2$, otherwise $2k+2$ | $2k+2$ |

Each line follows by testing the difference against $k$. Commutativity exhausts all permutations and parentheses with these three inputs used once. As soon as $k^r>2$, even collecting all such scalar evaluations misses some minimal answers.

## What runs in SK

The [lesson](../book/en/natural-numbers.md#can-we-keep-just-the-smallest-multiple) gives the bracket abstractions for `Start`, `Has`, `Meet` and `Pick`. `Meet` can consume its own output directly, including both orders of a three-input calculation. `Pick` takes an index from 0 to $k-1$ for a ray and 0 for a single minimal choice. The host supplies the prime coordinates, factors ordinary inputs, assembles independent choices, and checks the mathematics. The browser reads the two exponents of the result and repacks them once for `Has` and `Pick`. The Python tests also run `Pick` on a composed SK term without that step.

The representation and proofs were designed by hand. The bounded search tests scalar bracketings, checks finite families against the quotient rule and compares with an independent sieve. It does not synthesize the operators. No claim of historical priority is made.

```sh
python3 -B research/full_multiples.py
node research/check_symbols.js
```

* All 43,643 nonempty subsets of exponent pools $\{0\}\cup[k,3k+1]$ for $2\le k\le6$, with ordinary integer intervals, and 49,600 triples of reachable pairs for associativity.
* 920 ordered pairs of legal inputs up to 256 across $2\le k\le5$. Compare common multiples up to 100,000 with those generated by the proposed minimal elements.
* All three scalar pairings on the first strictly increasing counterexample in $\{0,k,k+1,k+2\}$ for $2\le k\le20$. Test all masks on six fixed primes for $2\le k\le5$ and count the 64-prime example without expansion.
* 850 observations with two SK reducers, each limited to 500,000 contractions. The largest used 23,026. A timeout raises an unknown result and cannot refute a candidate. The JavaScript checks independently exercise both bracketings on all 12 selectable exponent triples.
