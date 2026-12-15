Three decimal ones and incompatible positions
=============================================

A positive decimal word uses only 0 and 1. We ask for **exactly three**
ones. Among numbers coprime to ten with three distinct prime divisors,
the first obstruction found in ascending order is

    8729 = 7 × 29 × 43.

Every pair of its prime factors accepts such a word. No word works for
all three. The obstruction persists for **7 × 43 × 29^k** for every
positive k, testing pairs of the three full prime powers.

### From a word to a finite constraint

Delete trailing zeros since ten is invertible. Write the result as
1 + 10^i + 10^j with distinct positive exponents. For each prime power
q let d be the order of ten modulo q. Index the orbit of 1 by exponent.
For each value a in that orbit, look up −1−a modulo q. A hit gives
a pair of allowed exponent residues. This takes d lookups instead of
d² trials. Keep equal residues and zero residues since actual positions
may differ by whole periods.

Choose **one pair per modulus**. The Chinese remainder criterion on
each coordinate says that chosen residues must agree modulo every
pairwise gcd of periods. To see sufficiency, take the strongest
constraint on each prime power dividing the periods. Agreement makes
the weaker ones automatic, and the remaining moduli are coprime.
Add multiples of the common period independently to obtain distinct,
positive positions. Choosing a fresh witness for each pair of moduli
would lose the requirement that all choices agree at once.

### Short certificate

| Divisor | Period | A working (i,j) |
|---|---:|---:|
| 7 × 29 | 84 | (5,12) |
| 7 × 43 | 42 | (14,28) |
| 29 × 43 | 84 | (12,33) |

For 301 = 7 × 43 the entire table reduces to one unordered pair.
Here is a reproducible finite certificate, including the period check.

```python
r = [pow(10, i, 301) for i in range(42)]
assert len(set(r)) == 42 and pow(10, 42, 301) == 1
assert [(i,j) for i in range(42) for j in range(i,42)
        if (1+r[i]+r[j]) % 301 == 0] == [(14,28)]
assert pow(10, 14, 29) == 28
```

Thus both exponents are multiples of 14. Modulo 29 each power is
either +1 or −1. Three signs cannot sum to zero modulo 29. This
rules out words of **every length**. It also rules them out for
every multiple of 8729.

### Why the pairwise witnesses survive higher powers of 29

Keep the witness for 301. For p equal to 7 or 43, start with the row
for 29p. Suppose the witness works for p × 29^k. Set T = 84 × 29^(k−1).
Adding tT to i preserves the condition modulo p since both 6 and 21
divide 84. Also 10^T = 1 + c × 29^k with c nonzero modulo 29.
Indeed (10^28−1)/29 is 13 modulo 29. Cubing gives the base case
with coefficient 39 modulo 29. Raising to the 29th power at each
step preserves that coefficient modulo 29 by binomial expansion.

Modulo 29^(k+1) the change to the sum is t × 10^i × c × 29^k.
Exactly one t from 0 through 28 cancels the next digit. Neither
initial pair has equal positions modulo 84, so they remain distinct.
This proves the family claim. A finite replay using modular powers
avoids writing a billion digits.

```python
assert (10**28-1)//29 % 29 == 13
for p,i,j in [(7,5,12),(43,12,33)]:
    for k in range(1,7):
        m = p * 29**k
        assert (1+pow(10,i,m)+pow(10,j,m)) % m == 0
        m *= 29
        step = 84 * 29**(k-1)
        i, = [i+t*step for t in range(29)
              if (1+pow(10,i+t*step,m)+pow(10,j,m)) % m == 0]
```

### Fewest ones versus smallest value

One 1 cannot work for 8729, and two cannot work even modulo 43
since its order is odd (21). Four suffice at positions 0, 19, 22, 27.
This is the smallest four-one solution by increasing highest position
then increasing next-highest position and so on (the first successful
highest position has just one solution, checked below). The numerically
smallest unrestricted word, 110100111010001, has eight ones.

```python
assert [(i,j) for j in range(2,27) for i in range(1,j)
        if (1+10**i+10**j+10**27) % 8729 == 0] == [(19,22)]
```

### Scope and replay

Run `python3 -B research/sparse_digits.py`. The program visits 549
eligible moduli through 8729, comparing the local join with direct
product orbits for the pairwise test and, when it passes, the joint test.
The [existing selector machines](suffix_tests.md) read the three power
orbits and five complete words in SK. Python constructs the machines,
joins constraints, and cross-checks all 84² position pairs using the
SK readings. Each of 73 reads has a 500,000-step budget. An exhausted
budget would leave the result unknown.

The constraints and proof are hand derived. The obstruction and witnesses
come from search. For related work on digit sums and automata see
[Computational aspects of sturdy and flimsy numbers](https://www.sciencedirect.com/science/article/abs/pii/S0304397522003516).
Here we fix a restricted decimal alphabet and the exact number of ones.
No priority claim is intended. [Book example](../book/en/natural-numbers.md#sparse-digits)
