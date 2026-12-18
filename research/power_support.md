# Which exponents survive when we forget multiplicities?

[Try the lists](https://tertiozhang.github.io/algebra-in-sk/#numbers/power-support) · [Program](power_support.py) · [First lesson](../book/en/primes.md#power-support) · [Earlier multiplier search](prime_reverse.md)

Fix $b\ge2$. Write $L_b(n)$ for the set of distinct prime factors of $b^n-1$ for a positive integer n. In particular $L_2(1)$ is empty. All sets below refer to the same base.

## One list against another

$$
L_b(n)\subseteq L_b(m)
\quad\Longleftrightarrow\quad
n\mid m \quad\text{or}\quad
(n=2\ \text{and}\ b+1\text{ is a power of two}).
$$

In particular, for base two the order by divisibility can be represented exactly by inclusion of finite sets of odd primes. For every base, intersection corresponds to gcd. When $b+1$ is a power of two, indices 1 and 2 have the same list. This is the only possible equality between different indices.

Here is an elementary proof. Let $g=\gcd(n,m)$. Subtracting $b^{n-m}(b^m-1)$ from $b^n-1$ for $n>m$ gives $b^{n-m}-1$. The Euclidean algorithm gives
$\gcd(b^n-1,b^m-1)=b^g-1$, proving the intersection statement. Inclusion now says that $z^t-1$ has no primes outside $z-1$, where $z=b^g$ and $t=n/g$.

If an odd prime q divides t, the sum $A=1+z+\cdots+z^{q-1}$ divides $z^t-1$. Every prime dividing A must divide $z-1$, so reduction modulo that prime shows it must be q. Hence $q\mid z-1$. Expand at $z=1+w$ with $q\mid w$. Then $A\equiv q\bmod q^2$ since q is odd. This would give $A=q$, impossible since $z\ge2$.

If $4\mid t$, every prime of $z^2+1$ divides $z-1$, so only 2 is possible. For even z this number is odd and greater than one. For odd z it is 2 modulo 8 and greater than two. Thus t is 1 or 2. In the second case $z+1$ must be a power of two. If $g>1$ is even the same square argument rules this out. If $g>1$ is odd, $(b^g+1)/(b+1)$ is odd and greater than one, again impossible. Therefore $g=1$ and $n=2$. Conversely if $b+1$ is a power of two, b is odd and $b^2-1$ has the same prime factors as $b-1$, which divides every $b^m-1$.

## A whole family of products

For a finite list A of positive indices, take the union of the $L_b(a)$, or equivalently the support of the product of the $b^a-1$. The empty product is 1. A canonical index set is obtained as follows.

1. At base two, drop index 1 and replace each 6 by 2 and 3. Indeed $2^6-1=63=3^2\cdot7$.
2. When $b+1$ is a power of two, replace each 2 by 1.
3. Remove duplicates and every index dividing a different retained index. Keep the remaining indices in increasing order.

For example in base two, $(6,4)$ becomes $(3,4)$, as does $(2,3,4)$. The factor 3 in $2^2-1$ is already supplied by $2^4-1$.

**Why this is complete.** We use the classical [Zsigmondy theorem (1892)](https://doi.org/10.1007/BF01692444), also stated as [Theorem 13 here](https://webhomes.maths.ed.ac.uk/~chris/papers/n_squared6.pdf#page=6). For $n>1$, the number $b^n-1$ has a prime absent from all earlier terms except in exactly the two situations handled in steps 1 and 2. For a retained index 1, any prime of $b-1$ works. If a prime first appears at n, the gcd identity shows it appears at m exactly when n divides m.

It follows that union A is included in union B exactly when **each expanded index of A divides some original index of B**. The forward direction uses the prime first appearing there. The reverse uses ordinary divisibility. On two reduced sets, mutual coverage implies equality because a chain $a\mid b\mid a'$ with a and a′ in the same reduced set forces $a=b=a'$. Thus the canonical set is unique.

**Shortest list, counted in original factors.** Usually the canonical set is shortest. The only reduction in count is at base two when it contains both 2 and 3. Replace these two indices by 6. To prove optimality, each maximal index in the canonical set must occur in the expansion of any equivalent list. Each original index contributes at most one such index, except 6 at base two. Repeating 6 cannot save any further slots. Shortest lists need not be unique. This cost ignores the magnitudes of the indices and the sizes of their SK encodings.

## Why forty of the forty-six rows follow one pattern

In the [reverse search](prime_reverse.md), compare the primes of $x(x+1)$ with those of $kx(kx+s)$, where $s=\pm1$. Put $h=k-s$. Impose a **shared-base condition**

$$
k=b^a,\qquad x+1=h b^c,\qquad b\ge2,\quad a,c\ge1,\quad x\ge2.
$$

Equivalently, k and $(x+1)/h$ are integers greater than one that are powers of the same integer. Their prime exponent vectors must be proportional. Dividing each vector by the gcd of its entries proves the converse.

**Classification.** The first set is always included in the second. Equality holds exactly when $a=c$ and $k+s$ is a power of two, including $2^0$. No cap on the parameters or primality of x is needed.

Indeed $kx+s=h(b^{a+c}-1)$. The factors of $x+1$ already occur in h and k. Since $kx+s$ is coprime to kx, equality requires every prime of $b^{a+c}-1$ to divide h. But h divides $b^{2a}-1$. By the single-list criterion, $a+c\mid2a$ or $a+c=2$. As $a<a+c$, both possibilities force $a=c$. Now $kx+s=(k-s)^2(k+s)$. All prime factors of $k+s$ must occur in $k-s$ and their gcd divides 2. Conversely any factor 2 required by $k+s$ is already present in $k-s$. This proves both directions.

Thus the multiplier must be one away from a power of two, and $x=k(k-s)-1$. This explains the forty regular rows in the saved search, including $k=2,s=-1,x=5$. It leaves the other six rows outside the hypothesis. For example $k=125,s=-1,x=4409$ gives $(x+1)/h=35$, which is not a power of the same integer as 125. The theorem does not classify those rows or predict which candidates are prime.

## What runs in SK

`Included b n m` uses the [remainder](number_remainder.py) and the [odd-part splitter](perfect_divisors.py). It tests $n\mid m$ and the stated exception. It never constructs the large powers. In the browser the prime lists are independently computed for display. `Cover b A B` uses [Scott lists](partitions.py), expanding only the left list. Each required index must divide at least one index on the right. Both terms receive Church numerals and return K or K I. Reordering or repeating indices does not change the interpreted set. The two reducers compare actual normal forms. Python handles factoring the test cases, selecting the canonical representatives and examining the old rows.

Run `python3 -B research/power_support.py --full`. The single-list theorem was checked by factoring at bases 2–24 and indices 1–12, giving 3,312 comparisons with 18 extra inclusions. The partner test covers 287 admissible parameter tuples at bases 2–10 and exponents 1–4 with both signs, including seven matches. These counts need not count distinct x. At each base 2–10, all subsets of indices 1–10 were grouped by their actual supports, checking equality of the canonical sets and the first attainable length. There were 9,216 subsets and 866 classes summed over bases. The index cap includes the only two-for-one replacement.

The closed programs have 961 and 1,928 leaves. At bases 2–8 and exponents 1–8, the first performed 448 comparisons. The second performed 256 comparisons of lists including empty and repeated inputs. The default run uses smaller SK samples. The proofs above are external mathematics. The programs apply their consequences. This is a reconstruction and application of existing number theory without a claim of historical priority.
