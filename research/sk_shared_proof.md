# Eleven equations determine a common proof on 1,025 positions

[Code](sk_shared_proof.py) · [A short proof of a rotation](sk_proof_rotation.md) · [How to check a pairing](sk_matching.md)

## What is unknown?

Each row contains two sums of the same length. Every summand is either x or y. Seek a **single list of deletion positions** which pairs equal letters in every row simultaneously. It is a permutation of the summand positions, represented by ranks in the shrinking negative list. There can be many SK expressions for the same list. We ask for uniqueness of the list. If the equations allow different permutations, their separate truth does not settle this question.

For example, `xy = xy` and `xy = yx` are both true when words stand for sums. The first requires the identity permutation and the second requires an exchange. There is no common pairing. The identity of the polynomial sums and the choice of proof are different constraints.

## A complete solution for this grammar

Stack the left sides in order and do the same on the right. A possible partner is now a **whole column** with the same sequence of letters. A shared proof exists precisely when both column multisets coincide. If the common multiplicities are $m_c$, the number of proofs as rank lists is $\prod_c m_c!$. Indeed each column class can be paired independently in any order. In particular a solution is unique just when all the columns on each side are distinct and their two sets agree.

The host solver groups the negative columns into queues and takes the first remaining equal column. A Fenwick tree converts each original index into a position among the surviving entries. It never enumerates permutations. For r rows of width N, building and hashing the columns costs expected $O(rN)$ operations, and updating and reading the positions costs $O(N\log N)$. This excludes large-integer arithmetic for the optional count.

## Finding the same solution inside SK

Represent a column by the squarefree monomial $\prod_{i:\,\text{letter at row }i=y}a_i$ in fresh commuting variables, one per row. Use 1 for the empty product. Different columns give different exponent vectors. Replace each positive or negative position by that monomial, preserving order, and take the corresponding two sums. This is a **new equation encoding the proof constraint**. It is not an algebraic assertion that x and y are 1 or variables named $a_i$.

For the two incompatible rows above the new equation reads $1+a_0a_1=a_1+a_0$. It fails. In general the proof of the multiset test implies that a pairing for the new equation is exactly a shared pairing. The host only encodes the columns and brackets the sums. The [closed SK producer and checker](sk_matching.md) receive the combined expression without any proposed permutation. The checker consumes the generated ranks in SK. A second run reads the ranks out for comparison to the independent solver. Neither program is told that a rotation will be the answer.

## Why exactly eleven?

With r two-letter rows there can be at most $2^r$ different column signatures. If two columns have the same signature, any valid permutation can be changed by swapping their assignments. Thus $N$ positions require at least $\lceil\log_2 N\rceil$ rows to force uniqueness. With unrestricted two-letter probes this is attained for any prescribed permutation by labeling the positions with distinct signatures and permuting the columns accordingly.

For $N=2^k+1$ we can attain the bound even with the special equations `w x = x w` and balanced w. Choose k rows for which the n letters of w, read vertically, give all words of length k exactly once. Each row is balanced. The leading x on the right collides only with the all-x column. One more row, formed by swapping x and y throughout the first w, is balanced and breaks this last tie. The leading x stays fixed. The only common rank list is n ones followed by zero. All other words of that length admit this same pairing by the [rotation argument](sk_proof_rotation.md). The first k rows alone admit exactly two pairings.

This constructs probes using knowledge of the family. The solver is given only the rows. The count eleven is for determining a common permutation of 1,025 positions from two-letter rows. It is not a lower bound on the number of ordinary examples needed to prove commutativity.

## What ran

For $k=10$ the separate host solver found one rank list. A second method inside SK found and checked the same list from the fused equation. For a separate replay on the original eleven equations, form a conjunction of their checkers with `Both = [u v c] u c (v c) False`. Supply the **same 80-leaf closed proof** once as c. The program can use its argument many times. In tree reduction these uses do not automatically share evaluation. The 80 leaves exclude the eleven inputs and their checking program.

| Positions | Rows | Fused SK generation and readback | Fused SK generation and check | Checking the shared proof on the original rows |
|---|---:|---:|---:|---:|
| 17 | 5 | 41,994 | 76,748 | 50,717 |
| 65 | 7 | 284,778 | 532,342 | 272,771 |
| 1,025 | 11 | 11,471,022 | 21,313,838 | 6,769,919 |

Each column measures a separate computation in S/K steps. The fused search constructs a list of positions. Its conversion to the short repeated program uses the externally proved pattern. Discovering that compression inside SK is a further question.

Run `python3 -B research/sk_shared_proof.py` for all 4,096 two-equation systems of width three against permutation enumeration, planted permutations of width five, incompatible examples and larger rotations. Use `python3 -B research/sk_shared_proof.py --power 10` for the largest joint replay. The native workspace ran out while checking the fused equation at 257 positions. That returned unknown. The command selects the independent Python reducers for powers 8 through 10 by default. Explicit `SK_ENGINE` choices are honored. This changes the reducer, not the equations or the single-contraction convention.

## A shorter common proof

The 80 leaves give a simple uniform bound for the family. For this particular size, use another numeral for ten. If `Two = NEXT I` and `Three = NEXT Two`, then `Two Three` iterates the tripling of a function twice and so represents nine. Thus `NEXT (Two Three)` represents ten in 26 leaves instead of 48. Applying ten to Two gives 1,024 in either case. The two descriptions are interchangeable **at this interface**.

| Proof | Leaves | Steps for eleven checks |
|---|---:|---:|
| Ordinary ten | 80 | 6,769,919 |
| Successor of nine by exponentiation | 58 | 6,774,671 |

The shorter description costs an extra 432 steps per use and 4,752 overall. This is the result of replaying the same conjunction, without allowing the checker to look at how ten was constructed. No claim of a shortest possible program is made.

Run this from `research/` using `SK_ENGINE=python python3 -B`.

```python
from natural_numbers import I, K, NEXT, S, app, numeral
from sk_proof_compile import join, numeric, one, read, repeat
from sk_shared_proof import expression, probes, program, together

two, three = numeral(2), numeral(3)
ten = (NEXT, (two, three))
power = numeric(1024, (ten, two))
p = join(repeat(1024, power, one(numeric(1, I))), one(numeric(0, (S, K))))
assert p.size == 58 and read(p.term, (1,)*1024+(0,)) == p.work
checks = [program(expression(a), expression(b))[1] for a,b in probes(10)]
print(p.size, together(checks, p.term))
```
