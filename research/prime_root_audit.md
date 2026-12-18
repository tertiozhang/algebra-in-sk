# Testing the one-extra-root theorem without solving for a family

[Proof](prime_rigidity.md) · [Reproduction](prime_root_audit.py)

Choose two nonconstant rational polynomials X,L independently, with either sign of leading coefficient. Test whether $X+1$ and $L(LX+1)$ have **at most one distinct complex root belonging to exactly one of them**. If so, and X and L are coprime, the theorem predicts one of three relations and one factor with a single distinct root. The search does not use the predicted forms to generate candidates or prune pairs.

## A cheap necessary test

Reduce the two polynomials modulo a small prime q for which the denominators and leading coefficients are units. A pair passing the exact test has a common set of primitive irreducible factors over the integers, possibly with different multiplicities, and at most one additional linear factor on one side. Indeed an unmatched nonrational root would bring its conjugates. Reduction preserves the common factors on both sides and can only make the extra linear factor contribute zero or one distinct residue. Degenerate constant contents cannot be zero modulo q because the leading coefficients survive. Thus **two differing residues suffice to discard a pair**. Passing the filter proves nothing.

For each residue t use three sets. Let A record $X(t)=-1$, B record $L(t)=0$, and C record $L(t)X(t)=-1$. The last two are disjoint. The number of differing residues is

$$
|A|+|B|+|C|-2|\{t\in A:L(t)\in\{0,1\}\}|.
$$

The graphs of X and of $-1/L$ where defined are represented by positions $qt+u$ for graph points $(t,u)$. Intersecting two such sets counts C in one integer operation followed by a population count. This is an implementation of the finite-field test. It places no restriction on how numbers are represented in SK.

Survivors go through exact rational squarefree parts and gcd. The degree of the product of the two unmatched squarefree quotients counts the unmatched roots without numerical approximations. Only after that test does the checker consult the three predicted families, including the required single-root condition.

## Bounds and results

Run `python3 -B research/prime_root_audit.py --box N D`. Numerator coefficients run from −2 to 2, degree from 1 to N and common denominator from 1 to D in lowest terms. The fields have prime orders from 5 through 47. “Exact” counts pairs sent to the rational test, including those rejected there. The three final columns count all accepted coprime pairs, ordered as in the [algebraic classification](prime_rigidity.md#an-exact-algebraic-byproduct).

| N,D | Inputs on either side | Ordered pairs | Exact | Quadratic | Linear | Double |
|---|---:|---:|---:|---:|---:|---:|
| 4,4 | 12,000 | 144,000,000 | 1,242 | 4 | 28 | 18 |
| 5,4 | 61,028 | 3,724,416,784 | 6,468 | 4 | 32 | 22 |
| 6,1 | 78,120 | 6,102,734,400 | 5,278 | 4 | 34 | 0 |

The default test compares the masks with direct evaluation in five fields and runs the **unfiltered** exact test on every discarded pair for N=1, D=2. Separately it builds all three families with a prescribed shifted root of multiplicity 1 through 8 and checks recognition. These are finite regression checks of a characteristic-zero theorem. They do not establish prime values at any parameter.
