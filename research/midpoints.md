# When a midpoint and a reflection can express each other

[Beginner lesson](../book/en/natural-numbers.md#can-two-points-have-two-midpoints) · [Interactive clocks](https://tertiozhang.github.io/algebra-in-sk/#numbers/midpoints) · [Source](midpoints.py)

Use the [previous recovery law](one_law.md) on a nonempty set. In coordinates with any one point as zero we have M(x,y,z) = x − y + z in an abelian group G. Call t a midpoint of x,y when M(t,x,t) = y. This means two equal displacements, with no metric or preferred direction. A clock may wrap around.

**Existence.** We need 2(t − x) = y − x. Thus the displacement must belong to 2G. Given one solution, all others differ from it by an element killed by doubling. Every pair has exactly one midpoint precisely when doubling is bijective. Denote this operation by H. On the six-mark clock 0 and 1 have none, while 0 and 2 have both 1 and 4.

**Formula language.** Use finite trees built from the input variables and the specified operation alone. The same tree must work for every input. No constants, tests, loops, decoding of points or extra operations. Count operation occurrences in the unfolded tree. Depth is the longest path in operations, with variables at depth zero. SK programs acting on a chosen representation are a separate question.

## A sharp boundary

Suppose doubling is bijective. The following are equivalent, even for a whole family of such groups requiring a single formula.

1. H is expressible with M alone.
2. M is expressible with H alone.
3. There is one positive integer e such that eg = 0 for every g in every group under consideration.

Let e be the least such integer when it exists. It divides every common annihilator by division with remainder. It is odd, since an even one could be halved by injectivity of doubling. The trivial case e = 1 needs only a variable. For e > 1 the following bounds are exact.

| Translation | Minimum |
| --- | --- |
| M to H, occurrences of M | (e − 1)/2 |
| M to H, depth | least d with 3ᵈ ≥ e |
| H to M, depth | least d with 2ᵈ ≥ e |

### From M to H

A tree with j ternary nodes has 2j + 1 leaves. Their signs in left-to-right order alternate +, −, +, …, + regardless of bracketing. Each child has odd length and the middle child reverses signs. A two-input tree therefore evaluates to x + k(y − x) with −j ≤ k ≤ j + 1. To be the midpoint, the nonzero odd number 2k − 1 must kill every difference. Thus 2j + 1 ≥ e, and a tree of depth d needs 3ᵈ ≥ e.

Conversely, fill e leaves alternately with x,y, beginning and ending with x. Writing e = 2j + 1, the result is x + j(x − y). Doubling gives x + y because e(x − y) = 0. Distribute the j−1 remaining nodes as evenly as possible among three subtrees. If j ≤ (3ᵈ−1)/2 then each subtree has at most (3ᵈ⁻¹−1)/2 nodes. This realizes both minima at once.

### From H to M

Pad a midpoint tree of depth d to a complete binary tree by replacing a shallower leaf t by H(t,t) as needed. It averages N = 2ᵈ leaves. Write a,b,c for the counts of x,y,z. Evaluating on one varying input at a time shows that a−N, b+N and c−N must kill every group element. In particular b+N is positive, so (3) is necessary. If N < e, the congruences force a = c = N, impossible because a+b+c = N.

For the least d with N ≥ e, put r = N − e. Then 0 < r < e. Use r copies of x, e−r of y, and r of z. Their sum equals N(x−y+z) in G. Repeated averaging yields M because multiplication by N is bijective. Identical siblings may be collapsed.

For e = 5 the counts are 3,2,3. For a formula shared by clocks of sizes 3,5,7 the least common exponent is 105. The optimal M tree has 52 nodes and depth 5. The H tree needs depth 7. No one finite tree works on every odd clock.

## The two languages on the rational line

M trees give precisely integer weights with sum one. For the converse, repeat each variable according to the magnitude of its coefficient and alternate positive and negative occurrences. H trees give precisely nonnegative weights with sum one and denominators powers of two. Pad to a complete binary tree in one direction and count leaves in the other. See [Matczak, Mućka and Romanowska, §1](https://arxiv.org/pdf/2403.17028#page=2) for the dyadic setting and generation by the arithmetic mean.

Consequently the only operations common to both languages on the rationals are the projections picking a single input. The same argument applies to any family with bijective doubling and no common positive annihilator. Clear powers of two and vary one input to see that different coefficient lists cannot agree universally.

With both operations together, one gets every affine combination with dyadic coefficients, including negative ones. For coefficients pᵢ/N summing to one with N a power of two, average N−1 copies of the first input and one integer combination with weights p₁−(N−1), p₂, … . Those integer weights sum to one. Conversely neither operation can introduce a new denominator prime.

## A prime factor test for averages of other sizes

On rational inputs let Aₙ denote the arithmetic mean of n arguments, for n ≥ 2. Generating Aₘ for m ≥ 2 by Aₙ with repeated variables and at most d nested layers is possible exactly when

```text
m divides nᵈ.
```

Indeed pad the tree to nᵈ leaves. Each of the m inputs must have weight 1/m, as witnessed by setting just that input to one and the others to zero. Conversely, give each input nᵈ/m leaves. Even if M is also available without charge, its integer arithmetic keeps all coefficients in (1/nᵈ)ℤ, so this criterion is unchanged.

Thus every prime of m must occur in n. When this holds, the minimum depth is the largest ceiling of vₚ(m)/vₚ(n) over primes p of m, where vₚ counts factors p. A finite yes/no test needs no factorization. If pᵃ divides m and a ≥ 1, then 2a ≤ 2ᵃ ≤ m, so ⌊m/2⌋ layers always suffice when any depth does.

```text
Depth := [nmd] Test (d n) m
Can   := [nm]  Test ((Div m 2 K) n) m
```

Here Test takes the dividend first and returns a selector. Church application d n computes nᵈ, and Div m 2 K selects the quotient. These are decision procedures, not cost estimates for reducing large Church powers. The page tests eight choices and, after acceptance, finds the first successful depth.

## Realizing the two operations in SK

As in the previous lesson represent a point a by the reflection R(a) taking t to a−t. M is still the same 16-leaf term. On an odd clock the finite formula can also be written using the numeral j.

```text
B    := S (K S) K
M    := B (B B) B
Iter := [jmxy] j (m x y) x
```

For rational points the positive and negative numerator counts a,b and denominator d > 0 represent (a−b)/d. Equality uses cross multiplication, so (8,0,32) represents the same point as (1,0,4). The following abbreviations expand by bracket abstraction using Church addition A and multiplication B.

```text
Q    := [abdh] h a b d
Ref  := [pq] p ([abd] q ([ceg] Q (A (B a g) (B e d)) (A (B b g) (B c d)) (B d g)))
Avg  := [pq] p ([abd] q ([ceg] Q (A (B a g) (B c d)) (A (B b g) (B e d)) (B 2 (B d g))))
Half := [uvt] Avg (u t) (v t)
```

Ref p q represents p−q. Hence M applied to three reflections returns the reflection at x−y+z. Half averages the outputs of two reflections, giving ((x−t)+(y−t))/2 = (x+y)/2 − t. Both operators preserve equivalence of fractions by these identities. Reflections are distinguished by their value at zero. The abstract impossibilities above concern formulas using a restricted operation. SK can use the underlying representation.

## Checks and limits

The criteria and constructions are manual deductions. We make no claim of priority. Python builds the trees from the proofs. Run `python3 -B research/midpoints.py`. It checks weights and optimal depths for the 100 odd exponents from 3 to 201 and independently merges reachable integer coefficients for each node count through nine. Two reducers check 135 clock pairs, both SK midpoint routes on 83 odd-clock pairs, nine direct reverse examples, 72 rational midpoint observations, 36 rational reflection examples, eight arity decisions and 32 depth tests. The browser suite `node research/check_symbols.js` checks all displayed clock pairs, four rational readings and all eight mean conversions.

Each observation allows 500,000 SK contractions. Direct expansion of the common reverse formula at (0,1,0) on seven marks reached that limit. A nested rational check for the midpoint of 1/2 and 1/3 at argument 1/2 hit the recursive evaluator's stack limit. Both direct runs remain unknown under those limits. Separate staged checks passed. For the seven-mark example the host observes each intermediate reflection on fresh slots and re-encodes the resulting point before the next SK step. For the rational example it reads and reduces the fraction 5/12 externally before checking the midpoint equation at 1/2. These staged runs rely on the equivalences proved above. They do not measure uninterrupted reduction.
