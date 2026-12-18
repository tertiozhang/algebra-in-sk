# Which primes have composite partners?

[Extension through ten million](prime_census.md) · [Targeted search](prime_partners.py) · [Second search](prime_crosscheck.py) · [First lesson](../book/en/natural-numbers.md#prime-partners) · [Smooth-neighbor proof](prime_questions.md)

Let $R(n)$ be the set of prime divisors of $n(n+1)$ for **positive** n. For each prime $p\le10^6$, which composite integers n have $R(n)=R(p)$? Only p has a size limit.

## An exact finite census

Among the 78,498 primes through one million, **16** have a composite partner. There are 20 prime–composite pairs and 19 different composite partners. The first row is the only row with two primes.

| Prime p | Composite n with the same support |
|---:|---|
| 2, 3 | 8 |
| 5 | 9, 15, 24, 80 |
| 11 | 32, 242 |
| 17 | 288 |
| 29 | 144 |
| 41 | 287 |
| 89 | 800 |
| 257 | 66,048 |
| 929 | 28,799 |
| 4,289 | 278,784 |
| 4,409 | 551,124 |
| 16,001 | 2,032,127 |
| 65,537 | 4,295,098,368 |
| 116,189 | 149,999,999 |
| 260,609 | 133,171,199 |

This is a computer-assisted result with two implementations. The proof of search completeness is separate from the integer checks of the displayed pairs. There is no inference to an unbounded prime range or claim of historical priority.

## Seven extra parity questions

Given R(n), ask for the parity of the exponent of each prime in a fixed list, treating absence as zero. Choose the list once for all n. The following is the unique least list to determine whether n belongs to the set of primes through one million, **even if n itself is unbounded**.

$$
2,\quad 3,\quad 5,\quad 7,\quad 17,\quad 257,\quad 65537.
$$

For each q below, the two supports are equal and **only** the parity at q differs.

| q | Prime | Composite |
|---:|---:|---:|
| 2 | 5 | 15 |
| 3 | 2 | 8 |
| 5 | 5 | 24 |
| 7 | 16,001 | 2,032,127 |
| 17 | 17 | 288 |
| 257 | 257 | 66,048 |
| 65,537 | 65,537 | 4,295,098,368 |

This proves necessity. The program checks that at least one of the seven distinguishes each of the twenty pairs. All other supports of the target primes contain only the prime itself. Indeed, an odd prime p is the largest label in its support because every prime divisor of $p+1$ is at most $(p+1)/2$. This excludes collisions with another odd prime. The prime 2 shares its support with 3, and $R(1)=\{2\}$ is not the support of any prime. Thus no prime larger than the bound can share the support of a target prime. A support outside the target list means “not a prime through the bound”, which does not in general mean “composite”.

A search capping both p and n at one million would miss the two sole-column witnesses at 7 and 65,537. This is a concrete cost of putting a bound on the wrong variable.

## Extension through two million

We froze the seven coordinates from the first million and then enumerated **all 70,435 further primes** up to two million by the second route. No changes to the list were needed. There is just one additional mixed class.

| Prime | Composite | Changed parity labels |
|---:|---:|---|
| 1,051,649 | 1,077,940,224 | 2, 3, 19 |

This pair was already predicted by the parametric construction below at j = 10. The additional census tests the coverage of the frozen questions. It is not a blind discovery of that example. The first route independently repeated the whole 1,000,001 to 1,100,000 interval (7,216 primes), including the complete support class of that prime. From 1,100,001 through two million only the second full enumeration was run. Thus the range through two million has **17 target primes** with partners and 21 prime–composite pairs, involving 20 distinct composite numbers. The proofs of necessity for the original seven labels still apply.

One can read off the result for **every integer cutoff** B in this range. Ask whether n is prime and $n\le B$ with no restriction on n. The columns below are compulsory by singleton differences and jointly sufficient by checking the other pairs. At B = 2 we must distinguish 2 from 3 and 8. At B = 3 the former distinction disappears. Only the shared class of 2 and 3 can contain primes on opposite sides of a cutoff, so other changes can occur only when a listed mixed class enters the target.

| B from | B through | Unique least set of parity questions |
|---:|---:|---|
| 2 | 2 | 2, 3 |
| 3 | 4 | 3 |
| 5 | 16 | 2, 3, 5 |
| 17 | 256 | 2, 3, 5, 17 |
| 257 | 16,000 | 2, 3, 5, 17, 257 |
| 16,001 | 65,536 | 2, 3, 5, 7, 17, 257 |
| 65,537 | 2,000,000 | 2, 3, 5, 7, 17, 257, 65,537 |

## A useful source of examples

The displayed family suggested looking at the ratio of the pooled products.

* For an odd prime p take $n=p^2-1$. The ratio is $p(p-1)$. Equal supports hold exactly when $p-1$ is a power of two, since $\gcd(p+1,p-1)=2$. For $p\ge5$ the exponent of that power must itself be a power of two (otherwise factor an odd power plus one), hence even. Thus only the parity at p changes. **Every further Fermat prime, if any, forces its own separate question.**
* For $s=\pm1$ take $t=2^j+s\ge3$, $p=t(t+s)-1$. If p is prime, use $n=tp-1$ for $s=1$ and $n=tp$ for $s=-1$. In the first case $tp-1=(t-1)(t+1)^2$, in the second $tp+1=(t+1)(t-1)^2$. The pooled ratio is $t^2-1$ in both cases. Its primes already occur in $p+1=t(t+s)$ because $t-s$ is a power of two. This gives nine pairs in the first million, including $16001\leftrightarrow2032127$.

These constructions do not exhaust the table. For example $4409+1=2\cdot3^2\cdot5\cdot7^2$ while $551124=2^2\cdot3^9\cdot7$ and $551125=5^3\cdot4409$. We do not know from this computation how often new questions become necessary as the prime limit grows.

## Why no composite bound is needed

We use classical Pell and smooth-neighbor machinery, with references and the new-prime lemma in [the enumeration note](prime_questions.md) and [the three-state proof](prime_decode.md). Set $R=R(p)$. For every nonempty squarefree product d of elements of R, write

$$
x^2-4dy^2=1,\qquad n=(x-1)/2 .
$$

Write $x_j+y_j\sqrt{4d}$ for the j-th power of the first positive unit. Discard the entire family if $y_1$ contains an outside prime. Otherwise a missing label q first appears at some index $r_q$, then at exactly its multiples. A label already present in $d y_1$ has $r_q=1$. The prime 2 is always present. For the other missing primes, the two roots modulo q are distinct inverses, exchanged or fixed by Frobenius. Thus the first zero of the second coefficient divides $(q-\chi_q(d))/2$, where $\chi_q$ denotes the quadratic character. Divide out prime factors of this bound while the resulting index still gives zero.

**There is only one candidate index per d.** Take $j=\operatorname{lcm}_{q\in R} r_q$. Every label is present at j. If an outside prime is present too, it persists at every multiple. If the support is exactly R, every proper multiple introduces an outside prime by the Størmer lemma applied to $x_j+\sqrt{4d y_j^2}$. There are no other possibilities. As in the [earlier search](prime_questions.md), saturated residues screen large positive coefficients, doubling the valuation cap if undecided.

### A second route

The second program starts from the first continued-fraction period of $\sqrt d$ instead of $\sqrt{4d}$. It squares the resulting unit if the norm is negative or its second coefficient is odd. For norm $-1$ the square is the first norm-one solution and has even second coefficient. In the positive case with odd second coefficient, the first power fails evenness and the second works. Halving the resulting second coefficient changes to the $4d$ convention.

It then walks all possible smooth extensions in order of their prime multipliers. It never computes a first-entry index. A new prime q is required at each extension by a prime factor $\ell$, so $\ell$ must divide $(q-1)/2$ or $(q+1)/2$. It tries both factor lists and checks the Lucas multiplier by doubling. When this multiplier is too large, its lower bound $U_\ell\ge2^{\ell-1}$ allows a residue screen. A smooth multiplier advances the search. Each step adds at least one new label and all divisors of a successful index must be smooth, so this exhausts the alternatives. Both routes share the underlying theorem. Their agreement tests the implementations, not the theorem itself.

## What runs in SK

For each known support, prepare a bucket of the target primes' seven exponent counts. The host supplies the exact support lookup and counts. A count is a Church iterator. Take $L=K$, $R'=S K$ and the [linear switch](prime_flip_cost.md) U. Then

```text
Agree = [a b] a U (b U L)
```

selects left for equal parities, right otherwise. Combine seven tests by conjunction and compare against the possible target rows by disjunction. An empty bucket returns the negative selector. The 35 inputs in the mixed supports require 6,503 contractions. Replaying the entire range $1,\ldots,10^6$ gives 78,498 positive decisions and 19,047,050 contractions, with 78,513 nonempty lookups. Extending the direct comparison to all 2,000,000 positive inputs through that limit gives 148,933 positive decisions, 148,948 nonempty lookups and 36,328,353 contractions. An independent sieve supplies the expected labels. This is a representation experiment. It assumes factor counts and a table of the target primes and does not speed up ordinary primality testing.

## How much can the search save?

If we know the exact support before choosing the questions, the picture changes. Fourteen mixed classes need **one** parity coordinate each. The class of 5 needs exactly three. In that class, comparing 5 to 15, 9 and 24 forces questions at 2, 3 and 5 respectively. All other classes need no questions. The maximum three is optimal even for adaptive choice, by the [prime-path argument](prime_questions.md).

The source uses the same decision-tree synthesis as the earlier smooth-neighbor experiment, now applied to the complete list of partners of each target. It compiles 15 closed SK selectors, together 224 leaves before supplying their inputs. Each selected exponent e supplies $e\,U\,R'$ to turn odd counts into left choices. The same 35 decisions take 1,169 raw contractions instead of 6,503. This reduction buys speed by using the complete census. It excludes preparing the tables, compiling selectors, identifying the support and obtaining the counts. Simply seeing a few examples would not justify the deleted questions.

With the extension through two million, the new class needs just one question, about 2. On **all 37 mixed inputs** the uniform reader takes 6,945 contractions and the 16 specialized selectors take 1,324.

## Reproduction

```sh
python3 -B research/prime_partners.py
python3 -B research/prime_crosscheck.py
python3 -B research/prime_partners.py --finite 1000000
python3 -B research/prime_partners.py --finite 2000000
python3 -B research/prime_partners.py --through 1000000
python3 -B research/prime_crosscheck.py --through 1000000
python3 -B research/prime_crosscheck.py --from-prime 1000001 --through 2000000
python3 -B research/prime_partners.py --from-prime 1000001 --through 1100000
```

The last four commands are long optional searches. For the two overlapping searches compare all nonsingleton groups, ignoring the extra d and index fields of the first search. Both enumerate the 78,497 **odd** primes through one million. The row for 3 covers 2 as well. The default tests check the stored positive groups by both methods and compare a smaller full census. They do not rerun the long negative search. The extension was run in four contiguous intervals ending at 1,320,000, 1,580,000, 1,800,000 and 2,000,000. Their prime counts were respectively 22,935, 18,325, 15,314 and 13,861.
