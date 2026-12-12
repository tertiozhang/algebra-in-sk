# Smooth neighbors and the product rule that constructs them

[Try the operator](https://tertiozhang.github.io/algebra-in-sk/#numbers/smooth-pairs) · [Lesson](../book/en/natural-numbers.md#which-neighbors-can-we-build-from-three-primes) · [Program](smooth_pairs.py)

Let $P$ be a finite set of primes. A positive integer is allowed if all its prime factors belong to $P$. This includes 1. An edge $E_a$ means that $a$ and $a+1$ are both allowed. Equality of edges means equality of their two ordered endpoints.

For $P=\{2,3,5\}$ there are exactly ten edges. This is a reproduction of a known answer. [D. H. Lehmer, *On a problem of Størmer*, Table IA, p. 69](https://scispace.com/pdf/on-a-problem-of-stormer-2mpsudvm07.pdf#page=13) lists the **upper** endpoints in the first three columns. We give an elementary search for any set of at most three primes, synthesize the only new universal product rule in the language below, and compile the results for subsets of $\{2,3,5\}$ into an SK program. We make no priority claim.

## The only new universal product rule

**Language.** Take consecutive integers $X,X+1,\ldots,X+w-1$. Form two products $A,B$ from these entries. Positions are fixed and may repeat, and the empty product is 1. We require $B(X)-A(X)=1$ for every positive integer $X$. We identify formulas up to permutation and regrouping of factors. There are no tests on the starting value, divisions, or extra constants.

**Classification.** Besides copying any two adjacent positions, the complete list consists of translations of

$$
(t-1)(t+1),\quad t^2.
$$

This bounds the formula search even when neither the length of the row nor the number of factors is bounded in advance.

1. The requirement is a polynomial identity over the integers because it holds for infinitely many inputs. Both products must be nonconstant, monic, and of the same degree $d$.
2. If offset $i$ is used on one side, set $X=-i$. The opposite product is $1$ or $-1$. Every opposite offset $j$ therefore has $|j-i|=1$. If one side uses two different offsets they must be distance two apart with the other side at their common midpoint. Thus the total number $r$ of distinct roots is 2 or 3, all in consecutive positions.
3. $A'=B'$ has degree $d-1$. A root of multiplicity $e$ in either product has multiplicity at least $e-1$ in the common derivative. The two root sets are disjoint, so $d-1\ge 2d-r$, or $d\le r-1\le2$. This is the constant-difference case of the polynomial abc bound. See [Stothers, *Polynomial identities and Hauptmoduln*](https://doi.org/10.1093/qmath/32.3.349). The [lesson](../book/en/natural-numbers.md#could-a-different-join-work) gives a version without derivatives.
4. Degree one gives only adjacent positions. In degree two we need three roots. The outside product has both ends once, the other product repeats the center, and the sign fixes the order.

The program first uses the distance and degree bounds. It enumerates multisets on the remaining two or three positions and compares exact coefficients, with no sample points needed for acceptance. For three inputs indexed from zero it returns

```text
(0)     (1)
(1)     (2)
(0,2)   (1,1)
```

The compiler takes the degree-two result. It uses the two available copies of the center, one from each input edge. This determines the multiplication pattern, not a unique SK syntax or the shortest implementation.

## A unique decomposition

Write $J(E_{t-1},E_t)=E_{t^2-1}$ for $t\ge2$. The product rule shows that this is a valid edge. Conversely, if $E_{t^2-1}$ is valid, $t$ divides $t^2$ and both $t-1$ and $t+1$ divide $t^2-1$. All three are allowed. Thus an edge can be obtained by a join **if and only if its upper endpoint is a square**. Taking the positive square root recovers both parents uniquely.

Every step back strictly decreases the upper endpoints. So the edges with nonsquare upper endpoint, called seeds here, generate the entire set. Every generating family using only this join must contain every seed. These statements hold for any finite $P$. They say nothing about minimality for languages with other operations.

## Why there are only eight seed tests

Assume $|P|\le3$. Without 2 there are no edges. Otherwise consecutive integers share no prime, so at least one endpoint is $q^n$ with $q\in P$ and $n\ge1$. Indeed, if both endpoints exceed 1 and both need two primes, that already takes four different primes. For $(1,2)$ choose the endpoint 2.

Fix $q$ and put

$$
D_q=\operatorname{lcm}\big(\{2\}\cup\{p-1:p\in P,\ p\ne q\}\big).
$$

We will prove the following bounds. In each implication all prime factors of the indicated neighbor must be in $P$.

| Neighbor | Necessary condition |
| --- | --- |
| $q^n-1$ | $n$ divides $D_q$ |
| $q^n+1$ | $2n$ divides $D_q$, or $q=2,n=3$ |

For a seed, if $q^n$ is on the right, discard even $n$ because the upper endpoint would be a square. If it is on the left, the exception $2^3+1=9$ also has square upper endpoint. Test the remaining signed powers, checking both smoothness and the nonsquare condition before merging duplicates.

| Base $q$ | $D_q$ | Exponents for $q^n$ on the right | Exponents for $q^n$ on the left |
| --- | --- | --- | --- |
| 2 | 4 | 1 | 1, 2 |
| 3 | 4 | 1 | 1, 2 |
| 5 | 2 | 1 | 1 |

These eight tests leave five seeds, indexed by $1,2,4,5,9$. The test with 3 on the left gives $(3,4)$, which can be generated. The pairs $(2,3)$ and $(4,5)$ were each encountered in both orientations. The five joins, now written with indices only, are

```text
1, 2 → 3       2, 3 → 8       3, 4 → 15
4, 5 → 24      8, 9 → 80
```

The queue keeps a dictionary keyed by the lower endpoint. Inserting $E_a$ only requires checking the two possible partners $E_{a-1}$ and $E_{a+1}$. Each new edge is enqueued once. The full bounds above, before dropping squares, already imply finiteness for at most three primes. Thus exhausting the queue proves completeness without a cutoff on the integers. With four primes the seed argument fails at $(14,15)=(2\cdot7,3\cdot5)$. The program rejects that larger input domain.

## Proof of the exponent bounds

The argument uses orders modulo a prime and elementary factorization. Stronger primitive-divisor results are available, beginning with [Zsigmondy](https://zenodo.org/records/2131326). See also this [modern statement, Theorem 2.1](https://nntdm.net/papers/nntdm-29/NNTDM-29-4-724-736.pdf#page=5). The proof here does not require a primitive divisor of the full power difference.

**Powers of two.** If $q^n+1$ is allowed and $n$ is even, it has an odd prime factor $p$. For even $q$ the entire number is odd and greater than 1. For odd $q$ it is greater than 2 and congruent to 2 modulo 4. The order of $q$ modulo $p$ divides $2n$ but does not divide $n$ because $q^n\equiv-1\pmod p$. Its power of two is therefore the full power of two in $2n$. The order divides $p-1$ and hence $D_q$. Odd $n$ requires only the factor 2 already present in $D_q$.

For the minus sign, if $4$ divides $n$, apply the preceding argument to the factor $q^{n/2}+1$ of $q^n-1$. Otherwise the power of two in $n$ already divides 2.

**Odd primes.** Write the allowed neighbor as $q^n-\sigma$ with $\sigma=1$ or $-1$. Suppose an odd prime $\ell$ occurs to a higher power in $n$ than in $D_q$. Set $u=q^{n/\ell}$ and $w=\sigma u$. The positive integer

$$
R=\frac{u^\ell-\sigma}{u-\sigma}
 =1+w+\cdots+w^{\ell-1}
$$

divides the neighbor. Take any prime $p$ dividing $R$. It belongs to $P$ and differs from $q$. Let $d$ be the order of $q$ modulo $p$. Then $d$ divides both $D_q$ and $2n$. Removing one factor $\ell$ from $2n$ cannot remove any factor needed by $d$, so $d$ divides $2n/\ell$. Thus $u^2\equiv1\pmod p$. Since $u^\ell\equiv\sigma$ and $\ell$ is odd, $u\equiv\sigma$ and $w\equiv1\pmod p$.

It follows that $R\equiv\ell\pmod p$, forcing $p=\ell$. Moreover, writing $w=1+\ell h$ and expanding modulo $\ell^2$ gives

$$
R\equiv \ell+\ell h\frac{\ell(\ell-1)}2 \equiv\ell\pmod{\ell^2}.
$$

So $R$, if greater than one, must equal $\ell$. For $\sigma=1$ the geometric sum is strictly larger than $\ell$. For $\sigma=-1$ it is

$$
1+(u-1)(u+u^3+\cdots+u^{\ell-2})\ge\ell.
$$

Equality requires $u=2$ and $\ell=3$. This yields only $q=2,n=3$ and the allowed neighbor 9 if 3 is available. This proves both bounds.

## One SK term with three readings

A proof term $P_a$ accepts an operation, its unit and three labels. The two entries are expressions in these five inputs. The same tree can be read in different commutative monoids.

| Question | Operation | Unit | Labels for 2, 3, 5 |
| --- | --- | --- | --- |
| Which numbers? | Church multiplication | 1 | 2, 3, 5 |
| How many copies of 2? | Church addition | 0 | 1, 0, 0 |
| Are only 2 and 3 used? | Logical AND | true | true, true, false |

`Check` compares the numeric middle readings. `Fuse` requires two valid, matching input proofs. It is an unchecked constructor. The graph builder only combines matching neighbors and the browser checks the middle with SK before applying it. The other interpretations follow by induction. Multiplication of integers adds prime counts, and a product is allowed exactly when both factors are. The two numeric copies of the center have identical prime counts by unique factorization.

The Python search derives the product indices, tests seeds, builds the graph, and compiles it. For the five starting pairs it factors the endpoints into the three input labels. The resulting closed `Report` term uses three permission flags and a consumer. It can count or list every allowed edge for any subset of $\{2,3,5\}$. The program is specialized to that fixed pool. The list of formulas is compiled in advance, and the SK runtime performs selection and evaluation. It does not rediscover the exponent bounds or validate arbitrary proof terms. Here a proof is a concrete construction with checked premises, without a claim of formal proof checking in a type system.

## Reproducibility

```sh
python3 -B research/smooth_pairs.py
node research/check_symbols.js
```

* Cross-check the formula synthesis against 66,351 ordered product pairs on widths 1 through 6, including empty products and unequal degrees up to 4. Five integer inputs determine a polynomial of degree at most 4.
* Across all 232 sets of at most three primes from the first eleven primes, run 928 signed tests and find 154 edges counted across sets. Compare against an independent scan of $a(a+1)$ for $1\le a\le100000$. Separately test the full exponent bounds through $n=64$ for each available base. These finite checks complement the proofs.
* Two SK reducers check 268 observations, including all 100 ordered middle comparisons, both endpoints and their prime counts, 80 permission tests and eight complete reports. Peak cost is 9,360 contractions per observation under a 500,000 limit. Exceeding that limit is an unknown result. All checks finished.
* The browser-side tests replay the ten edges, their prime counts, all 100 middle comparisons and the lists for all eight prime selections. The [bilingual textbook](../book/zh/natural-numbers.md#只用-235-能拼出哪些相邻的数) includes the actual definitions of `Bridge`, `Fuse` and `Report`.
