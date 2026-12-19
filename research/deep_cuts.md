# A proof that takes exponentially many rounding rounds, or one comparison

[Move the proof forward](https://tertiozhang.github.io/algebra-in-sk/#numbers/deep-cuts) · [Program](deep_cuts.py) · [Strict averages](strict_means.md)

Consider the following family of common-divisor questions. The input has $2m+1$ variables, one premise per variable, no exponent above four, and the same two-slot rule everywhere. Put $L=2^m-1$.

- The least possible largest input in a counterexample is $2^{2L+1}$.
- Proving the lower bound on the corresponding maximum prime count takes **exactly L rounds** of Chvátal–Gomory rounding in the given count variables. A round may take all available cuts at once.
- Allow one case split on the order of two counts and ordinary linear reasoning finishes both branches.

This measures the number of successive uses of a proof rule. It says nothing about minimum proof size in a stronger logic, the number of SK contractions, or the time needed to discover the formula. A single finite SK program generates the entire family of long proofs.

There is a classical precedent for the geometry. [Bogart, Raymond and Thomas, *Small Chvátal Rank*, Example 2.9](https://arxiv.org/pdf/0705.1027#page=5) discuss high rank for thin triangles and point to Schrijver `23.3. Here we build the obstruction from small monomial rules and prove the lower bound with **all** chain variables present. A projection alone would leave open the possibility that the auxiliary coordinates admit stronger cuts. We make no priority claim.

## The divisibility problem

Let $m\ge1$. Use inputs $a_0,\ldots,a_{m-1}$, $b_0,\ldots,b_{m-1}$ and t. Let $G$ be the product of their squares. For convenience $a_m=b_m=1$ are constants. At each index $0\le i<m$ form two premises by modifying the factors of G.

| Head | Add | Remove |
|---|---|---|
| $a_i$ | two $a_i$ | $b_0$ and $a_{i+1}$ |
| $b_i$ | two $b_i$ | t and $b_{i+1}$ |
| t, once only | two t | $a_0$ and t |

These are monomials, so the recipe works at zero. Seek a positive integer dividing all the premises but missing G. If an input is zero, G is zero and no such integer exists. Otherwise choose a prime occurring more often in the divisor than in G. Use capitals for its nonnegative integer multiplicities. Put $X=A_0$, $Y=B_0$, $d=Y-X$ and $A_m=B_m=0$. The rules become

$$
2A_i-Y-A_{i+1}\ge1,\qquad
2B_i-T-B_{i+1}\ge1,\qquad T-X\ge1.
$$

Conversely any feasible integer vector gives a counterexample by taking powers of two with these counts and using the divisor $2G$ at that input. No prime is smaller than two. Thus we may minimize the largest count and then exponentiate.

## The short proof

Multiply each chain in order by $2^{m-1},2^{m-2},\ldots,1$ and add. All interior variables cancel. Add L copies of $T-X\ge1$ to the second result. We obtain

$$
X-Ld\ge L,\qquad X+(L+1)d\ge2L.
$$

For example $m=2$ gives $X-3d\ge3$ and $X+4d\ge6$.

If $d\le0$, the second inequality gives $X\ge2L$. If $d\ge1$, the first gives the same conclusion. Since d is integral this covers everything. In particular $T\ge2L+1$. Both branches also give $Y\ge2L$.

To attain the bound take

$$
A_i=B_i=2(2^m-2^i),\qquad T=2L+1 .
$$

The two chains have margins two and one respectively. The last rule is tight. These counts are even coordinatewise least. Iterating the real inequalities backwards gives $A_i\ge(1-2^{i-m})(Y+1)$ and $B_i\ge(1-2^{i-m})(T+1)$. Substitute the endpoint bounds and take ceilings.

## If the only integer rule is rounding

Start with the real feasible set $P_0$ of the displayed count inequalities and nonnegativity. In round r, take every lower bound $c\cdot v\ge b$ valid on $P_{r-1}$ with integral coefficient vector c and intersect with $c\cdot v\ge\lceil b\rceil$ to obtain $P_r$. All cuts in one round use the same previous set. This is the [Chvátal–Gomory closure](https://www.sciencedirect.com/science/article/pii/0012365X73901672). We measure the first round forcing $\max v_i\ge2L+1$, without a separate final rounding for free. We do not assert the entire integer hull is then obtained.

### A schedule of L rounds

With s steps left, maintain the two inequalities

$$
X-sd\ge2L-s,\qquad X+(s+1)d\ge2L.
$$

Initially $s=L$. Mix $2s$ copies of the first with one of the second and divide by $2s+1$. Do the reverse simultaneously. The new left sides are $X-(s-1)d$ and $X+sd$, both integral on integer inputs. The right sides before rounding are

$$
2L-s+\frac{s}{2s+1},\qquad 2L-\frac{s}{2s+1}.
$$

Rounding up advances the invariant by one step. At $s=0$ we get $X,Y\ge2L$. The multiplier is forced if we ask for this particular unit change of slopes using one copy of the other row. Solving $ws-(s+1)=(w+1)(s-1)$ gives $w=2s$.

### Why every faster rounding schedule fails

Write $V(x,d)$ for the vector with the following entries, for $0\le i<m$.

$$
A_i=x-(2^i-1)(d+1),\quad
B_i=x+2^i d-2(2^i-1),\quad T=x+1 .
$$

The dummy entries at i=m are still zero. All interior rules are equalities, and the last rule of each chain reduces to one of the two eliminated inequalities. The two vectors $U=V(2L,0)$ and $W=V(2L,1)$ are nonnegative integral solutions. Let e have every coordinate one. Adding any nonnegative integer multiple of e to U preserves feasibility since every original row has nonnegative coefficient sum.

For $0\le r\le L$ put

$$
p_r=V((3L+r)/2,1/2)=\frac{U+W}{2}-\frac{L-r}{2}e.
$$

At $p_0$ the last two inequalities hold and the entries are nonnegative. Suppose $p_r$ survives round r and consider **any** next cut with integral normal c.

- $c\cdot e<0$ is impossible for a valid lower bound, since every $U+je$ survives.
- If $c\cdot e=0$, the value at $p_{r+1}$ is the average of the values at U and W. Both integer solutions meet the rounded bound.
- If $c\cdot e\ge1$, moving from $p_r$ to $p_{r+1}$ increases the value by at least one half. The old value was a multiple of one half, so the new value meets the rounded bound.

This proves $p_r\in P_r$ for every r. The largest coordinate of $p_r$ is T, equal to $(3L+r)/2+1$. It lies strictly below $2L+1$ until $r=L$. The proof still works if a maximum variable is introduced with just the inequalities bounding every coordinate from above. Give it the same value as T in every witness.

## Reading the proof as an SK computation

```text
Length = [m] m ([u] Next (Add u u)) Zero
Proof  = [m f z] (Length m) ([p u] f (Add u u) (p (Next u))) (K z) I
Round  = [w a b] Div (Add (B w a) (Add b w)) (Next w) K
Both   = [w p] p ([a b] Cell (Round w a b) (Round w b a))
```

Here `I` is Church one, `B` multiplies numerals, `Cell a b h` gives `h a b` and [Div](number_division.py) returns the quotient first. Brackets use [abstraction](clock_bit.py). `Length` reuses [Limit](strict_means.py) with base two.

For $m=2$ the term `Proof 2 f z` reduces to the action of `f 2 (f 4 (f 6 z))`. The innermost transformation therefore uses weight six. `Round` computes $\lceil(wa+b)/(w+1)\rceil$ with natural operations. Use `Both` as f and the starting pair as z to carry both right sides through the proof.

The same term with action `K Next` and starting numeral L returns $2L$. This shorter interpretation uses the established invariant that the first right side increases by exactly one per round. It recovers the conclusion without replaying the two divisions. Its validity depends on the invariant.

The construction, elimination, proof language and general arguments were chosen externally. SK generates the weights and executes their arithmetic. Python verifies the signed coefficients and exact rational ceilings, tests the lower-bound witnesses and runs the earlier SK strict-average network as a separate check. The browser uses SK to emit weights and evaluate both roundings. It re-encodes the counts between layers and displays the fractional witness by the formula above.

## Checks and limits

```sh
python3 -B research/deep_cuts.py --full
node research/check_symbols.js
```

| m | Inputs | Rounding rounds | Least maximum count | Simultaneous strict-average updates |
|---|---:|---:|---:|---:|
| 1 | 3 | 1 | 3 | 5 |
| 2 | 5 | 3 | 7 | 16 |
| 3 | 7 | 7 | 15 | 41 |
| 4 | 9 | 15 | 31 | 93 |
| 5 | 11 | 31 | 63 | 202 |

The final column counts strict changes before stabilization. The checks enumerate integer count vectors up to the claimed maximum for m=1,2, verify both elimination identities on the original variables, reject truncated schedules and each single-weight increment, and replay the staged certificates through m=5. The shortened action is tested through m=10. The finite tests support the implementation. The lower bound for all cuts follows from the half-step argument.

Directly nesting the pair computations finishes in 1,660 and 81,723 contractions for m=1,2. For m=3 the direct result is unknown at two million contractions. An attempt with a sixteen-million allowance hit the native workspace limit. The staged run recovers (14,14), and the shortened interpretation returns 14 in 695 contractions. Neither resolves the cost of that direct execution.
