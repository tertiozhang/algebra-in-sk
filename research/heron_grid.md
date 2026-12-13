# From squared distances to every placement on the square grid

[Try a placement](https://tertiozhang.github.io/algebra-in-sk/#numbers/heron-grid) · [Begin with four counters](../book/en/natural-numbers.md#can-a-triangle-fit-the-grid-when-no-side-can-lie-flat) · [Source](heron_grid.py) · [中文记录](../研究日志.md#heron-grid)

A triangle of lengths 5, 29 and 30 cannot have a horizontal side on the unit grid. Its area is 72, so none of its three heights is an integer. But the points $(0,0),(-3,4),(-21,-20)$ give precisely those lengths. Even the tilted placement can be reconstructed from four Gaussian quotients.

We keep vertex labels, fix one point at the origin and choose an orientation by requiring the first noncollinear triple to have positive signed area. We identify rotations by multiples of a quarter turn. We do not identify arbitrary rotations of a shape relative to the grid.

## The test

Suppose a finite noncollinear set of points in the Euclidean plane has integer **squared** distances $D_{ij}$, with at least one nondegenerate triangle of rational area. Define

$$
g=\gcd_{i<j}D_{ij}.
$$

1. The set fits the unit square grid exactly when $g=x^2+y^2$ for some integers $x,y$.
2. Take one normalized placement with squared distances $D_{ij}/g$. It always exists. Multiplying it by $x+iy$ gives **every** placement of the original set. Take $x>0,y\ge0$ to count each placement once.
3. Under these hypotheses it suffices to test *any one* squared distance between distinct points for representation as two squares. Either all edges pass or none do. The gcd still controls the number of placements.

The rational-area condition is necessary because twice the area of a grid triangle is an integer determinant. For instance, the three squared lengths 1, 1, 1 have gcd 1, but the area is irrational. Conversely the squared lengths 3, 3, 6 give rational area $3/2$, but 3 is not a sum of two integer squares. Both tests matter.

### The integer-sided case

Let the three lengths $a,b,c$ be positive integers satisfying the strict triangle inequalities. Set $A=a^2,B=b^2,C=c^2$. For area $S$,

$$
(A+B-C)^2+(4S)^2=4AB.
$$

For example, expand the dot product and determinant of the two sides leaving the origin. If $S$ is rational, $4S$ is rational with integer square and hence integral. Squares modulo 4 force both terms being squared on the left to be even. The perimeter is even since $k^2\equiv k\pmod2$. Thus at least one side is even. Label it a. Dividing by four gives

$$
\left((A+B-C)/2\right)^2+(2S)^2=AB\equiv0\pmod4.
$$

Again both squares must be squares of even integers. Hence $S$ itself is an integer. In this case $g=\gcd(a,b,c)^2=L^2$ and $(L,0)$ is always available.

**The number of placements is odd.** Besides $(L,0)$, every representative $(x,y)$ has a distinct partner $(y,x)$ because $2x^2=L^2$ is impossible for positive integers. In particular every primitive integer-sided triangle with rational area has exactly one placement in our convention. Multiplying its *lengths* by 5 gives three placements from (5,0), (4,3) and (3,4). Multiplying its *squared lengths* by 5 instead gives two, from (1,2) and (2,1).

## Recover the primitive triangle

Represent a point $(x,y)$ by the Gaussian integer $x+iy$. Its conjugate is $x-iy$, and its norm $N(z)=\bar z z$ is its squared length. The product $\bar u v$ records a dot product in the real part and a determinant in the imaginary part. Products multiply norms.

First divide the three squared distances by their gcd. In this section $A,B,C$ denote the resulting coprime-as-a-set squared distances. The area also divides by g. The same parity argument applied to the normalized squared lengths gives a Gaussian integer

$$
z=(A+B-C)/2+i\sqrt{4AB-(A+B-C)^2}/2,\qquad N(z)=AB.
$$

Seek $N(u)=A$, $N(v)=B$ and $\bar u v=z$. Run the Gaussian Euclidean algorithm on $(A,z)$. In each division round both coordinates of the quotient to nearest integers. The squared distance to the rounded point is at most $1/2$, so the norm of the remainder is at most half the divisor norm. Let d be the last nonzero remainder. Back substitution gives $d=sA+tz$ over the Gaussian integers.

**Why $N(d)=A$.** Because d divides A and z, $N(d)$ divides the real and imaginary parts of $A^2,Az,\bar z z$. Their common gcd is $A\gcd(A,B,\Re z,\Im z)=A$, since a common divisor of $A,B,\Re z$ divides $C=A+B-2\Re z$. Conversely, expanding $N(sA+tz)$ shows it is a multiple of A. These two divisibilities prove the equality.

Now set $u=A/d=\bar d$ and $v=z/d$. Their norms and mixed product are as required. Moreover $su+tv=1$. This last fact will rule out any missing rotations.

### Why the quotients alone suffice

A division sends $(x,y)$ to $(y,x-qy)$. Its inverse sends $(u,v)$ to $(qu+v,u)$. This inverse commutes with multiplication of **both** entries by the same Gaussian integer. Replay the quotients in reverse from $(1,0)$ instead of $(d,0)$ and the output is precisely $(A/d,z/d)$. The common factor disappears without a division in SK.

For 5, 29, 30 the starting pair is $(25,-17+144i)$. The final nonzero remainder is $-3-4i$. Replaying the quotients gives the following states.

| Quotient used in reverse | First point | Second point |
| --- | --- | --- |
| Seed | 1 | 0 |
| $2i$ | $2i$ | 1 |
| $2+2i$ | $-3+4i$ | $2i$ |
| $-1+6i$ | $-21-20i$ | $-3+4i$ |
| 0 | $-3+4i$ | $-21-20i$ |

Check the three squared lengths 25, 841, 900 and the determinant $(-3)(-20)-4(-21)=144$.

### SK representation and equality

The [lesson](../book/en/natural-numbers.md#can-a-triangle-fit-the-grid-when-no-side-can-lie-flat) gives the precise bracket abstractions. Encode a route with four nonnegative Church counts on $1,i,-1,-i$. Two routes are equal as points when their east minus west and north minus south counts agree. They can remain distinguishable as SK terms by a reader that selects just the east slot.

Addition acts componentwise. Multiplication convolves the four slots cyclically because $i^4=1$. Evaluation at $i$ preserves sums and products, and conjugation exchanges the north and south slots. Thus all geometric operations respect point equality. The same point can act on another point. Partial application of `Mul` to the north unit agrees with `Turn` on every encoded input.

The host supplies the Gaussian quotients and scale representatives. `Back` replays the quotients and `Place` applies the scale. `Check` computes the three squared lengths and the mixed product. The first attempt to inline the whole calculation exceeded the 500000-contraction limit on a counter of the third square for 5, 29, 30. This leaves that evaluation unknown. The two-stage version reads the eight counters and re-encodes each as a Church numeral, preserving even the redundant opposite steps. The host performs this intermediate readback. It does not supply the final coordinates or cancel opposing counts before the second SK calculation.

## One construction for a whole point set

Translate the chosen point to zero and divide all distances by $\sqrt g$. Write $p_j$ for these normalized points, initially regarded as ordinary complex numbers. Choose labels so that $p_1,p_2$ are independent and positively oriented. Their triangle has rational area by hypothesis and normalization. The dot product of any two position vectors is rational by polarization of the squared distances. Solving for each vector in the basis $p_1,p_2$ therefore gives rational coefficients. Every pairwise determinant is a rational multiple of the basis determinant.

Form the matrix $G_{ij}=\bar p_i p_j$. Both parts are rational. For every pair,

$$
(2\Re G_{ij})^2+(2\Im G_{ij})^2=4G_{ii}G_{jj}.
$$

The first doubled part is integral by the distance formula, the second has integer square and is rational. Reducing modulo 4 shows both doubled parts are even. This works for collinear triples as well. Thus G has Gaussian integer entries. The ordinary gcd of all real and imaginary parts is 1, since any common divisor would divide every $D_{ij}/g$.

### Only a single row is needed

Let $A=G_{11}$ and $h_j=G_{1j}$. One can compute this row directly from the normalized squared distances $t_{ij}=D_{ij}/g$. Write $d_{ij}=(t_{0i}+t_{0j}-t_{ij})/2$ and $H=\sqrt{A t_{02}-d_{12}^2}>0$. Then

$$
h_j=d_{1j}+i\frac{A d_{2j}-d_{12}d_{1j}}{H}.
$$

This follows by taking the dot product of $h_2=d_{12}+iH$ with $h_j$. The code in `normalized_grid` assumes an actual planar squared distance matrix with independent first two vectors. It uses integer arithmetic for these entries.

Take $d=\gcd_{\mathbb Z[i]}(h_j)$ by successive Euclidean divisions. As $\bar h_i h_j=A G_{ij}$, the norm of d divides A. Conversely, d is a Gaussian integer linear combination of the row entries, so its norm is a multiple of A. Hence $N(d)=A$. The points $u_j=h_j/d$ are integral and satisfy $\bar u_i u_j=G_{ij}$, retaining all normalized distances and the chosen orientation. They generate the unit ideal, meaning that $\sum_j c_j u_j=1$ for some Gaussian integers $c_j$.

### Completeness and the single-edge test

Any placement of the original set with the same origin and orientation has the form $v_j=w u_j$ for one complex number w with $N(w)=g$. Indeed, the images of two independent vectors determine a direct similarity. If the new points are grid points, then

$$
w=\sum_j c_j v_j \in \mathbb Z[i].
$$

Conversely every Gaussian integer with that norm works. Multiplication by $1,i,-1,-i$ accounts for all quarter turns, and exactly one representative has strictly positive real part and nonnegative imaginary part.

Finally, suppose *one* squared distance $D_{ij}$ between distinct points is a sum of two squares, say $N(z)$. We also know $D_{ij}=gN(u_i-u_j)$. Cancel the Gaussian gcd of z and $u_i-u_j$, leaving coprime Gaussian integers a and b with $a\bar a=g b\bar b$. Then b divides $\bar a$, since it divides $a\bar a$ and is coprime to a. The Gaussian integer $\bar a/b$ has norm g and supplies the placement. The reverse implication follows by reading an edge of a grid drawing. In particular an integer length suffices because its square is a norm.

As a concrete four-point example, the following matrix gives squared distances.

```text
  0   25  841    4
 25    0  900   41
841  900    0  929
  4   41  929    0
```

The normalized construction returns (0,0), (3,−4), (21,20), (−2,0). Its first three points are a half turn of the earlier triangle. Multiplying the whole table by 3 preserves rational area but prevents every grid placement. Multiplying by 5 permits two placements in our convention.

## Sources and scope

The classical triangle and the example with no integer height appear in [Fricke, Proposition 1.7 and the preceding example](https://arxiv.org/pdf/math/0112239#page=3). [Marshall and Perlis, Section 2](https://www.math.lsu.edu/~aperlis/publications/latticetetrahedra/marshallperlis_latticetetrahedra_26Mar2012.pdf#page=3) explain the Gaussian rotation method for integral distances. [Knopf, Milzman, Smith, Zhu and Zirlin, Corollary 1](https://sites.lafayette.edu/smithder/files/2015/12/PlanarEmbeddingsLocalPreprint.pdf#page=12) address planar sets with integer squared distances in a broader family of lattices. Their characteristic-one case includes rational triangle areas and the sufficient condition of an integer-length edge. See also [Conrad on Gaussian arithmetic](https://kconrad.math.uconn.edu/blurbs/ugradnumthy/Zinotes.pdf). We present a direct gcd derivation, a classification under the stated conventions and an SK replay, without claiming priority.

Run `python3 -B research/heron_grid.py` and `node research/check_symbols.js` from the repository root.

- For all three **labelled** squared distances from 1 to 40, there are 54838 strict triangles. Of 1245 with rational area, 153 fail the norm test. Independent enumeration of grid vectors gives the identical set of 4524 positively oriented pairs across 1092 realizable shapes, before removing quarter turns.
- For integer sides sorted by length, 191250 triangles have perimeter at most 300. Exactly 532 have rational area. Of those, 73 have no horizontal placement on the grid. The first by perimeter is (5,29,30) at 64. The numbers of shapes with 1, 3 or 5 placement classes are 499, 32 and 1. Only (75,100,125) reaches five, from the representations (7,24), (15,20), (20,15), (24,7) and (25,0) of 625.
- For labelled four-point configurations, fix the first point at zero and let each other point have squared norm at most 9. Take distinct points with the first two vectors independent and positively oriented. The construction recovers all 8632 placements from 2156 distance tables. Tripling each table rules out every edge. This finite-set extension is tested in Python.
- For 30 displayed placements two reducers agree on 720 individual counters with at most 80726 contractions per reading in the two stages. A fresh outer `f` is consumed immediately because no SK step can rewrite it away. The observer stops at a fresh `x`. The browser tests also compare all 30 placements and five empty cases with independently enumerated vectors. The algebraic proofs use external mathematics. The grid search supplies independent checks only.
