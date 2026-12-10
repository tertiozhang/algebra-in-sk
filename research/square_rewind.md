# Plan backward to bound the target

[Interactive examples](https://tertiozhang.github.io/algebra-in-sk/#numbers/rewind) · [Lesson](../book/en/natural-numbers.md#can-the-same-step-run-backward) · [Code](square_rewind.py) · [中文推导](../研究日志.md#L3762)

For X²+Y² = n, 0 ≤ X ≤ Y, let XY choose the smallest X and Gap the smallest Y−X. Prescribe their ordered residue cells (x,y) and (p,q) modulo a positive m. The [direct test](square_stars.md) says that a target exists exactly when

```text
m gcd(m,2x,2y,2p,2q) divides x²+y²−p²−q².
```

**Theorem.** Every compatible ordered pair of cells occurs at some n ≤ 442·(4096m²)⁴. The same bound works simultaneously for every test in a minimum-size [collection of center comparisons](square_stars.md#one-center-per-component). In particular, if a Boolean question on the two residues ever gives different answers under the two search orders, its first disagreement is at most this bound.

The constant is deliberately generous. The point is that the target itself is bounded by a fixed power of m. Waiting for the starting residues to return gave a short description of a potentially enormous target. Here we prescribe where the iteration must **finish**.

## One SK operation, two directions

Use the [Pell step](square_moduli.md) L on quadruples and let J change the sign of the second coordinate. Direct multiplication gives

```text
L(x,y,p,q)   = (x, 3y+2p+2q, 2y+2p+q, 2y+p+2q)
JLJ(x,y,p,q) = (x, 3y−2p−2q, 2p+q−2y, p+2q−2y)
L JLJ = JLJ L = identity.
```

Since J² is the identity, J Lʲ J = L⁻ʲ, including modulo even m. L preserves the signed form x²+y²−p²−q² exactly. Its integral inverse shows that the gcd in the test is unchanged too. Reducing coordinates modulo m respects the test by the [square expansion](square_stars.md#necessity-and-reduction-to-primitive-data). Thus every inverse image of a compatible target is compatible.

The closed SK term uses the [natural-number symbols](../book/en/natural-numbers.md) and [remainder](number_remainder.py). Give it d = m−1 as a Church numeral. N adds one, B multiplies Church numerals, and brackets denote abstraction into S and K.

```text
Row    := [dxypq] Four x (Rem (B d y) (N d)) (Rem p (N d)) (Rem q (N d))
Mirror := [dt] t (Row d)
Rewind := [djt] Mirror d (j Lift (Mirror d t))
```

The input x is already a residue and never changes. Multiplication by d represents negation modulo m. The two outer readings suffice because L has integer coefficients. No reduction modulo m is required between steps. The unreduced numbers can grow quickly, so this identity alone gives no SK speed guarantee.

For m = 4 the requested residues (0,1,3,0) become (0,3,3,0) under J. Lift gives (0,15,12,9), which Mirror reads as (0,1,0,1). Those residues happen to be a valid equal-norm seed. Lifting once over the naturals gives (0,5,3,4) and n = 25. The old deterministic construction gave 116,847,025 for the same request.

## Why a logarithmic number of steps suffices

Fix an intended count j. First compute L⁻ʲ of the requested cells modulo m. Apply the unchanged [seed construction](square_stars.md#recover-two-sorted-pairs) to these earlier cells. This gives sorted nonnegative integer pairs (X,Y),(P,Q) of equal positive norm. Running j ordinary steps from this seed lands in the requested cells. The seed may change with j.

**Uniform seed bound.** In the previous construction g divides m, e is 1 or 2, and the auxiliary modulus is U = 2m/(ge). The representatives of the two complex factors initially have lengths below √2 U. At most 16U times directions of lengths ≤ √10 and ≤ √2 are added. The resulting lengths are below 53U and 25U. Multiplying and scaling by ge/2 bounds each coordinate by 2650m²/(ge). Write H = 4096m², so 1 ≤ Y ≤ H for every j.

Write s = P+Q, δ = Q−P. We have X ≤ Y, Y ≤ s ≤ 2Y and δ² ≤ 2Y² by equal norms and sorting. Define integers a,b by

```text
a + b√2 = (3 + 2√2)ʲ
(a,b) starts at (1,0) and advances to (3a+4b, 2a+3b).
```

Then a is odd and 0 ≤ b < a. After j steps X and δ are unchanged, Y′ = aY+bs and s′ = as+2bY. This follows by induction from L. Equivalently P and Q each gain ((a−1)/2)s + bY.

Choose the first j with a ≥ H. Since 3a ≤ 3a+4b ≤ 7a, this takes O(log(m+1)) steps and a < 7H. Now

```text
Y′ ≥ HY ≥ Y²,        s′ ≥ HY ≥ Y²,
X² < 2Y′+1,          δ² < 2s′+1.
```

The first inequality on squares makes (Y′+1)² too large for n. The second makes (s′+1)² too large for 2n = s′²+δ². Thus XY and Gap really return the prescribed pairs, even if there are other solutions. Finally Y′ ≤ 3aY ≤ 21H², giving n ≤ H²+441H⁴ ≤ 442H⁴. This proves the theorem. For the Boolean consequence, if every center comparison agrees, both searches agree throughout each component.

## A stopping rule with a precise scope

Try j from zero upward, using exactly one seed per earlier cell quadruple. Keep candidates passing both strict inequalities and minimize (n,j) in that order. At any j, **every** seed has Y,s ≥ 1. Thus n ≥ (a+b)². This lower bound increases with j, even as the seed changes. Once it reaches the incumbent n, no later step can improve the answer. The theorem and geometric growth give O(log(m+1)) trials, each using integers of O(log(m+1)) bits. This counts trials in the integer planner, not SK contractions.

Stopping at the first certified result is unsafe for minimization. Modulo 12, cells (11,5) and (1,1) give n = 128,586,361,442 at three steps but 5,269,743,770 at four. The old waiting strategy always appears among the candidates because a return takes the desired cells back to themselves. The new minimum therefore cannot be larger. The guarantee concerns this seed rule and the sufficient inequalities only. Other seeds and other ways to certify the minima could give smaller targets.

## How many ordered requests can any method realize?

Let R(m) count compatible ordered pairs of cells, including loops. This is the exact minimum number of targets needed to demonstrate **every** possible request, since each n gives at most one ordered pair and each compatible pair has a witness. This is a larger task than testing label agreement by center comparisons.

The direct test splits over coprime moduli, so R is multiplicative with R(1) = 1. For each prime power q = pᵃ we get

```text
R(q) = 1 + (p+1)² (q³−1)/(p²+p+1)       for odd p
R(q) = 6(q³−1)/7                         for p = 2.
```

Call a quadruple primitive at p when at least one entry is prime to p. In the nonprimitive case divide all four coordinates and the modulus by p. The gcd loses a factor p, the form loses p² and the remaining test is precisely the one at q/p. This contributes R(q/p).

**Odd p.** At level one the change of variables to vectors (x−u,y−v) and (x+u,y+v) is invertible, where (u,v) denotes the second cell. The equation becomes a zero dot product. A zero first vector gives p² choices, the other p²−1 vectors give p each. Remove the all-zero quadruple. There are p³+p²−p−1 primitive choices. At each new level three added digits are free and one is forced by a coordinate with invertible double. The primitive count grows by p³ each time. Sum the geometric series and add R(1).

**Two.** At level one the primitive norms must agree modulo 4. There are four choices with one odd entry in each pair and one choice with both pairs odd in both coordinates. At level two equality modulo 8 keeps half of the 16 lifts of each mixed pattern, since changing one even coordinate by 2 flips its square by 4 modulo 8. All 16 lifts of the all-odd pattern work. Thus the primitive count is 48. From level a ≥ 2, changing an odd coordinate by 2ᵃ changes its square by 2^(a+1) modulo 2^(a+2). Exactly eight of the sixteen lifts work. Adding the nonprimitive contributions yields the formula.

For odd q the formula gives R(q) ≥ q³. For powers of two it gives R(q) ≥ 3q³/4. Hence for **every m** some compatible request needs n ≥ R(m)−1 ≥ 3m³/4−1, counting zero as a possible target. For the strict-inequality method alone, prescribing x = m−1 already forces 2Y′ ≥ (m−1)² and thus n ≥ (m−1)⁴/4. The same cell twice is compatible. This last restriction belongs to the certificate, so it gives no fourth-power lower bound for unrestricted methods.

Run the following from `research/` to check the formulas against all ordered requests through modulus 32.

```python
from itertools import product
from square_moduli import factors
from square_stars import direct
def requests(m):
    total = 1
    for p, q in factors(m):
        if p == 2:
            total *= 6 * (q**3 - 1)//7
        else:
            total *= 1 + (p+1)**2 * (q**3-1)//(p**2+p+1)
    return total
for m in range(1, 33):
    assert requests(m) == sum(direct(m, z[:2], z[2:])
                              for z in product(range(m), repeat=4))
print([requests(m) for m in (2, 4, 8, 12, 25, 32)])
```

## Checks and limits

Run `python3 -B research/square_rewind.py` and `node research/check_symbols.js`. The operator and construction were designed by hand. The program chooses j and constructs and checks the integer pairs. For m = 1 through 16 every residue quadruple is checked for inversion and compatibility preservation. For m = 1 through 8 every compatible request is compared with the first 20 unpruned counts. The proof justifies the infinite tail.

| m | Center comparisons | Strictly smaller | Largest selected j | Old maximum digits | New maximum n |
|---:|---:|---:|---:|---:|---:|
| 4 | 10 | 6 | 3 | 13 | 2,682,415,233 |
| 12 | 126 | 104 | 5 | 15 | 169,399,934,522,729 |
| 25 | 600 | 600 | 6 | 56 | 132,331,602,623,728,985 |
| 50 | 2,425 | 2,425 | 9 | 57 | 85,912,603,093,873,268,609 |
| 64 | 4,000 | 3,988 | 10 | 61 | 169,446,059,324,294,896,845 |

Of 86,832 comparisons through modulus 64, 84,941 improved and the rest tied. The earlier [increasing-n scan](square_moduli.md) needed only 17,141 as its last target for m = 25, with freedom to use different links. The bound above is far from a practical optimum.

The closed Rewind term has 1,398 leaves. Two Python reducers and the JavaScript reducer replay four backward and four forward calculations, including readout. The four targets are 25, 225, 841 and 10. For 25 the counts are 9,204 backward and 643 forward. A budget overrun would be unknown. Choosing j, constructing integer seeds and comparing large targets are external operations.

For the general idea of reversing symmetries of integral matrices see [Baake and Roberts](https://arxiv.org/abs/math/0006092). The specific identity and bounds used here are proved above. No historical priority is claimed.
