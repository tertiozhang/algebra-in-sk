# Recovering the missing diagonal of a product table

[Five-minute example](../book/en/primes.md#missing-squares) · [SK certificates and bases](missing_squares.py) · [Independent short-proof search](square_triples.py)

The numbers remain visible. What is hidden is a law about their **labels**.
Give each index from 2 to N a label w in a commutative cancellative
monoid, written additively. A card (a,b) asserts

    w(a) + w(b) = w(ab).

Keep exactly the cards with 2 ≤ a < b and ab ≤ N. Swapping inputs
makes no difference. Labels need not be distinct. Which diagonal
laws follow for every such labeling? Integer labels already witness
all the failures below.

## A third factor and a sharp cutoff

For prime p with p² ≤ N the missing law at p follows exactly when

    N ≥ 12       if p = 2
    N ≥ 2p²      if p is odd.

Take q ≥ 2 distinct from p and p². Whenever p²q fits, use three cards.

    w(p²) + w(q) = w(p²q) = w(p) + w(pq)
                           = w(p) + w(p) + w(q).

Cancel w(q). The smallest available q is 3 for p = 2 and 2 otherwise.
This argument works even if q is composite.

Below the claimed cutoff for odd p, give p² label 1 and everything
else label 0. No visible card produces p² or uses it as an input.
For p = 2 below 12, mark **both 4 and 8** if present. The only
affected card is 2 times 4 giving 8, and it still holds. The all-zero
labeling agrees on every prime but satisfies the missing law.

Cancellation matters. With Boolean OR as addition, give p the value
0 and every other index 1. Every unequal pair has at least one 1,
and its product is composite. The diagonal at p fails forever.

## Exactly which three cards can prove it?

Work over the rationals and count distinct cards with nonzero coefficient
in a linear certificate. Write R(a,b) for the formal vector
e_a + e_b − e_ab. The target is 2e_p − e_(p²). Each vector has coordinate
sum one. Since p is prime, only a card with p as input contributes
there. Since p² has no allowed factor pair, only a card with p² as
input contributes at p².

In any certificate the largest product T must exceed p², and its
coefficient must cancel among cards producing T. Distinct unordered
factor pairs of T have disjoint inputs. With two cards this would
leave four nonzero inputs, and with three all producing T it would
leave six. Neither gives the two target coordinates.

With exactly three cards, two therefore produce T with opposite
coefficients. The third has coefficient one by coordinate sums.
Subtract that third row from the target. Four entries of equal
absolute value must remain. If the third card did not contain p, the
entry at p would be 2 and there would be a unit entry (its product,
which cannot be p or p²). So it is (p,q). The difference is

    e_p + e_(pq) − e_(p²) − e_q.

Here q cannot equal p², since four distinct entries are needed.
The signs force the two pairs (p,pq) and (p²,q), and T = p²q.
Conversely every such q works. Thus **all shortest linear certificates**
are instances of one expression, up to ordering and swapping inputs.

    R(p,p) = R(p,pq) + R(p,q) − R(p²,q).

The coefficient argument is specific to rational linear combinations.
The identity itself has integer coefficients. The earlier direct proof
uses only cancellation, without assuming subtraction is available.

## How many cards are enough for the whole table?

Call a prime square loose if present but below its cutoff. Let h count
loose squares and r count primes through N. Assign arbitrary labels to
the r primes and h loose squares. Each other composite has its usual
sum of prime labels with multiplicity, except that 8 uses w(2)+w(4)
when 4 is loose. These assignments work because the only possible
appearance of a loose square in a card is 2 times 4 giving 8.
In particular every composite base x with x² ≤ N satisfies the
diagonal law. Indeed N is then at least 16, and no loose odd prime
square can divide x² since its prime divides the composite x.

To force all the other labels, retain one unequal factorization per
composite admitting one. Only prime squares admit none, as splitting
off the smallest prime shows. At each recovered p² choose (p,pq)
for T = p²q with the least q above, and also retain (p²,q).
These T are distinct. The card for pq is forced by its unique
nontrivial unordered factor pair. First recover all these squares,
then induct on the remaining composites. This forces exactly the
assignments just described, even over a cancellative monoid.

With N−1 labels the construction uses N−1−r−h cards. Fewer cannot
suffice universally, since over the rationals each card lowers the
dimension by at most one. At N = 60 the 68 cards reduce to 41, with
49 still free in addition to the 17 prime labels. This concerns
logical redundancy, not reduction speed.

## What was computed

Run both scripts with Python 3 and assertions enabled, for example
`python3 -B research/missing_squares.py` and
`python3 -B research/square_triples.py`.

* The host chose the certificate template and basis. For N = 2 through
  256 the first script checks the selected cards against the full deck,
  both ranks modulo two, the predicted size, and integer counterexamples.
  The rank check alone would not establish the general result.
* CERT is a closed SK term obtained by bracket abstraction. It takes
  Church numerals and three constructors for a card, sum and difference.
  Two reducers normalize it with symbolic output constructors for all
  25 primes below 100 and the least q. The host reads each resulting
  tree, rejects forbidden leaves and checks its full integer vector.
  The peak was 59,617 contractions within 500,000. This generates
  instances of a supplied proof, not a search for the general theorem.
* Independently the second script tries all 52,462 subsets of one to
  three cards through 60. Exact integer elimination tests rational span
  with no prescribed shapes or coefficients. It finds respectively
  12, 4, 1 and 0 supports for p = 2, 3, 5 and 7, exactly the predicted sets.

The classifications are external arguments. No priority claim is made.
