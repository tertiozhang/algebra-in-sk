# How much room does multiplication need inside addition?

[Try three sums in the book](../book/en/natural-numbers.md#multiplication-labels) · [Experiment](multiplication_labels.py)

Give each of 2 through n a different positive integer label W. For all
a, b, c in this range require both directions of

```text
W(a) + W(b) = W(c)    ⇔    ab = c.
```

Factors may repeat. Minimize the largest label M. No order condition
is imposed. A sum for ab > n must miss the set of labels. We also
solve the stricter **cutoff** problem where every such sum must exceed M.
Both problems allow unused positions below M. The difference is whether
a sum of two labels can land there.

At **n = 21**, the optima first differ. A maximum of **44** works with
an internal miss. A cutoff needs **45**. In every optimal labeling at
44, the sum for **5 × 5** lands at the unused position **42**.

## Why prime weights are enough

If x = pq ≤ n with p prime and q ≥ 2, the equation pq = x forces W(x) = W(p) + W(q). Inductively each occurrence
of each prime contributes its weight once. Conversely, summing the
weights of prime factors satisfies every required multiplication.
This leaves distinctness and the ban on false hits for ab > n. An
assigned weight is just a positive integer, with no specified relation
to the size of its prime.

Here are witnesses. In each row construct the other labels by the rule above.

| Mode | W(2) | W(3) | W(5) | W(7) | W(11) | W(13) | W(17) | W(19) | M |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ordinary | 11 | 14 | 21 | 26 | 31 | 34 | 38 | 41 | 44 |
| Cutoff | 11 | 16 | 23 | 24 | 36 | 37 | 41 | 42 | 45 |

For the first row the out-of-range pairs with sum at most 44, up to
order, are (2,11), (3,9), (5,5). All give 42. The next two positions
**are** occupied. They encode 20 and 16.

## A counting obstruction for any cutoff

Let a = W(2) and h = ceil(n/2). Each of the h integers x > n/2 through
n has 2x > n. Its label must occupy one of the a positions from M−a+1
through M. Thus a ≥ h. For k = floor(log₂ n), the label of 2^k is ka.
Every cutoff therefore has M ≥ kh.

For n = 21 this gives a ≥ 11. Also 20 = 2 × 2 × 5 is in range while
25 = 5 × 5 is out. Hence

```text
2a + W(5) ≤ M < 2W(5).
```

It follows that W(5) > 2a and M ≥ 4a+1 ≥ 45. This proves the sharp
cutoff bound without searching. One can check the upper witness by the
pair test below.

More generally, let g count distinct positions at or below M reached
by out-of-range sums. At most g of the h labels above can lie at or
below M−a, since adding a sends them to distinct missing positions.
This gives **a + g ≥ h** even without the cutoff. The first witness
escapes the inequality involving 25 by sending it to a hole.

## Finite proof of the first difference

```text
n         2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21
ordinary  1  3  4  6  7  9 12 15 16 18 20 23 24 27 32 36 36 40 41 44
cutoff    1  3  4  6  7  9 12 15 16 18 20 23 24 27 32 36 36 40 41 45
```

`rows` assigns the primes in increasing order. When p receives a weight,
it fills every x whose largest prime factor is p, in increasing x.
The cofactor x/p is already known, taking W(1) = 0 for bookkeeping.
Each occupied position and each sum at or below the cap for a product
above n is forbidden to future labels. A duplicate label or a false
hit on an existing label kills the branch immediately. In cutoff mode any such sum at or below the
trial cap kills the branch. We test caps starting at n−1. At the first
success the largest occupied position equals the cap, since any smaller
maximum would have worked with its own cap.

Every prime above n/2 occurs in zero true equations. Its name can be
permuted freely among those primes. Sorting just their weights removes
equivalent branches. The small oracle enumerates all injections into
1 through 8 for n = 2 through 6, comparing the complete sets after this
symmetry choice in both modes.

### Independent check at 44

The following standalone enumeration uses no incremental blocking.
Fix a,b,c,d for 2,3,5,7. Bounds on 16,9,20,21 limit their ranges.
Test the sixteen determined labels together. The remaining four primes
are interchangeable, and a position that fails for one alone cannot
work with all four present. All subsets tested here contain the product
of any two of their elements whenever it is at most 21.

```python
from itertools import combinations, product

def exact(w):
    inv = {v:i for i,v in w.items()}
    return (len(inv) == len(w) and max(inv) <= 44 and
            all(inv.get(x+y) == (i*j if i*j <= 21 else None)
                for i,x in w.items() for j,y in w.items()))

cores, complete = 0, []
for a,b in product(range(1,12), range(1,23)):
    for c,d in product(range(1,45-2*a), range(1,45-b)):
        w = {2:a, 3:b, 4:2*a, 5:c, 6:a+b, 7:d, 8:3*a, 9:2*b, 10:a+c,
             12:2*a+b, 14:a+d, 15:b+c, 16:4*a, 18:a+2*b, 20:2*a+c, 21:b+d}
        if not exact(w):
            continue
        cores += 1
        free = [t for t in range(1,45) if exact(w | {11:t})]
        for tail in combinations(free, 4):
            v = w | dict(zip((11,13,17,19), tail))
            if exact(v):
                complete.append((max(v.values()), a,b,c,d, *tail))
print(cores, sorted(complete))
```

There are 170 surviving assignments on the first sixteen numbers
of the construction. The complete rows, with M first, are

```text
44   11 14 21 26   31 34 38 41
44   11 14 21 27   31 34 37 40
44   11 15 21 24   27 31 34 40
44   11 15 21 24   31 34 38 40
```

The enumeration includes **all** rows with M ≤ 44. None ends below
44. All four have W(5) = 21, ruling out an occupied 42. The third row
also has a miss at 38. In the other three, 42 is the sole position at
or below M hit by an out-of-range sum. Permuting the four isolated
primes gives 4 × 24 = 96 labeled solutions.

## Why a finite table always exists

A simple upper bound even for the cutoff problem uses rounded logarithms.
With k as above, put B = 2(n+1)k. Assign prime p the integer
floor(B log₂ p), computed exactly as the bit length of p^B minus one.
Add over prime factors. Each x ≤ n loses less than k from B log₂ x,
and the sum for a pair loses less than 2k. The real gap between
successive scaled logarithms up to n+1 is at least

```text
B log₂(1 + 1/n) ≥ B/(n+1) = 2k.
```

Indeed ln(1+1/n) is the integral of 1/t from n to n+1.
Thus labels strictly increase, and for ab ≥ n+1 their sum exceeds
W(n). This proves existence with M ≤ B log₂ n. Rounding each composite
independently would lose the exact product identities.

For related terminology, [Blackburn and McKee, Section 5.1](https://arxiv.org/pdf/1006.5812#page=6)
study bijections from 1 through k to the cyclic group of order k
respecting products up to k. Here addition takes place in the ordinary
integers and the reverse implication is mandatory. We make no claim
of priority.

## SK replay and scope

Run `python3 -B research/multiplication_labels.py`. Python supplies the
factor lists, searches the prime weights and builds a stream indexed
by label. Positions 0 through 44 hold the corresponding number or zero
for no match. A self-repeating zero stream handles all larger indices.
The existing SK terms `Total`, `Plus` and `At` read each of the 20 labels
and compute all 400 ordered products of the first row. The lookup
receives the unevaluated sum of two unevaluated totals. No host integer
is decoded between these operations. The observations compare the
normal forms on fresh f,x to exactly the expected layers of f around x.
The budget is 500,000 contractions per observation. Exhaustion is
unknown. All observations finished, with a maximum of 4,504 contractions.

This certifies the two-input problem. For arbitrary labelings, summing
more than two labels before a lookup requires a separate argument.
For instance, W(2) = 1 and W(3) = 3 work at n = 3, yet 1+1+1
would decode as 3. For the first witness at n = 21, any invalid partial
sum is at least 42 and any further label adds at least 11, so the
error cannot turn into a valid product. The repeated-input conclusion
for this row follows by induction. The optimization concerns maximum
label only. It does not account for the decoder's size or running time.
