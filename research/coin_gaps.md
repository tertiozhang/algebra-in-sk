# Two exchanges connect all bags. Five find the next length.

[Program](coin_gaps.py) · [Try it](https://tertiozhang.github.io/algebra-in-sk/#numbers/coin-gaps) · [中文](../book/zh/natural-numbers.md#coin-gaps) · [English](../book/en/natural-numbers.md#coin-gaps)

Use unlimited coins of values 6, 9 and 20. A bag is a triple of nonnegative
counts (a,b,c). Order is ignored. Its length is a+b+c. At fixed amount,
sort the **distinct** lengths. The gaps between consecutive lengths form
the delta set of the amount.

For 60 the lengths are 3, 7, 8, 9 and 10. The union of the delta sets over
all amounts is {1,2,3,4}. This is known. See [Barron, O’Neill and Pelayo,
Example 2.9](https://www.ams.org/mcom/2017-86-307/S0025-5718-2016-03160-9/S0025-5718-2016-03160-9.pdf#page=4).
For broader delta set algorithms see [García-Sánchez, Llena and Moscariello](https://arxiv.org/abs/1701.00988).
Here we derive an operational version with a minimal list of fixed
displacements. We make no claim of priority.

## What counts as one exchange?

An exchange adds one fixed integer vector to the bag, preserving value and
keeping all counts nonnegative. For connectivity we may use either direction
as often as we like. For a **successor** we have to reach the next distinct
length from the given bag in a single exchange, or report that none exists.
Only one witness per length is requested. Count vectors in the dictionary,
not SK leaves, branch tests, or the number of programs.

| Try in order | Change to (a,b,c) | Length gain | Bag forcing this vector |
|---|---|---:|---|
| two 9s available | (+3,−2,0) | 1 | (0,2,0) |
| three 20s and eight 6s | (−8,+12,−3) | 1 | (8,0,3) |
| three 20s and five 6s | (−5,+10,−3) | 2 | (5,0,3) |
| three 20s and two 6s | (−2,+8,−3) | 3 | (2,0,3) |
| three 20s | (+1,+6,−3) | 4 | (0,0,3) |

At amount 108, the last exchange takes (8,0,3) to (9,6,0), jumping
from 11 to 15 coins. Undo the first exchange three times to get (0,12,0).
Those two reversible exchanges suffice for connectivity. A successor
must go directly from 11 to 12. This forces the second vector.

## Proof for a family

Let the values be 2p, 3p and q with p ≥ 2, q > 3p and gcd(p,q) = 1.
Write G = ⌈q/3⌉ − p. Exactly **two** reversible exchanges suffice for
connectivity, and exactly **G+1** fixed vectors are necessary and sufficient
for successors. The union of the delta sets is {1,…,G}.

**Rows.** At fixed amount n, all c agree modulo p. For a given c put
s = (n−qc)/p. A length h in the first two coins solves
2a+3b = s and a+b = h, hence (a,b) = (3h−s,s−2h). The row contains
exactly one bag at each length in

```text
[c + ceil(s/3), c + floor(s/2)].
```

For nonnegative integral s only s=1 gives an empty row. Lowering c by p
adds q to s. Both endpoints increase strictly, since q>3p. Every nonempty
row with c ≥ p has a nonempty next row. Thus a shortest starting bag can be
found by taking the largest c ≤ n/q in the required residue class, skipping
s=1 if necessary, and using the lower endpoint. If no such nonnegative c
remains, the amount is impossible.

**Successor.** When b ≥ 2, (3,−2,0) gains one coin. Otherwise the bag is
at its row maximum. Rows with larger c cannot help. If c < p we are done.
Otherwise the next row ends strictly above the current length L and
starts at L + ⌈(q−a)/3⌉ − p. No later row starts earlier. The smallest
possible increase and the corresponding displacement are

```text
d = max(1, ceil((q−a)/3) − p)
v(d) = (3(p+d)−q, q−2(p+d), −p).
```

Indeed the two changes in the first coins must sum to p+d and have
weighted sum q in units of p. Their values are forced. For d from 1 to G,
the middle entry is nonnegative since q ≥ 7 and 2⌈q/3⌉ ≤ q. So try
v(1),…,v(G) in order, checking a ≥ max(0,q−3(p+d)).
This works even when two rows overlap.

**Lower bound.** For each d take (max(0,q−3(p+d)),0,p). Its next
length has gap d by the formula, including d=G. Only row c=0 can
supply that longer length and it contains exactly one such bag.
This forces each v(d). From (0,2,0), the only next bag is (3,0,0)
because larger c would have to be at least p, and pq > 6p.
This forces the extra vector. The same witnesses realize every gap.

**Connectivity.** The local exchange connects each row. The vector v(G)
has nonnegative first two entries, so it joins every row with c ≥ p to
the next. Both directions are allowed. One reversible exchange alone
would have to connect the two bags at 6p, hence could never change c.

## Running the construction

Python derives the fixed thresholds from the formula and uses bracket
abstraction to compile a closed term. The [book](../book/en/natural-numbers.md#coin-gaps)
gives its definition for 6, 9, 20. Each Scott counter chooses between
zero and passing its predecessor to a continuation. The term tests
availability and builds the next triple itself. A success continuation
can be the same SK operator again. The browser reads and re-encodes each
bag for display. The Python test also chains up to five calls without
decoding in between. It checks equality of exact triples at the readout.

Run `python3 -B research/coin_gaps.py`, optionally with `SK_ENGINE=python`.
An independent enumeration groups all bags by amount and length up to
3pq for 2 ≤ p ≤ 8 and 3p < q ≤ 3p+24 with coprime parameters
(101 systems, 430,321 bags), and separately through 600 for 6, 9, 20
(36,421 bags). It checks successor membership, stopping and forced
vectors. The SK sample covers four systems, a from 0 through q−3p+1,
b from 0 through 3 and c in {p−1,p,p+1,2p}, plus five chained
observations at 60. All 597 observations completed within 2,200
contractions each, with a 500,000-step budget. The universal statements
above use the row proof.
