# Building a primitive root from shorter cycles

[Work through residues modulo 7](../book/en/natural-numbers.md#how-can-two-short-cycles-visit-every-nonzero-residue) · [Try the six pairs](https://tertiozhang.github.io/algebra-in-sk/#numbers/primitive-roots) · [Reproduce](primitive_roots.py)

Modulo 31, multiplication by 6 has order 6 and multiplication by 15 has order 10. Their product 28 has order 15. Taking the second action twice gives `6 × 15² ≡ 17`, of order 30. We ask which positive exponent k in `a bᵏ` guarantees the least common multiple of the orders when the two orders are all we know. The order is the first positive return time to the identity.

## A criterion using only the orders

Let m and n be the two orders in a finite cyclic group, and put `L = lcm(m,n)`. For each prime q dividing L, write i and j for its multiplicities in m and n. A positive integer k works for **every** such pair if and only if it meets all the following conditions.

| Counts of q in (m,n) | Condition |
| --- | --- |
| i > j | Any k |
| i < j | q does not divide k |
| i = j > 0 | q divides k |

Consequently the **least positive universal k** is the product of the primes in the third row, each taken once. The empty product is 1. The shape of the word fixes the exponent of a at 1. The statement compares exponent values within this family.

**Sufficiency.** For commuting elements, `h=a bᵏ` satisfies `hᴸ=1`. To test for the full order L it suffices to show `h^(L/q) ≠ 1` for each prime q dividing L. Every proper divisor of L divides at least one of those exponents. Write `A=a^(L/q)` and `B=b^(L/q)`. Each has order 1 or q. If i>j only A has order q. If i<j only B has order q and the chosen k preserves it. If i=j, both have order q and k kills B. In all three cases `ABᵏ` has order q. This direction applies to any commuting pair of finite order.

**Necessity.** If i<j and q divides k, both factors in the test become the identity. Suppose instead i=j>0 and q does not divide k. In the cyclic subgroup of size `q^i`, choose the q-components of a and b as `t^(−k)` and t for a generator t. Both have order `q^i` and their product with the required powers is 1. Give the other prime components any values of the prescribed orders. The direct product of these cyclic prime-power groups is cyclic of order L, and embeds in any cyclic group whose order is a multiple of L. This constructs a counterexample for that k. Taking the product of the mandatory primes satisfies all the conditions and divides every eligible k.

For orders 6 and 15 modulo 31, exponent 1 fails on (6,9) and exponent 2 fails on (6,7). Exponent 3 works on every pair of these orders. On (6,9) itself exponent 2 also succeeds. The quantifier over pairs accounts for the difference.

## Why generators exist and how many return queries suffice

In the nonzero residues of a prime field let E be the least common multiple of all element orders. Repeatedly merge commuting elements by the sufficient construction above. This produces an element of order E. Every nonzero residue is a root of `X^E−1`, so the polynomial root bound gives `p−1 ≤ E`. Each element order divides `p−1` by Lagrange's theorem, hence E equals `p−1`. This also explains how a collection of shorter orbits can supply a generator. Multiplication by an element h gives the powers of h when started at 1.

Suppose N is the known order of a cyclic group, and the only observation of an unknown element g is the Boolean answer to `g^e=1`. A generator always exists, as does an element of order N/q for each prime divisor q. Distinguishing the latter from a generator needs an exponent e divisible by N/q and not by N. The same e can do this for at most one q because the least common multiple of N/q and N/r for distinct primes q,r is N. Even an adaptive procedure must distinguish every such candidate along its accepting branch. Thus exactly as many queries as there are distinct prime factors suffice and are necessary in the worst case. The standard exponents N/q attain the bound. The SK checker additionally verifies `gᴺ=1` so it can test an arbitrary proposed order. The bound counts yes/no return queries, independently of the cost of computing a power.

Modulo 31, `17¹⁵ ≡ 30`, `17¹⁰ ≡ 25` and `17⁶ ≡ 8`. These three observations certify order 30 for a nonzero residue. Modulo 13, both 3 and 9 have order 3. Their guaranteed merge has order 3, so the test with target 12 fails, as required. If both inputs are nongenerators but their orders have least common multiple N and their unadjusted product loses a prime, N must have at least three distinct prime factors. One prime must be tied at full multiplicity for the loss, and each input must miss a different prime. Hence N≥30. The example modulo 31 attains the first possible prime modulus.

## More than two actions

For a finite cyclic group consider `∏ aᵢ^kᵢ` where the orders `mᵢ` are fixed and the weights are nonnegative integers. Let `L=lcm(mᵢ)`. For each prime power `q^t` exactly dividing L, count the indices with `q^t` dividing `mᵢ` and q not dividing `kᵢ`. A length-L result for all choices of the elements occurs exactly when **the count is odd for q=2 and equals one for every odd q**.

To see this, raise the product to L/q. Each counted index can contribute any nonzero element in additive coordinates modulo q, independently, as its q-component ranges over generators of the required order. Every other index contributes zero. Modulo 2 each counted term contributes 1. For odd q, a single nonzero term survives. With a positive even number of terms one can cancel in pairs. With an odd number at least three one can use the triple 1,1,−2 and cancel the rest in pairs. With no contributing terms the sum is zero. The other prime components can be chosen independently. For example, the product of three odd powers of a generator of an eight-element cyclic group always has order eight.

## SK and reproducibility

The fixed residues act as selectors on a finite table. An element's address consists of left and right pair projections. Its address is assigned by increasing residue, independently of multiplicative order. The multiplication table for a and the table for b are compiled from ordinary modular arithmetic. SK receives those tables and the factored order data. It computes k, returns the composite action, executes its powers and checks the order. The prime modulus, input orders and their factorizations are supplied by the host. A direct orbit walk independently checks the numerical outputs. The general proofs above use group and field arithmetic outside SK.

Run `python3 -B research/primitive_roots.py`. In cyclic groups of sizes 1 through 48, direct enumeration over elements checks 12,956 exponent classifications for 450 order profiles whose least common multiple is the group size. The three-input test checks 8,262 universal classifications in groups of sizes 4, 6, 8, 9, 12 and 15 with weights 0, 1 or 2. Two SK reducers replay 222 numerical observations including the singleton group modulo 2. The largest reading takes 88,522 of the 500,000 permitted steps.

The usual order formulas and the primitive root theorem provide the background. Conrad gives an lcm construction for commuting elements. This experiment derives the constraints imposed by keeping the first exponent fixed and requiring success over all pairs. We make no historical priority claim. [Keith Conrad, *Orders of Elements in a Group*, §6](https://kconrad.math.uconn.edu/blurbs/grouptheory/order.pdf#page=10) · [Victor Shoup, *A Computational Introduction to Number Theory and Algebra*, §§2.7, 6.5](https://shoup.net/ntb/ntb-v2.pdf#page=175)
