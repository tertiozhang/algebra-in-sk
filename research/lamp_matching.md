# Defining addition and multiplication from divisibility and a shifted squarefree predicate

[Two keys and two doors](../book/en/primes.md#lamp-matching) · [Try all 16 patterns](https://tertiozhang.github.io/algebra-in-sk/#numbers/lamp-matching) · [Finite SK verifier](lamp_matching.py)

**Theorem.** On the positive integers, let L(n) say that n + 1 is squarefree. In the language consisting of divisibility, equality and L, there are fixed parameter-free first-order formulas for the graphs of ordinary multiplication and addition on the original elements. The same formulas work if finitely many values of L are reversed, at arbitrary positions.

The [previous width argument](successor_lamps.md) gave a different definition for each fixed prime assuming multiplication. Here we first recover multiplication. Then a way to compare finite sets lets us turn the variable number of conditions in that argument into a fixed formula.

Throughout, “finite” in a proof about integers is ordinary external finiteness. Whenever the formula needs to **test** that the solutions of a formula F(t) are finite, use

$$
\operatorname{Fin}(F) \iff \exists b\,\forall t\,(F(t)\Rightarrow t\mid b).
$$

A finite set has a common multiple, even the empty set, and every positive b has only finitely many divisors. The notation is a template for substituting the indicated formula F with fresh bound variables. We never quantify over predicates.

## 1. Writing an arbitrary finite pattern

For distinct positive addresses a in A, prescribe one bit per address. There are arbitrarily large positive c such that L(ca) returns exactly those bits.

We also need a restricted version. Require c coprime to a given M. It suffices that for each prime q dividing M some unit residue u modulo q² avoids q² dividing ua + 1 for all addresses requested on. The unrestricted case takes M = 1.

**Proof.** First use the uncorrupted predicate. Write H for addresses requested on. Choose Y > 2|H| larger than M, every address and 1.

- For each prime q ≤ Y dividing M choose the allowed unit u and impose c ≡ u modulo q².
- For each other prime q ≤ Y impose c ≡ 0 modulo q.
- For each address b requested off, choose a different prime r > Y. Impose cb ≡ −1 modulo r². This is possible since r > b. No a in H is forced off there, since r does not divide a − b.

Combine the conditions by the Chinese remainder theorem into a positive progression c = c₀ + Dj, with D the product of the moduli. For a in H and any remaining prime q > Y, the condition q² dividing ca + 1 rules out at most N/q² + 1 of the indices 0 ≤ j < N. Indeed q does not divide D or a. Only q up to a constant times √N enter. The total loss is at most

$$
|H|N\sum_{h>Y}h^{-2} + O_{A,D,c_0}(\sqrt N)
\le |H|N/Y + O_{A,D,c_0}(\sqrt N).
$$

Thus infinitely many indices survive. For empty H the progression alone suffices. Taking c arbitrarily large also avoids every altered bit in any fixed finite error set. This proves the pattern claim.

**Why the restriction matters.** On addresses 1 and 3 no odd c lights both in the uncorrupted structure. One successor is a multiple of 4. A proof that simply replaces every product by a least common multiple would fail here.

## 2. Multiplication before any use of multiplication in the formula

The bottom of the divisibility order is 1. Primes are the elements covering 1. “Coprime” means having only 1 as a common divisor. The least common multiple is the least upper bound in this order, so all these notions already have first-order definitions.

For prime p let R(p,x) consist of the divisors d of x other than 1 whose only prime divisor is p. Externally these are p, p², … through the last power dividing x. This description of R in the language of divisibility does not use a power function. Write T(u) for the prime divisors of u. Any finite set of primes can serve as T(u), including the empty set T(1).

For two definable sets X and Y and a formula E(d,r), write **Pair(X,Y,E)** for the conjunction

- for every d in X there exists exactly one r in Y with E(d,r),
- for every r in Y there exists exactly one d in X with E(d,r).

Here “exactly one” expands as existence plus equality of any two witnesses. These bounded quantifiers simply stand for first-order quantifiers with membership conditions.

Define **Fit(p,x,u)** by requiring that p does not divide u and that there exists c coprime to both p and u such that

$$
\operatorname{Pair}\big(R(p,x), T(u),\, L(\operatorname{lcm}(c,d,r))\big).
$$

The variables d and r in the lamp test are the two endpoints. Fit implies that the number of tags in T(u) equals the exponent of p in x. Conversely, for any equally numerous set of sufficiently large prime tags, Fit holds. To see this, the addresses dr for powers d and tags r are distinct by unique factorization. Prescribe a bijection on this grid, with every other cell off. Apply section 1 with M equal to p times the product of the tags. At p every address is divisible by p. At a tag prime r each required light excludes at most one unit residue. Choosing tags large enough that r(r − 1) exceeds the number of required lights leaves a unit residue free. The resulting c is coprime to all the rows and columns, so the least common multiple in the test really is cdr. Empty grids cause no difficulty.

The fixed formula **Mul(x,y,z)** now says that for every prime p there exist coprime u,v for which

$$
\operatorname{Fit}(p,x,u)\ \land\
\operatorname{Fit}(p,y,v)\ \land\
\operatorname{Fit}(p,z,\operatorname{lcm}(u,v)).
$$

The tags are disjoint and the third set is their union. Soundness follows by adding the exponents at each prime. For completeness choose two sufficiently large disjoint tag sets of the required sizes for each p and apply the lemma three times with independent lamp codes. If p divides none of the inputs take u = v = 1. The size threshold is only used in the existence proof. The formula never compares numerical magnitudes.

For instance at p = 2 in 2 × 2 = 4 use tags 11 and 13, with individual codes 1 and 3. The joint code 1 tests the successors 23, 27, 45, 53 and gives a diagonal matching. Code 3 on the joint grid lights all four cells and fails uniqueness.

## 3. Finite sets and cardinal arithmetic

From now on a product in a formula abbreviates a fresh variable constrained by Mul. The multiplication just proved is essential here.

**Set codes.** Every pair of numbers (b,c) specifies the finite set of a such that a divides b and L(ca) holds. Every finite set is represented. Choose b a common multiple and apply section 1 to all its divisors with the desired membership pattern. Existentially choosing a finite set therefore takes two ordinary number variables.

**Comparing sizes.** For finite definable sets X and Y, write Eq(X,Y) if there is a prime tag set T(u) whose members divide no element of X or Y, and there are two codes c and d with

$$
\operatorname{Pair}(X,T(u),L(cxr))\ \land\
\operatorname{Pair}(Y,T(u),L(dyr)).
$$

Here x,r and y,r are the respective endpoints. This implies equal cardinality. Conversely take sufficiently many fresh primes. The products xr are distinct for distinct pairs because a tag divides no x. The same holds for yr. Apply section 1 separately to the two grids. The intermediate tags prevent collisions such as 2 × 6 = 3 × 4.

Use the following fixed abbreviations for cardinal operations on finite sets.

- Sum(X,Y,Z) chooses two disjoint prime sets U,V equinumerous with X,Y and requires Eq(U ∪ V,Z).
- Times(X,Y,Z) makes the same choices and requires Eq({uv with u in U and v in V},Z). Unique factorization and disjointness make each pair count once.

Disjointness, union and the displayed product set use ordinary membership formulas. Every auxiliary prime set is quantified by its single support code. No sum or product of cardinalities occurs as a primitive of the language.

## 4. From the width of a prime to one formula for every number

For prime p and a coded finite family A, define Block(p,A) by applying Fin to the condition on t

$$
p\nmid t \quad\land\quad \forall a\in A\ L(at).
$$

Call the family essential if it blocks but removing any single a makes it cease to block. Removal just adds an inequality in the membership test.

By the [cover and sieve proof](successor_lamps.md), before any lamp errors, either there are no solutions or there are infinitely many. Blocking means that the multipliers cover all unit residues modulo p². Each multiplier covers at most one, so every essential family has exactly p(p − 1) members and such families exist. Finitely many wrong lamps change only finitely many t for each finite A. Thus the identical characterization holds with the Fin test.

For a finite set X define **PrimeSize(p,X)** to require p prime and the existence of an essential family A and an element h in X such that

$$
\operatorname{Times}(X,X\setminus\{h\},A).
$$

Since m(m − 1) is strictly increasing on positive integers, this identifies exactly the sets of size p. No variable-length tuple of multipliers is needed.

To define **Size(n,X)** choose a finite set U of prime tags coprime to n and a code c for a table. For each divisor d of n abbreviate the membership formula for a row by

$$
X_d = \{r\in U : L(cdr)\}.
$$

Require the following three conditions.

1. The row at 1 is a singleton.
2. For every d dividing n and every prime p such that dp divides n, there exists a finite set P with PrimeSize(p,P) and Times(X_d,P,X_{dp}).
3. Eq(X_n,X) holds.

Induction along divisor chains forces each row to have exactly d members. Conversely, choose n fresh prime tags and choose any d of them for each row d. All addresses dr are distinct because the tags do not divide n. Section 1 supplies one code for this entire table. This also works for n = 1.

Finally **Add(x,y,z)** chooses three finite sets X,Y,Z and requires Size(x,X), Size(y,Y), Size(z,Z) and Sum(X,Y,Z). This is exactly x + y = z. Setting the second argument to the bottom element defines successor.

Every abbreviation depends only on earlier ones. In particular Size quantifies over divisors simultaneously, without calling itself. Expanding these templates gives fixed finite first-order formulas on the original domain, independent of the input numbers and of the finite set of errors.

For a composite example take n = 6, U = {7, 11, 13, 17, 19, 23} and c = 21053 with no errors. The four rows at d = 1, 2, 3, 6 are {17}, {7, 17}, {7, 19, 23} and U. Check each entry by testing cdr + 1 for square divisors. Both divisor chains through 2 and 3 lead to the same final size. The intermediate sets need not be nested.

## 5. What was verified and what was proved

The proof and SK verifier are human constructions. The [program](lamp_matching.py) sieves candidate codes by arithmetic progressions, retaining the first witness for each pattern in the two-by-two example. It checks these against an independent direct square-divisor test. The last of 16 patterns first appears at 4,867. A bound of 4,866 would leave one unresolved. The two matchings first occur at 1 and 23.

The fixed SK term takes rows and column selectors as Church lists. It checks both directions of Pair. Each scan tracks zero, one or at least two hits. Both empty lists pass. A nonempty side facing an empty side fails. Two reducers agree for all 689 Boolean matrices with 0 through 3 rows and columns. Exactly 10 pass, namely the empty matching and the permutations of sizes 1 through 3. The peak was 2,032 contractions within 100,000 per case. Reproduce with `python3 -B research/lamp_matching.py`.

The host supplies lamp readings and searches finite codes. SK checks the matrix. The theorem about unbounded quantifiers is an external proof. First-order definability alone gives no finite-query procedure for evaluating these formulas on a black box.

For comparison, [our factorial marks](factorial_marks.md) also fix every name but do not suffice for uniform definability over divisibility. [Robinson, `1](https://www.math.umd.edu/~laskow/713/Spring17/juliarobinson.pdf#page=3) defines addition given multiplication and the full successor function. For the classical power-free pattern context see [Mirsky](https://doi.org/10.1112/plms/s2-50.7.497). The argument here does not assume a successor function in its language and makes no claim of priority.
