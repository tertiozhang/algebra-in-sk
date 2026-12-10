# How many comparisons are enough for an arbitrary modulus?

[Interactive lift](https://tertiozhang.github.io/algebra-in-sk/#numbers/pell) · [Lesson](../book/en/natural-numbers.md#can-the-same-remainders-come-back) · [Code](square_moduli.py) · [中文推导](../研究日志.md#L3630)

## The question and the result

Fix a positive integer m. Choose any Boolean label for each ordered residue pair modulo m. On x²+y² = n, with 0 ≤ x ≤ y, read the label of the solution returned by [one of two SK searches](diophantine_squares.md). XY minimizes x. Gap minimizes y−x. Both say No on a miss.

Join the cells of the two answers at each solvable n. A valid labeling gives both searches the same verdict for every natural n, so it must be constant along every path. Conversely that condition suffices. The [previous construction](square_orders.md#all-cells-can-occur-for-either-order-and-any-modulus) shows that all m² cells occur in either role.

**Theorem.** The number of connected components is

```text
C(m) = m        for odd m
       3m/2     for even m.
```

Consequently 2^C(m) labelings work. A smallest complete set of tests of the form “compare the two verdicts at this n” has m²−C(m) members. Each test can merge at most two components, and a spanning forest attains the bound. Equivalently, one can inspect the classes below without running any searches. Agreement for the two orders implies agreement for **all solutions of every fixed equation**.

The proof has two parts. First we turn certain congruences into actual edges between the two extreme solutions. Then we identify the classes forced by those edges. No finite cutoff is assumed in the proof.

## 1. Make two representations extremal while preserving their cells

Suppose x²+y² = p²+q² > 0, with each pair sorted and nonnegative. Keep x and d = q−p fixed. Put s = p+q. The equality becomes s²−2y² = 2x²−d². Multiplying s+y√2 by 3+2√2 preserves this difference since 9−8 = 1. Written using natural numbers alone the step is

```text
s = p + q                 w = s + 2y
(x,y,p,q) ↦ (x, 3y + 2s, p + w, q + w).
```

The matrix on (y,p,q) has rows (3,2,2), (2,2,1), (2,1,2) and determinant one. Thus the step permutes the finite residue triples modulo **every** m. Positive multiples of a return time restore all initial cells. Meanwhile y and s grow without bound. Eventually x² < 2y+1 and d² < 2s+1. A smaller first coordinate would require at least y+1, already too large. A smaller gap would require at least s+1 in the identity 2n = s²+d², again too large. At sufficiently late returns the first pair wins XY and the second wins Gap. This works even if the starting pairs were in the opposite order.

In particular, two sorted representations of the same positive norm always yield an edge between their cells somewhere, though generally at a different target. At norm zero the two answers already coincide. This proves the assertion about all solutions independently of the count.

## 2. A supply of edges from Gaussian multiplication

Write z = a+bi for a cell and N(z) = a²+b². Conjugation changes the sign of b. All arithmetic in this paragraph is modulo m until explicitly lifted. For arbitrary Gaussian residues h and r and for ε in {1,i} we may join

```text
h r     and     ε h conjugate(r).                       (1)
```

Indeed, take any Gaussian integer representatives and add m·t times suitable directions H and R to h and r. For ε = 1 take H = 1+2i, R = 1. For ε = i take H = 3+i, R = 1+i. In each case HR = εH conjugate(R), equal respectively to 1+2i or 2+4i. Both lifted products have the same norm and, for large positive t, their leading terms put them strictly inside 0 < real part < imaginary part. They now represent two sorted solutions and keep their prescribed residues. Part 1 turns them into the required extrema. This argument also works when either factor was zero modulo m.

We can apply (1) at one prime power dividing m while holding every other prime-power coordinate fixed. Use the Chinese remainder theorem on the real and imaginary parts of h and r. For ε = 1, elsewhere use r = 1 and h equal to the cell to be kept. We will need ε = i only when working at a power of two. At all other factors 1+i is invertible, so take r = 1+i and h equal to the desired cell divided by r. Then i conjugate(r) = r. Thus local paths can be followed one at a time. The total class count is the product of the local counts once we show that actual edges cannot cross the local classes.

## 3. The local classes

Write ℓ for a prime and e ≥ 1 for its exponent. In each case the class label is determined by the cell, and for actual representations it is determined by the common integer n. We show that all cells with the same label are joined by paths of type (1).

### Odd ℓ congruent to 1 modulo 4

Use N(z) modulo ℓᵉ as the label. A square root of −1 exists modulo ℓ by cyclicity of the nonzero field elements. It lifts one power at a time since its double is a unit. Evaluating i at the two opposite roots identifies the Gaussian ring with two copies of the residue ring multiplied componentwise. The change of coordinates is invertible, conjugation swaps the coordinates, and the norm becomes their product.

In these coordinates, (u,v) connects to (uv,1) by taking h = (u,1), r = (1,v) in (1). This even works for zero divisors. There are exactly ℓᵉ labels.

A path can be essential. Modulo 25, the original cells (0,0) and (5,0) have the same label. No single n can realize both, since the first forces divisibility by 625 while the second has exactly two factors of 5 in its norm. The intermediate cell (4,3) connects them. At 105,625 the extreme pairs are (0,325) and (204,253). At 16,400 they are (4,128) and (80,100).

### Odd ℓ congruent to 3 modulo 4

Let k be the number of common factors ℓ in the coordinates, capped at e. Reserve a single class for k = e. Otherwise divide them out, write z = ℓᵏu and f = e−k, and record k and N(u) modulo ℓᶠ. Since −1 is not a square in the residue field, a primitive pair has norm prime to ℓ. Thus for nonzero n, k is the smaller of e and half the ℓ-adic valuation of n. Zero has k = e. The reduced norm is n/ℓ²ᵏ when k < e.

Two primitive elements u,v with the same norm have a unit ratio t = v/u of norm one modulo ℓᶠ. Unless t = −1 modulo ℓ, set r = 1+conjugate(t). It is invertible and t r = conjugate(r). In the exceptional case solve first for −t, then multiply r by i to flip the sign of conjugate(r)/r. Taking h = u/r and scaling h by ℓᵏ gives (1) at the original precision. More explicitly, lift the factors from modulo ℓᶠ arbitrarily before scaling, so any lift error vanishes modulo ℓᵉ.

Every unit norm occurs. Modulo ℓ, the squares and the desired value minus the squares are two subsets of size (ℓ+1)/2 and must intersect. A nonzero coordinate lifts any next digit of the norm because its double is invertible. Thus the number of labels is 1 + Σ(ℓᶠ−ℓᶠ⁻¹) = ℓᵉ, summed over 1 ≤ f ≤ e.

### Powers of two

Again extract the common power 2ᵏ capped at e. Apart from the zero cell, put f = e−k and record k and the primitive norm modulo **2^(f+1)**. The extra bit is well defined because changing either coordinate by 2ᶠ changes its square by a multiple of 2^(f+1). A primitive pair has one odd coordinate or two. Its norm is odd or twice an odd number. Hence k is determined by n, by taking the integer part of half its 2-adic valuation and capping at e. Treat n = 0 separately as before.

**Opposite parities.** Such elements are units. For two with equal labels take their ratio t modulo 2ᶠ. Its norm is one modulo 2^(f+1), since the norm into that extra bit is well defined and multiplicative. When f = 1 the two units are 1 and i, so (1) suffices. For f ≥ 2, multiply t by a power of i to get t′ = a+bi with a ≡ 1 modulo 4. The norm condition modulo 8 forces 4 to divide b. With integer representatives put

```text
r = (1 + conjugate(t′))/2.
```

Its real part is odd and its imaginary part even. It is invertible and t′r − conjugate(r) = (N(t′)−1)/2 vanishes modulo 2ᶠ. Undo the power of i using ε = 1 or i and, for a minus sign, replace r by ir. This gives t = ε conjugate(r)/r. As in the odd case put h = u/r and scale back by 2ᵏ.

**Both odd.** For f = 1 only one such cell exists. For f ≥ 2 divide both Gaussian integers by 1+i. The quotients are units whose norms agree modulo 2ᶠ. If they disagree in the next bit, add 2^(f−1)(1+i) to one quotient. This changes nothing after multiplying back by 1+i modulo 2ᶠ. It changes the quotient norm by 2ᶠ times the odd sum of its coordinates plus 2^(2f−1), flipping the required bit. Apply the unit argument, then multiply h by 1+i and restore the common power of two.

**Counting.** For each f the odd norms are all values 1 modulo 4 at precision f+1, giving 2^(f−1) labels. Indeed odd squares realize all values 1 modulo 8 by lifting an odd root from precision j to j+1 with a possible increment of 2^(j−1), j ≥ 3. Adding 2² supplies the values 5 modulo 8. At precision two only 1 is needed. The both-odd norms are twice unit norms at one bit less precision, since multiplication by 1+i takes units to both-odd pairs. This gives one label at f = 1 and 2^(f−2) at f ≥ 2. Including the zero cell, the sum is

```text
1 + (1 + 1) + Σ[2^(f−1) + 2^(f−2)] = 3·2^(e−1)     (2 ≤ f ≤ e).
```

This completes the local proof. Multiplication of the counts gives the claimed formula, including m = 1 by the empty product.

## What was actually run

[The program](square_moduli.py) compiles the step using the textbook addition, doubling, and a four-entry continuation. In this display plus and twice are abbreviations for the closed arithmetic terms. Bracket abstraction eliminates the variables.

```text
Four = [xypqh] h x y p q
Advance = [xypq] Four x (y + 2·((p + q) + y)) (p + w) (q + w)
w = (p + q) + 2·y
Lift = [t] t Advance
```

Two tree reducers and the browser replay ten finite iterations including full readout. Starting with (3,4) and (0,5) the first step gives (3,22) and (13,18). The next gives (3,128) and (88,93). At this point the cells modulo four have returned, the two extrema are in the requested order, and the common norm is 16,393. The measured 4,353 steps include reading the four numerals. The program generates witnesses. It does not minimize the target.

Run `python3 -B research/square_moduli.py` and `node research/check_symbols.js`. Integer arithmetic independently checks (1) through m = 16 and scans the lattice through n = 250,000 to recover the last necessary comparison for each m from 1 through 64. The program checks the key of every retained edge and stops merging when the class bound is attained. The [earliest-counterexample proof](square_orders.md#two-bounds-that-meet) applies unchanged. For m = 1 no target is required. Exhausted budgets mean unknown. The theorem gives the number of necessary comparisons for every m, while the last target is obtained by a separate search.

The equation, orders, construction and proof were chosen by hand. For background see [Conrad on generalized Pell equations](https://math.stanford.edu/~conrad/154Page/handouts/genpell.pdf) and [Grau, Oller-Marcén, Rodríguez and Sadornil on Gaussian norm-one groups](https://dml.cz/dmlcz/144786). The theorem here concerns the connected components induced by the two searches. No historical priority is claimed.

## An independent check of the extra bit

The following optional Python check exercises the two delicate steps at powers of two. It constructs the required ratio for every norm-one residue at the stated precision and checks the adjustment for every both-odd cell, for f from 2 through 10. It uses only integer arithmetic.

```python
def rotate(z):
    x,y=z
    return -y,x
def mul(z,w):
    x,y=z
    a,b=w
    return x*a-y*b,x*b+y*a
def norm(z):
    x,y=z
    return x*x+y*y
def mod(z,m):
    return tuple(x%m for x in z)

for f in range(2,11):
    m=2**f
    count=0
    for x in range(m):
        for y in range(m):
            if (x*x+y*y)%(2*m)!=1:
                continue
            count+=1
            t=x,y
            a,b=t
            j=0
            while a%4!=1:
                a,b=rotate((a,b))
                j+=1
                assert j<=3
            assert b%4==0
            r=(1+a)//2, -b//2
            assert norm(r)%2==1
            assert mod(mul((a,b),r),m)==mod((r[0],-r[1]),m)
            if (-j)%4>=2:
                r=rotate(r)
            s=(r[0],-r[1])
            if j%2:
                s=rotate(s)
            assert mod(mul(t,r),m)==mod(s,m)
    assert count==m
    for x in range(1,m,2):
        for y in range(1,m,2):
            z=((x+y)//2,(y-x)//2)
            new=(z[0]+m//2,z[1]+m//2)
            assert mod(mul(new,(1,1)),m)==(x,y)
            assert (norm(new)-norm(z))%(2*m)==m
    print("f",f,"rotations",count,"both odd",m*m//4)
```
