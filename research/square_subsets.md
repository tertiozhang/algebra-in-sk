# Square subproducts and the cost of remembering a choice

[Try the four examples](https://tertiozhang.github.io/algebra-in-sk/#numbers/square-subsets) · [SK lesson](../book/en/natural-numbers.md#which-selections-multiply-to-a-square) · [Executable checks](square_subsets.py)

Choose a nonempty set of positions in a finite list of positive integers. Use each position at most once. When is their product a perfect square? Repeated values occupy different positions. We will count **selections**, so equal numerical products may occur several times.

The same list of 60 numbers below needs either 3 or 1,048,575 distinguishable live states at peak, depending on the reading order. The observable is a yes/no answer at the end of a single pass. Changing the observable to the exact square root can destroy the small bound even in the good order.

## Share the factors that matter

For each input $n_i$ maintain an integer $r_i$ and active blocks $(d,A)$ satisfying

$$
n_i=r_i^2\prod_{(d,A):\,i\in A}d.
$$

Start with $r_i=1$ and one block per input with a singleton support. Drop empty supports and units. Whenever $d=t^2$, multiply $r_i$ by $t$ throughout its support and discard this block.

If $g=\gcd(a,b)>1$ for two blocks $(a,A)$ and $(b,B)$, replace them with

$$
(a/g,A),\qquad (b/g,B),\qquad (g,A\triangle B).
$$

Multiply $r_i$ by $g$ on $A\cap B$. At each position the two old blocks contained zero, one or two copies of the extracted $g$. This gives the invariant immediately. The product of active bases, counting each block once, drops by at least a factor of $g$. There can be at most $\log_2\prod_i n_i$ splits.

**One split can mislead.** Splitting 12 and 18 by 6 leaves 2, 3 and 6, which still overlap. Treating these as independent would miss the square $12\cdot18\cdot6=36^2$ if the third input 6 were grouped with the shared 6. Continuing gives $12=2^2\cdot3$, $18=3^2\cdot2$ and $6=2\cdot3$.

At termination the active bases are pairwise coprime nonsquares. A base can be composite, even divisible by a square. Each has a prime with **odd exponent** in that base and absent from every other active base. For a selection $M$ put $c_d=|M\cap A_d|$. The product is square exactly when all $c_d$ are even. In that case its positive square root is

$$
\prod_{i\in M}r_i\ \prod_d d^{c_d/2}.
$$

For 210, 858 and 5005 the blocks 6, 35 and 143 already suffice. Each occurs in two inputs. Selecting any one input forces both others, with root $6\cdot35\cdot143=30030$.

For the background on coprime bases see [Bernstein, *Factoring into coprimes in essentially linear time*](https://www.sciencedirect.com/science/article/pii/S0196677404000732). Our implementation repeatedly scans pairs and sets square parts aside. The split bound says nothing about the cost of rescanning or large-integer arithmetic.

## Generate the selections once each

Make a column $v_i$ over $\mathbb F_2$ with a 1 for each active block containing position $i$. Thus $M$ works exactly when $\sum_{i\in M}v_i=0$. The empty selection has product 1 and is temporarily included. Parity dependencies are a classical device in factoring, for example [Dixon, algorithm AL, step 4](https://pages.cs.wisc.edu/~cs812-1/dixon.pdf#page=2). Here we look for all exact square products of the given integers.

Eliminate columns in input order, attaching to each sum the set of positions that produced it. Adding columns means taking the symmetric difference of their attached sets. Each reduction to zero gives a move with a fresh largest position. Hence the moves are independent. If the rank is $r$, there are $n-r$ such moves. They span the kernel, so toggling arbitrary subsets of them produces exactly $2^{n-r}-1$ nonempty answers, each once, after discarding the all-off setting.

| Toggle | Positions shown by value | Square root |
| --- | --- | ---: |
| A | 6, 10, 15 | 30 |
| B | 6, 14, 21 | 42 |
| C | 10, 14, 35 | 70 |
| A and B | 10, 14, 15, 21 | 210 |
| A, B and C | 15, 21, 35 | 105 |

The table gives five of seven nonempty selections for the first example. The shared 6 drops out of A and B, so the combined root is $30\cdot42/6$.

Conversely, **any binary homogeneous linear system** can occur. Assign a distinct prime to each row and take the product of the primes indicated in each column as the corresponding input. A zero column gives 1. Multiplying each input by the square of a different extra prime makes the values distinct without changing the answers. No particular factorization or basis is canonical here.

## Exactly how many pasts can be merged?

Fix the reading order. At one cut, $L$ denotes positions already read and $R$ the rest. A history is live when some completion succeeds. Two live histories may share a state exactly when the sets of accepted suffixes coincide. A distinguishing suffix forces separate states in any deterministic one-pass recognizer. Conversely, the set of accepted suffixes determines both next states by restricting the next flag. This proves minimality separately at every layer.

Let $U,V$ be the spans of the columns on the two sides. Write

$$
a=\dim U,\quad b=\dim V,\quad r=\dim(U+V),\quad
\lambda=a+b-r,\quad u=|L|-a,\quad v=|R|-b.
$$

If the empty selection is allowed, the live width is $W=2^\lambda$. Indeed the prefix sum $s$ must also be the suffix sum. Feasible values are exactly $U\cap V$, of dimension $\lambda$, and distinct values give disjoint nonempty sets of suffixes. This is the familiar rank expression for binary linear trellises. See [Kashyap, §2.2 on matroid connectivity and trellis width](https://arxiv.org/pdf/0705.1384#page=4).

**Forbidding the empty selection** gives the following exact correction. Brackets are 1 if their condition holds and 0 otherwise.

$$
W_* = 2^\lambda -1 + [u>0] + [v>0].
$$

The $2^\lambda-1$ nonzero sums are unaffected. The zero sum has two possible histories.

* A nonempty prefix of sum zero exists exactly when $u>0$. It accepts every suffix of sum zero, including the empty choice.
* The empty prefix remains live exactly when $v>0$. It accepts the nonempty suffixes of sum zero.

When both occur the empty suffix separates them. The correction can be $-1,0,+1$, even though only one answer was removed. The same one-state bound applies after taking a peak over cuts and then minimizing over orders. If no nonempty answer exists, every live width is zero. A total recognizer also needs one rejecting state at a cut where some dead history is reachable.

| Cut | Empty allowed | Nonempty required | Reason |
| --- | ---: | ---: | --- |
| 210 / 858, 5005 | 2 | 1 | Neither side alone has a nonempty square. |
| 6, 10, 15 / 77, 91, 143 | 1 | 2 | Each side has a square, and the groups have disjoint prime supports. |

## Find an order without listing every permutation

For a set of positions $L$ the width $w(L)$ depends only on the set. With $E$ the full position set, the optimal remaining peak satisfies

$$
P(E)=w(E),\qquad
P(L)=\max\left(w(L),\min_{i\in E\setminus L}P(L\cup\{i\})\right).
$$

Pick the next position and apply the same argument to the remaining decisions. This uses $2^n$ subsets in place of $n!$ permutations, still exponential. For a lexicographically first optimum, keep the original optimum as the budget at every step and take the first index whose remaining peak fits.

| Reading order | Live widths, empty selection excluded |
| --- | --- |
| 6, 10, 14, 15, 21, 35 | 1, 2, 4, 4, 4, 2, 1 |
| 6, 15, 35, 10, 14, 21 | 1, 2, 4, 7, 4, 2, 1 |

The maximum of 4 in the first row is optimal. The four interactive lists have at most six entries.

## The same sixty numbers

Use $3m$ distinct primes to build $m$ disjoint triples of the form $ab,ac,bc$. Each triple must be taken in full or skipped in full. At a cut let $f$ count finished triples, $h$ untouched triples and $s$ split triples. Each whole triple contributes one dependency on its own side. Each split triple contributes one dimension to the intersection because the two columns on one side sum to the single column on the other. The supports are disjoint, giving

$$
W_* = 2^s-1+[f>0]+[h>0].
$$

For $m\ge 3$, reading whole triples in succession has peak 3. Any order splitting two triples at once reaches at least 3. Every other order must finish each triple before starting the next, hence reaches 3 inside a middle triple. This proves optimality directly.

Read the first entry of every triple, then all the second entries, then all the third entries. With all triples split the width is $2^m-1$. If fewer are split the width is at most $2^{m-1}+1$, so that peak is exact. With $m=20$ this gives **3 against 1,048,575**. The program builds the grouped graph and computes the interleaved ranks. It never constructs a million-state graph or runs subset optimization on sixty positions.

Widths count distinct live residual questions at a fixed layer. A compiled tree can duplicate equal subterms. An integer encoding a state index needs logarithmically many bits. Neither the number of SK contractions nor wall-clock speed follows from the width ratio.

## What changes if the output is the root?

Suppose the machine must return the exact positive root at the end or reject. Count every part of its retained state, with no early output or external accumulator. Two live histories now agree on every future report exactly when their prefix products agree and, if empty selections are forbidden, they agree on whether they have taken any position.

Equal data clearly suffice. Conversely, choose one accepted suffix of the first history. If the second rejects it they differ. If both return the same root, square it and divide out the common positive suffix product. The prefix products must agree. With equal products and different empty status the products must both be 1. The empty suffix distinguishes them when a nonempty selection is required. This last case matters when inputs include 1.

After 19 complete triples in the grouped example, **two** live acceptance states suffice. But the $2^{19}$ prefix products are all different by unique prime factorization, and all can be followed by the last whole triple. There must be **524,288** distinct live states for the exact root at that cut. This is why the graph in the demonstration answers a membership question and computes the numerical witness separately.

## What runs in SK

The host chooses the factor splitting rule, performs elimination, compares orders and builds a layered graph. It carries a parity sum and, only if needed, the flag for having selected something. The suffix rank test discards sums outside the remaining span. When the prefix is empty and an answer must be nonempty, the suffix must also have a nonzero dependency. The proof above shows all retained states are distinct as questions about the future.

The host compiles closed SK terms by bracket abstraction. K means take and $0=K\,I$ means skip. In the first example the output of the generator is an operation expecting a reader $h$.

```text
Xor  := [a b] a (b 0 K) b
Make := [x y z h] h (Xor x y) (Xor x z) (Xor y z) x y z
Fork := [u v x] x v u
```

The last three flags uniquely identify the toggles. In general every emitted flag is the XOR of its incident toggles, or zero if none. A recognizer runs in the opposite direction, taking one flag per position. At a branching node `Fork u v` returns the remaining program for skipping or taking. An accepting leaf is K. A dead branch with $j$ unread flags wraps 0 in $j$ applications of K so it can still consume exactly those flags. If the two outgoing edges coincide, a single K ignores the current input. Induction on the unread length proves that partial application gives the corresponding residual question for every flag sequence.

A separate SK calculation reads each block's occurrences and pairs the selected ones. Its state is a pair of an unmatched flag and an accumulator. The first hit sets the flag. The second clears it and applies a supplied operation once to the accumulator. Inductively, after $c$ hits the state contains the parity of $c$ and the result of $\lfloor c/2\rfloor$ applications. Supply successor starting at zero to count pairs, or multiplication by $d$ starting at one to produce $d^{\lfloor c/2\rfloor}$. The [lesson](../book/en/natural-numbers.md#use-the-pairs-to-find-the-square-root) gives the terms. The browser runs the SK generator and recognizer, using JavaScript for the charts and the displayed root. The separate SK pairing checks run in Python.

## Scope of the checks

Run `python3 -B research/square_subsets.py` and `node research/check_symbols.js` from the repository root.

* Compare direct integer square tests with the block witnesses and generated selections for all 7,315 nondecreasing lists of length 0 through 4 over 1 through 18, covering 105,601 position sets. Compare both notions of state with direct suffix reports under both empty-selection conventions.
* For each of the four examples, compare every permutation under both conventions with direct suffix grouping, 2,904 cases in all. Verify the optimum and its deterministic tie break. Check the special family of 20 triples separately.
* Two SK reducers agree on 736 generator and recognizer readings with at most 129 contractions and 253 pairing readings with at most 5,148. All finish within 500,000 steps per reading. Small accepted roots in the pairing fixtures are also multiplied in SK. The 30030 example reads its three factors separately.
* The browser code checks 544 membership tests with prefix completions and 32 generator settings across the four lists and both conventions.

The mathematical arguments apply to arbitrary finite positive lists within the specified observation model. The implementation checks are finite. We make no priority claim about these results.
