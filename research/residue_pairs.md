# What can a symmetric operation see in a pair of residues?

[First calculation](../book/en/natural-numbers.md#how-many-pairs-can-hide-behind-one-sum-and-product) · [Interactive table](https://tertiozhang.github.io/algebra-in-sk/#numbers/residue-pairs) · [Reproduce](residue_pairs.py)

Fix m ≥ 2. Inputs are unordered pairs with repetition in Z/mZ. In calculations we write the representatives 0 through m−1. Every observation is a symmetric function of the **original** two residues with output in Z/mZ. A family distinguishes two pairs if some member returns different residues. The question concerns information available before discarding the inputs.

| Allowed observations | Complete description of a class | Separate every pair exactly when |
|---|---|---|
| Integer polynomial functions | Same sum and product mod m | m is prime |
| Functions respecting every divisor congruence | Same unordered pair modulo each maximal prime power dividing m | m is a prime power |
| Arbitrary functions of the residues | Same unordered pair mod m | Always |

The first and second partitions agree exactly when m is squarefree. For instance modulo 18 they have 108 and 135 classes respectively, among 171 unordered pairs. The pairs (0,3), (6,15), (9,12) have sum 3 and product 0. Modulo 9 they become (0,3), (6,6), (0,3). Modulo 2 each is (0,1) up to order. Thus the middle pair separates at the second level. The other two stay together until the last level.

## Why polynomial observations stop at the sum and product

For a formally symmetric polynomial, group the monomials into diagonal terms and swapped pairs. With s = x+y and t = xy, these are powers of t and multiples of xᵏ+yᵏ by powers of t. Start the power sums at 2,s. Each subsequent one equals s times the preceding one minus t times the one before it. This works in every residue ring.

A subtlety is that a polynomial can be symmetric **as a function** even when its written coefficients are asymmetric. Averaging with its transpose would require dividing by 2. Instead expand in the monic falling factorials Lᵢ(X) = X(X−1)…(X−i+1), with L₀ = 1. There are integer coefficients aᵢⱼ in the basis Lᵢ(x)Lⱼ(y). If the function is symmetric, its difference from its transpose vanishes modulo m on the entire nonnegative grid by periodicity. Apply i and j forward differences in the respective variables at the origin. Since ΔLᵣ = r Lᵣ₋₁, this isolates

```text
(aᵢⱼ − aⱼᵢ) i! j! ≡ 0 mod m.
```

Each Lᵢ(x)Lⱼ(y) is an integer multiple of i! j! on the grid. For i < j we may therefore replace aⱼᵢ by aᵢⱼ without changing the function. This constructs a formally symmetric representative even for even m. Conversely sum and product are themselves observations.

If (a,b) and (x,y) agree on both, (a−x)(a−y) = 0 modulo m. For a prime modulus one factor vanishes and the sum fixes the partner. For m = uv with u,v > 1, (u,v) and (0,u+v mod m) are different with identical readings. This proves the first row.

## One operation, two ways to compare

An operation respects divisor congruences if replacing each argument by an equal residue mod d leaves the answer unchanged mod d, for every d dividing m. Polynomial operations pass this test. If q = pᵉ is a maximal prime power in m, any such operation induces a function on the residues modulo q. Symmetry allows the arguments to be exchanged independently in each induced function. Agreement of every local unordered pair forces equal outputs by the Chinese remainder theorem.

Conversely, on the representatives modulo q, compare remainders mod p, p², …, pᵉ and select the argument with the smaller remainder at the first difference. Call this operation Pick(p,e). Equivalently order the base-p digits starting with the least significant. Every prefix fixes one residue class modulo a power of p. Stopping after j digits gives the selected residue mod pʲ, since later choices only resolve ties in that prefix. Thus Pick respects all divisor congruences of q.

Combine the local choices by the Chinese remainder theorem to get a single residue z mod m. This is a symmetric, congruence-preserving operation because every divisor of m consists of prefixes of the same prime powers. It need not select one of the two original residues. The sum and z recover each local unordered pair as {z, s−z} modulo q. The implementation displays the components of z separately. No reconstruction of z is necessary. This proves the second row. If all prime powers are primes, the first row already recovers every local pair. If p² divides m, take a prime-power component pᵉ with e ≥ 2. There (0,0) and (pᵉ⁻¹,−pᵉ⁻¹) have equal sum and product but differ locally. Keep all other components zero and lift. This proves the squarefree criterion.

If exactly r components have unequal entries, there are 2ʳ ways to orient those components, each yielding one ordered pair by the Chinese remainder theorem. A global swap identifies complementary orientations, giving **2ʳ⁻¹ unordered pairs for r > 0 and one for r = 0**. Thus the number of classes is the product of q(q+1)/2 over the maximal prime powers. When at least two primes divide m one can take unequal entries at both to force ambiguity.

Finally Pick(m,1) is ordinary minimum on canonical representatives. The sum modulo m then recovers the partner. The two uses of Pick have identical selection, commutativity, associativity and idempotence laws, but only the nested order is guaranteed to respect every smaller modulus. On (2,4) modulo 8, Pick(2,3) returns 4 and Pick(8,1) returns 2.

## How many compatible orders are there?

Every commutative associative operation returning one of its arguments is the minimum of a unique total order. Define x ≤ y when the operation returns x. Selection gives reflexivity and totality, commutativity gives antisymmetry, and associativity gives transitivity. Minimum respects a partition exactly when every block is an interval in the order. Indeed, if a < b < c with a,c in one block and b outside, replacing a by c changes the block of min(a,b). Conversely, two disjoint interval blocks have a fixed order.

For m = pᵉ every congruence class at depth j splits into p classes at depth j+1. Order these p children independently at each internal node. Every admissible order arises uniquely in this way. There are 1+p+…+pᵉ⁻¹ = (m−1)/(p−1) internal nodes, hence

```text
number of compatible orders = (p!)^((m−1)/(p−1)).
```

Modulo 8 this leaves 128 of the 40,320 possible orders. For two or more distinct prime factors no such order exists. Otherwise its minimum and the sum would distinguish every pair, contradicting the orientation count. For a direct example modulo 6, the pairs (0,5) and (2,3) agree locally but have no common entry. Even a symmetric compatible selector without associativity is impossible there, and the same construction works by independently swapping just one of two unequal components.

## Evidence and scope

See [Cégielski, Grigorieff and Guessarian, Definition 1.1](https://arxiv.org/pdf/1506.00133#page=1) for the unary congruence condition and [Guha and Dukkipati, §6](https://arxiv.org/pdf/1203.1122) for multivariate polynomial functions over prime-power residue rings. The arguments above are direct derivations for unordered pairs. No priority claim is intended.

Run `python3 -B research/residue_pairs.py` and `node research/check_symbols.js`. The candidate operations and arguments were chosen by hand. Python compares partitions and fiber sizes on every unordered pair for 2 ≤ m ≤ 96, and independently enumerates all orders for 2 ≤ m ≤ 8 as a check on the counting formula. Two reducers test 199 ordered prime-power inputs and 14 examples of modular sum, product and minimum. The browser checks all 321 unordered inputs for m in {5,6,8,12,18}. The host handles factoring, reducing to local representatives and grouping examples. The closed 531-leaf SK term iterates a digit comparison, returning K or K I to select an original argument. Each numeric result is read by applying a step and seed. The observation limit is 500,000 reductions, with overruns treated as unknown.
