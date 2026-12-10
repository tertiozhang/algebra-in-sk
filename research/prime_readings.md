# Which multipliers turn a number into a sum of two squares?

[Try the two readings](https://tertiozhang.github.io/algebra-in-sk/#numbers/primes) · [Beginner lesson](../book/en/natural-numbers.md#what-must-we-multiply-by) · [Reproduce](prime_readings.py)

Take positive integers n and m. We allow zero as either coordinate of a sum of two squares. Let **R(n)** be the product of the distinct primes congruent to 3 modulo 4 whose exponents in n are odd. An empty product is 1.

**All three conditions are equivalent.**

1. nm is a sum of two squares.
2. R(n) = R(m).
3. m = R(n)s for some positive sum of two squares s.

In particular the least possible m is R(n), since s = 1 works. For n = 15 the multipliers start 3, 6, 12, 15. Multiplying by 9 fails even though it is a multiple of 3. For n = 21 both 3 and 7 need a partner. The product 21 leaves remainder 1 modulo 4, which hides the two separate obstructions.

## Why the prime test works

Here is a proof of the classical two-square criterion. It assumes unique factorization of positive integers and arithmetic modulo a prime.

* If a prime p = 4k+3 divides x²+y² but y is nonzero modulo p, then t = x/y satisfies t² = −1 modulo p. Multiplying all nonzero residues by t permutes them. Cancelling their product gives t^(p−1) = 1, whereas (−1)^((p−1)/2) = −1. Thus y, and then x, must be divisible by p. Dividing both coordinates by p removes exactly two copies of p from the sum. Repeating proves the exponent is even.
* For p = 4k+1, pair nonzero residues with their multiplicative inverses. Only 1 and −1 are self-inverse, so (p−1)! ≡ −1 modulo p. Pairing j with p−j instead gives ((2k)!)² ≡ −1. Write t = (2k)!. Among (a,b) with 0 ≤ a,b ≤ ⌊√p⌋ there are more than p pairs. Two give the same residue a+tb. Their differences u,v satisfy u²+v² ≡ 0. The sum is positive and strictly below 2p, hence equals p.
* We have 2 = 1²+1² and p² = p²+0². Combine the pieces using (a²+b²)(c²+d²) = (ac−bd)²+(ad+bc)². Absolute values give nonnegative coordinates.

This recovers a known theorem. See [the pigeonhole proof attributed to Axel Thue](https://math.univ-cotedazur.fr/~pauly/Fermat.pdf#page=3) and [Don Zagier's alternative involution proof for primes](https://people.mpim-bonn.mpg.de/zagier/files/doi/10.2307/2323918/fulltext.pdf).

In a product, exponents add. At each prime of the first kind, the sum is even exactly when the two parities agree. This proves (1) ⇔ (2). Under (2), R(n) divides m and removing it leaves all those exponents even, giving (3). Conversely multiplying a sum of two squares by R(n) sets precisely the required odd exponents in m.

## One SK term, two readings

A positive number is supplied as a complete prime factorization with **one block per distinct prime**. Use the [book's Church numerals](../book/en/natural-numbers.md), with B for multiplication and Z for the zero test. Brackets compile to S and K by [abstraction](clock_bit.py). A numeral reads as j when application to fresh f and x normalizes to j nested applications of f to x.

```text
First := [abcd] a
Turn  := [habcd] h b c d a
Value := [pe] e p
Need  := [pe] (p Turn First 0 0 0 (e Z 0)) p
F₁₅   := [h] B (h 3 1) (h 5 1)
```

Each block hands its prime and exponent to h. Multiply the answers with B, using 1 for the empty record. With Value the Church application e p reads as p^e. With Need the prime itself turns a four-position selector. Only residue 3 selects the fourth position. There e alternates 0 and 1 by applying Z repeatedly. The selected numeral acts on p, giving p^0 = 1 or p^1 = p. Thus **F₁₅ Value** reads as 15 and **F₁₅ Need** as 3. No trial pairs enter either calculation.

The input convention matters. Two separate blocks (3,1), (3,1) read as 9 under both handlers. One grouped block (3,2) reads as 9 and 1. Multiplying block answers is sound because distinct blocks have disjoint prime supports. In general R(ab) = R(a)R(b)/gcd(R(a),R(b))², since a shared odd exponent cancels. Zero is already 0²+0² and has no such prime record.

## Reproduction

Run `python3 -B research/prime_readings.py` and `node research/check_symbols.js`. Python supplies the grouped factors and the illustrative pair. The two closed readers and the record are constructed by hand, with no operator search. Two independent SK reducers check both readings for 1 through 64, plus the split-block counterexample, with a 10,000-step limit per reading. Exceeding it means unknown. The browser replays eight records under both readings.

A separate integer check generates all 24,028 positive sums through 100,000 directly from coordinates. It checks the criterion on that interval, minimality through 316, and both equivalences on all 99,856 ordered pairs through 316 in each coordinate. These finite checks supplement the proof. The proof is mathematical prose, not a formal derivation inside SK.
