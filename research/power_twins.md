# Translation, exchange and the first power that separates two multisets

All entries are natural numbers, including zero. Multiplicities count. Write $P_k(A)=\sum_{x\in A}x^k$ with $0^0=1$, and $D_k=P_k(A)-P_k(B)$. Start with $A=\{0\}$ and $B$ empty. A round of positive integer size $h$ sends the pair to

$$A'=A\uplus(B+h),\qquad B'=B\uplus(A+h).$$

Here $\uplus$ retains every occurrence, and both copies use the original pair. Cancelling one occurrence of a common entry on each side preserves every difference $D_k$. The general problem of equal sums of like powers is the Prouhet–Tarry–Escott problem. The familiar powers-of-two construction is a special case of these rounds. [E. M. Wright, *Equal Sums of Like Powers*](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/977D369B61ECE0FBDFC216CC4822F047/S0013091500002698a.pdf#page=1) · [Allouche and Shallit on the Prouhet–Thue–Morse sequence](https://cs.uwaterloo.ca/~shallit/Papers/ubiq15.pdf)

## Reading the first difference without building either list

Each occurrence corresponds to a labelled subset of the shifts: take the copy on a round to include its shift. Its value is the subset sum. Even subsets go left and odd subsets go right. Thus both the signed multiplicity polynomial $C(X)$ and the exponential generating function of the power differences factor:

$$C(X)=\prod_{j=1}^r(1-X^{h_j}),\qquad
C(e^t)=\sum_{k\ge0} D_k\frac{t^k}{k!}.$$

Each factor $1-e^{h_j t}$ begins with $-h_jt(1+h_jt/2+\cdots)$. For $P=\prod h_j$ and $H=\sum h_j$, it follows that

$$D_0=\cdots=D_{r-1}=0,\qquad D_r=(-1)^r r!P,\qquad 2D_{r+1}=(r+1)H D_r.$$

This is a formal series argument, so it needs no convergence assumption. Alternatively a round replaces a polynomial probe $p(x)$ by $p(x)-p(x+h)$ on the preceding pair. This kills constants and lowers a polynomial's positive degree $k$ by one, multiplying its leading coefficient by $-kh$.

A closed SK action stores the pair $(r,g)$ with $g=|D_r|$. Initially it is $(0,1)$. A shift $h$ sends it to $(r+1,(r+1)hg)$. It predicts the first separating degree and its exact gap after any continuation by positive shifts, with two natural numbers instead of $2^r$ occurrences. This measures the number of stored values; their integer sizes and SK reduction costs still grow. The full list contains more information. The shifts $(1,6)$ and $(2,3)$ both give $(r,g)=(2,12)$. Their cubic differences are 126 and 90. An order-sensitive SK reader can distinguish even two orderings of the *same* shifts, although they construct the same multisets.

## Recognizing exactly this construction after cancellation

The input is the entire finite signed multiplicity row $c_0,\ldots,c_D$, with trailing zeros dropped. The seed, origin and left-minus-right orientation are fixed. The unit polynomial corresponds to no shifts. Otherwise a product must have $c_0=1$. Let $h$ be the least positive index with $c_h\ne0$. No nonempty subset can have sum below the smallest shift, and only a single occurrence of that smallest shift can make its value. Thus $h$ is forced and $c_h$ is minus its multiplicity. A positive first coefficient rejects the candidate.

For one copy of the forced factor compute $q_i=c_i+q_{i-h}$ for $0\le i\le D$, with $q_j=0$ for $j<0$. This is formal division by $1-X^h$. The division is exact as polynomials precisely when the last $h$ entries $q_{D-h+1},\ldots,q_D$ vanish. Beyond $D$ the homogeneous recurrence just repeats those last values. On passing the test the quotient has degree exactly $D-h$, since $c_D=-q_{D-h}$. Repeat on the quotient until reaching 1 or a rejection. Degree strictly decreases and each factor was forced. This proves termination, completeness and uniqueness of the positive shift multiset. A cancelled common part and the original execution order cannot be recovered from its difference.

Seeing a negative leading discrepancy alone is insufficient. For $1-X+X^2$ the first candidate is 1, but the last quotient coefficient is 1 and division is inexact. More subtly, equal-square triples can pass several divisions without being in this family. For $(0,6,11)$ versus $(2,3,12)$, shifts 2 and 3 peel off exactly. The next candidate 5 fails the terminal-zero test.

The executable inverse uses two nonnegative coefficient streams. `Lead` scans the excesses from positive degree 1 and returns the first forced shift, or zero on failure or exhaustion. `Quot` uses the existing coin-counting SK operator `Allow`: multiplying each stream by $1+X^h+X^{2h}+\cdots$ implements the division recurrence. The host reads the two coefficients, takes their difference, checks the last $h$ places, removes common copies and schedules the next pass. The two SK rules perform the scan and coefficient computations. This staging avoids expanding earlier quotient calculations anew.

## Exactly which triples this construction reaches

Two different one- or two-element multisets cannot have equal counts, sums and square sums. For two entries of sum $s$ and square sum $q$, the product is $(s^2-q)/2$, so they are the roots with multiplicities of the same quadratic. For three entries, also knowing the cube sum determines their product by Newton's identity, hence fixes the whole monic cubic. Thus unequal triples agreeing through squares first differ at cubes. Any successful shift construction for them must have exactly three shifts.

Let these shifts be $a\le b\le c$. Before cancellation the four entries on each side are

$$A=\{0,a+b,a+c,b+c\},\qquad B=\{a,b,c,a+b+c\}.$$

With positive shifts the only possible overlap between the two rows is $a+b=c$, in which case precisely one common occurrence cancels. The resulting triples are

$$\{0,2a+b,a+2b\},\qquad\{a,b,2(a+b)\}.$$

**Reflection test.** Take any nontrivial pair of disjoint triples of natural numbers agreeing in sum and square sum. Translate their joint minimum to zero and orient the pair so that the left contains zero. Write $L$ for their joint maximum. The normalized difference comes from positive shifts if and only if the right triple is obtained by replacing every left entry $x$ by $L-x$.

Necessity follows immediately from the displayed three-shift form. To prove sufficiency suppose the triples are reflected. Write the right triple as $a,b,L$ with $a\le b$. Both $a,b$ are positive by disjointness. The reflected left triple is $0,L-b,L-a$. Equality of sums gives $L=2(a+b)$, so these are exactly the triples generated by $a,b,a+b$. The argument includes repeated entries with their multiplicities. Reflection alone without the equal-sum hypothesis would be insufficient.

For shifts $(1,2,3)$ the reduced triples $(0,4,5)$ and $(1,2,6)$ have sum 9 and square sum 41. Their cubes sum to 189 and 225. This also attains the least possible span with distinct entries and disjoint sides: six distinct integers need span at least five, and six consecutive integers have odd total, which rules out two equal sums. The example has span six.

In contrast $(0,6,11)$ and $(2,3,12)$ each sum to 17 and have square sum 157. Reflecting the first triple in the interval $[0,12]$ gives $(1,6,12)$, which differs from the second. A search through span 12 finds eight normalized pairs of disjoint distinct triples agreeing through squares. Six pass the construction test. The other two, both of span 12, are the example just given and its reflected, reoriented copy $(0,9,10)$ versus $(1,6,12)$. The span boundary for this first failure follows from exhaustive finite search; the reflection characterization holds at every span.

## Reproduction

Run `python3 -B research/power_twins.py`. The seed, translation rule, proof, SK encoding and inverse algorithm were selected by hand. The two triple lists in the rejection example came from grouping all distinct triples in 0 through 12 by their sum and sum of squares, then testing disjoint compatible pairs. This search did not prescribe a target pair.

- For all 924 sorted shift multisets of lengths zero through six with entries 1 through 6, compare the signed coefficients with independent enumeration of labelled subsets. Verify the first two potentially nonzero power differences, the three-shift cancellation criterion and exact factor recovery.
- For all 15,625 rows with constant 1 and at most six further coefficients in $[-2,2]$, in trimmed form, every accepted row is reproduced from the recovered shifts. The complete recognition claim follows from exact division.
- Two SK reducers check 358 observations including raw entries, powers, predicted gaps, order-sensitive readings, and quotient coefficients on accepted and rejected rows. Peak cost is 8,188 steps with a limit of 500,000 per observation. The products and scope statements above are proved outside the SK evaluator. No claim of literature priority is made.

[Textbook with compressed SK definitions](../book/en/natural-numbers.md#which-power-first-tells-two-lists-apart) · [Interactive comparison](https://tertiozhang.github.io/algebra-in-sk/#numbers/power-twins) · [Experiment](power_twins.py)
