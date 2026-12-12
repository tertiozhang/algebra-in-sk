# When do two ways of splitting a sum commute?

Put distinct nonnegative integers in two boxes. Take one number from each. Require that the totals are exactly $[N]=\{0,\ldots,N-1\}$, each once. Write $A\oplus B=[N]$ for this unique sum. The same letters also name programs. $A(x)$ is the contribution of box $A$ to the unique expression for $x$.

There are three separate questions.

1. **Which boxes work?** Ordered factorizations of $N$ give all answers with 1 on the left.
2. **Which programs can run in either order?** For two splits, there are four pairs to compare across the splits. Exactly **zero, one or four** can commute. This result also works on finite sets with holes.
3. **Can we decide compatibility without trying inputs?** On an interval, put the two lists of running products together. The four pairs commute if and only if the resulting numbers form a chain under divisibility.

The construction of the boxes is classical. Compare [Huxley, Lettington and Schmidt, Theorem 9](https://arxiv.org/pdf/1712.05195#page=19), [Nathanson on de Bruijn's additive systems](https://arxiv.org/abs/1301.6208) and [Rivals on counting interval tiles](https://www.lirmm.fr/~rivals/RESEARCH/TILING/). We give an elementary interval proof and derive the program tests below. No priority claim is made for these tests.

## Peel a forced block

Take $N\ge2$. Both boxes contain 0, and exactly one contains 1. Put it on the left. If the right box contains only zero, the left box is $[N]$ and we record the single factor $N$. Otherwise let $d$ be the smallest positive integer on the right. Then $d\ge2$, all of $[d]$ is on the left, and $d$ itself cannot be on the left.

**Claim.** The left box consists of whole blocks $kd+[d]$ and the right box contains only multiples of $d$.

Suppose the claim holds up to the start $x=kd<N$ of a block with $k\ge1$. Sums of two earlier entries cover whole blocks because the earlier left entries are in whole blocks and the earlier right entries are multiples of $d$. If these sums already include $x$, they cover its block and no entries can be added there. Otherwise $x$ must be a new entry on exactly one side.

* If $x$ is on the right, adding $[d]$ on the left covers the entire block.
* If $x$ is on the left, $x+d$ is a valid sum, so the block fits. Putting $x+r$ on the right for $0<r<d$ would give the collision $x+d=(d-r)+(x+r)$. With the right side excluded from this block, the only way to fill each $x+r$ is to put it on the left. A new left entry plus a positive right entry would already reach the next block.

Thus the last block is also full, $d$ divides $N$, and

$$
A=[d]\oplus dA',\qquad B=dB',\qquad A'\oplus B'=[N/d].
$$

Now $B'$ holds 1. Exchange sides before the next step. Each factor is forced, so we obtain a unique ordered list $[d_1,\ldots,d_t]$ of integers at least 2 with product $N$. Conversely, reading any such list backwards, start with two singleton zeros and use

$$
(L,R)\longmapsto ([d]\oplus dR,\ dL).
$$

Division with remainder proves uniqueness at every step. For $N=1$ the empty list gives two singleton zeros.

For several labelled boxes, place the one holding 1 on the left and group the others on the right. Every individual right box is a subset of their sum, since the others can contribute zero. Hence each right box also scales down by $d$. Repeat, recording which box gets each new digit. Consecutive recipients differ. A box containing only zero receives no digit.

### What the search saves

For $N=24$, testing all pairs of subsets containing zero and placing 1 only on the left leaves $2^{44}$ pairs before other conditions. Peeling gives just 20 answers. The SK term `Paths` tests possible first divisors and only descends through exact divisions. With $F(1)=1$, the number of oriented answers satisfies

$$
F(N)=\sum_{d\mid N,\ d>1} F(N/d).
$$

The count is sensitive to the number of factors. At $N=2^k$ the ordered lists correspond to cuts between $k$ copies of 2, so $F(N)=2^{k-1}$ for $k\ge1$. Enumerating all answers still takes time proportional to the output at a minimum. The program uses trial division and makes no claim of efficient integer factorization.

## Why two commuting pairs force all four

Let $T$ be **any finite set of nonnegative integers containing zero**. Suppose

$$
T=A\oplus B=C\oplus D.
$$

Each box is a subset of $T$. The maps $P,Q$ select the $A,C$ components, respectively. Write $P',Q'$ for the $B,D$ components. All four maps are idempotent. Their images are their fixed points. For example $P(x)=x$ exactly on $A$, and $P(x)=0$ exactly on $B$. Composition stays inside $T$.

Form the four intersections

| | $C$ | $D$ |
| --- | --- | --- |
| $A$ | $I$ | $J$ |
| $B$ | $K$ | $H$ |

**Claim.** If any two of $PQ=QP$, $PQ'=Q'P$, $P'Q=QP'$, $P'Q'=Q'P'$ hold on every input, then
$$
A=I\oplus J,\quad B=K\oplus H,\quad C=I\oplus K,\quad D=J\oplus H.
$$

Consequently $T=I\oplus J\oplus K\oplus H$. Both orders simply keep the common component. For instance $PQ$ keeps $I$. Conversely any such simultaneous refinement gives all four commutations. There are two cases up to exchanging labels.

### Two equations sharing a map

Suppose $P$ commutes with $Q$ and $Q'$. For $x=c+d$ with $c\in C,d\in D$,

$$
P(x)=Q(P(x))+Q'(P(x))=P(c)+P(d).
$$

Here $P(c)\in I$ and $P(d)\in J$. All choices in $I,J$ occur by taking $c=i,d=j$. Thus $A=I\oplus J$.

Fix $i\in I$ and put $E_i=\{c-i:c\in C,\ P(c)=i\}$. Define $F_j$ from $D$ in the same way. These are nonempty subsets of $B$. For every $i,j$ we have

$$
E_i\oplus F_j=B.
$$

Indeed choices in the two fibers give exactly the inputs whose $P$ value is $i+j$, by the previous display and uniqueness in $I\oplus J$. Those inputs are precisely $i+j+B$. Uniqueness in $C\oplus D$ gives uniqueness after subtracting $i+j$.

Now fix $j=0$. Encode a finite set $U$ by the polynomial $\sum_{u\in U} X^u$. Direct sum gives multiplication. Cancel the nonzero polynomial of $F_0$ to get $E_i=E_0=K$. Fixing $i=0$ gives $F_j=F_0=H$. This proves the claim.

### Two equations on a diagonal

Suppose $PQ=QP$ and $P'Q'=Q'P'$. First take $i\in I,j\in J,x=i+j$. This is a valid $C+D$ input. Then

$$
Q(Px)=P(Qx)=i,\qquad Q'(P'x)=P'(Q'x)=0.
$$

Hence $P'x\in C$ and $Px=i+Q'(Px)$. Subtract $i$ from $x=Px+P'x$ to get $j=P'x+Q'(Px)$. But $j\in D$ has zero $C$ component. Thus $P'x=0$, so $i+j\in A$.

Conversely take $a\in A$. Write $a=i+d$ with $i=Qa\in I$ by commutation and $d=Q'a\in D$. Now $Q(Pd)=P(Qd)=0$, so $Pd\in J$. We have just proved $i+Pd\in A$. Uniqueness of $a=(i+Pd)+P'd$ forces $P'd=0$. This gives $A=I\oplus J$. Exchanging both pairs of labels and interchanging the two splits gives the other three identities.

### One success is insufficient

The first example by interval length occurs at $N=20$.

```text
[2,2,5]    A = {0,1,4,5,8,9,12,13,16,17}    B = {0,2}
[5,2,2]    C = {0,1,2,3,4,10,11,12,13,14}   D = {0,5}
```

Both $B(D(x))$ and $D(B(x))$ are zero for every input, since $B(5)=D(2)=0$. The other three pairs all fail for the first time at 6.

| One order | Reverse order |
| --- | --- |
| A(C(6)) = 1 | C(A(6)) = 4 |
| A(D(6)) = 5 | D(A(6)) = 0 |
| B(C(6)) = 0 | C(B(6)) = 2 |

The exceptional pair can even have a nonconstant product. Give both $B$ and $D$ the same extra low digit of size 2 by replacing each of these boxes $U$ by $[2]\oplus 2U$ and scaling the opposite boxes by 2. The two orders now keep the parity of the input. The other three failures persist on doubled inputs. At $N=6$, the rules $[2,3]$ and $[3,2]$ have **no** commuting pair. All four first differ at 3.

## Compare rules without executing them

The **boundaries** of a factor list are its running products, omitting the last one, $N$. A rule $[2,3,2]$ has boundaries 2 and 6. They mark the places where the chosen box changes. Every radix digit $j$ has weight equal to the product of the earlier factors, starting at 1.

If the combined boundaries of two rules form a divisibility chain, insert 1 and $N$ as endpoints. Consecutive ratios give a common digit system. Splitting a factor $uv$ into $u,v$ with the **same** recipient preserves that box because $[uv]=[u]\oplus u[v]$. Each original projection now keeps a selection of digits, so all four pairs commute.

Conversely, two successful pairs give the four intersections above. Apply the several-box construction to those intersections. Regrouping them by rows or columns just merges successive factors with the same recipient. By uniqueness, each original boundary is one of the boundaries in the refined system. Hence every two boundaries are comparable by divisibility.

This extends to any family of pairwise compatible splits. All boundaries together form one chain. Refine its ratios into primes. With $k$ prime factors of $N$ counted with multiplicity, at most $2^k$ different projections can belong to such a family, counting both sides and the constant zero and identity. Every choice of a subset of these $k$ digits occurs and two different subsets differ at some place weight. Thus the bound is exact. This bound assumes compatibility of the **splits**, not just commutation of individually selected projections.

## Closed SK programs

Use [bracket abstraction](clock_bit.py), [Church arithmetic](natural_numbers.py), [predecessor P](number_steps.py), [Div with quotient and remainder](number_division.py), [Equal](strong_divisibility.py), [Pair](consecutive_runs.py), and [Scott lists and Fold](partitions.py). `B = S (K S) K` composes two programs. `Times` is this same term acting on numerals. `K` selects the first field of a pair and `S K` the second. A comma separates list entries. Adjacent arguments indicate application.

```text
Empty   := [x h] h 0 0
Step    := [d f x h] Div x d ([q r] f q
              ([a b] h (Plus r (Times d b)) (Times d a)))
Split   := Fold Step Empty
Project := [l c x] Split l x c
Run     := [d v t] d ([f x] Cons x (f (N x))) (K t) v
Grow    := [d p] p ([a b] Pair
              (Fold ([x t] Run d (Times d x) t) Nil b)
              (Fold ([x t] Cons (Times d x) t) Nil a))
Single  := Cons 0 Nil
Boxes   := Fold Grow (Pair Single Single)
Finish  := [n d h t] h (Cons n Nil) t
Decide  := [g d h v q r] r (K v)
              (g g q ([l u] h (Cons d l) u) v)
Try     := [g n f d h t] Div n d (Decide g d h (f (N d) h t))
Walk    := [g n] P (P n) (Try g n) (Finish n) 2
Paths   := Walk Walk
Pack    := [l t] Fold Cons (Cons 0 t) l
Codes   := [n] Paths n Pack Nil
Probe   := [p q x] [B p q x, B q p x]
Seek    := [p q n] n ([f x] Equal (B p q x) (B q p x) (f (N x)) x) (K n) 0
```

* `Split` passes two numbers to a reader. When `Div x d` gives quotient q and remainder r, recursively split q into a and b, then return r + d b and d a. This is exactly the block proof above. The empty list accepts the sole input zero. `Boxes` constructs the two sorted sets directly. `Run d v t` puts d successive numbers starting at v in front of t.
* `Paths n h t` folds all ordered factorizations for n at least 2. It starts with divisor 2, tries n−2 consecutive candidates, and finishes with the single factor n. A nonzero remainder selects the rest of the search. Exact division recursively enumerates a strictly smaller quotient at least 2 and prefixes the current divisor. `Codes` uses zero as a separator between lists. Exchange the two boxes to obtain the other orientation.
* `Seek p q n` compares the two compositions from input 0 upward. A mismatch immediately returns the current input. The sentinel n means agreement at all n inputs. `Probe` gives both results for inspection. An observation that exceeds its budget is unknown.

## Evidence and scope

Run `python3 -B research/sum_boxes.py`, `python3 -B verify.py` and `node research/check_symbols.js`. The search space and transformation rules were chosen by hand and compiled to closed SK terms. The actual factorizations, boxes and first counterexamples in the interactive examples are produced by reduction. The structural proofs above are external mathematical arguments.

* A second solver takes the least unused sum and puts it in one box. It cannot be the sum of two positive entries that are still missing, since both would be smaller. Reject a placement if any newly forced sum is missing from the remaining target. With the first positive on the left, this agrees with every generated split for N from 2 through 40.
* Across all distinct pairs of oriented rules at N from 2 through 120, compare the full projection tables with the running-product test. Of 30,545 rule pairs, 20,134 give zero commuting pairs, 257 give one and 10,154 give four. The program also examines all 4,095 subsets of 0 through 12 containing 0 and at least one other point. The corresponding counts are 25, 4 and 591. In this second experiment the test is the unique sum of the four intersections.
* Two independent SK reducers check 117 observations. These cover the full factor lists for 2 through 12, the delimited codes and every box at 6, 12, 20 and 24, and the first disagreements and probes for three pairs of rules. The largest observation takes 137,592 contractions under a 500,000-step limit.
* JavaScript checks the 288 unordered rule pairs including equal rules at the four interactive sizes. It compares the SK programs with direct integer addition, first disagreements and sample inputs.

[Interactive comparison](https://tertiozhang.github.io/algebra-in-sk/#numbers/sum-boxes) · [English lesson](../book/en/natural-numbers.md#which-two-boxes-make-every-sum-once) · [中文教材](../book/zh/natural-numbers.md#哪两盒数能让每个和恰好出现一次) · [Source](sum_boxes.py)
