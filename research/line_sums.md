# Recovering piles from line sums

[Interactive readings](https://tertiozhang.github.io/algebra-in-sk/#numbers/line-sums) · [First calculations](../book/en/natural-numbers.md#can-seven-totals-reveal-seven-piles) · [Python](line_sums.py) · [中文记录](../研究日志.md#line-sums)

One stone at point 0 and three stones at points 2, 3 and 4 give the same seven line parities on the [seven-point dial](cyclic_plane.md). In fact exactly **eight** binary layouts give that report. We can keep the budget at seven readings and still recover the layout for every modulus by replacing three carefully chosen line questions with point questions.

## Two passes count every pile

The argument works on any finite projective plane of order $q$. Write $k=q+1$ and $v=q^2+q+1$. Let $B$ be the square incidence matrix with lines as rows and points as columns. Put a nonnegative integer $x_i$ at each point. The line sums form $y=Bx$. Write $T$ for the sum of all the piles.

* Each point lies on k lines. Thus the readings sum to $kT$.
* In the sum of the readings through point i, every other point occurs once and i itself occurs k times. Hence $(B^t y)_i=T+q x_i$.

These two counts recover the input by exact division. They also test a proposed list of natural readings. Require the sum to be divisible by k and each $(B^t y)_i-T$ to be a nonnegative multiple of q. This suffices because $B^t B=qI+J$ is invertible over the rationals, where $J$ is the all-ones matrix. The two counts give a left inverse of a square matrix, hence a two-sided inverse.

The chosen dial uses the symmetric rule that point i lies on line j when $i+j$ belongs to the mark set. Therefore $B^t=B$. The very same SK term `Sweep` computes both passes. The implemented `Exact` inverse expects genuine totals. It does not implement the validity test for arbitrary reports.

## Which differences are invisible?

For a modulus $m$ of at least two, take pile values in $0,\ldots,m-1$. With unrestricted natural piles we could always hide m extra stones at one point. Now two layouts coincide on the readings exactly when their difference z satisfies $Bz=0$ modulo m. Each attainable report has as many preimages as the zero report, by translation.

Let $s=\sum z_i$, $d=\gcd(m,k)$ and $g=\gcd(m,q)$. The same counts give $ks=0$ and $q z_i+s=0$ modulo m. Split z as follows.

1. The constant vector with entry s is invisible, with d possible values for s. Its coordinate sum is s because $v=qk+1$.
2. After subtracting that vector, the remainder has sum zero and is killed coordinatewise by q. It must be $(m/g)w$ with w taken modulo g. Its own line sums vanish exactly when $Bw=0$ modulo g. Every such w has sum zero modulo g because k is invertible there. For $g=1$ there is just one choice.

The split is unique. If $g>1$, the difference between the indicator vectors of two lines gives a nonzero w. Every third line meets both once, and on either chosen line the signed difference is $q$ or $-q$. So the readings determine every layout exactly when $\gcd(m,q(q+1))=1$.

### Counting the ambiguity when the order is prime

Let $q=p$ be prime and let r be the rank of B over the field with p elements. The image of B has dimension r, and applying $B^t$ to it leaves dimension one since $B^t B=J$ in that field. The lost $r-1$ dimensions fit in the kernel of $B^t$, of dimension $v-r$. Thus $r\le (v+1)/2$.

Over the rationals $qI+J$ has eigenvalues q on the zero-sum subspace and $q+v=k^2$ on the constants. It follows that $|\det B|=k q^{(v-1)/2}$. Choose r rows independent modulo p and subtract integer combinations of them from the other rows until every remaining entry in those other rows is divisible by p. Their number $v-r$ cannot exceed the exponent of p in the determinant. Consequently $r=(v+1)/2$.

Since g is 1 or p, the exact number of layouts per attainable report for prime order is

$$
\gcd(m,p+1)\;\gcd(m,p)^{(v-1)/2}.
$$

The prime assumption matters. Our order-four example has rank 10 modulo 2, leaving 11 undetectable dimensions among 21 entries. The simple prime-order rank argument would have suggested 11 as the rank. For background, [Smith's rank formula](https://www.sciencedirect.com/science/article/pii/S0021980069800463) gives $1+(p(p+1)/2)^a$ for the classical plane over the field of size $p^a$. [Chandler, Sin and Xiang](https://arxiv.org/abs/math/0312506) treat invariant factors in much greater generality. We compute ranks directly for the selected dials. Agreement with the classical formula alone does not identify a plane.

### The eight binary layouts

In the seven-point plane the only binary changes that preserve every line parity are zero and the seven complements of lines. Each complement meets every line in zero or two points. These eight changes already exhaust the formula. For a general m, add any constant c satisfying $3c=0$ modulo m, and when m is even optionally add $m/2$ on the complement of one line. This generates all matches without trying all $m^7$ layouts. The interface uses this construction.

| Modulus | Attainable reports | Layouts per report |
| ---: | ---: | ---: |
| 2 | 16 | 8 |
| 3 | 729 | 3 |
| 4 | 2,048 | 8 |
| 5 | 78,125 | 1 |
| 6 | 11,664 | 24 |

## Seven fixed questions for every modulus

Choose seven distinct questions from the seven point readings and seven line sums. Use the same choices for every input and modulus. An integer square matrix works for every modulus precisely when its determinant has absolute value one. The adjugate then supplies an integer inverse. A zero determinant or a prime divisor of the determinant gives a singular reduction over some prime field.

We need at least three point questions. Even with all seven original parities, two more binary answers can split a class of eight into at most four parts. Three collinear points also fail, since flipping the complement of their line leaves all three values fixed. The remaining point triples form $35-7=28$ triangles.

For any triangle, call the third point on each side a tip. There are three distinct tips. The last point off the sides is the hub. Each known vertex lies on two side lines. Its remaining line goes through the hub and the opposite tip. These three lines account for all lines through the hub. The seventh line contains exactly the three tips. After subtracting known point contributions the available seven line readings thus become

$$
a,\ a+h,\ b,\ b+h,\ c,\ c+h,\ a+b+c,
$$

where a, b and c are the unknown tips and h is the unknown hub. Call the first six readings three pairs. Choose four readings.

* **Without the last sum.** Use one entire pair and one entry of each other pair. There are $3\cdot2^2=12$ choices. An entire pair gives the hub. Omitting a pair would hide its tip.
* **With the last sum and an entire pair.** Choose that pair and one of the four other entries. These $3\cdot4=12$ choices give the hub, two tips, then the last tip by subtraction.
* **With the last sum and one from each pair.** Adding the three selected entries and subtracting the last sum gives $t h$, where t is the number of entries that included the hub. Exactly the three choices with $t=1$ work for every modulus. For $t=0$ the hub is absent. For t equal to 2 or 3, increase the hub by one and decrease each affected tip by one modulo t. All four readings stay fixed.

This gives $28(12+12+3)=756$ universal plans with exactly three direct readings. Each admits an order in which one new point can be solved at a time. More point readings are allowed in other plans. For a **fixed** modulus the minimum may be lower. In particular, no replacements are needed modulo 5.

## From plans to terms

The generator orders the triangle vertices as 0, 1, 2. Its first plan keeps lines 0, 1, 6, 5, in that order. For point readings a, b, c followed by line readings d, e, f, g, the expressions in point order are

```text
a, b, c, d−a−b, f−b−c, g+a+b−c−d, e−a−c.
```

The host solves for the signed coefficients by repeatedly selecting a line with one unknown and substituting previous expressions. Before bracket abstraction, it replaces subtraction of y with addition of $(m-1)y$. The resulting closed term `Restore` takes m and a seven-entry report. The SK term computes the remainders itself.

```text
Exact (Sweep X)
Restore m (Mod m (Mix X))
```

Both expressions accept vectors of Church numerals. They are read by applying each of seven selectors and observing the iteration count on fresh symbols. Equality is entrywise, in order. In the second expression the count at each point must be below m. The intermediate report stays inside the term. Neither inverse decides which measurement plan to use.

## Scope and reproduction

Run `python3 -B research/line_sums.py` and `node research/check_symbols.js` from the repository root.

* Python independently checks the absolute determinants of all 3,432 seven-question subsets. With three point questions the counts at determinants 0, 1, 2 and 3 are 273, 756, 168 and 28. It compares the generated sets, the determinant criterion and the one-unknown procedure for every such choice.
* For all layouts at moduli 2 through 6 the host counts the fibers directly. For orders 2, 3, 4, 5, 7, 8, 9, 11, 13 and 16 it checks the prime-field rank and two double-pass examples on a selected cyclic plane.
* Two ordinary SK reducers check 630 coordinates, including nested exact and modular reconstructions. The maximum is 26,394 contractions per coordinate against a limit of 500,000. Reaching the limit without a result would mean unknown. JavaScript runs the exported terms on 59 test inputs. In a separate host check it groups all 376,760 layouts at moduli 2 through 6, tests the match generator once per distinct report and checks that the selected mixed reports never collide.
* The incidence model, measurement types and compilation strategy are human choices. Search selects working sets of readings. The counting arguments are external mathematics. This reconstruction makes no priority claim.
