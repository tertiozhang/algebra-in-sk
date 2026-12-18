# The least multiplication memory for two prime powers

[Experiment](prime_staircase.py) · [Successor theorem](prime_successor.md) · [First lesson](../book/en/natural-numbers.md#prime-staircase)

Choose two different primes $p,q$ and two integers $a\ge b\ge1$. Consider any yes/no question about a positive integer that depends only on its two exponents $v_p,v_q$ and has **least** additive period $p^a q^b$. We are free to choose the question. What is the smallest possible number of reachable states if the inputs are the prime factors in any order, with repetitions?

Put $d=\lceil a/b\rceil$. The answer is

$$
M(a,b)=
\begin{cases}
a+1 & (b-1)d<a,\\
a+b-1 & (b-1)d\ge a .
\end{cases}
$$

For fixed $a$, the first case is precisely $b=\lceil a/j\rceil$ for some positive integer $j$. Indeed $d$ is the smallest possible step that reaches $a$ within $b$ moves. If it reaches $a$ too soon, so does every larger step.

| Exponents | Least additive period for 2 and 3 | Minimum states reading factors | A question attaining it |
|---|---:|---:|---|
| 4, 3 | 432 | 6 | Is the number divisible by 16, 6 or 27? |
| 4, 4 | 1,296 | 5 | Do 2 and 3 occur at least four times in total? |
| 6, 5 | 15,552 | 10 | Is it divisible by 64, 6 or 243? |
| 9, 5 | 124,416 | 10 | Does the count of 2 plus twice the count of 3 reach nine? |

The first example uses a different question from [the previous six-state table](prime_successor.md#a-gap-below-the-maximum). Equal least periods do not specify equal questions. For $a=6,b=5$, even eight or nine states cannot suffice. The excess over a single counter can grow arbitrarily large by taking $b=a-1$ with $a\ge4$.

## Two constructions

In the first case add 1 on a $p$ and $d$ on a $q$, stopping at $a$. Answer yes exactly there. In the second case answer yes if the input is divisible by $p^a$, $q^b$ or $pq$. Both questions have the required cutoffs, as witnessed on the axes. The [successor theorem](prime_successor.md) gives the exact period.

For the second construction keep the empty input, the all-yes state and the two separate chains of positive counts below their cutoffs. The last states on the two chains can be merged. Each still answers no and the next watched prime of either kind gives yes. This gives $2+(a-1)+(b-1)-1=a+b-1$ states. In this case $b\ge3$.

## Why it suffices to count staircases

Two input prefixes can share a state exactly when **all** continuations give the same output. The equivalence classes themselves form a deterministic machine since appending a letter preserves equivalence. This is the standard residual-language description of a minimal automaton. See [Hoffmann, definitions 1–3](https://arxiv.org/pdf/2111.13523) for the commutative setting and index vectors. Our arguments below are self-contained and make no priority claim.

Work in these classes. Write $X,Y$ for the two actions and 1 for the start. All other factors act trivially. The actions commute. By the [cutoff proof](prime_successor.md), the states $1,X,\ldots,X^a$ are distinct with $X^a=X^{a+1}$, and likewise for $Y$ with cutoff $b$. Here each power denotes the state reached from 1. A premature repetition would persist forever on that axis and eventual constancy would make the cutoff smaller, including after every continuation.

If the two axes have no common state except 1, there are already $a+b+1$ states. Otherwise $X^i=Y^j$ for some positive $i,j$. Taking a sufficiently large power of this equality yields $X^a=Y^b=Z$, fixed by both actions. Taking powers is legitimate since equality of reached states is preserved under every continuation and the actions commute.

Now mark only $Z$ as yes. This can merge more states. It retains both cutoffs since the preceding axis states differ from $Z$. The no cells $(i,j)$ form a downward closed set with positive row widths

$$
h_0=a\ge h_1\ge\cdots\ge h_{b-1}\ge1 .
$$

From cell $(i,j)$ the remaining no cells have widths $h_j-i,h_{j+1}-i,\ldots$ with nonpositive values removed. Distinct lists mean distinct futures. The empty list is the all-yes state. A lower bound for the number of lists therefore bounds the size of the original machine, even for arbitrary nonmonotone labels.

## Count words instead of tables

Put $h_b=0$. Write one Y for each row followed by $h_j-h_{j+1}$ copies of X. There are exactly $a$ X's and $b$ Y's. Each nonempty remaining list corresponds to a **distinct contiguous word beginning with Y and ending with X**. Indeed delete the prefix before row $j$, then cut just before the last $i$ X's and remove trailing Y's. Conversely any such interval specifies these two cuts. Recover its list by counting the X's to the right of each Y.

For instance $(4,1,1)$ gives `YXXXYYX`. Its five distinct intervals are `YX`, `YXX`, `YXXX`, `YYX` and `YXXXYYX`. Add one for the empty list.

### Interval bound

Write the word as $r$ runs of pairs $Y^{v_i}X^{u_i}$, indexed from 1. All lengths are positive. Let $F_k$ count distinct intervals spanning exactly $k$ pairs. Different $k$ cannot give the same word.

The first $k$ pairs yield $u_k$ intervals starting with just one Y and varying the final X length. The last $k$ pairs yield $v_{r-k+1}$ intervals ending with just one X and varying the initial Y length. Only one word can be common, so

$$
F_k\ge u_k+v_{r-k+1}-1.
$$

For $r\le2$ the sum already gives $a+b-2$. Suppose $r\ge3$. The interior of a $k$-pair interval, after deleting its first Y run and last X run, is specified by $k-1$ adjacent entries of

$$
(u_1,v_2),(u_2,v_3),\ldots,(u_{r-1},v_r).
$$

If this sequence is nonconstant, every length from 1 to $r-2$ has at least two distinct windows. Otherwise each pair of consecutive windows agrees and all entries agree. For each $2\le k\le r-1$ we thus gain at least one over the displayed bound. If the two end windows differ there is no overlap. If they agree, another interior contributes an extra word. Summing gives $a+b-2$.

If the sequence is constant, say $(U,V)$, then for $1\le k\le r-2$ an internal window allows all $UV$ choices of endpoint lengths. The first and last windows also allow $v_1 U$ and $V u_r$ choices respectively. We need just $U+V$ for each of these $r-2$ values of $k$, keeping the original bound for the last two.

* If $U,V\ge2$, then $UV\ge U+V$.
* If $V=1$, we have $U+1$ choices unless $v_1=1$ and $u_r\le U$. In that exception the word is $(YX^U)^{r-1}YX^{u_r}$, giving $b=\lceil a/U\rceil$.
* If $U=1$, the symmetric exception gives $a=\lceil b/V\rceil$, forcing $a=b$ under our ordering.

Every exception is therefore already in the single-counter case. Otherwise there are at least $a+b-2$ nonempty futures plus the empty future. This finishes the lower bound.

## Execution and checks

`python3 -B research/prime_staircase.py` synthesizes a staircase from the cutoffs, obtains states by closing under the two cuts, and compiles each action and reader into a closed SK term. State $i$ is $K^i I$ with $I=S K K$ and $K^i$ indicating nested wrapping. With $m$ states, an operator for outputs $z_i$ is

$$
[q]\ q\ (K^{m-1}z_0)\ (K^{m-2}z_1)\ \cdots\ z_{m-1}.
$$

The brackets expand by SK abstraction. The first $i$ arguments disappear. The selected value drops the rest. The reader uses K for yes and I for no. The state bound excludes factorization, program size and evaluation time.

* The two reducers verify 1,518 action and reader calls over all 55 ordered cutoff pairs $1\le b\le a\le10$. The period routine independently checks the two exponents on the resulting graphs.
* For 4,733 oriented staircases with $a+b\le14$, compare the count of different intervals with the number of reachable lists and check the minimum.
* On all oriented capped rectangles with $(a+1)(b+1)\le16$, visit 190,288 binary output tables. Reject a missing cutoff by comparing the final two slices. Compare all remaining futures directly, stopping a candidate once it cannot improve the current best. This check allows arbitrary outputs.

The choices of cutoffs, the proof and the translation scheme are human-directed. Finite enumeration suggested the dichotomy. The lower bound applies without an enumeration limit.
