# A proof and a counterexample through the same SK checker

[Lesson 49](../book/en/primes.md#linear-check) · [Change a proof step](https://tertiozhang.github.io/algebra-in-sk/#numbers/linear-check) · [Program](linear_check.py)

The [prime interval proof](prime_cover.md#a-better-upper-bound-from-the-second-run) used an error coefficient of 80. Here we obtain, for real $x\ge1$,

$$
\psi(x)\le \frac{90}{77}Ax+60\sqrt x.
$$

A closed SK program searches for the multipliers that cancel four unknown quantities. It computes the ratios that close the induction. A second SK program checks a claimed consequence and, with the data transposed, can check a counterexample. The estimates feeding the linear step and the induction itself are external mathematics.

## What the checker accepts

Write each premise as $r_i\cdot v\ge0$ and a goal as $g\cdot v\ge0$. Given nonnegative integer weights $m_i$, `Check` requires

$$
\sum_i m_i r_{ij}=g_j\quad\text{for every column }j.
$$

Then adding the weighted premises gives the goal for every real assignment satisfying them. This is the direct implication behind standard linear certificates. Compare the Farkas rule in [A Simple Proof Format for SMT](https://ultimate.informatik.uni-freiburg.de/smtinterpol/smt2022.pdf#page=7). Rational statements can be scaled by positive common denominators before encoding. The implementation checks equality of the supplied rows and weights in integer coordinates. It does not decide all implications.

The compiler moves each negative coefficient across the equality and places the two nonnegative sums in a pair of functions. Each function accepts the same tuple of weights. The goal coefficient is a fixed constant in that column, so an all-zero tuple cannot prove a nonzero target. The SK term folds the column list, comparing both results and rejecting on the first mismatch. The Python interface checks dimensions and encodes only natural weights. These guarantees assume well-formed encoded data. Arbitrary untyped SK expressions are outside this contract.

## The five inequalities

Use the [period-30 filter and its factorial estimate](prime_filter.md#converting-the-three-numbers-to-a-bound). All logarithms have base 2. For $x\ge10$ put

$$
p=\psi(x),\quad t=T(x),\quad v=\psi(x/6),\quad w=\psi(x/7),\quad z=\psi(x/10).
$$

Write $X=Ax$, $Y=5\sqrt x$, $B=uX$, $D=rY$ for nonnegative parameters $u,r$. Seek $p\le B+D$. The smaller arguments may use the induction hypothesis. The proof uses the following rows.

| Premise | Justification | Copies |
|---|---|---|
| $p\le t+v-w+z$ | The first two runs of ones in the filter | 420 |
| $t\le X+2Y$ | $E(x)\le10\sqrt x$ | 420 |
| $12v\le2B+5D$ | $1/\sqrt6\le5/12$ | 35 |
| $7w\ge X-7Y$ | $E(x/7)\le5\sqrt x$ | 60 |
| $30z\le3B+10D$ | $1/\sqrt{10}\le1/3$ | 14 |

Here $E(y)=5(2+\log y)$. For the fourth premise, $2+\log(10/7)<3<\sqrt{10}$, and $\sqrt x-2-\log(x/7)$ increases for $x\ge10$. The second premise follows from $2+\log x\le2\sqrt x$ on the same range. The fourth row must be used in the displayed direction because $w$ occurs with a minus sign in the first row.

## What is searched and what is recovered

If the first multiplier is $m>0$, canceling $t,v,w,z$ forces the others to be $m,m/12,m/7,m/30$. This elimination pattern is given to the program. `Search` tries positive multiples of 30 in increasing order and uses SK division to test 7 and 12. Thirteen trials end without a witness. The fourteenth yields 420, the least possible positive integer multiplier. Exhausting the budget alone cannot establish impossibility.

`Pack` turns this answer into the five weights without host decoding. `Solve` checks the internal columns and reads the remaining coefficients from the premise matrix. Their combined inequality is

$$
420p\le360X+1260Y+112B+315D.
$$

The residual program returns four Church numerals **360, 308, 1260, 105** in 1,813,208 contractions including observation. The two denominators here are $420-112$ and $420-315$. The fixed sign pattern makes these differences nonnegative. The generic checker compares both sides directly, with no truncated subtraction.

To obtain $p\le B+D$ for independent nonnegative $X,Y$, it suffices to take

$$
u=\frac{360}{308}=\frac{90}{77},\qquad r=\frac{1260}{105}=12 .
$$

The program returns the unreduced pairs. The host simplifies the fractions. Since $Y=5\sqrt x$, the error coefficient is 60. Below 10 the elementary bound $\psi(x)\le2x$ suffices. Induction on expanding ranges now proves the claimed bound. The earlier coefficient 80 remains valid.

These thresholds are sharp **for the five abstract rows with independent inputs**. Put the last four premises at equality and choose $p=t+v-w+z$. For $X=1,Y=0$ this forces $308u\ge360$. For $X=0,Y=1$ it forces $105r\ge1260$. No sharpness claim is made for the analytic function, where $X,Y$ are linked and the square-root estimates need not be tight.

## Why rejection can be strengthened

A mistaken draft put 105 in place of 315 in the weighted inequality. Those numbers have different roles. The contributions to $D$ are $35\cdot5+14\cdot10=315$. The number 105 is what remains after rearranging.

Rejecting one certificate still leaves open whether a different certificate could work. Here the same checker can verify a counterexample. Take the coordinates in order

$$
(p,t,v,w,z,X,Y,B,D)=(102,79,20,10,13,77,1,90,12).
$$

All five premises and the correct target are tight. The incorrect target misses by $210\cdot12=2520$. Therefore it does not follow from the five rows. The numbers describe an abstract assignment, without asserting they occur at a common real input to $\psi$.

Transpose the array so each **variable** supplies one weight and each **inequality** becomes one column. Now `Check` tests the exact slacks, including the negative last one. Reproduce this from `research/` with the following code.

```python
from linear_check import CHECK, ROWS, GOAL, TYPO, app, columns, nat, read, weights, ZERO

values = (102,79,20,10,13,77,1,90,12)
matrix = tuple(zip(*ROWS, GOAL, TYPO))
slacks = (0,0,0,0,0,0,-2520)
term = app(CHECK, columns(matrix, slacks), weights(values), nat(1), ZERO)
assert read(term, 4_000_000) == (1, 2_189_836)
```

The default two-million-step observation budget was insufficient. It left the verdict unknown. Raising the budget here allows a complete check. This use of a transpose assumes a nonnegative assignment. Signed assignments would need a different encoding.

## Replaying the programs

Run `python3 -B research/linear_check.py --full`. Besides reading the coefficients, the program independently checks the nine columns of the stated goal with the search result, and rejects the reversed fourth premise, the erroneous coefficient, zero weights and 73 single-entry changes to premises, goals or weights. The mutation tests provide finite regression evidence. Soundness of accepting a well-formed certificate follows from adding nonnegative multiples.

Two implementation choices matter. Large Church constants are built by doubling to keep the abstraction tree shallow. In a product of a weight and a known constant, iterating the weight on the constant avoids repeatedly evaluating a division. The difference operator uses a stack with an empty case and a case holding the preceding stack and successor length. Popping the empty stack leaves it empty. Thus $m$ pops after $n$ pushes give $\max(n-m,0)$. The stack is an SK term throughout.
