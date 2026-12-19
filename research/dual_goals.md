# A proof or a counterexample from the same SK term

[Lesson 50](../book/en/primes.md#dual-goals) · [Toggle a premise](https://tertiozhang.github.io/algebra-in-sk/#numbers/dual-goals) · [Source](dual_goals.py)

In [the previous experiment](linear_check.md) we supplied a counterexample by hand. Can we compile the **premises alone** so that a new goal gets either a proof or an assignment that breaks it? Here is a complete construction for independent homogeneous linear inequalities with rational coefficients over unrestricted real variables. The basis calculation runs in Python. A single closed SK term takes the compiled system and a goal as arguments, chooses the outcome and builds its evidence. We check that evidence against the original rows.

## Why 316 can be too large

Use the [five premises](linear_check.md#the-five-inequalities) from the prime interval estimate, with variables ordered as $(p,t,v,w,z,X,Y,B,D)$. Ask which coefficients $k$ give

$$
420p\le360X+1260Y+112B+kD.
$$

* With those five premises alone the exact answer is **$k=315$**. The weights $(420,420,35,60,14)$ give the inequality by addition. At $v_*=(9,0,5,0,4,0,0,0,12)$ every premise is tight. The right side minus the left is $12(k-315)$. Both $v_*$ and $-v_*$ are allowed, so this difference must vanish.
* Add $D\ge0$ and the answer becomes **$k\ge315$**. Use the extra row with weight $k-315$. The positive point still rules out all smaller $k$.

This argument covers real $k$. The program takes integer coefficients, or rational coefficients after positive scaling. In the prime application $D=12Y\ge0$. The negative point exposes a missing sign assumption in an abstract implication. It gives no counterexample to the prime estimate.

## Compiling the premises

Let $A$ have $m$ independent rows $A_i$ in $n$ variables, $1\le m\le n$. After clearing denominators, all entries are integers. We seek to decide

$$
Ax\ge0\quad\Longrightarrow\quad gx\ge0
$$

for a row $g$. Complete $A$ to a square invertible matrix by appending coordinate rows as needed during elimination. For each column of its inverse multiply by a positive common denominator $d_i$ to obtain an integer vector $v_i$. These $n$ vectors form a basis, and

$$
A v_i=d_i e_i\quad(i\le m),\qquad A v_i=0\quad(i>m).
$$

Here $e_i$ is a coordinate vector in $m$ dimensions. Every $v_i$ is feasible. For the last $n-m$ vectors, called free directions below, the opposite sign is feasible too.

## What the SK term decides

`Solver system goal proof point` traverses the compiled list. A goal is a function that feeds its positive and negative coefficient parts to an argument. Two functions stored with each vector consume these same parts to compute natural numbers $p,q$ with $p-q=gv_i$. Writing $g=g^+-g^-$ and $v=v^+-v^-$, these are

$$
p=g^+v^++g^-v^-,\qquad q=g^+v^-+g^-v^+ .
$$

| Probe | $p<q$ | $p=q$ | $p>q$ |
|---|---|---|---|
| Row $i\le m$ | Return $v_i$ | Save $0/d_i$ | Save $(p-q)/d_i$ |
| Free direction | Return $v_i$ | Continue | Return $-v_i$ |

The encoding uses a zero scale tag for a free direction. The comparator sees the two sums before any subtraction. Subtraction on naturals clamps negative answers to zero, so reversing these operations would hide negative scores. A successful step wraps the proof receiver so it can prepend a fraction when the rest succeeds. The point receiver stays unchanged. A late counterexample therefore discards all provisional multipliers. `REPORT` exposes the selected output with distinct tags. Python decodes the numbers and independently evaluates the original rows or their weighted sum.

**Completeness.** Each returned point satisfies the premises and makes the goal strictly negative. If no point is returned, put $\lambda_i=gv_i/d_i$ for $i\le m$. All these numbers are nonnegative. The rows $g$ and $\sum_i\lambda_i A_i$ agree on each of the first $m$ vectors by construction. Both vanish on the other vectors. Agreement on a basis proves equality, so the weights prove the implication for every real input. They are unique by independence.

This is a dual basis construction using standard nonnegative linear certificates. Compare the Farkas rule in [A Simple Proof Format for SMT](https://ultimate.informatik.uni-freiburg.de/smtinterpol/smt2022.pdf#page=7). The proof above and the choice of representation are external. The program computes the evidence for an individual query.

## How many tests are necessary?

Fix the premises and let the unknown goal be a rational linear form. Two ways of observing it have different sharp bounds.

1. **Directional queries.** A query at a rational vector gives the sign of the score, including a separate zero outcome. The table decides validity with at most $n$ queries. Exact scores also recover the proof. Even an adaptive deterministic procedure receiving exact scores needs $n$ in the worst case. Follow the transcript for the zero goal. Fewer than $n$ vectors have a common nonzero rational annihilator $h$. Both $h$ and $-h$ give the same answers as zero. At least one fails on a feasible basis vector, whereas zero is valid.
2. **A fixed list of feasible points, accepting exactly when every score is nonnegative.** For $m=n$, the same $n$ points suffice. For $m<n$, add just one point $-\sum_{i>m} v_i$. Its score forces all nonnegative free scores to sum to zero. To see why $n$ points cannot suffice in this case, dependent points leave an undetected annihilator. On $n$ independent points we can assign all scores 1 and still perturb the resulting goal slightly in any rational direction while keeping every score positive. Some such goal lies outside the proper row span of $A$, so it is invalid. Thus the minimum here is $n+1$.

For the five rows in nine variables these counts are **9 and 10**. Testing the two signs of each free direction separately would use 13 points. The bounds count mathematical queries. The SK implementation computes two natural sums per direction and may repeat work during reduction. The lower bounds impose no restriction on programs that inspect the syntax of the goal directly.

## Reproduction and limits

Run `python3 -B research/dual_goals.py --full`. Step counts use full leftmost outermost reduction including observation, excluding compilation and replay.

| Rows | $k$ | Output | S/K contractions |
|---|---|---|---|
| 5 | 105 | $v_*$ | 220,569 |
| 5 | 315 | weights 420, 420, 35, 60, 14 | 362,861 |
| 5 | 316 | $-v_*$ | 282,955 |
| 6 | 105 | $v_*$ | 38,016 |
| 6 | 315 | same weights followed by 0 | 483,592 |
| 6 | 316 | same weights followed by 1 | 484,045 |

The extended test covers all ordered one- and two-row systems in two variables with entries in $\{-1,0,1\}$. For each of 56 independent systems it checks 25 goals against the nine points in that grid and replays the evidence. In two dimensions a perpendicular to a nonzero row has coordinates in the same grid, so it contains the required boundary directions. The compiler refuses 34 dependent systems. A refusal says nothing about validity. A reduction exceeding five million steps remains unknown. The browser checks the displayed family with integral weights. The Python replay also handles fractions.

The construction assumes correctly encoded finite data. The general proof covers the linear step only. Analytic estimates and the induction linking them to primes still require separate justification.
