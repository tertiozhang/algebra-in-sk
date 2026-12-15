Recovering two factors from the halves of a repetend
=====================================================

Take a reduced fraction x/m between 0 and 1 with gcd(m,10) = 1 and
**least** period 2h. Let R = 10^h. Read the two h-digit blocks A and B
as integers, keeping leading zeros when deciding h. Reduce these fractions:

    (A+B)/(R−1)       (B−A)/(R+1)

Their positive denominators u and v satisfy

    u = gcd(m,R−1),   v = gcd(m,R+1),   uv = m.

So the two readings separate all prime powers of m according to what
a half turn does to the remainder. The denominator of the sum collects
the powers on which the remainder stays put, and the denominator of the
difference collects those on which it changes sign. The two factors
are independent of x. The sum reading can exceed one and the difference reading can be negative. For example, 20/21 repeats 952380,
giving 1332/999 = 4/3 and −572/1001 = −4/7.

### Proof

Let y be the remainder after h digits. Long division gives
Rx = Am + y and Ry = Bm + x. Adding and subtracting gives

    (A+B)/(R−1) = (x+y)/m
    (B−A)/(R+1) = (y−x)/m.

Since x is a unit modulo m, gcd(m,x+y) = gcd(m,1+R) and
gcd(m,y−x) = gcd(m,R−1). Also m divides (R−1)(R+1), whose two
factors are coprime because R is even. Reduction therefore leaves
exactly the stated denominators. In particular the sum is all nines
iff u = 1, since 0 < (x+y)/m < 2. A shortest period forces v > 1.

### Prediction without reading digits

For each exact prime power q in m let d be the order of 10 modulo q.
The least common multiple L of the local orders equals 2h by divisibility.
If L/d is even, d divides h and q divides R−1. Otherwise q divides R+1.
Consequently u = 1 precisely when all local orders contain the same
positive number of factors of two. This is the two-block case of
[Midy's property, Lewittes, Theorem 4 and its historical note](https://arxiv.org/pdf/math/0605182#page=13).
The proof here uses the sum and the difference to read both factors
even when the test fails. We make no priority claim.

* 77 = 7 × 11 has local periods 6 and 2. Both contain one factor of two.
  Its blocks 012 and 987 sum to 999.
* 119 = 7 × 17 has local periods 6 and 16. Both are even, yet at h = 24
  the remainder has already returned modulo 7 and has changed sign
  modulo 17. The reduced denominators are 7 and 17.

### Reproduction

Run `python3 -B research/midy.py`. For every eligible m up to 300 the
script compares local periods to direct long division. For the 84 even
periods it checks the two denominators on all 11,016 reduced proper
fractions. Of these 84 moduli, 52 pass the complement test.

The existing [SK Cycle](repetends.py) supplies the complete digit lists
for nine unit fractions. Python handles the cuts, gcds, local predictions
and comparison. The 500,000-step initial budget can grow to one million.
The 119 case requires 588,093 contractions. Exhausting the final budget
would leave an unknown. The derivation above is by hand.
[Book example](../book/en/natural-numbers.md#midy)
