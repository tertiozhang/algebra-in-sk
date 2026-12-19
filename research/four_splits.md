# The one integer overlap table on four splits that needs fractions

[Lesson 90](../book/en/primes.md#four-splits) · [Change the counts](https://tertiozhang.github.io/algebra-in-sk/#numbers/four-splits) · [Exact solver](four_splits.py)

## The question

Keep the [previous observation model](split_overlaps.md). Each full prime-power block goes left or right in each of four labeled coprime splits. A record v lists its four choices, written below as 1 for left and 0 for right. Let C(v) list the contribution of one block to the total, the four left sizes and the six pair intersections, in that order. Its entries are 1, the four coordinates and the six products of pairs of coordinates.

Given eleven nonnegative integer counts, a fractional realization assigns nonnegative real weights to the sixteen records. A whole realization requires integer weights. The latter is precisely an actual family of splits up to naming the blocks. One may give each block a different prime.

**Known theorem.** Among integer count vectors with a fractional realization, exactly one lacks a whole realization.

$$
H=(4,\quad 2,2,2,2,\quad 1,1,1,1,1,1).
$$

This is the four-variable case of the binary marginal semigroup in [Sullivant, Normal binary graph models, Lemma 2.6](https://arxiv.org/pdf/0906.1784#page=5), where the single exception is reported by a Normaliz computation. The other three cells of each two-way table are recovered by subtraction from the two single counts and the total. We give a self-contained hand proof and a constructive solver. No priority claim is made.

## Why H fails and how to repair it

A quarter of each record realizes H. Any three splits work on four actual blocks by pairing the first block with each of the other three. To rule out four, reverse the sides of each split that omits the first block. This preserves H since each other left side has size two and loses one shared block while gaining one. Now four different partners are needed and only three exist.

Two constructions suffice for the proof. For any record v,

- H + C(v) has a five-block realization,
- 2H − C(v) has a seven-block realization.

For v = 0000, take 1111 and the four singletons for the first construction. For the second take all eight even records except 0000. Before removing 0000 each position occurs four times and each pair twice. For general v exchange left and right in all positions where v is 1. Such an exchange acts linearly on the counts. For example reversing A sends its size to N − A and its overlap with B to B − AB. It fixes H and sends C(0000) to C(v). These operations adjust target counts and may rearrange every block.

## A hand proof for every total

**1. Five free parameters.** Write x(v) for the weights of a fractional solution. There is an integer solution b to the same linear equations if negative entries are allowed. Put the pair counts on records with exactly two ones. Fill the singleton records from the remaining single counts and the empty record from the remaining total. This triangular construction also shows that the eleven equations are independent.

Their kernel therefore has dimension five. A basis is given by parity times the constant and the four coordinates. Indeed each equation tests a monomial of degree at most two. Multiplying by one more coordinate leaves at least one unused position over which the alternating signs cancel. The five functions are independent by evaluation at zero and the four singletons. Thus

$$
x(v)=b(v)+(-1)^{|v|}(a_0+a_1v_1+a_2v_2+a_3v_3+a_4v_4).
$$

Choose a nonnegative solution with as few positive entries as possible. Among its zero records we can select five affinely independent ones. Otherwise a nonzero affine form vanishes on every zero record. Its signed version is a kernel direction, with both signs since its sum is zero. Move along it until one more weight vanishes. This contradicts the choice.

**2. Only denominators 1, 2 and 3.** At the five selected zeros the affine form takes integer values. Its coefficient matrix M has rows (1,v). Let d be its absolute determinant. Replace each of the last four columns by twice itself minus the first column. The determinant grows by 16 in absolute value, and every new entry is ±1. The volume is at most the product of the row lengths, since orthogonal projection in successive volume calculations can only shorten them. Thus

$$
1\le d\le 5^{5/2}/16<4.
$$

By the integer adjugate formula all five coefficients have denominator dividing d. If they are integral we are done. Otherwise remove the integer parts ⌊x(v)⌋ of the nonnegative weights and examine the fractional residues. There is a nonzero affine form f modulo d with

$$
x(v)-\lfloor x(v)\rfloor =
\frac{[(-1)^{|v|} f(v)]_d}{d},
$$

where brackets denote the least nonnegative residue. The zero set of f contains those five affinely independent vertices.

**3. Halves.** Modulo 2, f is a parity condition on a selection of coordinates, possibly complemented. At least three coordinates must participate. A single coordinate fixed to one value confines the zeros to a hyperplane. Two coordinates force equality or complementarity, again a hyperplane. A nonzero constant has no zeros.

Consequently the eight nonzero residues give weight one half to a parity class involving at least three positions. After fixing any two positions there is still an unused participating coordinate, so exactly half of their completions belong to the class. The residual counts are H.

**4. Thirds.** Modulo 3 each nonzero slope is ±1. By reversing selected coordinates we can put the zero condition in the form “the number of ones in j selected positions is congruent to r modulo 3.” Reversing also changes the overall parity sign when an odd number of coordinates is reversed. We allow either overall sign below.

For j ≤ 3 the allowed levels in those positions form either a single level or, for j = 3, the two vertices 000 and 111. Neither spans the required affine dimension, even with the unused coordinates free. Hence j = 4. Level 2 alone also fails. The possibilities left are levels 0 and 3 or levels 1 and 4. Reversing all four interchanges them. We may therefore take f(v) equal to the number of ones up to overall sign.

| Number of ones | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Number of records | 1 | 4 | 6 | 4 | 1 |
| Fractional weight, first sign | 0 | 2/3 | 2/3 | 0 | 1/3 |
| Fractional weight, other sign | 0 | 1/3 | 1/3 | 0 | 2/3 |

For the first sign the total is 7, every single count is 3 and every pair count is 1. This is 2H − C(1111). For the other sign the counts are H. Undo the reversals to obtain 2H − C(v) for some v or H.

**5. Finish.** A seven-block remainder is repaired directly. If the remainder is H and the integer parts include any record v, take one copy of it and repair H + C(v) using the five-block construction. Put all untouched integer parts back. Only H itself can be left without a whole realization.

## Exact algorithm and SK scope

The host enumerates the 4,368 ways to choose five zero records. It skips singular systems, precomputes integer adjugates and stops at the first nonnegative solution. This search size is independent of the total. Integer arithmetic costs still depend on the input length. Failure of every chart certifies that even fractions cannot work. For example three blocks cannot support four disjoint singletons, since their total required mass is four.

Run `python3 -B research/four_splits.py`. There are 2,672, 320 and 16 nonsingular choices with determinants of absolute value 1, 2 and 3 respectively. The test enumerates all 352 nonzero coefficient residues compatible with these choices. It also excludes H by inspecting all 3,876 multisets of four records.

The SK part uses the previous overlap reader. Reversing positions of every record is a 76-leaf term. Its two templates and 16 possible instructions give 32 constructions, each checked on all eleven counts. To replay the small impossibility proof, orient all splits to include block zero and rename the first two distinct partners 1 and 2. Only nine choices for the last two partners remain. SK checks all six pairs on each. The two reducers agree on 406 readings, with a peak of 1,550 contractions under a 50,000-step bound. The general kernel and determinant arguments above are external reasoning.

## Why no fixed local check can suffice with more splits

Take n = 4, 8, 16, … blocks and n splits. Require each left side to have n/2 blocks and every pair to share n/4. All proper subsets of the splits can be realized simultaneously within each subset. The full set cannot. The uniform fractional assignment of n/2ⁿ to each record always works. This is a separate family of examples in growing dimension, consistent with the uniqueness statement for exactly four splits.

Write each split as a column of plus and minus ones. Each column is perpendicular to the constant column. Two split columns are perpendicular because all four joint choices occur n/4 times. We cannot have n + 1 mutually perpendicular nonzero columns in n dimensions.

For the matching construction start with the one-entry matrix (1). Double the matrix by placing four copies in a square and negating just the lower right copy. Orthogonality is preserved by direct multiplication. Its first column is constant. The remaining n − 1 columns realize all requirements after any one split is dropped. Smaller selections follow by restriction. Thus tests that inspect only a fixed number of splits at a time cannot suffice in general.

This is the classical orthogonal-array argument and [Sylvester construction](https://rcin.org.pl/impan/Content/115436/PDF/WA35_140256_11371-2_Art96.pdf). See also [Rao’s work on orthogonal arrays](https://doi.org/10.2307/2983576). In a separate check outside the default suite we doubled through order 128, verified every pair, and replayed all 154 single and pair readings at orders 4, 8 and 16 through SK, with a peak of 3,104 contractions.
