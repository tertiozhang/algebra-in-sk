# Which polynomial permutations survive at prime powers?

The input is an integer polynomial $F$ and a prime $p$. Its table modulo $m$ sends a residue to the remainder of its value. A permutation hits each residue exactly once. We work in the ring of integers modulo $p^k$. In particular, the ring modulo 9 has zero divisors.

Modulo 3 the expressions $x$, $x^3$ and $x+3x^2$ give the same identity table. At inputs 0 through 8 their outputs modulo 9 are

| Expression | Outputs in input order |
| --- | --- |
| $x$ | 0, 1, 2, 3, 4, 5, 6, 7, 8 |
| $x^3$ | 0, 1, 8, 0, 1, 8, 0, 1, 8 |
| $x+3x^2$ | 0, 4, 5, 3, 7, 8, 6, 1, 2 |

## A test for every higher power

For $m=p^j$, $j\ge1$, expand the powers in $F(a+mt)$. All terms containing $m^2$ are divisible by $pm$, so

$$F(a+mt)\equiv F(a)+mt F'(a)\pmod{pm}.$$

The $p$ inputs above the same residue $a$ therefore lie above the same output modulo $m$. Their next digits form an affine function $c+vt$ modulo $p$, with $v=F'(a)\bmod p$. If $v$ vanishes they all coincide. Otherwise they permute the $p$ possible output digits. Consequently $F$ permutes every modulus $p^k$, $k\ge2$, exactly when its base table permutes modulo $p$ and all $p$ slopes are nonzero. Sufficiency follows by induction since the derivative modulo $p$ depends only on the lowest digit. Necessity follows at the first two levels. A permutation at any higher level would induce surjections at both lower levels.

Take $R_a=F(a)\bmod p^2$ and $U_a=F(a+p)\bmod p^2$, for $0\le a<p$. The low output is $R_a\bmod p$. The slope is $(U_a-R_a)/p\bmod p$, hence nonzero precisely when $U_a\ne R_a$. All other square-modulus outputs follow by interpolation:
$$F(a+pt)\equiv R_a+t(U_a-R_a)\pmod{p^2}.$$
The same $2p$ readings of a fixed polynomial thus decide bijectivity at arbitrarily high powers. They determine its entire table modulo $p^2$. They need not determine its actual table modulo $p^3$ (compare $x$ with $x+p^2$).

This is the classical permutation-polynomial criterion. Frisch and Krenn give the criterion in Fact 2.7 and the first-level lifting counts in Lemma 2.8. The earlier project experiment used the local digit equation to follow roots of a chosen output. Here we decide whether *all* outputs have a unique preimage and count the possible bijections. [Frisch and Krenn, §2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4707142/) · [Earlier root-lifting experiment](root_lifts.md)

## Every affine choice is realizable

For each $a$ choose three residues $b_a,c_a,v_a$ modulo $p$. The proposed output on $a+pt$ is $b_a+p(c_a+v_at\bmod p)$. There is an integer polynomial that realizes all these choices simultaneously. Set
$$E_a(x)=1-(x-a)^{p(p-1)},\qquad
F(x)=\sum_{a=0}^{p-1}E_a(x)\big(b_a+pc_a+v_a(x-a)\big).$$
On the class $a$ the power vanishes modulo $p^2$, including when $p=2$. On any other class the base is a unit, so Euler's theorem makes the power 1. Exactly one summand is active. Conversely two readings on each class recover its three parameters, so different choices give different square-modulus functions.

There are $p^{3p}$ polynomial functions. For permutations choose a permutation of the low digits, any of $p$ offsets per class and any of $p-1$ nonzero slopes per class. This gives $p![p(p-1)]^p$ permutations, of which $[p(p-1)]^p$ lift each prescribed base permutation. These counts classify tables, so different polynomial expressions for the same table are counted once.

Every permutation preserving congruence modulo $p$ permutes the low digits and chooses a digit permutation in each class. For $p=2,3$, all $p!$ digit permutations are affine because $p!=p(p-1)$. For every prime $p\ge5$ there are more digit permutations than affine ones. Modulo 25, swap just 0 and 5 and fix every other input. The swap preserves the low digit and is a bijection. On the class of 0 its first two outputs demand $t\mapsto1-t\bmod5$, which would send 10 to 20. The swap fixes 10, so no integer polynomial induces it.

## Why two probes per residue are necessary

Consider a deterministic algorithm with an unknown integer polynomial of unrestricted degree. A query chooses any integer and obtains only its output modulo $p^2$. The decision asks whether the polynomial permutes at every prime power $p^k$, $k\ge2$. On the identity polynomial any accepting run needs at least two distinct input classes modulo $p^2$ above *each* low digit. Indeed, if only $a+pt_0$ was probed above $a$, replace its digit map by the constant $t_0$ while keeping every other row the identity. If no query touched this row, choose any constant. This alternative is polynomial by the construction above and agrees with every observed answer. Thus all subsequent adaptive queries and the final decision agree, even though the changed row has collapsed. This proves the sharp worst-case bound $2p$. It still holds if the base identity table was given. Some negative instances can terminate earlier. Access to coefficients, a fixed degree limit, or an oracle returning full integer values gives different information.

## What executes in SK

Church numerals encode nonnegative representatives, and two outputs agree when their remainders give the same number of applications on two fresh symbols. The closed test takes a prime and a closed evaluator returning natural-number values on its queried inputs. It compares the two probes above each residue, checks low outputs against earlier rows, and short-circuits on failure. The decision also accepts two prepared lookup functions through the separate table-checking term. The affine readout reconstructs every output from the sampled pair. The query theorem counts distinct oracle locations and permits storing replies. Normal-order SK reduction may repeat an application at one location. Polynomiality and primality are hypotheses supplied by the caller. The mathematical criterion also applies to polynomials with negative values, using canonical residue outputs.

The experiment enumerates all parameter arrays for $p=2,3$, evaluates their representing polynomials independently, and compares the criterion with direct whole-table bijectivity. It also checks small signed-coefficient polynomials at higher powers. The general proofs are given above. [Reproduce the checks](permutation_lifts.py) · [Worked SK definitions](../book/en/natural-numbers.md#when-does-a-remainder-map-stay-reversible) · [Inspect the tables](https://tertiozhang.github.io/algebra-in-sk/#numbers/permutation-lifts)
