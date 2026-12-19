# Finding what to compare in a proof by cases

[Try the SK filter](https://tertiozhang.github.io/algebra-in-sk/#numbers/split-search) · [Program](split_search.py) · [First example in the book](../book/en/primes.md#split-search)

In the [paired chains](deep_cuts.md), comparing two prime counts saved exponentially many rounds of rounding. Can we find the right comparison without supplying the pair?

For the two-slot, one-rule-per-head systems defined below, **five counts are necessary and sufficient for a one-split proof to exist while every individual count and every difference of two counts fails**. The lower bound here is a finite exhaustive computation. The five-count example has a short proof by hand. Its only successful splits compare sums of two counts with sums of two others, even when all integer coefficients and thresholds are allowed.

## A five-count example

Use five positive integers a through e. Write G for the product of their squares. Each premise starts with G. Add two copies of the head and remove one copy at each listed slot. A dash removes nothing. Look for a positive common divisor of all premises that fails to divide G.

| Head | Slots | Required counts at a missing prime |
|---|---|---|
| a | –, b | $2A\ge B+1$ |
| b | –, c | $2B\ge C+1$ |
| c | b, d | $2C\ge B+D+1$ |
| d | d, e | $D\ge E+1$ |
| e | a, a | $2E\ge 2A+1$ |

As in [strict averages](strict_means.md), take a prime whose exponent in the divisor exceeds its exponent in G. Its multiplicities in the inputs must obey the displayed inequalities. Conversely, take powers of two with any such integer counts and use the divisor $2G$. No smaller prime can realize a given positive count with a smaller input.

The least counts are $(2,3,4,4,3)$ by monotone iteration from zero. Thus the smallest possible largest input is 16. With fractions, $(3/2,2,3,3,2)$ is feasible at height three. Here is what the search found for the missing step.

$$
U=B+D-A-C,\qquad V=A+C-B-E.
$$

Adding rows 1 and 3 gives $2U\le D-2$. Adding rows 2 and 5 gives $2V\le C-2$. Row 4 gives $U+V=D-E\ge1$. If every count is below four, both U and V are below one. Their sum then forces both to be strictly positive. Either one being integral suffices for a contradiction.

For example, split on whether $A+C\le B+E$ or $A+C\ge B+E+1$. In the first branch $U\ge1$ forces $D\ge4$. In the second $V\ge1$ forces $C\ge4$. In terms of the original integers, adding counts means counting the prime in a **product**. Comparing these sums asks which of two products contains more copies of this particular prime.

### Four points rule out every simpler choice

Divide each row by four. Every point satisfies all five inequalities below height four.

| $4A$ | $4B$ | $4C$ | $4D$ | $4E$ | What is integral |
|---:|---:|---:|---:|---:|---|
| 6 | 8 | 12 | 12 | 8 | B, C, D, E and their differences |
| 8 | 10 | 14 | 14 | 10 | A |
| 9 | 9 | 14 | 15 | 11 | A − B |
| 7 | 10 | 15 | 15 | 11 | A − C, A − D, A − E |

Each proposed simple split leaves at least one of these points in one of its branches, whatever threshold it chooses. Together with the two additions above, this verifies the separation from simple comparisons by hand.

## What counts as one split?

Fix n heads. Each has one unordered pair of slots from $0,1,\dots,n$, allowing repetitions and self-reference. Slot 0 means a constant zero count. We work with the original rows

$$
Mv\ge\mathbf1,\qquad (Mv)_i=2v_i-v_j-v_k,\qquad v\ge0 .
$$

In particular, a row with a repeated slot keeps its original right side. Rounding it separately would add a proof rule. H is the minimum possible maximum integer count, when feasible. To prove this bound, suppose all coordinates are strictly below H. Call the resulting **real** feasible points low. If none exist, linear reasoning suffices.

A [split disjunction](https://optimization-online.org/wp-content/uploads/2011/11/3236.pdf#page=1) chooses an integral vector c and integer q, then branches on $c\cdot v\le q$ or $c\cdot v\ge q+1$. Allow only real linear reasoning within a branch. Success means precisely

$$
q<c\cdot v<q+1\quad\text{at every low point.}
$$

Swapping branches replaces $(c,q)$ with $(-c,-q-1)$. No auxiliary integer variables, extra rounding or repeated splits are allowed. We make no priority claim for the method or counts.

## How six examples limit infinitely many choices

Let $f(v)=c\cdot v-q$. At a low point on a half-integer grid, $f$ must equal $1/2$. At a quarter-grid point its only possible values are $1/4,1/2,3/4$. This turns the unknown coefficients themselves into a system of equations.

For the five counts the program obtained the following six points, displayed after multiplication by four.

```text
4A  4B  4C  4D  4E
 6   8  12  12   8
 8  10  14  14  10
 8   9  14  14  10
 9   9  14  15  11
 7   9  14  14   9
 7   9  14  14  10
```

Append a column of −4 to these rows. The matrix is invertible. The first two right sides must be 2 and each remaining right side is 1, 2 or 3. Just $3^4=81$ right sides cover **all** possible successful comparisons. Solving exactly leaves 36 integral solutions, 18 up to sign. Checking the closed cap $v_i\le4$ leaves the two splits above. The program enumerates its 12 vertices independently by tight rows and Cramer's rule.

Why do closed-cap checks work? Every point on the cap is a limit of low points by mixing with the least real point. Hence $0\le f\le1$ on the cap is necessary. Also check $0<f<1$ at the least real point. These tests suffice. From that point continue the ray through any other low point until the first cap contact. All row slacks remain nonnegative along this ray. Strictness at the start and the closed bounds at the far end give strictness in between.

The search for test points raises one coordinate at a time on a grid with denominator $d=2,4,8$. In scaled units propagate each lower bound using $w_i\gets\max(w_i,\lceil(d+w_j+w_k)/2\rceil)$. Stop raising a coordinate once the cap is reached. Keep independent rows until the affine coefficients are determined by their values. Failing to find a basis gives **unknown**. The same propagation at $d=1$ computes H. On a trap-free system all these iterations terminate since a sufficiently large multiple of a positive integer solution bounds every finite seed.

## A faster test for pairs, for any n

A nonempty set of heads with both slots inside it is a trap. Summing is unnecessary. Its least count would have to be strictly larger than the average of two counts at least that large. When no trap exists, $Mv\ge0$ implies $v\ge0$. Otherwise the negative minimum would propagate to both slots of every minimizing head and give a trap. Hence M is invertible with $R=M^{-1}\ge0$. The least real point is $\ell=R\mathbf1$. Clearing denominators gives an integer solution.

Suppose $\max\ell<H$. Every feasible vector has the form $\ell+Rs$ with $s\ge0$. For each column i compute just one point

$$
p^i=\ell+\alpha_i R_{\cdot i},\qquad
\alpha_i=\min_{k:R_{ki}>0}\frac{H-\ell_k}{R_{ki}}.
$$

The maximum of column i occurs at i. Otherwise the positive maximum would propagate to both slots away from i, giving a trap. In particular $R_{ii}>0$.

To maximize $v_i-v_j$ on the closed cap, replace v by the point z on ray i with $z_i=v_i$. Then $v-z$ vanishes at i and satisfies every other homogeneous row. The same negative-minimum argument shows $v-z\ge0$. Thus z stays inside the cap and only improves the difference. The difference increases weakly along the ray, so its maximum occurs at $p^i$. Exchange i and j for the minimum. With j the dummy zero, the minimum is at $\ell$.

This reduces all pair tests to **n+1 points**. Choose the order with the larger fractional part first. The only possible threshold is $q=\lfloor\ell_i\rfloor-\lfloor\ell_j\rfloor$. Equal fractional parts exclude both orders. Check the open gap at the start and both closed ends using the two contacts. For n through three we check the extrema against all vertices as well.

## Finite census

Every row has $\binom{n+2}{2}$ choices. The program merges simultaneous renamings of heads and slots, counts each orbit with its actual size and checks disjoint coverage. The following entries count labelled systems. The first two columns after the total handle traps and already established real bounds. Single and pair columns refer to the available simple proofs. “Sums required” means a split works but no count or pair difference works. “None” excludes **every** one-split proof under the rules above.

| n | Total | Trap | Real bound | Both simple kinds | Single only | Pair only | Sums required | None |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 3 | 1 | 1 | 0 | 1 | 0 | 0 | 0 |
| 2 | 36 | 15 | 10 | 4 | 3 | 2 | 0 | 2 |
| 3 | 1,000 | 444 | 192 | 126 | 85 | 75 | 0 | 78 |
| 4 | 50,625 | 22,830 | 7,292 | 7,028 | 3,529 | 4,428 | 0 | 5,518 |
| 5 | 4,084,101 | 1,833,075 | 464,840 | 578,390 | 221,551 | 380,930 | 1,080 | 604,235 |

The five-head census used 36,796 representatives. Half and quarter grids left 13 representatives unresolved before checking more points or verifying surviving candidates. Eighths ruled out four. The other nine admit comparisons of two sums. Four have one working split each and five have two, up to exchanging branches. Every successful normal in these nine classes is a permutation of $(-1,-1,0,1,1)$. The program checks this **after** solving for unrestricted coefficients. No unknown systems remain through five heads.

A tiny negative control uses $2A\ge1$, $2B\ge1$, $2C\ge A+B+1$. The integer height is two. Below two the four feasible points $(1,1,3),(2,1,3),(1,2,3),(1,1,2)$ divided by two force f to equal one half at four affinely independent points. This would require c zero and q nonintegral.

## Returning to the paired chains

For [those chains](deep_cuts.md) of length $m\ge2$, the only successful splits up to branch exchange use $Y-X$ and $T-Y$ at threshold zero. Here is a proof for all lengths.

Keep the previous notation $L=2^m-1$, $H=2L+1$, $d=Y-X$ and let $e=T-X-1\ge0$. Eliminating the two chains gives $X-Ld\ge L$ and $X+(L+1)d\ge2L+Le$. At a low point $X<2L-e$, so $e<d<1$. Thus both d and $1+e-d$ lie strictly between zero and one.

Start at the least integer vector W from the previous proof. Its A rows have margin two, its B rows and final row margin one.

* Lower X and T by half to obtain P. From P, lower any single interior $A_i$ by half or raise any single interior $B_i$ by half. These are low half-grid points. The A row being lowered has one spare unit and the B predecessor has a spare half. Comparing with P kills every interior coefficient of c.
* From W lower X and T by one, Y and all interior A counts by half. The initial A row retains margin one because both of its slots decrease. The initial B row retains margin one as well. Comparing with P forces $c_X+c_Y+c_T=0$.
* Write $c\cdot v=a d+b(T-X)$. Both W and W with only Y raised by one are feasible cap points. Their values b and $a+b$ are integers in $[q,q+1]$. At P the value is $b+a/2$, strictly inside. Hence $a=\pm1$. Orient to $a=1$, so $q=b$.
* Finally lower X by three quarters, T by one quarter and all interior A counts by half from W. This low point gives $d=3/4,e=1/2$. The test $0<d+be<1$ leaves only $b=0,-1$.

At length one the interior A slot is absent. An additional comparison works since the first inequality gives $d+e<1$ and $d>e\ge0$.

## What actually runs in SK

[The book](../book/en/primes.md#split-search) defines `Filter` using the [three-way selector](number_choice.py). Its six Church inputs check $a>b$, $c\ge d$ and $e\le f$ in order. For general forms the first comparison checks the smaller of the two distances to the edges against zero. The other two compare the extremal values with zero and one. Python shifts both sides by a common offset when needed, clears denominators and divides out a common positive factor. Equal tuples reuse SK results. Exhausting a reduction budget raises an exception.

Python generates systems, does exact rational linear algebra and supplies bounds to the SK selector. The SK [strict-average iteration](strict_means.py) also reconstructs the integer witness in the five-count example. The general proofs and the short explanation by addition are external mathematical arguments. The proof search language was chosen by hand.

```sh
python3 -B research/split_search.py
python3 -B research/split_search.py --full
python3 -B research/split_search.py --census
```

The default includes the five-count example and the census through three. The second goes through four. The last covers all five. An open question is whether comparisons of larger sums can become indispensable as the number of counts grows.
