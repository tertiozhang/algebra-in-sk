# Reading a pair of huge products with two small rotations

[Try the two wheels](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-rotations) · [SK compiler and tests](prime_rotations.py) · [Root index](prime_formula_search.md) · [Eventual machines](prime_orbits.md)

The [search](prime_formula_search.py) recovered the quadratic and cubic given by [Ruiyi Zhang, Theorem 2](https://ryzfsu.github.io/papers/equal-radicals-consecutive-products.pdf#page=6). The family and the choice of twelve residue classes appear there. Here we also derive the converse, compile the test to SK and compare programs. For integer $t\ge7$, set

$$
x=(t^2-4)/3,\qquad y=(t^3-3t-2)/4.
$$

Both numbers are integers and the two products of neighbors have equal prime supports **if and only if**

$$
t\not\equiv0\bmod4,\qquad t\equiv1,2,7,8\bmod9.
$$

Integrality alone requires $3\nmid t$ and $4\nmid t$, by checking squares modulo 3 and the cubic modulo 4. At such inputs both products are even. Now

$$
x(x+1)=(t^2-4)(t^2-1)/9,\qquad y(y+1)=(t^2-4)(t^2-1)^2/16.
$$

The only remaining question is 3. Both factors $t^2-4$ and $t^2-1$ contain it. After division by 9 it remains exactly when one factor contains 9. This gives the four allowed residues modulo 9. At $t=5$ (below the stated range), the two formulas give 7 and 27, whose lists differ at 3. There are also such failures inside the range, for example $t=13$.

The [generic machine](prime_orbits.py) clears the denominator with 144, checks residues modulo 864 and minimizes to 36 states. Every residue occurs. The acceptance set projects onto all nonzero classes modulo 4 and onto exactly the stated four classes modulo 9. No nonzero translation preserves the first projection. A nontrivial translation modulo 9 has order 3 or 9, which cannot divide the size 4 of the second projection. A period must therefore be divisible by 36. The periodic predicate is used on the entire cycle for testing. The card interpretation here starts at 7.

## The SK implementation

All bracket abstractions expand into S, K and application. $B=S(KS)K$ composes functions. The numerals are iterators. Let $C=[f a b]\,f\,b\,a$, $R_1=I$, $R_2=C$ and for $n\ge2$ set $R_{n+1}=B\,C\,(B\,R_n)$. Then

$$
R_{n+1}\ f\ a\ b\to^* R_n\ (f\,b)\ a.
$$

By induction, $R_n$ moves the first of n arguments to the end before calling f. Alternatively let $q_i$ select argument i out of n starting at zero. Put $J_n=[i]\,i\,q_1\ldots q_{n-1}\,q_0$. This table sends $q_i$ directly to $q_{i+1\bmod n}$. In both cases

$$
[t]\ t\ \text{move}\ q_0\ b_0\ldots b_{n-1}
$$

selects $b_{t\bmod n}$. Use K and S K to choose the yes and no continuations. These are observed as selectors. The no selector need not have the same literal normal form as K I.

## Searching representations

For each divisor d of the period, project the accepted residues modulo d. This is the strongest necessary test using that remainder alone. Intersect projections to get the exact original set. The rejected inputs give a small set cover problem. There are five inclusion-minimal covers here, with moduli 36 alone, or one of the pairs (4,9), (4,18), (9,12), (12,18). Test every order and either implementation of each move. The second test in a conjunction is only demanded if the first succeeds.

| Strategy | S/K leaves | Sum of contractions on t = 0 through 35 |
|---|---:|---:|
| One rotation of length 36 | 864 | 356,718 |
| One table of length 36 | 2,770 | 82,882 |
| Table 4 then rotation 9 | **261** | 74,826 |
| Table 9 then table 4 | 277 | **27,414** |

The last two are the nondominated cost pairs among the 34 programs in this grammar. The counts include the application to the numeral and two open continuations. No arithmetic powers, card values or prime factorizations are computed during these SK reductions. This comparison measures leftmost-outermost contractions on unshared terms, not elapsed time. Other grammars, input distributions and evaluation orders can change the ranking.

For the [two-exponent example](prime_orbits.md), $R_4$ moves forward and $B\,R_4\,(B\,R_4\,R_4)$ moves backward by making three forward turns. Apply the first i times and the second j times to the same initial selector. Mark only position 2. The resulting closed term has 250 leaves and does not construct $2^i3^j$.

Run `python3 -B research/prime_rotations.py --full`. The two winning programs were replayed for $7\le t\le864$, the two-exponent term for $0\le i,j<20$. All 34 programs were also checked on one full period. For $7\le t\le20,000$, there are 9,997 integral pairs and 6,665 matches, checked independently by repeated gcd removal on both actual products. For $t\le360$ we also compare explicit prime lists.
