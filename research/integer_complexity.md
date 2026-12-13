# When do all shortest formulas inherit a factor of three?

[Change the input](https://tertiozhang.github.io/algebra-in-sk/#numbers/integer-complexity) · [Beginner lesson](../book/en/natural-numbers.md#what-changes-when-every-1-becomes-a-2) · [Experiment](integer_complexity.py) · [Chinese notebook](../研究日志.md#integer-complexity)

A formula is a binary tree with leaves 1 and internal operations addition or multiplication. Each occurrence of 1 costs one. Parentheses are free. Repeated subtrees cost their full size each time. Let $C(n)$ be the least cost for $n\ge1$. For each shortest formula replace all leaves by the same input $X$. Write $\mathcal P(n)$ for the set of resulting polynomials, identifying equal coefficient vectors. Equivalently, two formulas agree after substitution at **every** natural input.

The structure of the optimal set can change even when the cost grows exactly as expected. The first example for $n\ge2$ occurs at $11\to33$.

| Target | Minimum ones | Distinct polynomials | Their values at 2 |
|---|---:|---:|---|
| 11 | 8 | 3 | 40, 42, 74 |
| 33 | 11 | 6 | 240, 252, 258, 444, 514, 1026 |
| 99 | 14 | 6 | 1440, 1512, 1548, 2664, 3084, 6156 |

Tripling by multiplication with $1+1+1$ maps $P(X)$ to $3XP(X)$. It multiplies the readings at 2 by six. Only three of the six readings for 33 arise this way. From 33 onward this map gives the entire next set at every step.

## Background and scope

The maximum achievable value for a given budget and the numerical stability of integer complexity are established results. See [Altman and Zelinsky, §§1–3](https://arxiv.org/pdf/1207.4841#page=2) and [Altman, Theorem 1.3 and Definition 1.4](https://arxiv.org/pdf/1606.03635#page=2). The search adapts [Arias de Reyna and van de Lune's bound on summands](https://arxiv.org/pdf/1404.2183#page=5). For more on the algorithm see [Cordwell et al.](https://arxiv.org/abs/1706.08424).

Our additional question concerns **every optimal tree**. The existence of one optimal factorization with a separate 3 does not imply that every optimal tree has such a factor. Below we give a direct ternary digit argument, an explicit sufficient threshold and the exact polynomial sets for one family. We make no claim of priority for these arguments. Cost here counts ones in arithmetic formulas. The number of S and K leaves in a compiled program and its reduction time are separate measurements.

## Searching all optimal last steps

The maximum value $E(m)$ possible with $m$ ones is $E(1)=1$, and for $m\ge2$,

$$
E(3j)=3^j,\quad E(3j+1)=4\cdot3^{j-1},\quad E(3j+2)=2\cdot3^j.
$$

One proof uses the largest product of positive parts summing to $m$. For $m\ge2$ no maximizing partition needs a 1, and splitting a part $r\ge5$ into 3 and $r-3$ increases the product. Replace fours by pairs of twos and three twos by two threes. This gives the displayed formula. The products also bound arbitrary formulas by induction. For a product, concatenate the two partitions. For a sum with both values at least 2 use $a+b\le ab$. Adding a single 1 is covered by $E(m+1)\ge E(m)+1$, since increasing any part by one increases the product by at least one. Every displayed maximum is attainable.

When looking for $C(n)$, a child of an optimal tree must be optimal for its own value. Start with the cost of $(n-1)+1$ and tighten it with every proper divisor pair. Call the resulting budget $M$. For a competitive sum let $t$ be the **smaller cost** of its two children. Then

$$
1\le t\le\lfloor M/2\rfloor,\qquad E(t)+E(M-t)\ge n.
$$

Find the largest such $t$ or eliminate all sums if none exists. The smaller *value* in any competitive sum is at most $E(t)$ for this largest $t$, even if the cheaper child is numerically larger. Keep ties at the budget. After finding the minimum, combine all retained child polynomials by addition or convolution, deduplicating exact coefficient vectors. One representative per vector suffices because either operation respects polynomial equality.

## A ternary bound on hidden factors

For any formula $F$ of value $v$ and cost $m$, flatten only the products at its root. Stop at a leaf or an addition. Count the resulting factors with value 3 and call their number $e(F)$. For example $3\cdot11$ exposes one such factor if 11 is a prime-valued sum. The expression $32+1$ exposes none. The definition also works on nonoptimal formulas.

Let $s(v)$ be the sum of the ternary digits and $\nu(v)$ the exponent of 3 in $v$. Define

$$
R(F)=3^m/v^3,\qquad W(F)=2^{\lfloor\log_{9/8}R(F)\rfloor}.
$$

The maximum formula above gives $R\ge1$. The code compares integer powers to avoid rounding at the boundary. We claim

$$
s(v)+2\big(\nu(v)-e(F)\big)\le W(F). \tag{1}
$$

The left side charges two units for each factor of 3 that fails to appear as a separate factor at the top.

**Products.** Both $\nu$ and $e$ add. The ternary digit sum of a product is at most the product of the digit sums, since each carry reduces their raw convolution sum by two. As $s\ge1$ and $\nu-e\ge0$, the left side for a product is at most the product of the two left sides. The ratios $R$ multiply and $W$ is supermultiplicative by the floor inequality.

**Sums.** Write $v=a+b$, $a\le b$, and $h=\min(\nu(a),\nu(b))$. Ternary addition gives

$$
s(v)+2\nu(v)\le s(a)+s(b)+2h.
$$

After removing $3^h$, at least one last digit is nonzero. If the sum ends in $j$ zeros, each of the last $j$ columns must carry. Write $W_a,W_b$ for the children's allowances. The ratio of the parent is $R_aR_b(ab/(a+b))^3$.

- At 1 the claim is immediate. At 2 it follows from $R\ge9/8$. A sum of value 3 exposes itself, so the left side is 1.
- If $a=1$ and $b\ge3$, then $R\ge3(3/4)^3 R_b=(9/8)^2R_b$. This more than covers $1+s(b)$. If $a=b=2$, $W\ge4$ suffices.
- If $a\ge2,b\ge3$ and $h=0$, then $ab/(a+b)\ge6/5$ and $W\ge2W_aW_b\ge W_a+W_b$.
- If $h\ge1$, then $ab/(a+b)\ge3^h/2$. Its cube is at least $(9/8)^{h+1}$, first at $h=1$ and then by induction. Thus $W\ge2^{h+1}W_aW_b\ge W_a+W_b+2h$.

These cases prove (1) by structural induction.

## Eventual inheritance of the whole optimal set

Fix $n\ge1$. Compute $W_0$ using **any** known formula for $n$. Tripling it $r$ times leaves $R$ unchanged. Hence every optimal formula for $v=3^r n$ has allowance at most $W_0$. Equation (1) forces

$$
e(F)\ge \nu(n)+r-\left\lfloor\frac{W_0-s(n)}2\right\rfloor.
$$

As soon as the right side is positive and $v>3$, every optimal tree exposes a factor of 3. That subtree must cost exactly three ones and have polynomial $3X$. Remove it and regroup the remaining factors. They give an optimal formula for $v/3$, since a cheaper one would improve $F$. Conversely each optimal formula for $v/3$ can now be tripled optimally. For this and every later step,

$$
C(v)=C(v/3)+3,\qquad
\mathcal P(v)=\{3XP(X): P\in\mathcal P(v/3)\}.
$$

Multiplication by $3X$ is injective. Thus even the number of different polynomial extensions stabilizes. This argument gives a sufficient bound which can be very loose. It imposes no bound on the number of syntactically different bracketings.


## Why eleven gives three and thirty-three gives six

Seven ones cannot make 11. It is prime, so a shortest formula must end in a sum, and the largest sum for seven ones is $1+9=10$. Eight suffice. The minimum-cost splits are $1+10$ and $2+9$. For 10 they are $1+9$ and $2\cdot5$. For 5 the two polynomials come from writing 5 as five ones or as $1+2\cdot2$. The only optimal product for 9 is $3\cdot3$, and no sum at its cost reaches it. Together these give

$$
\mathcal P(11)=\{2X+9X^2,\ X+10X^2,\ X+2X^2+8X^3\}.
$$

We can now classify all shortest formulas for $11\cdot3^r$, without waiting for the general bound to take effect.

**Separate the factor containing 11.** A shortest formula has no redundant factor 1. Among its top factors, exactly one has value $v=11\cdot3^j$ for some $0\le j\le r$. Every other factor is a positive power of 3. A power $3^a$ costs exactly $3a$ by the maximum formula, so its optimal ratio $R$ is 1. Every sum with value at least 4 has $R>1$ by the sum cases above. Thus the only possible top factors besides $v$ are individual threes. Removing them leaves at most $8+3j$ ones for the sum producing $v$.

**An exceptional sum.** Suppose $j\ge1$. We have $v\ge33$ and $R\le 3^8/11^3$. If both summands were at least 2, then

$$
R\ge \left(\frac{2(v-2)}v\right)^3\ge (62/33)^3 > 3^8/11^3.
$$

Hence the sum is $1+y$ with $y=11\cdot3^j-1$. Its second child has at most $7+3j$ ones and

$$
R_y\le\frac{3^{7+3j}}{(11\cdot3^j-1)^3}
=\frac{3^7}{(11-3^{-j})^3}\le\frac{3^{10}}{32^3}<\frac{243}{125}.
$$

Every top factor of this child must have ratio below $243/125$, because ratios multiply and none is below 1. Only values 2, 3, 4 can qualify. A leaf costs 1 and has ratio 3. Sums of values 5, 6, 7 require at least 5, 6, 6 ones respectively by checking their summand pairs, so all have ratio at least $243/125$. For a sum of value at least 8, a summand 1 gives ratio at least $3(7/8)^3$ and two summands of at least 2 give at least $(3/2)^3$. Both exceed the cutoff.

Since $3\nmid y$, only 2 and 4 remain. Thus $y=2^h$ and $R_y\ge(9/8)^h$ since 2 and 4 cost at least two and four ones. But $(9/8)^6>243/125$ and $y\ge32$. This forces $h=5$, $y=32$, $j=1$. Each factor has its minimum cost, using ten ones altogether. A top factor 4 here is an addition of four ones and contributes $4X$. A pair of separate twos contributes $4X^2$. Using zero, one or two additive fours gives precisely $32X^5,32X^4,32X^3$.

**All possibilities.** The two possible values of $j$ both give cost $8+3r$. All their polynomials are attainable by the constructions just described. Thus

$$
\begin{aligned}
\mathcal P(33)&=\{3XP:P\in\mathcal P(11)\}\ \cup\ \{X+32X^d:d=3,4,5\},\\
\mathcal P(11\cdot3^r)&=\{(3X)^{r-1}P:P\in\mathcal P(33)\}\quad(r\ge1).
\end{aligned}
$$

The two sets in the first line are disjoint by their linear coefficients. The readings at 2 distinguish all six in this family. In general we compare coefficients, since different polynomials can agree at a particular input.

## Reading a formula as an SK operator

The [lesson](../book/en/natural-numbers.md#what-changes-when-every-1-becomes-a-2) gives the definitions. Each tree becomes a closed program by abstracting its leaf and its two operations. A program can itself be passed to another program.

```text
F x Add B     reads the arithmetic value at x
F 1 Add Add   counts occurrences of 1
Lift F        constructs a new formula with polynomial 3X times the old one
```

The representation, cost, tripling rule and proofs were chosen by hand. Python searches arithmetic trees and compiles representatives to SK. Two reduction engines check their observations with fresh arguments for the natural numbers. Equality here concerns the induced arithmetic polynomials. No claim of equality on arbitrary SK arguments or minimal SK length follows.

Run `python3 -B research/integer_complexity.py` from the project root.

- Through 2,048 the pruned search checks 3,764 sum splits instead of 1,048,576. Unpruned search returns exactly the same costs and all the same optimal last steps. Through 50,000 the pruned count is 147,903 against a calculated baseline of 625,000,000. Neither count includes divisor tests.
- An independent closure by size through twelve ones reproduces the optimal polynomial sets for all 60 reachable values. A second closure checks (1) for all 772 attainable size and value pairs through sixteen ones, including nonoptimal trees, using the minimum exposed count at each pair. The optimum-only check extends through 50,000.
- For $2\le n\le1000$, 155 values have $C(3n)=C(n)+3$ with extra polynomials. The first saving in cost occurs at $107\to321$, with costs 16 and 18. For $11\cdot3^r$ the search checks $0\le r\le7$.
- For 1 through 100 the reducers check one representative per optimal polynomial for value and cost, with additional checks at input 2 for 11, 33 and 99 and of Lift on all representatives for 11 and 33. The 706 observations finish in at most 98,511 contractions each. These finite checks are separate from the arguments for all $r$.
