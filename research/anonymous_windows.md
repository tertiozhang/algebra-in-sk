# What survives when every product forgets prime names separately?

[First example](../book/en/primes.md#anonymous-windows) · [SK and host checks](anonymous_windows.py) · [Earlier model with consistent names](window_products.md)

Take an ordered row of n **squarefree** positive integers, allowing 1.
A question selects a union of at most r nonempty consecutive intervals,
where r ≥ 1. Multiply the selected entries. Keep only the sorted list of
positive prime exponents. The same prime cannot be tracked from answer
to answer. We know which positions were selected. Two rows count as
the same if one global renaming of primes takes one to the other.

With every permitted answer available:

* The number of primes shared by any specified set of up to 2r positions
  is determined. At 2r+1 it can fail.
* The smallest ambiguous row length is 3r+1. Each side needs at least
  4^r distinct primes, even for longer rows. Both minima are attained
  together.
* At that first length all ambiguities come from the same replacement,
  possibly repeated and with common primes left untouched.

These are claims for this model. No claim of priority is made.

## Four entries

Compare (21,6,35,15) with (21,6,35,14). For one interval every answer
agrees. The ten answers, grouped by length and listed left to right, are

    1     11        11        11        11
    2     112       1111      112
    3     1122      1122
    4     1223

Here 112 means two primes occur once each and another occurs twice.
Positions 1,2,4 share the prime 3 on the left and no prime on the right.
Selecting just those positions gives 1113 versus 222. This requires two
intervals. The values of the products themselves were never reported.

## Reading intersections without matching names

Represent a prime by its nonempty support S, the set of positions using it.
A row is a multiset of such supports. Let C(A) count supports containing
A, including C(∅), the number of distinct primes. The latter is the
length of the full-row answer. For any question T and integer j ≥ 1,

    M_j(T) = sum over reported exponents e of binomial(e,j)
           = sum over j-subsets A of T of C(A).

Both sides count a prime with j selected occurrences. Set M_j(∅)=0.
Thus knowing these sums is equivalent to knowing the list: recover
the frequency of the largest exponent first, subtract it, and descend.

For a target A of size j ≤ 2r, pair its sorted positions consecutively,
keeping a last singleton if necessary. Take the interval spanned by each
pair, and write U for their union including the singleton. Deleting any
subset B of the marked endpoints leaves at most r intervals, even when
two original intervals touch. Then

    C(A) = sum over B contained in A of (−1)^|B| M_j(U minus B).

Every j-set missing a marked endpoint cancels in pairs. Only A survives.
If n ≤ 3r, every larger A omits at most r−1 positions and hence can
itself be queried, giving C(A)=M_j(A). All exact support multiplicities
follow by subtracting strict supersets in descending size.

## Why at least 4^r primes?

In two different rows with identical answers pick a smallest A where
C differs. Write j=|A|, so j ≥ 2r+1. Group primes by their exact
intersection with A, including the empty intersection. In each cell
B contained in A the difference is (−1)^(j−|B|) times the difference
at A. Indeed inclusion-exclusion uses only C on subsets of A, and
only C(A) differs. Half the cells require at least one prime on one
side and the other half require one on the other side. This gives
2^(j−1) ≥ 4^r per side.

## A collision at both minima

Arrange 3r+1 positions in order

    u₀, a₁, b₁, u₁, a₂, b₂, u₂, …, aᵣ, bᵣ, uᵣ.

A support takes exactly one of each pair aᵢ,bᵢ and independently
includes or omits each u. Put one prime on each support, assigning
the support to the left or right row by the parity of the number of
selected b's plus the number of included u's. This gives 4^r primes
on each side.

If T misses a u, toggling that u matches opposite sides with equal
answers. If T treats a pair alike, switching which member belongs to
the support also matches them. To avoid both cancellations T must take
all u's and exactly one in each pair. This leaves r separate holes
between included positions and requires r+1 intervals. Each such T
is itself a support of size 2r+1, so C(T) is 1 against 0. Appending
entries equal to 1 preserves indistinguishability at longer lengths.

## Why this is the only replacement at the first length

Now n=3r+1. A difference in C is possible only at size 2r+1.
The r missing positions must be internal and pairwise nonadjacent,
otherwise the set itself has at most r intervals. Form a homogeneous
multilinear polynomial H in the 3r−1 internal positions. For each
such set of holes use their product of variables as a monomial,
weighted by the difference in C on its complement.

Let D be the sum of all first partial derivatives. Then D H = 0:
the coefficient at any r−1 holes sums all differences obtained by
adding one hole. This is exactly the difference of M_(2r+1) on the
complement of the r−1 holes, a permitted question.

**Length lemma.** A nonzero homogeneous multilinear polynomial of
degree d ≥ 1 on m consecutive variables, using no adjacent pair in
a monomial and killed by D^(s+1), needs m ≥ 3d−1−s for 0 ≤ s ≤ d.
For s=0 at equality the space has dimension at most one.

Work over the rationals. At s=d the size of a nonadjacent set gives
2d−1. For d=1 and s=0 a nonzero linear form with coefficient sum zero
needs two variables and is unique up to scale there. Induct on degree,
and for fixed degree descend in s. For d ≥ 2 and s<d differentiate
with respect to the second variable. The resulting polynomial lives
on positions 4 through m, has degree d−1 if nonzero, and is killed
by D^(s+1). If m<3d−1−s it vanishes by induction.

Whenever that derivative vanishes, write H=x₁A+B with A,B on positions
3 through m. The equation gives D^(s+1)A=0 and
D^(s+1)B=−(s+1)D^s A, hence D^(s+2)B=0. Even for m=3d−1−s the tail
has only m−2 variables, fewer than 3d−1−(s+1). Thus B vanishes by
induction, leaving D^s A=0. For s=0 this directly says A=0. For s>0
and m strictly below the claimed bound, the tail length satisfies
m−2 < 3(d−1)−1−(s−1), so induction on degree gives A=0 as well.
This proves the length bound.

At equality we need uniqueness only for s=0. The same argument with
B=0 and A=0 shows that the second-variable derivative is injective
into the equality case of degree d−1.
Induction gives the dimension bound.

Apply this lemma to H with d=r and s=0. The explicit collision gives
a nonzero solution with a coefficient of magnitude one, so any integral
difference is an integer multiple of it. Recovering exact multiplicities
by descending subtraction is linear. After removing common supports,
the two rows therefore consist of copies of the displayed replacement.

## What runs in SK

Run `python3 -B research/anonymous_windows.py`. The host chooses
endpoints and supplies each anonymous list as a Scott list of Church
numerals. LIFT iterates the rule binomial(n,h+1) = sum over i<n of
binomial(i,h), starting with the constant one at h=0. MOMENT folds
that function over one list. The host assembles the signed expression
without reading any intermediate result. SK sums the two sides before
iterating predecessor, so truncated subtraction loses nothing.

Two reducers checked 216 nested outputs for every eligible target of
sizes 1 through 2r on both constructed rows at r=1,2. Peak cost was
150,301 contractions within 500,000. The host checked all 9,360 subsets
at r=1 through 4, including the forbidden questions that separate the
rows. Independently it enumerated the 3,875 nonempty support multisets
on four positions with at most four primes, quotienting by prime
renaming before grouping by observed answers. Exactly one pair collided.
The general proofs above are external. No recovery of individual names
or of arbitrary nonsquarefree rows is claimed.
