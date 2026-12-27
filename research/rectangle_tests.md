# Recovering every rectangular-band term with a single SK test

[中文入门](../book/zh/majority-test.md) · [Worked example](../book/en/majority-test.md) · [Search and verification](rectangle_tests.py) · [Two presentations for a closure system](closure_presentations.md)

**Result.** On the four-point square, one extra operation can tell us whether an arbitrary common SK program does something expressible using only the original splice. A single binary operation subject to the same representation requirement cannot do it. There are 2,704 ternary operations that work. Exactly one is unchanged under every permutation of its arguments. It takes a majority in each coordinate and **fails its own test**.

Here “one test” means one operation B and the universal equation that H commutes with B. The equation can have many instances. We assume H gives a valid output on all required inputs. There is no general termination decision procedure in the experiment.

## Recovering the example from two SK terms

[The earlier search](first_last.py) compares expressions built from two binary operations, `K` and `S K`. They keep the first and last argument respectively. It extracts the following common identities and searches tables satisfying them.

```text
x ⋆ x = x
(x ⋆ y) ⋆ z = x ⋆ z
x ⋆ (y ⋆ z) = x ⋆ z
```

Use the first four-element model with two distinct rows and two distinct columns. The row and column classes recover coordinates in $D=\{0,1\}^2$. The rule in those coordinates is

$$
(r,c)\star (s,d) = (r,d).
$$

All coordinates here are labels inferred from the table. We use the two SK encodings of its generation rules, constructed in [closure_presentations.py](closure_presentations.py), without adding an orientation or a presentation identifier to a program's inputs.

The subsets closed under the splice are exactly the rectangles, including the empty set. Given U, all pairs of a row from U and a column from U can already be made by one splice. Thus a table H on D can be implemented on both presentations by one SK program exactly when each output row and each output column is chosen from those present among its inputs. This is a separate requirement from being expressible by the splice alone. In this note, **common** always means satisfying the two-presentation requirement with literal output normal forms.

Let n be a positive arity throughout. Only positive arities have common operations in this example. On each of the $4^n$ input lists there are two choices for the output row unless all input rows coincide. Exactly $2\cdot 2^n$ lists have a constant row. The column calculation is the same, and the choices are independent. The number of common n-ary operations is

$$
2^{2(4^n - 2^{n+1})}.
$$

In contrast, a term in the binary splice without named constants always takes the row of its leftmost input and the column of its rightmost input. Every ordered pair of positions i,j works, via $x_i\star x_j$. Hence there are precisely $n^2$ term operations.

## How much do unary maps remember?

For a map $g:D\to D$, require

$$
g(H(x_1,\ldots,x_n))=H(g(x_1),\ldots,g(x_n)).
$$

Each map preserving the original splice has the form $(r,c)\mapsto(u(r),v(c))$. This follows by applying it to a splice. Conversely any such two maps work, giving 16 endomorphisms. The four bijective ones act by flipping coordinates independently.

Commuting with all 16 forces the output row to depend only on the list of rows. Apply a map fixing rows and setting all columns to the same value. Similarly the output column depends only on columns. Each component is then an idempotent self-dual function of two-valued inputs. Idempotence means it returns x on a constant list of x. Self-duality means flipping all inputs flips the output. Those two conditions suffice as every map of a two-element set is a constant, the identity or a flip.

Complementary input lists come in pairs. One pair is fixed by idempotence and one output can be chosen freely for each other pair. Across both coordinates this gives $2^{2^n-2}$ choices. The table shows why relying on the binary case would be misleading.

| Arity n | Common SK operations | Also commuting with all 16 maps | Splice terms |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 |
| 2 | 65,536 | 4 | 4 |
| 3 | $2^{96}$ | 64 | 9 |
| 4 | $2^{448}$ | 16,384 | 16 |

In the binary search, commuting with just the four bijections leaves 16. Both checking all 16 maps and directly imposing the three original identities on the candidate table leave the same four binary operations. Equality here is verified by comparing sets of tables.

## One test for every positive arity

Let B have m inputs. To say that B and H commute, lay out an arbitrary m-by-n matrix of points. Apply H to each row and B to those results. Compare with applying B to each column and H to those results.

$$
B\big(H(\text{row}_1),\ldots,H(\text{row}_m)\big)
=
H\big(B(\text{col}_1),\ldots,B(\text{col}_n)\big).
$$

Call B **complete for the splice** if it is common itself and, for each positive n, among common H this equation holds on every matrix exactly for the $n^2$ splice terms. Any complete test must commute with the original splice. Commuting with that binary generator also ensures commuting with all its terms by induction.

Take B to be M, the majority operation on each coordinate separately. It is common and commutes with the splice. Here is a direct proof of the converse which also extracts a short term.

Fix the column of each input, initially putting all points in row 0. Change rows one point at a time to 1. The output row goes from 0 to 1 by the generation restriction. Pick an adjacent pair of input lists U,V where this upward change happens, say at position i. For any input list W, applying M down the columns of the matrix with rows U,V,W yields U or V according to the row of $W_i$. The output row after H is therefore the row of $W_i$. Applying H first gives output rows 0, 1 and the row of H(W), whose majority is the last one. The test implies H(W) follows input i in its row for every W. Repeat for columns. This proves $H(x_1,\ldots,x_n)=x_i\star x_j$.

The majority test fails on itself. With a = (0,0) and d = (1,1), take

```text
d d a
d a d
a a a
```

Doing rows first gives d, and doing columns first gives a. For the [printed SK definition](../book/en/majority-test.md), both presentations give those exact normal forms in 390 and 401 contractions respectively, without decoding between the inner and outer operations. The ability to recognize a language does not require the test itself to belong to that language.

## Classifying every single test

Commuting with the splice says B has a row component u and a column component v, acting separately. To see this, splice two arbitrary m-tuples coordinatewise, then apply B. Its output row is determined by the first tuple, although all its input columns can be replaced using the second tuple. The column argument is dual. Conversely such a pair always commutes with the splice. On two values the generation requirement on either component is precisely idempotence. Thus all possible tests can be searched among pairs of idempotent functions on two-element sets.

### Reduction to a scalar condition

**Criterion.** Each component must commute with no idempotent operation of any positive arity other than projections. This is necessary and sufficient.

If an idempotent nonprojection h commutes with u, put h on rows and the first projection on columns. This gives a common nonterm commuting with B. The same argument applies to v.

In the other direction, fix the entire list Y of input columns of H. The resulting output-row function $h_Y$ on input rows is idempotent by the generation restriction. It commutes with u because we can use Y in every row of the test matrix and v is idempotent. By assumption $h_Y$ is a projection, with some selected position $i(Y)$.

The position cannot depend on Y. The function u must depend essentially on at least two arguments, since an idempotent projection commutes with everything. For any m lists $Y^1,\ldots,Y^m$ let $Y^*$ be the pointwise application of v to them. For an essential input k of u, choose constant rows of bits in every slot except k so varying slot k between 0 and 1 changes u. Let the row bits in slot k be arbitrary. The test equation then forces $i(Y^*)=i(Y^k)$, since the two projections must agree on that arbitrary bit list. Use two distinct essential inputs. Their column lists may be chosen independently, so all positions $i(Y)$ coincide. Apply the same proof to the other coordinate. This gives a splice term.

### Why three arguments suffice to find every scalar obstruction

Suppose an idempotent function h on two values gives only projections whenever its variables are identified into three groups, allowing unused groups. Then h itself is a projection.

To prove this, let a subset of positions win if its indicator vector has h-value 1. In every partition into at most three blocks, exactly one block wins, and the winning unions are exactly those containing that block. This is the projection condition on the corresponding minor. The whole set wins. Split a nonsingleton winning set into two parts and use its complement as the third block. One part still wins. Repeating yields a winning singleton. Partitioning into this singleton, the rest of an arbitrary set containing it and the complement of that set shows that every set containing the singleton wins. No disjoint set wins. Thus h projects to that position.

Identifying variables preserves commutation by repeating input columns in a matrix. Consequently checking the 64 idempotent ternary functions against a component u detects every possible obstruction, for every input arity H.

### A direct formula for the obstruction

For idempotent two-valued u the following are equivalent.

1. Some idempotent nonprojection commutes with u.
2. u commutes with itself.
3. u is a conjunction or a disjunction of a nonempty subset of its arguments, or the parity of an odd-sized subset.

To see that 1 implies 3 take a witness of arity at most three by the preceding proof. If it has a nonprojection binary minor, u commutes with conjunction or disjunction, the only two nonprojection idempotent binary functions. In the first case the true input sets of u are upward closed and closed under intersections. Their intersection is a nonempty set of required inputs, giving conjunction. The disjunction case is dual.

Otherwise all binary minors are projections, so the ternary witness is self-dual. Its outputs on the three singleton indicators specify it. Exactly one true output would make it a projection. No true outputs gives majority. Three give parity. For two true outputs, permute variables so that the witness is $h(x,y,z)=\operatorname{maj}(x,y,1-z)$. Then $h(x,y,h(x,y,z))$ is majority, as is seen by separating $x=y$ and $x\ne y$. Commutation is preserved under composition.

If u commutes with majority it commutes with both meet and join, by fixing the third input to all zeros or all ones and using idempotence. This leaves projections. If u commutes with ternary parity, fixing one input to zero gives additivity under two-input parity. Decompose a vector into singleton indicators. The result is parity over a subset, of odd size because u preserves 1.

Each operation in 3 commutes with itself by evaluating the same selected submatrix in either order. Finally 2 gives a witness unless u is a projection, in which case conjunction commutes with u. This proves the equivalences.

The scalar part belongs to the established theory of centralizers of Boolean functions. For the general classification see [Tóth and Waldhauser, *On centralizers of finite lattices and semilattices*, §4, Theorem 4.4](https://www.math.u-szeged.hu/~tothe/otka/ET2.pdf). We gave the short restricted proof to make the hypotheses and exhaustive bound explicit. No priority claim is made.

### Counting

At test arity m there are $2^{2^m-2}$ idempotent two-valued operations. There are $2^m-1$ conjunctions, the same number of disjunctions and $2^{m-1}$ odd parities. Pairwise intersections consist precisely of the m projections. The number of complete grid tests is therefore

$$
\left(2^{2^m-2}-2(2^m-1)-2^{m-1}+2m\right)^2.
$$

At m = 1 or 2 there are none. At m = 3, 52 out of 64 operations per coordinate qualify, giving $52^2=2{,}704$. Among symmetric idempotent ternaries, conjunction, disjunction and parity fail the criterion. Majority is the unique remaining choice on each coordinate. The qualification that the test itself be common matters. An external operation allowed to invent a missing coordinate would face a different problem.

## Reproducibility

```sh
python3 -B research/rectangle_tests.py
SK_ENGINE=native python3 -B research/rectangle_tests.py --all --jobs 4
SK_ENGINE=python python3 -B research/rectangle_tests.py --all --jobs 3
```

The default enumerates the 65,536 common binary tables, computes the 16 maps directly from the splice, and checks the two binary filters by equality of the results. It enumerates candidate scalar tests with up to three arguments, checks their ternary centralizers by the matrix equation, and independently tests them against themselves. For the 64 ternary tables derived from the endomorphism constraint it checks the maps directly, and then the full majority equation. A counterexample can reject a table early. The nine surviving tables agree with the nine splice terms.

A decision-tree search implements the winning symmetric test. Nodes select one of four branches by applying the current object to K and then to four options. A leaf may return any input that gives the right result on every row still under consideration. Otherwise try every unread input and minimize the sum of the child costs plus one. Re-reading the same label on one path gives no new information. This proves a minimum of 13 reader nodes within this grammar. The resulting term has 561 S/K leaves and takes 96–156 contractions. The general compiler gives 4,676 leaves and 188–224 contractions. Both are checked on each of the 64 triples in both presentations. No claim of a shortest unrestricted SK term is intended.

The optional replay compiles every table in each indicated class, checks the ternary candidates against the original product, and checks exact normal forms of the SK applications. These results count individual S or K contractions in leftmost outermost order. The budget is 10,000 per call. An exhausted budget would leave the run incomplete.

| Class | Tables | Compiled leaves | SK applications | Total contractions | Steps per application |
|---|---:|---:|---:|---:|---:|
| All common binary operations | 65,536 | 997–1,100 | 2,097,152 | 254,377,984 | 114–130 |
| Common ternary operations commuting with the splice | 4,096 | 4,198–4,834 | 524,288 | 108,283,904 | 185–226 |

We chose the square, required transfer between its two presentations and asked for one commutation equation. The search did not assume that the answer was majority. The generic table compiler provides the finite existence witnesses. The input tracing proof for the two presentations and the matrix arguments above supply the universal bounds.
