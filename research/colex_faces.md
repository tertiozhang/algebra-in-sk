# Which numbers can be the maximum under a face budget?

Take distinct unordered sets of $k$ nonnegative integer labels. A $q$-face is any $q$-element subset of one of them. Identical faces count once. Write $D_{k,q}(m)$ for the least number of faces among families of $m$ sets. For $1\le q<k$, let $U_{q,k}(s)$ be the most sets possible with at most $s$ faces. The lower-shadow theorem is due to Kruskal and Katona. The constructions below implement its numerical form, its inverse, and the individual jumps. [Katona, *A theorem of finite sets* (1968)](https://real.mtak.hu/21121/1/paper_7.pdf) · [Frankl and Tokushige, §2, *Invitation to intersection problems for finite sets*](https://www.renyi.hu/~pfrankl/F_T_Invitation.pdf#page=7)

## A set is a number

In colexicographic order, the larger of two different sets of equal size owns their largest differing label. Equivalently, compare the decreasing lists lexicographically. The first four triples are 012, 013, 023 and 123. For $X=\{x_1<\cdots<x_k\}$ its zero-based rank is

$$R_k(X)=\sum_{j=1}^k {x_j\choose j}.$$

All $\binom{x_k}{k}$ sets of $k$ labels smaller than $x_k$ precede the block having largest label $x_k$. Within that block apply the same rule to the remaining labels. This proves the formula, with $\binom ab=0$ for $b>a$. To invert it, take the largest $x_k$ whose binomial fits the rank and continue with the remainder. Pascal's identity makes that remainder smaller than $\binom{x_k}{k-1}$, so the next label lies strictly below $x_k$. Repeating gives one set for every nonnegative rank and every $k\ge1$.

The host uses doubling and binary search for the labels. The SK decoder on $0,\ldots,n-1$ works from the top down, under the input condition $0\le r<\binom nk$. At label $x$ with $j$ places left, all $\binom xj$ choices that omit $x$ come first. If that entire block fits below the requested position, take $x$, subtract the block size and decrement $j$. Otherwise omit $x$. This visits at most $n$ labels and never lists the combinations in a skipped block. Passing a sufficiently large $n$ makes the bounded decoder cover any given rank. This counts decisions, separately from the cost of computing binomials or reducing their SK representations.

## Why taking a prefix minimizes every lower layer

Write $I_k(m)$ for the first $m$ sets. Its $q$-shadow is itself a prefix. Indeed, if $Y'$ is a face of $X$ in the prefix and $Y<Y'$, we can obtain a set no later than $X$ containing $Y$. If $Y$ already lies in $X$, use $X$. Otherwise add $Y\setminus X$ and remove the same number of elements from $X\setminus Y$, including the largest label in the symmetric difference of $Y$ and $Y'$. That label belongs to $Y'$ and exceeds every label added. The resulting set is earlier than $X$.

Here is a compression proof on a finite universe, by induction on its size. Empty families, $q=0$ and $q=k$ are immediate. Choose a label $v$ and split the family into the section omitting $v$ and the section containing it with $v$ stripped off. Replace each section by a colex prefix of the same size on the remaining labels. Faces omitting $v$ form the union of the two section shadows at level $q$. By induction, both replacement shadows have minimum size, and they are nested prefixes, so their union cannot grow. Faces containing $v$ correspond to the $(q-1)$-shadow of the second section, which also cannot grow. A change strictly decreases the sum of the full sets' colex ranks. Repeat until every section is compressed.

Suppose a fully compressed family still omits $A$ but contains a later $B$. They can neither share nor both avoid a label, since that would create an inversion in one section. Hence they are complementary and $n=2k$. No set can stand between them: it would form another inversion with $A$ or $B$ and would have to be that set's unique complement. For the same reason every set before $A$ is present and every set after $B$ absent. The adjacent complementary pair straddles the first use of $n-1$. Thus $A$ is the last $k$-set avoiding $n-1$, and $B$ the first using it. Relative to the prefix of the same size, one set was removed from the full $k$-layer on $2k-1$ labels and one added. For $k\ge2$, each of its proper faces has at least two extensions in that full layer. Removing $A$ loses no face, and adding $B$ cannot help. This proves the minimum for every finite input and therefore for finite families of natural-number labels. Being fixed under these compressions alone does not certify a minimum: on four labels the three edges 01, 02 and 03 are fixed, while the triangle 01, 02 and 12 uses one fewer vertex.

## Read the same digits in two directions

Decode $m$ as the rank of the **first excluded** $k$-set $X$. Put $d=k-q$. The answer is

$$D_{k,q}(m)=\sum_{\substack{1\le j\le k\\x_j\ge j\ge d}}{x_j\choose j-d}.$$

For $m>0$ the first block consists of every $k$-set below $a=x_k\ge k$. This contributes all $\binom aq$ faces below $a$. The remaining sets contain $a$ and a prefix at level $k-1$. Their only new faces contain $a$, so remove that label and recurse at level $q-1$. For $q=0$ every nonempty family contributes just the empty set. At remainder zero stop. This last condition explains the test $x_j\ge j$: a zero-padded rank digit must stay silent even if lowering its binomial index would give a nonzero value.

For the inverse, decode $s$ as the rank of a $q$-set $Y=\{y_1<\cdots<y_q\}$. Complete $Y$ to a $k$-set $E(Y)$ by inserting the $d$ smallest missing nonnegative labels. This is its first possible parent in colex order. The shadow prefix of $I_k(m)$ stays within $s$ faces exactly until $Y$, the first forbidden face, appears. Thus

$$D_{k,q}(m)\le s\quad\Longleftrightarrow\quad m\le R_k(E(Y))=U_{q,k}(s)
   =\sum_{j=1}^{q}{y_j\choose j+d}.$$

To obtain the last expression, observe that above the last inserted label every original entry moves $d$ places in the increasing list. The entries at and below it make a consecutive prefix from zero and contribute zero to the rank, including the corresponding raised terms. This inverse assumes $q\ge1$. With only the empty face counted, a budget of one allows arbitrarily many sets. On a fixed $n$-label universe the maximum is additionally capped at $\binom nk$.

## Who pays for the next face?

Let $h$ be the least nonnegative label missing from the next $k$-set $X$ of rank $m$. A $q$-face $Y\subset X$ first appears at $X$ precisely when $E(Y)=X$. The $d$ deleted labels must therefore all belong to $0,\ldots,h-1$: any larger deleted label loses priority to the missing $h$. Conversely, any $d$ deletions there are the $d$ smallest labels missing from $Y$. Consequently

$$D_{k,q}(m+1)-D_{k,q}(m)=\binom hd.$$

This counts the exact budgets for which $m$ can be the maximum: they run from $D(m)$ through $D(m+1)-1$. A zero increment skips that maximum entirely. Among the $\binom nk$ ranks from 0 through $\binom nk-1$, exactly $\binom{n-d}{q}$ occur as maxima on an unrestricted label set, since their next set must contain all of $0,\ldots,d-1$. This count excludes the upper endpoint $\binom nk$.

For triples and pairs, the first three triples use six pairs; the fourth, 123, brings none. The fifth, 014, brings two. Four triples are therefore optimal for both budgets six and seven. Three triples are feasible but are never the maximum under **any** pair budget. In graph language this is the greatest possible number of triangles given an upper bound on the number of edges: the graph of all observed pairs contains every selected triangle, and the family of all triangles of any graph uses at most its edge count.

## Implementation and evidence

The project chose the order, encodings, proof and operators by hand. The SK list stores greatest label first. Applying a probe to a label and its current place gives one summand. `Measure` folds these summands for rank, minimum and inverse. `Gain` reads the first missing label from the same list. `Decode` builds a list in SK. The English atlas stages the decoded list once between independent readings; the regression also sends an unevaluated decoder directly into the readers.

Run `python3 -B research/colex_faces.py`. Against independently enumerated sets and actual faces on up to nine labels, the audit checks 4,097 prefix insertions and 4,172 inverse budgets. It enumerates all families on up to six labels for every nonempty strictly lower layer (2,231,782 family/layer checks). For $2\le k<n\le5$, a separate audit checks 10,744 coordinate compressions and finds the fixed three-edge star above. Two SK reducers agree on 243 observations, with a peak of 51,006 steps under a 500,000-step limit. General optimality follows from the argument above. No literature priority is claimed.

[Implementation](colex_faces.py) · [Textbook](../book/en/natural-numbers.md#how-many-pairs-must-the-triples-use) · [Change the triples and the budget](https://tertiozhang.github.io/algebra-in-sk/#numbers/colex-faces)
