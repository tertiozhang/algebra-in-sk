# Which proof is best depends on how zero is written

[Exact experiments and local reductions](sk_proof_cost.py) · [Proof as a list of positions](sk_matching.md) · [Prime application](prime_elimination.md)

Two copies of x occur on each side of $x+x=x+x$. After subtraction, pair the two positive copies with the two negative copies. The first choice can take either position 0 or position 1. The last choice must take 0. Here is the entire search.

| Code for zero | Positions | SK leaves in proof | Contractions to verify |
|---|---|---:|---:|
| $K I$ | 0, 0 | 52 | 873 |
| $K I$ | 1, 0 | 51 | 953 |
| $S K$ | 0, 0 | 48 | 871 |
| $S K$ | 1, 0 | 49 | 952 |

Both zeros satisfy $Z f z\to^* z$ for arbitrary arguments. They have different normal forms before application. Changing **only the encoding of zero** changes which proof is shortest. The faster one stays the same.

## Two exact scores

Fix the polynomial input and the distribution order. Consider **only successful** lists of n positions encoded literally with `Prepend` and `End` as in the [matcher](sk_matching.py). Use $I=S K K$ for one and repeated applications of `NEXT` for larger positive numerals. Change zero as in the table. For each rank list put

$$
R=\sum_i r_i,\qquad J=\#\{i:r_i>0\}.
$$

Number the originally negative pieces and write down their original indices in removal order. At step i, exactly $r_i$ remaining pieces have smaller indices. Thus R is precisely the number of inversions of this permutation, including exchanges of different copies of the same monomial. Let d be the dimension passed to `matcher`, at least 1 even for a constant.

| Zero | Proof leaves | Verification contractions |
|---|---|---|
| $K I$ | $4+24n+5R-6J$ | $C+(85+d)R-6J$ |
| $S K$ | $4+22n+5R-4J$ | $C-n+(85+d)R-5J$ |

C is fixed for this input. It can be calibrated from **any one** successful replay. It need not be the cost of an executable all-zero proof, since such a proof may fail. Contractions use the project's full leftmost-outermost replay to a free answer label with no shortcuts. The formulas compare checking costs, excluding discovery, readback and compilation. They make no claim about the shortest arbitrary SK term or elapsed time.

### Accounting for length

`End` has four leaves and `Prepend` adds twenty plus its numeral. A positive r uses $3+5(r-1)$ leaves. The zeros use four and two. Summation gives the two length formulas.

### Accounting for time

The local reductions below use variables as opaque arguments. `local_costs` replays them with the original single-step rules. Stop at a free head and leave its arguments unevaluated. On a successful run a selector ultimately consumes every proof position and both lists end. The final answer is a single free label, so no further reduction of arguments is required.

1. A literal proof cell calls the step function with a rank delayed by one K contraction and with its tail. These fixed charges occur n times. When the positive cell supplies its head and tail to the step function, the open term reaches `i (K NextPop i) (K Pop i) n j`. Here i is the rank, n the remaining negative list and j the continuation. Each use of `NextPop` thus costs **one extra step** to expose it. `Pop` is exposed exactly once per rank.
2. The two zeros consume 3 and 2 steps to return their second argument. One consumes 2 to expose the first argument applied to the second. `NEXT m f z` takes 5 steps to reach `f (m f z)`. For a successful positive rank r the whole chain is demanded. The numeral itself therefore costs $5r-3$. Relative to using zero this adds $5r-6$ or $5r-5$.
3. One use of `NextPop` passes over a cell, deletes farther down and restores the skipped piece. The following table isolates its charges. Letters for intermediate arguments describe the literal residual terms. A single entry can be checked without normalizing the rest of the proof.

| Open call | Head and remaining arguments | Contractions |
|---|---|---:|
| `NextPop q l j` | `l (K False l) h` | 12 |
| `h u t` | `q t g` | 17 |
| `g v w` | `j v rest` | 24 |
| `rest a b` | `b (K u b) (K K u w b)` | 24 |

A restored cell is eventually consumed, whether it is skipped again or removed at the next step. Its tail costs two K steps to expose w. Its head costs one K step per use of u, hence d. To see the latter count, `Same` visits every coordinate once on an equal pair. At one coordinate the exponent comparison takes the form `m T E (n T D)` with final result selectors. The two numerals hand control back and forth by `T a g →* g a`. For equal exponents this consumes both chains through their ends. Each numerical argument is entered once. Pointwise addition in a monomial likewise enters each factor once per coordinate, since `Join u v e f z` reaches `u e f (v e f z)`. Thus even a noncanonical product representing the same exponent contributes its own fixed traversal cost. No copy of a monomial is compared more than once as a removed piece.

In particular all costs of exposing the **original** cells, tails and exponents sum independently of their removal order. A skipped head is passed along without inspecting its value. Each original cell is opened once and the only extra cells are the restorations in the table. Every accepted pairing compares the same multiset of equal exponent pairs, so the selector costs of numerical comparison are also unchanged. This accounts for the common C. Each skip adds $1+12+17+24+24+2+d=80+d$, plus the numeral charge already computed. Summing gives the step formulas. This is a cost argument for this exact checker. The code separately tests the finite local reductions and the totals on complete proofs.

## All the optimal proofs without enumerating them

Say a proof is dominated if another uses no more leaves and no more steps, with at least one strict improvement. Scan the positives in order, always deleting the **first** equal negative. Mark the occasions where the first **two** remaining negatives both match the current positive. Let h be the number of marks.

* For $K I$ there are exactly $2^h$ nondominated proofs. At each mark choose position 0 or 1. All other choices are forced. Using 1 at j marks saves j leaves and adds $(79+d)j$ contractions relative to the all-first strategy. Thus there are $h+1$ different cost pairs, with $\binom hj$ proofs at the jth one.
* For $S K$ the first-match strategy is the unique nondominated proof. It minimizes both measures.

**Proof.** Suppose a choice uses a later occurrence while the first equal occurrence will be used later in time. Swap those two assignments. Write $b<c$ for their original negative indices, and u for the number of assignments strictly between the two times whose original index is strictly between b and c. Uncrossing drops R by $1+2u$. It drops J by at most $1+u$. Only the earlier choice and these u intermediate positions can lose a positive rank. The later choice can only gain rank.

The time saving is strictly positive under either encoding. For $S K$ the length saving is at least $5(1+2u)-4(1+u)>0$. For $K I$ it is at least $4u-1$, positive unless $u=0$. In that last case it is still positive unless J drops by one. This requires the first occurrence to be at the head and the later assignment to stay at rank zero after the swap. If any unconsumed index lay strictly between b and c, it would either contribute to u or remain at the later assignment, giving that assignment positive rank after the swap. Thus the exception requires **exactly the first two positions**.

Consequently any other deviation can be replaced by a strict improvement in both scores. Repeating terminates because R decreases. Choosing either of the first two equal entries leaves the same word of monomials, so all marked choices are independent. For $K I$ their length and time changes have opposite signs. None of the marked variants dominates another, and any other proof can be improved into a marked variant. This proves the result.

## Where this matters

The degree-four certificate in the [prime elimination](prime_elimination.md) has 28 pairs and 576 admissible rank lists. There is one mark. The two nondominated literal proofs with the original zero cost **1,683 leaves and 101,370 steps** or **1,682 leaves and 101,455 steps**. With the short zero the single optimum is **1,673 leaves and 101,365 steps**. The default checker has not been changed. The experiment compares presentations of the same proof problem.

## Reproduction

Run `python3 -B research/sk_proof_cost.py`. It checks the open transitions, all rank lists for eight motivating equations, the nondominated sets on a small alphabet and both zero encodings. The larger runs below use the same loops. A rank list in this table is checked twice, once per zero code.

| Options | What varies | Successful rank lists checked |
|---|---|---:|
| `--copies 10` | Ten indistinguishable copies of x on each side | 3,628,800 |
| `--copies 9 --mixed` | Nine copies of xy with different syntax and orders of the factors | 362,880 |
| `--words 6` | 35,169 ordered identities on six positions over three letters | 524,880 |

The first two runs check both formulas against every measurement and track minimum lengths. The last also computes the entire set of nondominated proofs by sorting observed scores independently of the theorem. In the ten-copy test the shortest original list is nine ones followed by zero, 235 leaves. With the short zero the shortest list is ten zeros, 224 leaves. The first-match proof with the original zero needs 4,257 steps.

If a proof can be **any program generating the positions**, the bit of freedom in each rank is no longer the whole story. [Compiling repeated pieces](sk_proof_compile.md) changes the optimum, and [one family](sk_proof_rotation.md) gives an unbounded separation between two description lengths.
