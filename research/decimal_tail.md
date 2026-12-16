# Fixed decimal output, variable input base

[Program](decimal_tail.py) · [Try a suffix](https://tertiozhang.github.io/algebra-in-sk/#numbers/decimal-tail) · [中文](../book/zh/natural-numbers.md#decimal-tail) · [English](../book/en/natural-numbers.md#decimal-tail)

Let F(n) be the **last nonzero decimal digit of n!**. Read the input
most significant digit first and output once at the end. The input base b
can vary. We allow leading zeroes and interpret the empty prefix as zero.

* Base five needs exactly 18 states. This machine is known, see
  [David Wilson's 2010 minimal automaton](https://oeis.org/A008904/a008904a.txt).
  Here we derive arithmetic updates and implement them in SK.
* A fixed finite number of states suffices precisely for powers of five.
  See [Cobham's base-dependence theorem](https://research.ibm.com/publications/on-the-base-dependence-of-sets-of-numbers-recognizable-by-finite-automata)
  for the general setting. Below we give an elementary argument with an
  explicit distinguishing suffix and quantitative bounds. No priority claim.
* For decimal input with exactly k digits still to come, the number of
  distinct possible answer tables grows as Θ(2ᵏ). This measures information
  about a prefix, not the execution space of a particular SK interpreter.

## Why 18?

Write D(n) = F(n) modulo 5. There are strictly more twos than fives in n!
for n ≥ 2, by comparing the sums of the floors at powers of two and five.
Consequently F(0) = F(1) = 1 and thereafter F is the unique even digit
among 2,4,6,8 representing D. Remove all factors of five from n! as in
[the previous experiment](factorial_unit.md), then remove the same number
of twos. For n = 5q+r the five-adic valuation is q plus that of q!.
Each full group contributes −1 from the four nonmultiples of five.
Since −1/2 ≡ 2 modulo 5, we get

    D(5q+r) = D(q) · 2^q · r!   mod 5,     0 ≤ r < 5.

Store u = D(q), v = 2^q mod 5 and a tag for zero, one, or at least two.
On digit r, update u to uv r! and v to v 2ʳ modulo 5 (2⁴ ≡ 1).
An old positive input always becomes at least two. From zero only 0 and 1
need special tags. Hence at most 16 ordinary and two exceptional states.

For a lower bound observe the pair (F(n),F(5n)), i.e. stop now or append
a zero. For n ≥ 2 these answers give u and uv modulo 5 and recover both
stored units. The table gives one n for every pair of residues (u,v).

| u \ v | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| 1 | 12 | 17 | 3 | 46 |
| 2 | 8 | 5 | 19 | 2 |
| 3 | 16 | 9 | 11 | 10 |
| 4 | 4 | 21 | 7 | 26 |

The two exceptional pairs (1,1) and (1,2) are distinct from all of these.
Thus the upper bound is tight. For base 5ˢ group the input into s-digit
base-five instructions per symbol, padding the first group as needed.
This gives an upper bound of 18, without asserting minimality in other bases.

## A constructive separation bound

Write b = 5ᵃm with 5 not dividing m. Define W_b(k) as the number of distinct
vectors

    ( F(bᵏ x + t) : 0 ≤ t < bᵏ ),   over all nonnegative prefixes x.

The suffix t has exactly k places, padded on the left. A single machine
for all lengths needs at least W_b(k) states for every k. Set h = ak and
A = mᵏ. We show

    5^floor(log₅ A) ≤ W_b(k) ≤ 16 · 5^ceil(log₅ A) + 1.

**Lower bound.** For two different prefixes x,y write j = v₅(|x−y|).
Whenever A ≥ 5ʲ⁺¹ we can separate them. Choose c from 1,2,3 so that

    s = (c·5ʲ − Ax) mod 5ʲ⁺¹

is nonzero and Ay+s is not divisible by 5ʲ⁺¹. At most one choice violates
each requirement. Thus 0 < s < A. Put t = 5ʰs. Both N = bᵏx+t and
M = bᵏy+t have exact five-adic valuation h+j. Their stripped residues
after dividing out that power of five differ modulo 5. The ratio

    D(N)/D(N−1) = (N/5^(h+j)) · 2^(−h−j)   mod 5

therefore differs from the ratio at M. The denominator in the field is
nonzero. At least one of t−1 and t separates the prefixes. This is the
algorithm in `witness`. Taking 5^floor(log₅ A) consecutive prefixes proves
the bound. If m > 1 any distinct prefixes eventually separate.

**Upper bound.** The recurrence iterated through h base-five places gives

    D(5ʰq+r) = D(q) · 2^(h q) · D(r)  mod 5,    0 ≤ r < 5ʰ.

Indeed the contributions of q in the h exponents are q,5q,…,5ʰ⁻¹q,
all equal modulo 4. This phase matters. For example D(42) = D(112),
yet F(210) ≠ F(560).

For x ≥ 1 and k ≥ 1, write t = 5ʰs+r. We need only the A consecutive
values of T(q) = D(q) 2^(h q) starting at q = Ax. All resulting integers
are at least two, so their residues determine their digits. Put L = 5ʲ
for the smallest power of five at least A. An aligned block has the form

    T(Ly+i) = [ D(y) · 2^((j+h)y) ] · [ D(i) · 2^(h i) ]  mod 5,  0 ≤ i < L.

Only the first bracket depends on y, and takes at most four values. A
window of length A crosses at most two such blocks. An offset in 0,…,L−1
and two factors suffice. Add one vector for x = 0. At k = 0 the bound
holds directly since F takes five values.

For b=10 this gives 2ᵏ/5 ≤ W₁₀(k) ≤ 80·2ᵏ+1. Encoding just the answer
table identity at this cut costs k+O(1) bits in the worst case. The bound
does not give a streaming algorithm that knows k, nor does it rule out
base conversion or computation with unbounded storage.

## A delayed distinction

For decimal prefixes x > 0 and k ≥ 1, all suffixes in a group
`t = 5ʰs+r` share a common nonzero multiplier D(r), here h=k. Comparing
two prefixes at r=0 therefore decides equality throughout that group.
At k=0 compare F itself. The search refines only the groups still tied.

| Maximum suffix length | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Surviving pairs among prefixes 1…1000 | 124330 | 7523 | 925 | 94 | 24 | 3 | 1 |

The remaining pair is **141 and 891**. All 1,111,111 common suffixes
of lengths zero through six give equal answers. Every seven-digit suffix
gives different answers. For seven zeros these are 6 and 2. All ten
million cases are covered by 128 checks, since each group has 78,125
suffixes. The uniqueness claim is restricted to the stated prefix range.

## Which work runs in SK?

`python3 -B research/decimal_tail.py` constructs five digit operators
by bracket abstraction. Units select one of four arguments. Multiplication
by a known unit permutes the arguments, and v itself chooses which such
permutation to apply to u. The host supplies the input digits. The browser
converts complete decimal inputs to base five first, outside SK. The 18
states describe observable data, without limiting sizes of intermediate
terms. Python handles prefix refinement, witness construction and proofs
by finite checks. No SK term synthesis is claimed here.

The program checks F against direct stripped factorials through 10,000
and tests 16,128 separating certificates across eight input bases. It
replays 726 SK observations with two reducers. These cover both readouts
of the 18 representatives and their 90 one-digit transitions, plus 510
readouts for the surviving pair. Maximum 6,717 contractions, no unknowns.
