# Undoing a forest with one subtraction

[Try five and six layers](https://tertiozhang.github.io/algebra-in-sk/#numbers/forest-inverse) · [SK generator and checks](forest_inverse.py) · [First lesson](../book/en/natural-numbers.md#how-many-layers-can-we-undo-at-once)

Apply the [ternary tree operator](product_windows.md#a-tree-as-an-operation-on-streams) to a stream five times. Can we recover the input by subtracting a fixed weighted sum of earlier output entries from each entry? **Yes for five, no for six** if all weights must be nonnegative integers. Six layers can still be undone in two such stages. The distinction comes from the permitted form of the inverse.

| Layers | Output on 1, 0, 0, … | First weight | Second weight | Fewest stages |
| --- | --- | --- | --- | --- |
| 1 | 1, 1, 3, … | 1 | 2 | 1 |
| 5 | 1, 5, 25, … | 5 | 0 | 1 |
| 6 | 1, 6, 33, … | 6 | −3 | 2 |

A single output fixes the weights, one at a time. For six layers the first weight must be 6 to clear position 1. At position 2 it would already remove $6\cdot6=36$ from 33. Every additional nonnegative contribution makes this at least as bad. For five layers the same test gives $25-25=0$. Proving that **all** later weights work takes a construction.

## What the SK terms do

Use the [stream definitions](product_windows.md#a-tree-as-an-operation-on-streams) of `Unit`, `Zeros`, `Add`, `Pad`, `At`, `U` and `Tree`. Numerals iterate actions. Brackets compile away by [abstraction](clock_bit.py). Each stream observation applies `At`, then reads a Church numeral on fresh symbols.

```text
Pair  := [a b h] h a b
Empty := Zeros Zeros
Cut   := [t] Pad (2 Tree t)
Lift  := [h a b] Pair (Add a (h b)) (Add b (h a))
Back  := [h p] p (Lift h)
Undo  := Back Cut
```

If $g=T f$ with $T=$ `Tree`, its defining equation gives $g=f+X T^2g$. Here $X$ means one `Pad`. Thus `Cut g` is exactly the part to subtract from $g$. We can keep the two streams separately. `Back` takes a correction **operator** as an argument and returns an action on such pairs.

A pair $(a,b)$ means $a-b$. Identify $(a,b)$ with $(a',b')$ precisely when $a+b'=a'+b$ at every position. On the full space of pairs of natural streams the difference map onto $\mathbb Z[[X]]$ has exactly this equivalence as its fibers. Componentwise addition and the product $(ac+bd,ad+bc)$ respect it, since their differences are the sum and product of the differences. Products here are convolution, so each coefficient uses only a finite sum. Likewise for any convolution operator $H$ on natural streams,

$$
(a+Hb)-(b+Ha)=(1-H)(a-b).
$$

This proves compatibility of `Back` even if the two representatives are changed independently before different calls. The pairs $(1,0)$ and $(0,0)$ remain distinct. The same identities apply to the streams that admit productive SK representations. No effective equality test for arbitrary infinite streams or finite representation of every abstract series is assumed.

Here is the five-layer correction, with the repeated additions written out in the same order as the compiler. `Hfive` acts on streams. `Back Hfive` acts on pairs.

```text
Make := [t y f] Add
          (Add (Add (5 (Add (y f)) Empty) (3 y (4 t f)))
               (3 (Add (3 y (5 t f))) Empty))
          (3 y (6 t f))
Hfive := Make Tree Pad
Seed  := Pair (5 Tree Unit) Empty
Slow  := 5 Undo Seed
Once  := Back Hfive Seed

At 2 (Slow K)  ⇓ 35
At 2 (Slow U)  ⇓ 35
At 2 (Once K)  ⇓ 25
At 2 (Once U)  ⇓ 25
```

Both differences are zero. The labels count correction stages only. A smaller stage count need not imply fewer SK reductions. Applying `Undo` six times to $(1,0)$ itself gives the reciprocal through degree two as $(1-0,0-6,15-12)$. Its positive quadratic coefficient is another way to see why a single subtraction cannot work.

## The general criterion

Choose any finite nonempty list of nonnegative integers $a_1,\ldots,a_A$. A node may stop for free or use one of the $A$ labeled rules at cost one, followed by $a_i$ ordered children. Two rules of the same arity have distinct labels. A rule of arity zero pays one unit, unlike a free stop. Write

$$
\Phi(z)=\sum_i z^{a_i},\qquad M=\sum_i a_i,\qquad \mu=M/A,\qquad C=1+X\Phi(C).
$$

$C$ records the counts by cost. For context see [Janson on weighted ordered trees](https://arxiv.org/pdf/1112.0510#page=6), where size counts vertices. Here only paid nodes contribute to the degree. The SK action is $T f=f+X\sum_i T^{a_i} f$. In `tree_op` a self-application supplies $T$ and a Church numeral supplies each finite iterate. By induction on the prefix length, uniformly over inputs, this equation defines a unique productive action. The first entry comes from $f$ alone. Computing one more entry needs only shorter prefixes from each nested call. Multiplication by $C$ satisfies the equation, so $T$ is convolution by $C$.

For integer $d\ge1$ a **stage** takes a stream $g$ to

$$
g_n-\sum_{j=1}^n h_j g_{n-j}
$$

at each position $n$, using the original entries for that stage. The weights are fixed nonnegative integers, independent of the input and position. In series notation this is multiplication by $1-H$, where $H=\sum_{j\ge1}h_jX^j$. It allows no access to the recovered input. We put no restriction on other kinds of inverse algorithms.

**Theorem.** One stage inverts $T^d$ on every input if and only if

$$
d\le 2\mu-1.
$$

Whenever it exists, the correction $H$ can be implemented by a finite SK term using just natural streams.

### The obstruction

Take `Unit` as the input. This forces $(1-H)C^d=1$, hence $H=1-C^{-d}$. Conversely this identity suffices for every input. The coefficients of $C$ in degrees one and two are $A$ and $AM$. Expanding $C^d$ or equating the first two coefficients in $C^d=1+H C^d$ gives

$$
h_1=dA,\qquad h_2=dAM-\frac{d(d+1)}{2}A^2.
$$

Thus the proposed bound is necessary. Even with no weight restriction the inverse cannot itself be multiplication by a natural stream, since its coefficient of $X$ is $-dA$.

### Balancing the arities

Repeatedly replace a pair $i,j$ with $j-i\ge2$ by $i+1,j-1$. Each move decreases the sum of squares and preserves the mean. The polynomial lost in that move is

$$
z^i+z^j-z^{i+1}-z^{j-1}=(z-1)^2\sum_{k=i}^{j-2}z^k.
$$

At the end $b=\lfloor\mu\rfloor$, $s=M-bA$ and

$$
\Phi(z)=\Phi_0(z)+(z-1)^2D(z),\qquad
\Phi_0(z)=(A-s)z^b+s z^{b+1}
$$

for a polynomial $D$ with nonnegative integer coefficients. Substitute $C-1=X\Phi(C)$ into one factor of the square to get

$$
C=1+Y\Phi_0(C),\qquad Y=\frac{X}{1-X^2\Phi(C)D(C)}.
$$

$Y$ has nonnegative integer coefficients. In `delay_op` its action solves $Yf=Xf+X^2\Phi(T)D(T)(Yf)$. Both shifts guard the recursive call. If $D=0$ a single `Pad` suffices.

### Eliminating the negative powers

Now assume $d\le2\mu-1$. Then $b\ge1$ and $d\le2b$. Telescope to get

$$
H=(C-1)\sum_{i=1}^d C^{-i}=Y\Phi_0(C)\sum_{i=1}^d C^{-i}.
$$

Each balanced arity $a$ contributes exponents from $a-d$ to $a-1$. For $d\le2b-1$ each negative exponent $-r$ has its own companion $r$ in the same interval. For $d=2b$, a rule of arity $b$ has one unmatched $-b$ and a rule of arity $b+1$ has one extra $b$. The bound forces $2s\ge A$, so we can pair all of them. In every pair $1\le r\le b$ and

$$
C^r+C^{-r}=2+(C-1)^2 C^{-r}(1+C+\cdots+C^{r-1})^2
=2+Y^2\left(C^{-r}\Phi_0(C)^2\right)(1+C+\cdots+C^{r-1})^2.
$$

The smallest exponent inside the parentheses is $2b-r\ge0$. What remains is a polynomial in $Y,C$ with nonnegative integer coefficients. The code `plan` constructs its monomials. `correction` replaces powers by iteration, products by composition and sums by `Add`. This proves sufficiency including the boundary case $h_2=0$.

For a single ternary rule the paired exponents at depth five are $-2,-1,0,1,2$. The construction gives exactly

$$
H_5=5X+X^3(C^4+3C^5+C^6).
$$

A related classical sufficient condition for the sign of a reciprocal uses log-convexity, as discussed by [Baricz, Vesti and Vuorinen](https://journals.umcs.pl/a/article/view/3944). The proof here works directly with the tree equation. We make no claim of priority.

## Same mean, different corrections

Fix $A,M$ and an admissible $d$. If $C_0$ solves the balanced equation, then $C=C_0(Y)$ by uniqueness. Thus $H=H_{\rm balanced}(Y)$. As $Y$ dominates $X$ coefficientwise, the balanced list minimizes every correction coefficient. If any balancing was needed, the first strict increase is at degree three. Its size is $d A^2 D(1)$, since $Y=X+A D(1)X^3+\cdots$.

At depth five the rules $(3,3)$ give weights $10,0,40,\ldots$ and $(1,5)$ give $10,0,120,\ldots$. The permissible depths agree even though later corrections differ.

## How many stages are necessary?

Suppose $r$ stages with arbitrary allowed kernels $H_i$ have product $\prod_i(1-H_i)=C^{-d}$. Put $u_i=[X]H_i$ and $v_i=[X^2]H_i$. Comparing degrees one and two yields

$$
\sum_i u_i=dA,\qquad
\sum_i u_i^2+2\sum_i v_i=dA(2M-A).
$$

If $w=2\mu-1\le0$ no finite number of stages can suffice. For $w>0$, Cauchy's inequality gives $(dA)^2\le r\sum_i u_i^2\le r d A^2 w$. Therefore $r\ge\lceil d/w\rceil$. When $w$ is a positive integer, grouping the original layers into blocks of size at most $w$ attains this lower bound, even against stages allowed to use unrelated weights. In particular the ternary answer is $\lceil d/5\rceil$.

For nonintegral $w\ge1$ grouping gives only $\lceil d/\lfloor w\rfloor\rceil$ as an upper bound. The next example closes this gap by changing what a stage does.

## Seven layers in three stages

Take $(1,2,2)$, so $C=1+X(C+2C^2)$ and $w=7/3$. A group of whole layers can have size at most two. The best partition of seven into such groups needs four stages. The lower bound allows three.

**What to search for.** Equality in the bound forces $u_1=u_2=u_3=7$ and $v_1=v_2=v_3=0$. Put $P=1/C=1-X(1+2C)$. Each factor $P^2$ starts with $1-6X-3X^2$. To make its linear coefficient $-7$ and its quadratic coefficient zero, multiply by a series starting with $1-X-3X^2$. One candidate is $L=1-XC$. Use it twice and let the desired product determine the last factor.

$$
Q=P^2 L,\qquad R=P^3/L^2,\qquad Q^2 R=P^7.
$$

**Why the tails work.** Substituting $P=1-X(1+2C)$ and $C-1=XC(1+2C)$ gives

$$
1-Q=7X+2X^3 C(1+2C)^2,\qquad
1-R=7X+X^3\frac{1+9C+8C^2+2C^3}{(1-XC)^2}.
$$

For the first identity use $Q=P^2-XP$ and $C+P-2=(C-1)^2P$. For the second, expand $(1-7X)L^2-P^3$. Collecting the terms of degree one and two in $X$ with $C$ held symbolic gives $4X(C-1)+X^2(-11C^2+2C-3)=-3X^2(C-1)^2$. Add the cubic term $X^3((1+2C)^3-7C^2)$ and replace one $C-1$ by $XC(1+2C)$ to obtain the stated numerator.

Both corrections are nonnegative in every degree. Their first three weights are $(7,0,18)$ and $(7,0,20)$. The geometric series $E=1/(1-XC)$ acts by $Ef=f+XT(Ef)$, another guarded self-application. `split_seven` uses two applications of $E$ in the second correction. Apply `Back` with the first correction twice and the second once. Any intermediate stream on a valid natural input is also nonnegative, since it equals that input multiplied by the reciprocals of the remaining stages, each of the form $\sum_{k\ge0}H_i^k$.

This gives the **exact minimum $\lceil 3d/7\rceil$ at every depth**. Repeat the construction for complete blocks of seven. For the remaining zero through six layers the respective stage counts $0,1,1,2,2,3,3$ are attained by ordinary groups of one or two. The lower bound matches each case.

In fact the result holds for any rule list of mean $5/3$. Write $A=3k$ and $M=5k$. The balanced polynomial is $k(z+2z^2)$. Replace $X$ by $kY$ in the two correction formulas to obtain the result for the original list by the balancing identity. The bound on stages is unchanged. For other nonintegral widths the general lower and upper bounds can still differ.

## Verification and limits

Run from the repository root.

```sh
python3 -B research/forest_inverse.py
node research/check_symbols.js
```

* The recurrence for forced weights provides an independent arithmetic check of the construction for all 329 nonempty sorted lists of up to four rules of arities 0 through 6, at depths 1 through 12. Coefficients 0 through 8 agree for 1,574 positive constructions. The second coefficient excludes the other 2,374. Another 240 staged examples use 20 coefficients each.
* The seven-layer factorization is checked through degree 31 for the list $(1,2,2)$. Two SK reducers check 176 individual observations, including degrees 0 through 3 for both new corrections. The longest of these routine readings took 146,465 contractions.
* The English demonstration reduces the ternary terms for the first three positions at depths 1 through 6. JavaScript computes the two forced weights from those readings and selects the grouping. The displayed pairs come from SK. The proof above covers the rest of each stream.

The choice of tree family, balancing argument and factorization were supplied by hand. The question concerns stage count. It does not measure the shortest SK term or the fastest evaluation.

### Optional longer reading

For the rules $(1,5)$ the routine SK checks stop at degree 2. A separate attempt to read degree 3 at depth five exhausted the usual 500,000 contractions. Replaying the same term with a larger bound completed in 1,754,265 steps. Both reducers gave 120, as predicted by the balancing identity. This one extra reading is outside the 176 routine checks.

```sh
PYTHONPATH=research python3 -B - <<'PY'
from forest_inverse import AT, UNIT, app, numeral, correction
from partitions import number, reduce_both
q = correction((1, 5), 5)
t = app(AT, numeral(3), (q, UNIT), "f", "x")
v, steps = reduce_both(t, budget=2_000_000)
print(number(v), steps)
assert number(v) == 120
PY
```
