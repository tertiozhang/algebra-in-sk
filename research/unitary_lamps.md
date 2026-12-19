# Recovering multiplication from coprime splits and shifted squarefree lamps

[Worked example](../book/en/primes.md#unitary-lamps) · [Try a substitution](https://tertiozhang.github.io/algebra-in-sk/#numbers/unitary-lamps) · [SK experiment](unitary_lamps.py)

**Theorem.** Take the positive integers with the binary relation U of unitary divisibility. Thus U(a,b) holds if b is a times some factor coprime to a. Give each integer n the single bit L(n) saying n + 1 is squarefree. There are fixed, parameter-free first-order definitions of the usual multiplication, ordinary divisibility, addition and successor on the original elements using only U, equality and L. The same definitions tolerate any finite set of erroneous bits.

This weakens the input in [the previous definability theorem](lamp_matching.md). A complete list of the coprime splits of every element yields U by projection. Neither ordinary divisibility nor a numerical order is supplied. We work with the whole infinite structure. The definition does not give a stopping rule for an algorithm making finitely many queries.

## 1. What the unmarked order loses

A [unitary divisor](https://acta.bibl.u-szeged.hu/13936/1/math_022_fasc_003_004_223-233.pdf) retains either an entire prime-power factor or none of it. For example, the unitary divisors of 12 are 1, 3, 4, 12. The atom 4 has no level below it other than 1. The following descriptions are first-order in U.

- The bottom is 1. Atoms cover the bottom. They are the positive powers of single primes, including the primes themselves.
- Two atoms have the same underlying prime if they are equal or have no common upper bound. Indeed two different powers of one prime cannot both occur as entire factors. Call such a class a direction. Quantifying over directions means quantifying over representative atoms.
- A direction occurs in x when some atom below x belongs to it. Denote the set of occurring directions by supp(x). Coprimality is disjointness of these supports. If x and y are coprime, their least upper bound is their ordinary product. We use this partial operation only on coprime pairs.

Every permutation of directions, together with independent permutations of the positive exponents in each direction, preserves U. Conversely these are all the automorphisms, since the atoms and directions are definable and every element is determined by its constituent atoms. Interchanging the powers 2 and 4 everywhere preserves U but destroys both ordinary divisibility and multiplication. Thus the lamps do real work.

## 2. An all-on test that survives wrong lamps

Write H for a finite list of rows and D for a finite set of directions containing their supports. Define Open(H,D) as follows.

> For every b there exists t avoiding all directions in D, with some direction outside supp(b), such that every lamp L(at) for a in H is on.

The product here is the least upper bound of two coprime elements. The requirement concerning b prevents a fixed finite list of exceptional witnesses from passing. Below H consists of the atoms below a single parameter C plus one or two specified rows. D is a union of supports of named parameters, possibly with one extra direction. Membership in H and D is expressed by these formulas, with no quantification over arbitrary sets.

**Local criterion.** Open(H,D) holds exactly when, for each ordinary prime q in D, at least one unit residue of t modulo q² avoids all congruences at ≡ −1 modulo q² for a in H. Here and below the arithmetic descriptions of residues are used in the external proof.

If one direction is fully covered, any apparent success must read an erroneous bit at some at. There are only finitely many such t, so choosing b divisible by all of them rules out Open.

Conversely, fix b and choose a fresh prime outside D and supp(b). Require that it divide t. Apply the [finite pattern proof](lamp_matching.md#1-writing-an-arbitrary-finite-pattern) with all rows requested on and t coprime to the product of the primes in D. In that proof enlarge the small-prime cutoff to include the fresh prime. Its congruence is t ≡ 0 there, exactly as required. The free unit at each prime in D supplies its local condition. The remaining square tail leaves arbitrarily large solutions, which also avoid the finite error set. This proves the criterion.

## 3. Equality of remainders without having a remainder operation

Fix a direction P whose underlying prime in the proof is p. Suppose P occurs in neither x nor y. Define **EqP(x,y)** by the following test for every C avoiding P. Write R for the atoms below C and D for the union of the supports of C, x and y.

1. Check the baseline Open(R ∪ {x,y}, D). If it fails, skip this C.
2. Require that Open(R ∪ {x}, D ∪ {P}) and Open(R ∪ {y}, D ∪ {P}) have the same truth value.

This is one formula irrespective of p. Our claim is

$$
\operatorname{EqP}(x,y) \iff x\equiv y\pmod {p^2}.
$$

The baseline frees every direction in D for both subfamilies. Only P can now block the test. Equal residues remove the same unit position at P and therefore cannot be separated.

**Why the baseline matters.** At p = 3 take x = 1, y = 10 and R = {7}. The two numbers agree modulo 9. At the unrelated direction 2, the rows 1 and 7 together exclude every odd t. The rows 10 and 7 allow t = 11, giving 111 and 78, both squarefree, and the local criterion gives Open. The baseline fails. Without it these equal residues would appear different.

**Separating distinct residues.** Suppose x and y differ modulo p². There are w = p(p − 1) unit classes. Choose one fresh prime tag for each unit class except the class of x. We need each tag to obey additional conditions.

- For each q dividing xy, prescribe the same unit residue for all tags modulo q². If exactly one of x,y is a unit there, use its residue. If neither is a unit, use 1.
- Make the tags distinct, outside the support of xy and different from p. Take each tag r large enough that r(r − 1) > w + 1.

The Chinese remainder theorem combines the prescribed unit residues with the chosen unit class modulo p². [Dirichlet's theorem on primes in arithmetic progressions](https://arxiv.org/abs/0808.1408) supplies arbitrarily large primes in each resulting progression. Let C be the product of the tags. This chooses a witness for the proof, with no need for the formula to order primes or recognize which atoms are primes.

At every q dividing xy at most one unit position is excluded by the entire baseline. Even q = 2 has two positions. At each tag prime there are more positions than baseline rows. Hence the baseline passes. At p each unit multiplier a excludes exactly one unit t by at ≡ −1, and different unit classes exclude different positions. Adding x to R completes the cover. Adding y duplicates an existing class and leaves one position open. This is the desired separation.

**Cost in this particular test model.** With the baseline guaranteed for every candidate in a comparison, a fixed family R plus a single unknown row can distinguish at most one unit class from the rest by blocking. If R leaves zero or at least two positions uncovered, the answer is constant. If one remains, exactly one class completes the cover. Thus identifying an unknown among all w classes from such answers needs w − 1 queries in the worst case, even adaptively. This bound is attained on a list of representatives chosen as large distinct primes in the desired classes. Use fresh large prime tags for each missing-class test and the same ambient support for every candidate in a test. All those primes can be chosen large enough that even the entire baseline leaves a free position at each. Test all but one class. It is a bound on these one-row tests, not on arbitrary logical queries.

## 4. A coprime substitute for a repeated factor

Define **Mul(x,y,z)** by requiring, for every direction P outside the supports of x,y,z, an element u with

- u coprime to x and avoiding P,
- EqP(y,u),
- EqP(v,z), where v is the least upper bound of x and u.

If xy = z, choose u congruent to y modulo p² and congruent to 1 modulo each prime dividing x. The Chinese remainder theorem gives such a positive u. Then v = xu is available and agrees with z modulo p².

In the reverse direction, for every eligible p the two comparisons imply xy ≡ xu ≡ z modulo p². Infinitely many primes are eligible. A nonzero difference cannot be divisible by all their squares. Hence xy = z.

Ordinary divisibility now means existence of a multiplier. Substitute this formula in the [previous addition construction](lamp_matching.md#4-from-the-width-of-a-prime-to-one-formula-for-every-number), which permits the same finite errors. Addition with the bottom element gives successor. The dependencies run from U to coprime products to Open to EqP to multiplication, with no use of ordinary multiplication as an input.

## 5. Finite SK experiment

Try x = y = 5. The two supplied coprime splits give pairs (13,65) and (41,205). Compare the seven cards 5, 41, 205, 13, 65, 25 and 61.

| p | One tag per unit class, in residue order | First shared t found after removing each tag |
|---|---|---|
| 2 | 17, 7 | 3, 33 |
| 3 | 19, 11, 31, 23, 7, 17 | 8, 58, 2, 16, 32, 118 |

The human-selected tags are primes. The baseline t = 6 lights every row before excluding p. Removing tag r forces t into the single remaining position. The [search](unitary_lamps.py) scans that progression up to 200, requiring coprimality with all cards and tags. A shared t must light the other tags and all cards outside the class of r. Cards in its class are forced dark by p². The code checks every relevant square divisor and verifies these patterns. For the clean finite tables each open case thus has an explicit witness, and the missing-class argument certifies each blocked case. The local criterion justifies the infinite Open statements. The finite readings themselves are not error-correcting.

**Why contexts must be allowed to vary.** As a separate stress test, take all unordered pairs of distinct integers in 1 through 50 avoiding p. For each tag removal let R be the five remaining tags at p = 3, or the single remaining tag at p = 2. Take D to be exactly the support of the two inputs and R. For each prime q to be checked, loop over units t modulo q² and check whether all required successors escape divisibility by q² for at least one t. At p = 3 the 561 pairs give 3,366 contexts. Only 1,088 pass the baseline. Skipping the baseline would yield 23 false separations of equal residues, counted by context. With it, none are false, but 284 of the 481 unequal pairs still lack a separating context among these fixed choices. At p = 2 all 600 contexts pass and all 156 unequal pairs are separated. This checks the local criterion on a bounded domain. Failure to find a separating context in a fixed list is inconclusive.

Omit the last column per prime. An all-zero signature names the omitted class. On these seven inputs the remaining 1 + 5 columns reproduce equality modulo 4 and modulo 9. They need not do so on arbitrary inputs.

The host supplies the tested rows and the two pairs. A single 340-leaf SK term scans the pairs and takes the first whose substitute agrees with y and whose product agrees with z. With both tests, 25 selects 41. So does 61, since 61 − 25 = 36. The false candidate 65 fails because 13 differs from 5 modulo 9. This is a finite filter, with no inference of global equality from the surviving list.

Run `python3 -B research/unitary_lamps.py`. The two reducers check 147 comparisons and 735 searches including empty, singleton and reversed lists, with a peak of 2,240 contractions under a 100,000-step budget. The code also checks every subset of the two small families of class tests. The general proof is external. No priority claim is made.
