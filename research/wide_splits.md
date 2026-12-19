# A short proof can have to compare long products

[Run the SK comparison](https://tertiozhang.github.io/algebra-in-sk/#numbers/wide-splits) · [Code](wide_splits.py) · [First example](../book/en/primes.md#wide-splits) · [Previous split search](split_search.md)

**Theorem.** For every integer $t\ge1$ and every $m\ge144(t+2)$ there is a system of $2m+1$ prime counts, one two-slot rule per count, with the following properties.

* The least possible largest input in a divisibility counterexample is $2^{m+2}$.
* One comparison of two sums of m counts proves the bound.
* Every proof by one integer split, after possibly exchanging branches, has negative coefficients on at least t different counts and positive coefficients on at least $t+1$ others. More precisely, we force coefficients −1 and +1 at specified positions. The coefficients elsewhere and the threshold are unrestricted integers.

Thus the minimum number of counts needed in the split grows linearly in the number of variables, up to constant factors. A sum of prime counts is the prime count in a product. Even allowing repeated factors, no fixed number of distinct inputs on either side suffices.

The proof model matters. We split once on $c\cdot v\le q$ or $c\cdot v\ge q+1$ in the original count coordinates. Inside each branch we may use arbitrary real linear reasoning. This measures how many coordinates a split needs. It leaves open what is possible with several splits, separate rounding steps or new integer variables. A comparison of prime counts in two products is different from comparing their numerical magnitudes.

For context, [Dey, Moran and Xu](https://arxiv.org/abs/2408.05392) study lists of sparse splits for binary mixed-integer programs. [Dey, Dubey and Molinaro](https://arxiv.org/abs/2103.09807) study lower bounds on tree size with general disjunctions. The argument below concerns the support of one split for this particular family. No priority claim is intended.

## Constructing the rules backwards from cancellation

Use $m\ge4$. The heads are $A_2,\ldots,A_{m+1}$, $B_2,\ldots,B_{m+1}$ and E. Abbreviate $C=A_{m+1}$ and $D=B_{m+1}$. Each row with head X and slots Y, Z means $2X-Y-Z\ge1$. A zero slot contributes nothing.

| Head | Slots |
|---|---|
| $A_2$ | $0,B_3$ |
| $A_3$ | $B_2,B_2$ |
| $A_i$ for $4\le i\le m+1$ | $B_{i-1},B_i$ |
| $B_2$ | $0,A_4$ |
| $B_3$ | $A_2,A_3$ |
| $B_i$ for $4\le i\le m$ | $A_{i-2},A_{i+1}$ |
| D | $D,E$ |
| E | $A_{m-1},A_m$ |

To read these as [monomial premises](strict_means.md), start with the product G of all input squares. For each row add two copies of the head input and remove one copy at each nonzero slot. A divisor of all these products missing G must have a prime whose multiplicities in the inputs obey the rows. An input zero cannot give a counterexample. Conversely, use powers of two with the indicated counts and divisor $2G$. Since two is the smallest prime, minimizing the largest input reduces to minimizing the largest count.

Let U be the sum of the B counts minus the sum of the A counts. Let $V=D-E-U$. The two groups of rows were chosen so their slots use every opposite head twice, except for one endpoint used once. In the second group E takes the place of D as a head. Summing each group, and retaining the D row, gives

$$
D-2U\ge m,\qquad C-2V\ge m,\qquad U+V=D-E\ge1.
$$

Split on $U\le0$ or $U\ge1$. In the first case $C\ge m+2$ and in the second $D\ge m+2$. A matching integer point is $A_i=B_i=i+1$ and $E=m+1$. Write $H=m+2$.

## How to force a long comparison

The proof has two parts. First, far from the top a change to one rule affects the two endpoints almost equally. Next, the coefficients are integers. This turns approximate equality into a sequence of forced signs.

### 1. A restriction on every successful split

Let M denote the matrix of the displayed rows. The real vector $\ell$ given by

$$
A_i=i,\qquad B_2=5/2,\qquad B_i=i\ (i\ge3),\qquad E=m
$$

satisfies $M\ell=\mathbf1$ and lies strictly below H. There is no closed set of heads containing both slots of each of its rows, since its smallest entry in $\ell$ would violate that row. Hence $R=M^{-1}$ exists and is nonnegative by the [minimum principle](split_search.md). Indeed, a negative minimum in any x with $Mx\ge0$ would force both slots to have that minimum. The kernel is therefore trivial by applying this to both signs.

Any successful split must have $q<c\cdot v<q+1$ throughout the real feasible set with all components below H. Otherwise one branch would still admit a point. At $\ell$ this forces $c\cdot\ell=q+1/2$, so the coefficient of $B_2$ is odd.

Write $b=2R^\top c$. For each column $r=R_{\cdot j}$ we may move from $\ell$ in direction r until we first reach the cap H. Along this ray the jth row alone gains slack. The last allowed distance parameter is $\alpha=\min_{i:r_i>0}(H-\ell_i)/r_i$. At $\ell+s r$ the split value is $q+1/2+s b_j/2$. Letting s tend to $\alpha$ from below gives

$$
|b_j|\le \max_i \frac{r_i}{H-\ell_i}. \tag{1}
$$

Two useful identities hold for a column indexed below the endpoints. First, $r_C+r_D=1$ because adding both group sums and twice the D row gives $C+D$. Second, $0\le r_i\le r_j\le\ell_j$. A positive maximum away from j would propagate along both slots until it hit j or formed a closed set. The last inequality follows from $R\mathbf1=\ell$.

### 2. The two endpoints become nearly indistinguishable

Put $L=3t+4$. We will only need columns j labelled $A_i$ or $B_i$ with $i\le L$. Fix one. Write $x_i=r_{B_i}$. Above level L all the rows are homogeneous. Substitute the A rows into the B rows to get

$$
3x_i=x_{i-3}+x_{i-2}+x_{i+1}\quad(L+2<i\le m),\qquad
x_{m+1}=(x_{m-2}+2x_{m-1}+x_m)/4.
$$

The shift by two keeps the substituted A rows away from the source j. Take $k\ge L+2$ and use the recurrence only for $i>k$.

All entries above k are between the extremes of $x_{k-2},x_{k-1},x_k$. An extremum outside this range would propagate to a smaller index by the averaging equations. Suppose $k+3\le m$. Each of $x_{k+1},x_{k+2}$ has weight at least $1/3$ on $x_{k-1}$. The next entry has weight at least $1/9$ on that same value via $x_{k+1}$. The range of the new triple is therefore at most $8/9$ of the old one.

Take $s=6(7t+14)$ blocks from $k=L+2$ and put $K=L+2+3s$. We have $K+2L\le m$ and $L\le2^{t+2}$. The initial range was at most L, so the last range is at most

$$
\delta=L(8/9)^s\le 2^{-6t-12},
$$

using $(8/9)^6<1/2$. Both $r_D$ and $r_C=(x_m+x_{m+1})/2$ are in that interval. They sum to one. Every B entry from K onwards, every A entry above K and the E entry are therefore at most $1/2+\delta$. At earlier indices $r_i\le L$ and $H-\ell_i\ge2L$. Applying (1) gives

$$
|b_j|\le1/2+\delta\quad\text{for every index in the chosen prefix.} \tag{2}
$$

### 3. Turning estimates into exact coefficients

Call the heads which use a given slot its parents, counting repetitions. Since $M^\top b=2c$, a slot X with parents P and Q obeys

$$
b_X-c_X=(b_P+b_Q)/2. \tag{3}
$$

The only parents of $B_2$ are two copies of $A_3$. Thus $c_{B_2}=b_{B_2}-b_{A_3}$ is odd with absolute value below two. Reverse the split if needed to make it +1. Now $b_{B_2}$ is within $\delta$ of $1/2$ and $b_{A_3}$ within $\delta$ of $-1/2$. Only $A_2,B_2$ use a zero slot, so $b_{A_2}+b_{B_2}=2\sum c_i$. By (2) this even integer is zero. Thus $b_{A_2}$ is also close to $-1/2$.

Call a value near $1/2$ positive and one near $-1/2$ negative in the following propagation. If $b_X$ is within $\epsilon<1/4$ of either half and both parents satisfy (2), their average by (3) is within $\epsilon$ of a half with one of the two signs. This follows because $c_X$ is integral. Each parent must be within $2\epsilon+\delta$ of that **same** half, since neither can exceed the bound (2) in magnitude.

* For $i=3,\ldots,L-1$ reach $B_i$ from the slot $A_{\max(2,i-2)}$. That slot is already negative. The other parent used in this step is also inside the prefix. The parents of $B_3$ are $A_2,A_4$. The parents of $B_i$ for $4\le i<L$ are $A_i,A_{i+1}$. In each case one is already negative, which forces the next A negative. This induction uses at most $2(L-3)=6t+2$ propagation steps. The error after d steps is bounded by $(2^{d+1}-1)\delta<1/4$.
* For $i=4,7,\ldots,3t+1$ the parents of $A_i$ are $B_2,B_6$ at the first step, then $B_{i-1},B_{i+2}$. The first parent is positive, initially by the orientation and thereafter by the previous step. The propagation rule for this negative A slot forces both parents to agree in sign. Thus $B_{i+2}$ is positive. The A slot is negative with two positive parents, forcing $c_{A_i}=-1$ by (3). The positive $B_{i+2}$ has two negative parents, forcing $c_{B_{i+2}}=+1$.

In particular the coefficients on $A_4,A_7,A_{10},\ldots,A_{3t+1}$ must all equal −1 and those on $B_2,B_6,B_9,\ldots,B_{3t+3}$ must all equal +1 (truncate each progression at its stated endpoint). These are the claimed counts. This proves the theorem for all t. The constants allow ample room for the error estimates.

## A finite check and a reusable SK term

For four pairs, [the affine test method](split_search.md) chooses two half-grid and eight quarter-grid points. The $3^8$ assignments to their fractional values leave 1,620 integral affine forms. The start and nine cap contacts leave four oriented forms, exactly U and V at threshold zero and their reversals. The group sums above prove sufficiency. Thus the smallest comparison for this instance has eight nonzero entries.

For longer instances the program computes individual columns by guessing $r_{B_2}$, propagating the other equations and solving the last linear condition at D. It checks $Mr=e_j$ exactly and compares with full inversion at small sizes. Direct use of (1) allows a smaller m than the uniform estimate. For example, with 432 pairs the finite check forces at least 37 negative and 38 positive entries. These lower bounds need not be sharp.

```text
Range  = [n h z] n ([p i] h i (p (Next i))) (K z) Two
Sum    = [n a] Range n ([i] Add (a i)) Zero
Branch = [n a b c d] Pick (Sum n a) (Sum n b) d c c
```

`Range` lists the indices from 2 through $m+1$ when given a constructor. Change the action and it adds a row. `Pick` is the [three-way comparison](number_choice.py). The single closed program `Branch` selects D if B has the larger sum and C otherwise. The same SK term handles every length. The number of different counts that a successful comparison must mention can grow even though the length of the program describing it stays fixed.

The family and general proof were constructed externally. Python performs exact linear algebra and builds finite certificates. SK generates the index sequence, executes the sums and selects the branch, and also checks the small cases by [integer iteration](strict_means.py). The SK term presumes the stated rules. It does not certify the theorem for arbitrary inputs.

```sh
python3 -B research/wide_splits.py
python3 -B research/wide_splits.py --full
```

The extended check covers all browser inputs, all columns through twelve pairs and selected prefix certificates through 576 pairs. Budget exhaustion is unknown.
