# Numerical semigroups from one row of carries

Suppose a set of positive step sizes has greatest common divisor 1. Starting at zero, take any finite number of steps, with repetitions allowed. The reachable set S is a numerical semigroup. Fix a reachable m ≥ 2. We will recover S and its addition from a row of m carries. Reading that row in reverse also detects whether exactly half of the numbers through the last gap are reachable.

## First reachable values

Let wᵢ be the least reachable number in residue class i modulo m, with w₀ = 0. Every class has a representative. The generators span the cyclic group of residues, and each generator’s negative residue is a nonnegative multiple of its own residue. Shortest paths from 0 on this finite graph, using the positive step sizes as edge weights, give the wᵢ. Every reachable number has a unique form wᵢ + mq for q ≥ 0. Conversely every such number is reachable because m is an allowed sum.

These representatives form the Apéry set. The number of gaps is g = Σᵢ⌊wᵢ/m⌋. Write W = maxᵢ wᵢ = wₚ. The largest gap is F = W − m, by taking the position immediately below each row start. For S equal to all natural numbers use the convention F = −1. Statements about a nonempty interval [0,F] assume at least one gap. If the steps have a common factor greater than one there are infinitely many gaps in the natural numbers. For the classical formulas and the reflection characterization of symmetric numerical semigroups, see [Selmer](https://doi.org/10.1515/crll.1977.293-294.1) and [García-Marco, Ramírez Alfonsín and Rødseth, §2](https://arxiv.org/pdf/1601.07337).

## Reconstructing addition

Use residue indices modulo m throughout. Define c(i,j) by

```text
wᵢ + wⱼ = wᵢ₊ⱼ + m c(i,j).
```

Each c(i,j) is a nonnegative integer by closure and minimality of the row start. Addition on pairs sends (i,q), (j,t) to (i+j mod m, q+t+c(i,j)). Let bᵢ = c(1,i), with b₀ = 0. Let B be the sum of one period of b and Pᵢ the sum of its first i entries. Following the row starts once around gives wᵢ₊₁ − wᵢ = w₁ − m bᵢ, including the step back to w₀. Summing gives w₁ = B. It follows that

```text
wᵢ = iB − mPᵢ
c(i,j) = bⱼ + bⱼ₊₁ + … + bⱼ₊ᵢ₋₁ − Pᵢ.
```

The second formula compares two paths of i consecutive steps, one starting at j and one starting at 0. For i = 0 both sums are empty. For example, the row [0,2,1,6] gives c(2,2) = (1+6)−(0+2) = 5 and w₂ = 10. Thus 10 + 10 lands five turns above the start of row 0.

**Converse, with fixed residue labels.** Start with an abstract integer table whose row and column 0 are zero. Associativity of addition on pairs demands

```text
c(i,j) + c(i+j,k) = c(j,k) + c(i,j+k).
```

Substitution of (1,i,j) forces c(i+1,j) − c(i,j) = bᵢ₊ⱼ − bᵢ. Starting at row 0 gives exactly the window formula. Conversely, for any integer word with b₀ = 0, the proposed wᵢ have cyclic differences B − mbᵢ. Telescoping shows m c(i,j) = wᵢ + wⱼ − wᵢ₊ⱼ. This identity gives associativity and commutativity, including before any sign constraint is imposed.

The window differences must all be nonnegative for addition on nonnegative levels to close. Summing c(i,j) over j gives iB − mPᵢ = wᵢ, so all row starts are then nonnegative as well. To keep i as the *ordinary residue* of wᵢ, require B ≡ 1 (mod m). Under these two conditions the rows wᵢ + mℕ are disjoint, contain 0 and m, cover every sufficiently large natural number, and are closed under addition. Their minima are exactly the proposed wᵢ. Conversely, every numerical semigroup with this chosen m produces such a word. The chosen m need not be the smallest positive element. Treating residues up to relabelling would give a different counting question. For the related polyhedral description using Apéry representatives, see [Kaplan and O’Neill](https://arxiv.org/abs/1912.03741).

## When does reversing the carry row preserve it?

For a proper numerical semigroup pair the positions n and F−n for 0 ≤ n ≤ F. They cannot both be reachable, since their sum would then be reachable. An unpaired gap is a position for which both numbers are gaps. Write δᵢ = c(i,p−i), so wᵢ + wₚ₋ᵢ = W + mδᵢ. The unpaired gaps in row i are precisely

```text
wᵢ − mt,       1 ≤ t ≤ δᵢ.
```

Indeed any gap in row i has this form with t positive. Its mirror is wₚ₋ᵢ − m(δᵢ+1−t). Both are below their respective row starts exactly in the indicated range. Both are nonnegative there because wᵢ and wₚ₋ᵢ are at most W, hence mδᵢ is at most either of them. This counts positions individually, even when n is its own mirror. Every one of the F+1−g reachable positions has a distinct gap as its mirror. The number of unpaired gaps is therefore Σᵢδᵢ = 2g−F−1.

Exactly half of [0,F] is reachable if and only if all δᵢ vanish, equivalently wᵢ + wₚ₋ᵢ = W for every i. Taking consecutive differences of this sum gives m(bₚ₋₁₋ᵢ − bᵢ). Thus the carry word in a symmetric semigroup satisfies bᵢ = bₚ₋₁₋ᵢ at every position.

Conversely, suppose bᵢ = bₛ₋ᵢ for every i and some s. Then wᵢ + wₛ₊₁₋ᵢ is constant. Its value at i = 0 is wₛ₊₁. All row starts are nonnegative, so this start is at least as large as every other. Their distinct residues make the maximum unique. Hence s+1 = p modulo m and all δᵢ vanish. **Some cyclic rotation of the reversed word matches the original exactly when the semigroup is symmetric.** The SK test needs only m and the cyclic row. It does not need F.

For steps 4, 9, 10, 15 the row is [0,2,1,6]. The last gap is 11. Both 5 and 6 are gaps and only five of the twelve positions are reachable. For steps 4, 6, 9 the row is [0,3,0,6]. Its reverse matches after one left rotation. The last gap is still 11, and six of the twelve positions are reachable. Steps 3, 4, 5 illustrate a self-mirror gap at 1 when F = 2.

## What was searched and what runs in SK?

The fixed representation and formulas above were chosen by hand. A host search exhausts carry words with 0 ≤ c(i,j) ≤ H by checking that each cyclic window of length i has sum between Pᵢ and Pᵢ+H. At m = 4, H = 2 a separate enumeration of all 19,683 normalized tables agrees exactly with the 27-word search. Eleven tables satisfy associativity, and two realize the given ordinary residue labels. Their rows and starts are [0,0,0,1] → [0,1,2,3] and [0,2,1,2] → [0,5,2,3]. At m = 8, H = 3 the word search checks 16,384 candidates and retains 304 associative tables, including 42 with fixed ordinary labels. These are counts of bounded tables in the given coordinates.

A separate coin recurrence checks 30,959 membership questions over 1,968 generator sets, as well as the gap counts, the unpaired gaps and the reflection axes. Two SK reducers agree on 116 observations for the three displayed step sets. The objects passed between SK operators are a cyclic stream of Church numerals and pairs of Church numerals. Equality of a numeric reading means its action on fresh symbols f and x is the expected iteration. `Join` returns another pair in this representation. `Sym` consumes only finitely many entries of the stream. Finding the Apéry set from the steps and searching for bounded carry words take place in Python. The general conclusions follow from the proofs above. We use these deductions as an executable presentation of established numerical-semigroup mathematics and make no literature priority claim.

[Run the experiment](semigroup_carries.py) · [Beginner lesson](../book/en/natural-numbers.md#which-additions-fit-in-one-row-of-carries) · [Interactive calculations](https://tertiozhang.github.io/algebra-in-sk/#numbers/semigroup-carries)
