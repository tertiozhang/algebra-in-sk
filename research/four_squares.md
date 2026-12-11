# Multiplying four squares, and finding the rule from the equation

[Try the two orders](https://tertiozhang.github.io/algebra-in-sk/#numbers/four-squares) · [Begin with four areas](../book/en/natural-numbers.md#how-do-we-multiply-sums-of-four-squares) · [Reproduce the search](four_squares.py)

Let N(x) be the sum of the squares of the coordinates of x. We asked for integer bilinear maps F from two d-dimensional rows to one d-dimensional row satisfying

    N(F(x,y)) = N(x) N(y)     for every pair of integer rows.

Bilinearity means that each output is an integer linear combination of products xᵢ yⱼ. This assumption, the ordinary sum of squares and the choice of dimension are inputs to the search. The signs and permutations of the multiplication were unknown. We first normalize the unit to the first coordinate vector e₀. Below we undo this normalization exactly.

## Why signed permutations are forced

Write Lᵢ y = F(eᵢ,y). Every column is an integer vector of squared length 1, hence a signed coordinate vector. Testing y = eⱼ + eₖ for distinct j and k makes distinct columns orthogonal. Thus Lᵢ is a signed permutation matrix. The same argument works in the other input.

Now L₀ = I and Lᵢ e₀ = eᵢ. Comparing the mixed terms for x = eᵢ + eⱼ forces Lᵢᵀ Lⱼ + Lⱼᵀ Lᵢ = 0 for i ≠ j. With i = 0 this gives skew symmetry for the remaining matrices. Consequently

    Lᵢ² = −I                       (i ≠ 0)
    Lᵢ Lⱼ = −Lⱼ Lᵢ                 (i, j distinct and nonzero).

These conditions with orthogonality are also sufficient. Expand the square of the length of the sum of xᵢ Lᵢ y. The mixed terms vanish and the diagonal terms give N(x) N(y).

Ignore signs for a moment. The underlying permutations commute, square to the identity and act transitively since 0 goes to every i. In this abelian permutation group, an element fixing 0 fixes the entire orbit and is the identity. There is exactly one element sending 0 to i. The group therefore has d elements, all of order at most two. It is a vector space over the two-element field. In particular d must be a power of two. In suitable coordinate labels, each permutation is translation j ↦ i ⊕ j. Here ⊕ adds **position labels** in that vector space. It imposes no encoding on the integers stored in the positions.

## Linear equations for the remaining signs

Write Lᵢ eⱼ = (−1)^s(i,j) e_(i⊕j), where s is either 0 or 1. Every equation below is modulo two.

    s(0,i) = s(i,0) = 0
    s(i,k) + s(i,i⊕k) = 1                              (i ≠ 0)
    s(j,k) + s(i,j⊕k) + s(i,k) + s(j,i⊕k) = 1          (i,j nonzero and distinct)

The last line says that going around a square in opposite orders produces opposite signs. Elimination in `solve` tracks the source equations of every row. Only free signs are enumerated. `check_law` then expands all quartic coefficients independently. A separate basis-triple check for associativity suffices by trilinearity.

| d | Sign variables | Rank | Sign assignments on one support | Labeled supports | With unit e₀ | All labeled integral laws |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 1 | 1 | 2 |
| 2 | 4 | 4 | 1 | 1 | 1 | 16 |
| 4 | 16 | 15 | 2 | 1 | 2 | 36,864 |
| 8 | 64 | 60 | 16 | 30 | 480 | 3,196,260,974,592,000 |

For d = 2ʳ there are (d−1)! ways to name the nonzero labels. Precisely the invertible linear changes of names preserve the addition table. Choosing their basis images successively gives ∏(d−2ʲ) possibilities for j = 0,…,r−1. Dividing the factorial by this product gives the support count. Each entry counts labeled tables. Isomorphic tables can occur more than once. The two normalized four-dimensional products reverse the input order. Both are associative. None of the 16 sign choices in dimension eight is associative, and relabeling cannot restore associativity.

To recover all laws, even those without an identity, take u = e₀ and set e = F(u,u), P(x) = F(x,u), Q(y) = F(u,y). Both P and Q are signed permutations taking u to e. Then

    x * y = F(P⁻¹ x, Q⁻¹ y)

has unit e. Conversely choose e in 2d ways, a normalized law with that unit by a fixed signed change of basis, and P,Q independently in 2^(d−1)(d−1)! ways each. Recover F(x,y) = P(x) * Q(y). The three choices e,P,Q can be read back from F, so there is no overcount. The script checks the unrestricted counts directly in dimensions one and two using a polynomial grid.

## A nine-equation obstruction

In dimension 16, elimination gives nine sign equations whose left sides cancel while their right sides sum to 1. Here is a symmetric version that also works in every larger power of two.

Choose two independent two-dimensional subspaces U and V with zero intersection. Each has three nonzero elements. For each nonzero i in U and nonzero j in V, use the last sign equation at k = u ⊕ v, where u is any nonzero element of U other than i and v any nonzero element of V other than j. This picks nine equations.

For fixed i and u, the terms with first index i use the two possible nonzero V coordinates other than j. As j runs over its three choices, each such coordinate occurs twice. The same argument with U and V exchanged counts the terms with first index j. Every sign cancels, leaving 0 = 1. Thus the four dimensions in the table are exhaustive in this integral bilinear problem. This argument does not rule out representing a number as sixteen squares or defining nonlinear operations.

The general real composition problem goes back to [Hurwitz’s 1898 paper](https://www.cs.toronto.edu/~yuvalf/Hurwitz%20Ueber%20die%20Komposition%20der%20quadratischen%20Formen.pdf). For the 30 × 16 octonion tables see [Schray and Manogue, equation 32](https://arxiv.org/pdf/hep-th/9407179#page=6). We give a reconstruction under the stated integral assumptions and make no priority claim.

## What sorting forgets

Let x = (1,0,1,1) and y = (1,1,0,1). Under the first normalized four-dimensional law the outputs are

    xy = (0,2,2,1)       yx = (0,0,0,3).

All three relevant sums are exact. N(x) = N(y) = 3 and both outputs represent 9. Keeping only the total is compatible with multiplication. Keeping the sorted absolute coordinates fails this test, since x and y already have the same sorted absolute coordinates but xy and yx do not.

Nine is minimal for this change under reversal. Swapping the inputs changes only coefficient signs, so each output coordinate keeps its parity. Below 9 there is only one total with two different sorted shapes, namely 4, and the shapes (0,0,0,2) and (1,1,1,1) have different odd counts. The script checks these small sets of sorted lengths and finds the witness among permutations of (0,1,1,1). This shape comparison is more informative than total area, yet it has no well-defined product induced by this law.

## From a multiple to a prime

Here is the constructive descent in [Keith Conrad’s account, Section 6](https://kconrad.math.uconn.edu/blurbs/ugradnumthy/descent.pdf#page=14). For an odd prime p the squares of 0 through (p−1)/2 are distinct modulo p. That set and the set of −1 minus those squares each have (p+1)/2 elements, so they overlap. A residue lookup supplies a,b with p dividing a² + b² + 1. The row x = (a,b,1,0) has N(x) = mp for 0 < m < p by the bounds on a,b. This takes two linear scans instead of testing all pairs.

If m > 1, choose centered residues r of x modulo m, each of absolute value at most m/2. Then N(r) = km. The case k = 0 would imply m² divides mp. The bound N(r) ≤ m² gives k ≤ m. Equality would require all four absolute values to be m/2. Each original coordinate would be m/2 times an odd integer. Four odd squares sum to a multiple of four, so again m² would divide mp. Both cases contradict 1 < m < p. Thus 0 < k < m.

Write bar(r) for r with its last three signs reversed. Both found products satisfy r · bar(r) = (N(r),0,0,0) by direct substitution. Since x ≡ r modulo m, bilinearity makes x · bar(r) divisible by m in every coordinate. Dividing the product by m gives a new row of squared length mp × km / m² = kp. Iterate until m = 1. For example,

    p = 79      (4,33,1,0)        N = 14 × 79
    m = 14      (13,8,0,−2)       N =  3 × 79
    m =  3      (1,7,2,−5)        N =      79

The prime 2 uses (1,1,0,0). Multiply prime representations for a composite, start with the identity for 1 and use four zeros for 0. This proves Lagrange’s four-square theorem.

**Why reversing every product here preserves the shape.** Reflection T in the last coordinate satisfies T(xy) = T(y)T(x), verified directly from the four rows in the lesson. It fixes all seeds. Our centered residues keep the original sign at a tie, so taking residues commutes with T, as do conjugation and exact division. Induction through descent and prime-factor multiplication gives reflected outputs for the two consistent conventions. This compares two complete runs. The example at 9 instead keeps both input rows fixed at the moment of reversal.

## Where SK enters

The [lesson](../book/en/natural-numbers.md#how-do-we-multiply-sums-of-four-squares) defines `Quad`, `Dot` and the four rearrangements. A signed integer is the difference of two Church counts. Addition, multiplication and negation respect that difference. The host compiles the chosen sign assignment to closed SK terms. `Make` takes the dot product operation as an argument once and uses it at four positions. `Swap` takes the resulting operation as data and produces its opposite. Output equality reads the four signed integers in order.

- `python3 -B research/four_squares.py` checks all canonical sign assignments, the obstruction, both constructions for 0 through 10,000, and 54 SK products using two independent reducers. One input pair is re-encoded with both counts increased in each coordinate. Each coordinate has a 500,000-step budget. The maximum in the default set is 4,243.
- Add `--large` to replay the three descent products at 439 in both orders as well. The maximum over 60 products is 38,027 contractions per coordinate. Large unary results take much longer to traverse.
- `node research/check_symbols.js` checks 38 products and ten descent steps against explicit coordinate arithmetic. The atlas uses SK for the signed products. The host chooses seeds, centers residues, divides, checks norms and draws the areas. The classification, the descent proof and the proof of minimality are mathematical arguments outside the SK evaluator.
