# A sharp saving of 37 leaves and 24 contractions

[中文教材](../book/zh/compiling-a-splice.md) · [English example](../book/en/compiling-a-splice.md) · [The two compilers](splice_compiler.md) · [Tagged replay](splice_costs.py)

Let T be any nonempty ordered binary tree with **m variable occurrences**, any repetitions and any positive number n of available inputs. At every internal node use exactly the closed term F below, with ordinary binary application. Translate the whole tree once by the specified bracket abstraction in argument order, innermost variable last in that order. Call the resulting curried program H. No preliminary simplification of the tree is performed. The execution cost of a program means the number of individual leftmost outermost S or K contractions to full normal form on n **already normal** points. Length counts S and K leaves without sharing.

**Theorem.** Normalize `DIRECT n H` to a new program J as in [the companion note](splice_compiler.md). For every n the following hold.

* J is literally H for a single variable and for the splice of two distinct variables given in increasing input order.
* In all other cases J is both strictly shorter and strictly faster per call.
* For $m\ge 3$ the savings are at least **37 leaves and 24 contractions**. Both bounds are attained at once by $n=3$ and $(x_0\star x_1)\star x_2$.

This theorem concerns a specific source grammar, translation, evaluation order and cost model. It does not include the cost of producing J. For the extremal example that cost is 1,643 steps. No lower bound on the size of arbitrary SK implementations is asserted.

## 1. Specify the accounting

Write applications left-associatively. The two projections of a pair are K and R. All pair fields themselves may be arbitrary normal terms.

```text
I = S K K
R = S K
C[a,b] = S (S I (K a)) (K b)
F = [xy] C[x K,y R]
G = [xy] C[y K,x R]
U = S (K K)
W = S (K U)
```

In order, the rules for abstracting x are

```text
[x] x     = I
[x] A     = K A                 if x is absent from A
[x] (A x) = A                   if x is absent from A
[x] (A B) = S ([x] A) ([x] B)   otherwise
```

We apply them in the order $x_{n-1},\ldots,x_0$ to the expanded source. The third line is a translation rule only. We never count it as an extra rule of SK. A closed copy of F is retained unchanged throughout abstraction. Every non-bound leaf is retained once, including in the third line.

Let i,j be the indices of the first and last occurrences in T. For $i\ne j$, put $a=\min(i,j)$, $b=\max(i,j)$ and

$$
g=a+3(b-a-1)+5(n-b-1)=5n-2i-2j-8.
$$

J wraps F or G with a copies of K, $b-a-1$ copies of U and $n-b-1$ copies of W. The wrappers have total length and application cost g. F has length 36 and costs 37 steps. G has length 34 and costs 35. For $i=j$, writing $t=n-1-i$, J has length and cost $i+3t-2$ if $t>0$ and length $i+3$, cost $i+2$ otherwise.

## 2. What must be evaluated before any abstraction overhead?

First substitute the points into the raw tree with no brackets left to process. For a subtree X let L(X) and R(X) denote the work to compute its left or right field by applying K or R. At a point these numbers are 6 and 7.

For a splice, ordinary reduction gives the exact recurrences

$$
L(X\star Y)=23+L(X),\qquad R(X\star Y)=25+R(Y).
$$

The full root costs $24+L(X)+R(Y)$. Here is a way to verify the split. With fresh irreducible p and q the normal forms and step counts are

| Term | Normal form | Steps |
|---|---|---:|
| F p q | C[p K,q R] | 24 |
| F p q K | p K | 23 |
| F p q R | q R | 25 |

There is a detail when p or q is itself a computation. The head path of `F p q K` reaches `p (K K p)` after 22 steps, and that of `F p q R` reaches `q (K R q)` after 24. The last selector contraction is delayed. For a point or a splice applied to a fresh selector h the head path uses h once at the head. Other copies in the two arguments are erased before use. For a point the head form is `h (K a h) (K b h)`. For a splice it is

```text
h (U (S I (K K)) p h) (K (U (S I (K R))) p q h)
```

In either selected argument the last h is discarded. Thus replacing h by a selector delayed by one K contraction adds exactly one step. In the full root the same two delays occur once each. This gives the recurrences for arbitrary subtrees, including very large erased middles.

Write l and r for the depths of the first and last leaves, measured in source splices. For $m\ge2$ the total raw work is

$$37+23(l-1)+25(r-1).$$

It is at least 60 when $m\ge3$, and at least 83 when $l+r\ge4$. Raw length is at least $36(m-1)$ from F alone.

## 3. Separate the cost of each parameter

Give each S or K introduced by the abstraction of $x_k$ a color k, copying colors on duplication. Give the original F terms and the point arguments a different, base color. The colors do not affect the rules.

**Delay lemma.** The subsequence of steps excluding one outer abstraction's color is the ordinary leftmost outermost evaluation with that parameter substituted in advance. This holds with additional arguments and in the presence of the remaining colors.

To prove it, regard `([x] A) v` as a delayed copy of $A[v/x]$. At a request for its head, the four abstraction rules above do exactly the following.

1. The identity spends two steps to expose v.
2. A constant spends one step to expose A.
3. The final-argument rule already has the substituted form.
4. An S step produces two delays, one for each child, with the same v.

Project each delay to its substituted form. Unexpanded delays are saturated redexes except in case 3, where no delay is needed. A surrounding S or K can copy or erase a whole delay. A redex cannot reach through the fixed head of a saturated delay. Treat the intermediate K of case 1 as part of that delay. Leftmost outermost evaluation exposes demanded delays before a step using their contents. Each exposure leaves the projection unchanged. Every other step is the next ordinary step of the projected computation, since a possible earlier redex in the projection would first require an earlier delay to be exposed. Under a normal head, arguments are processed in order. This gives the claim by induction, including duplication and erasure.

Peel the parameters from the outside in. After peeling all of them the base steps are exactly the raw evaluation in §2. To bound the steps of a particular color k, peel just the earlier parameters. We can then study the abstraction of $x_k$ with earlier parameters already supplied. Since these are closed points and contain none of the other variables, substitution for them leaves the other abstraction choices unchanged. Earlier colors cannot make a retained later parameter cheaper.

### Costs along paths

Track a variable occurrence in the application tree, using L and R for left and right edges here. A **clean right turn** is a right edge whose left sibling contains no occurrence of the variable being tracked. This is only a counting device.

Suppose a distinguished occurrence of $x_k$ supplies a field of the final result. Its path, just before abstracting $x_k$, has q clean right turns. Each contributes at least two leaves and two steps of color k, except possibly the terminal turn. Indeed the application rule creates S and, on the x-free left sibling, K. To reach that occurrence, the S must fire and the left operand must be exposed. A full normal form cannot keep the unreduced left delay. The only exception is the final-argument rule at the last edge into the variable. Therefore each count is at least $2q-2$. Any additional right turn contributes at least the S step, with at most one terminal exception across the entire path. Equivalently, if the path has h right turns in total, a lower bound is $h+q-2$. The bound can be replaced by zero if negative.

The occurrence is genuinely demanded. Label each original point field separately for this argument. The raw result uses the first row and the last column, even if several input positions have equal values. The delay lemma traces the surviving occurrences back through the substitutions. Any abstraction of a different variable preserves the chosen occurrence once in the syntax and preserves occurrence order.

How do these paths change when another variable y is abstracted?

* An absent y adds a clean R, because the new term is K applied to the old one.
* The final-argument rule removes a single L. It can only remove an edge with a bare variable as its right sibling.
* In the application rule a descent to the left changes L to LR, adding a clean R with sibling S. A descent to the right remains R. All old clean right turns remain clean. Continue into the chosen child.

A traversal terminates in the absent-variable case or by removing an L. It follows that each later binder adds a clean R or consumes an existing L. No new L is introduced. An L whose right sibling contains a closed F can never be removed, because that copy of F persists.

The first occurrence initially has path $(LR)^l$ with l clean right turns. After $t_i=n-1-i$ other abstractions it has at least $t_i$ clean right turns. If even one of its L edges is protected by a right sibling containing F, it has at least $t_i+1$. The last occurrence initially has path $R^r$. Thus after $t_j=n-1-j$ other abstractions it has at least $t_j$ clean right turns and at least $r+t_j$ right turns in total.

### Sum the contributions

Every parameter other than the two endpoint indices costs at least one introduced leaf and one step. For $m\ge2$ the root always contains F. A removal of a final argument at the root is possible only for an endpoint. Initially a bare right argument there is the last variable. Removing it can expose the first variable if the remaining term is F applied to one variable. Once a constant or S abstraction has occurred at the root, its right operand cannot be a bare variable. Indeed no application in this syntax is headed by a variable, and abstracting any subterm can never give a bare variable. These facts are preserved by all four rules.

For distinct i and j the two endpoint contributions can be added because their colors differ. Together with the other $n-2$ parameters we obtain a common lower bound for **both** introduced length and additional execution cost,

$$
(n-2)+(2t_i-2)+(2t_j+r-2) = g+r-2 \ \ge\ g-1.
$$

If one of the L edges of the first occurrence is protected, add two more. For coincident i and j count only the first path, giving $n-1+2t_i-2=i+3t_i-2$. In this last case J's length and cost are at most five more than the lower bound even when $t_i=0$.

## 4. Finish the comparison

**One or two occurrences.** For a single variable the bracket abstraction gives exactly the selector used by DIRECT. For two distinct occurrences the three regions of ignored variables give the same K, U and W wrappers as in J. In increasing order the unwrapped term is F by two final-argument removals. In decreasing order the unwrapped term is `S (K (S F)) K`, with length 40 and cost 41. Replacing it by G saves six of each. For two identical occurrences the inner term is `S F I` of length and cost 40, surrounded by $K^i$ and $U^{n-1-i}$. Replacing it by the selector strictly improves both.

**At least four occurrences.** If the endpoints coincide, the raw length and cost alone more than cover the possible five-unit difference in §3 and the desired savings. If they are distinct the length saving is at least

$$36(m-1)+(g-1)-(36+g)\ge71.$$

For steps, $l+r\ge4$ gives a saving of at least $83+(g-1)-(37+g)=45$. In the remaining case $l+r=3$, one of the L edges of the first path is protected. For $l=1$ the right subtree at the root contains F. For $l=2,r=1$ the right subtree of the left child contains F, since at least four leaves occur. Thus at least $g+1$ steps are added to the raw computation. The saving is at least $60+(g+1)-(37+g)=24$.

**Exactly three occurrences.** One final argument handles unbounded arity with only 26 small cases. Whenever a variable is absent from a source containing F, delete its position and compact the remaining indices. Reinsert it after p earlier *used* positions. Its wrapper is $A_p$, with

$$A_0=K,\qquad A_{p+1}=S(K A_p).$$

To see this for all missing positions together, process binders from the last toward the first. An unused binder puts K outside the current term. Each earlier used binder passes through every already added wrapper, changing $A_p$ to $S(K A_p)$ by the application rule. The inner expression always contains F, so it cannot trigger the final-argument exception there. This proves the factorization even for interleaved gaps.

The wrapper costs exactly $1+2p$ leaves and steps. Indeed $A_{p+1} f x\to^2 A_p(f x)$, and K takes one step at the end. The target adds at most that much. With distinct endpoints its increment is 1, 3 or 5 according to the number of selected positions preceding the insertion. With coincident endpoints its increment is at most 1 before the selected input and at most 3 afterwards, by the selector formula. Thus deleting unused positions cannot increase the savings.

With every input used, at most three positions remain. The following finite part of the proof is directly reproducible by `three_leaves()` in [splice_costs.py](splice_costs.py). For each n list the triples $(a,b,c)$ using every index in $0,\ldots,n-1$. For each triple form both parenthesizations. Expand by the four rules in §1, count leaves and reduce on distinct pairs of fresh symbols. Subtract the selector or wrapper costs in §1.

| Used positions | Trees | Least length saving | Least step saving |
|---:|---:|---:|---:|
| 1 | 2 | 74 | 64 |
| 2 | 12 | 42 | 26 |
| 3 | 12 | 37 | 24 |

The last row is sharp in both columns on the same tree. Its original program has length 76 and cost 64. The result `U F` has length 39 and cost 40. This completes the proof for every n and m.

## 5. Separately check the reasoning

```sh
python3 -B research/splice_costs.py
python3 -B research/splice_costs.py --all
```

The audit labels every S and K introduced by a binder and runs a tagged traversal. It removes the colors and compares the syntax with the existing translator. It independently compares normal forms and step counts with the project's two reducers. It checks raw work, lower bounds by binder, the wrapper factorization in the boundary cases and the resulting inequalities. Using distinct normal symbols for the fields makes accidental equality of outputs visible.

The full run enumerates every labeled tree through 8, 7, 6, 5 and 4 occurrences at arities 1, 2, 3, 4 and 5 respectively. It adds deterministic cases with long gaps, large erased middles and seeded random trees at arities 4, 8, 17 and 32. The resulting 74,748 audit cases include 44 ties, 50 strictly improved two-occurrence cases and 74,654 larger cases. This extra census checks the argument. The proof uses only the 26 bounded cases after the structural reductions above.
