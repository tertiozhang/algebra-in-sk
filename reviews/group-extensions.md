# Which operations can act on all three group carriers?

[Project review](2026-12-27-audit.en.md) · [中文回顾](2026-12-27-audit.md) · [Reproduce](group_extensions.py) · [Original search](../research/joint_groups.py)

The original bounded search returned 62 implementations of the group of order two. Retaining their SK expressions lets us ask a different question. Which **single** SK terms can extend all these implementations, and how many isomorphism classes can such extensions distinguish?

**Answer.** With the interface below, exactly two classes can be distinguished, of sizes 38 and 24. A six-leaf term suffices. For each positive arity n, the shared operations are precisely the tables that fix one distinguished input, the all-A tuple. This characterization has no term-size or reduction-budget restriction. The choice of the three carriers comes from the original finite search.

If the program also receives [the multiplication term as input](#multiplication-input), the sharp bound rises to eight. Both bounds refer to isomorphism of the expanded structures. The original groups still have a single isomorphism type.

## The interface

Write `R = S K` and `I = R K`. Give the elements of each carrier local names A and P, independent of which is the group identity e.

| Carrier | A | P | Implementations with e = A | With e = P |
|---|---|---|---:|---:|
| C | `R R` | `R` | 6 | 0 |
| B(K) | `R K` | `K (R K)` | 16 | 12 |
| B(S) | `R S` | `K (R S)` | 16 | 12 |

In each row `A x →* x` and `P x y →* y`. The concrete elements are different SK normal forms. Membership and return values use these exact normal forms. We allow an operation of positive arity n when a closed SK term H, given just n elements of **one** carrier, reduces to an element of that carrier for every input row on all three carriers. The identical term is used everywhere. It has no separate access to the multiplication program, the identity, a representation tag or the syntax of its arguments. Isomorphisms must preserve the original group and all the newly named operations.

This choice matters. For example a constant term returning `I` on B(K) can be written as `K I`. Its result lies outside the other two carriers. Requiring joint closure changes the problem. There is no common nullary element because the carriers are disjoint.

## The key restriction, proved by tracking a reduction

Take a tuple of A and P labels. Choose any finite reduction on C that ends at a carrier element. We will show that it forces the corresponding result on both B(b), for b equal to K or S.

1. Mark **only** the input occurrences. An A mark covers the whole tree `R R` and a P mark covers the whole tree `R`. An A contains no separate P mark. An identical substring written into the program H carries no mark. For a comparison run replace the marks by `Aᵦ = R b` and `Pᵦ = K (R b)`. Ordinary S and K steps copy, move or erase whole marks in the same way in both runs.
2. No marked tree has an internal redex. There are only two ways a redex can use part of a mark in the fixed head of its rule. They are `A x` and `P u x`. In C the S step gives respectively `K x (R x)` and `K x (u x)`. In the comparison run reduce `Aᵦ x` or `Pᵦ u x` straight to the corresponding x. Both paths exist by the two SK rules.
3. The path on C need not take the erasing K step immediately. Flag its entire pending `K x w` and interpret that subtree in the comparison run by the current interpretation of x. A step in x is mirrored, a step in w is ignored and contracting the flagged K leaves the interpretation unchanged. Outside steps can copy or delete the flag. A saturated K redex cannot be part of the fixed head pattern of a larger redex, so these cases exhaust the possibilities. This invariant also handles nested flags. At the normal endpoint no flags remain.

Now inspect the two possible endpoints on C.

* For `P = S K`, the whole endpoint is either a surviving P mark or literal `S K`. A literal would give the same normal form in B(b), outside B(b). This contradicts closure and [uniqueness of normal forms](../research/step_intervals.md). The P mark must therefore survive, giving `Pᵦ`. In particular **at least one input must have been P**.
* For `A = (S K) (S K)`, a whole A mark gives `Aᵦ`. A P mark on the left gives `Pᵦ t → Aᵦ`, regardless of the right subtree. With a literal `S K` on the left, the comparison would instead end at `R R` or `R Pᵦ`. Both are normal and outside B(b). The last case is impossible.

Thus all three tables agree after relabeling, and the all-A input must give A. The marks are proof annotations. They introduce no new SK rule, program primitive or test for syntactic equality.

## Every allowed table has a program

A fixed test reads either label on any carrier.

```text
Read x = x K K I
Read A →* K
Read P →* K I
```

`K` selects its first argument, `K I` its second. Make a finite decision tree using the test on each input in order. At a leaf requesting A, return `x₁ x₁`. On all three carriers both `A A →* A` and `P P →* A`. At a leaf requesting P, return any input whose test read P. There must be one because the all-A row requests A. Bracket abstraction turns the tree into a closed SK term.

There are $2^n$ rows. One is forced, and the remaining rows are independent. Therefore there are exactly $2^{2^n-1}$ shared operations of positive arity n. The script constructs all 2 unary, 8 binary and 128 ternary tables and replays 12, 96 and 3,072 applications respectively. This tests the construction for small n. The argument above proves the count for every n.

## What this does to the 62 implementations

Within a fixed choice of e, matching A to A and P to P preserves the multiplication and inverse because a group of order two has only one table on two given elements with a specified identity. The proof above shows that the same correspondence preserves **every** admissible new operation, even if many are added. So at most two classes remain.

Adding the unary operation with value A everywhere distinguishes the choices of e by the equation `H(e) = e`. In 38 implementations it holds and H preserves multiplication. In 24 it fails even on the product of two identities. This attains the upper bound. Individual expansions using just the identity operation can of course leave the original group class intact.

## Shortest separator with one input

Generate all binary application trees with S or K leaves, including terms with redexes. Compare the two ordinary reducers at each step against the 32-contraction, 128-leaf limits of the original group experiment. Each term has six applications, one on each element of the three carriers.

| Source leaves | Trees | A definite output outside its carrier | Identity on every carrier | Constant A on each carrier | Unresolved after all cells |
|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 2 | 0 | 0 | 0 |
| 2 | 4 | 4 | 0 | 0 | 0 |
| 3 | 16 | 14 | 2 | 0 | 0 |
| 4 | 80 | 74 | 6 | 0 | 0 |
| 5 | 448 | 409 | 39 | 0 | 0 |
| 6 | 2,688 | 2,458 | 227 | 1 | 2 |

All 550 smaller trees are settled. No smaller unary term can separate the groups under joint closure. At size six there were 33 unresolved cells across nine terms. Seven of those terms had a definite out-of-carrier output elsewhere. The other two are left unclassified. The minimal length follows without claiming a unique shortest expression.

The search recovered `H = S (S S) S (S K)`. With `W = S R` the first two contractions give the nine-leaf normal form `S W (R W)`. On a fresh symbol x we have

```text
H x →* S W (R W) x
    →  W x (R W x)
    →  R (R W x) (x (R W x))
    →* x (R W x)
    →* x x
```

This takes eight contractions by leftmost outermost reduction. The open computation also shows why the seven-leaf `S I I` in the earlier example has the same action. The two programs have different normal forms before application. Restricting the search to normal forms could miss this six-leaf witness.

## How to check

```sh
python3 -B reviews/group_extensions.py
SK_ENGINE=python python3 -B reviews/group_extensions.py
```

The script reruns the bounded group search and replays the accepted cells. It then enumerates the unary trees, checks the witness by an open reduction, and tests the two laws against each implementation's actual multiplication. Only the final decision-tree checks use the switchable shared engine. The first checks retain the two Python step functions of the original experiment.

The result concerns simultaneous closure on these exact SK carriers. Using a separately transported operation, accepting results by a looser reading or passing the concrete multiplication program as an extra argument changes the question. No claim of priority is made.

<a id="multiplication-input"></a>

## Changing one input changes the answer from two to eight

Now allow a fixed program to receive the concrete multiplication term F as well as elements. Write the added operation as `H F x y`. **Only H is fixed.** Each implementation supplies its own F. All outputs still have to belong to the original carrier. This is a different interface from the one in the theorem above.

[Search and replay](multiplication_input.py) give a short example. The unary operation `[F x] F (K x) x x` returns the group identity everywhere on six implementations and acts as the identity function on the other 56. All six have e = A. This splits the earlier class of 38.

Here is a concrete pair on the very same carrier. Set `g = K I`. For both multiplication terms the four products on `(I,I), (I,g), (g,I), (g,g)` are `I, g, g, I` in this order.

```text
V  = S (K S) S
F₁ = S V (K K)
F₂ = S (S S V) K

F₁ (K g) g g →* g
F₂ (K g) g g →* I
```

The first argument `K g` is outside this two-element carrier. Group laws leave the programs free to act differently there.

### An upper bound for any program using F

The 62 implementations contain 14 distinct multiplication programs. Feed each a single fresh symbol X and reduce fully using the two ordinary SK rules. Eight different terms remain. In the table the counts include the different inverse programs. The letters a and b in the first column are explained below.

| Code | Normal form of F X | e | Implementations |
|---|---|---|---:|
| aaa | `S X (X K)` | P | 12 |
| aab | `S (S X) (S (K K) X)` | A | 4 |
| aba | `X (S X) (S (S X)) (K X)` | A | 6 |
| abb | `X (K X) (S (S X) (K X))` | A | 6 |
| baa | `S (S X) K` | A | 8 |
| bab | `X (S X K)` | P | 12 |
| bba | `S (X K) (K X)` | A | 6 |
| bbb | `S (X (S X)) K` | A | 8 |

Here is why two implementations in the same row cannot be separated by any such operation. This part uses an external mathematical argument. Translate S to `λu v z. u z (v z)`, K to `λu v. u`, and application to application. Each SK contraction translates into β-reduction. A translates to `λz. z` and P to `λu v. v` up to β-conversion, independently of the carrier.

Every multiplication program in this search has the form `S U V`. Its translation and that of `λX. F X` both reduce to the translation of `λX. U X (V X)` with X fresh. Thus equality of the open normal forms in the table implies β-convertibility of the translated multiplication programs. This argument needs no η rule. Within a row the group identities have the same A/P label, so matching labels is a group isomorphism.

Under any fixed H, corresponding inputs and the two F programs therefore produce β-convertible translations. Joint closure gives a carrier element on each side. Their labels must agree because the two different λ normal forms for A and P cannot be β-convertible. This is where we use the [Church–Rosser theorem for β-reduction, cr.12](https://builds.openlogicproject.org/content/lambda-calculus/church-rosser/church-rosser.pdf#page=5). The translation supplies a necessary condition for a separation. The actual executions and all membership tests use literal SK terms.

### A single binary operation attains the bound

Ask these three questions of F. Each leaves exactly one of two fresh symbols a, b. Their concatenated answers are the codes in the table.

```text
Q₁ F a b = F K K K (R S) a b
Q₂ F a b = F (K (K S)) S K R K a b
Q₃ F a b = F S (S R) R R S K a b
```

The [search](multiplication_input.py) considered 395,918 ordered lists of one to six closed normal forms, each at most three leaves and together at most ten leaves. It stopped at the first non-selector on 383,413 lists and at a 128-step cutoff on 10,238. The other 2,267 lists gave selectors for all 14 programs. Excluding constant responses and identifying equal response vectors left 89 vectors. Of these, 36 triples separated all eight rows. The displayed triple costs 24 argument leaves, the best observed in this search. Cutoffs and the restricted grammar prevent a global size claim. At least three two-way answers are needed to label eight rows.

To turn the answers into one operation, compute `e = F x x` inside SK. This works in every group of order two. Write g for the only other element. Compare x and y to e using their A/P readings. The desired table is

| H F | e | g |
|---|---|---|
| e | e | `Q₁ F e g` |
| g | `Q₂ F e g` | `Q₃ F e g` |

On a nontrivial row one of x and y supplies g. In the code the equality test first reads x, then chooses the reading of e or its negation. All choices, including the call that obtains e, are compiled into one closed term of 390 S/K leaves. There is no host dispatch on the identity of F. Evaluating all four cells in each of the 62 implementations gives 248 runs of 175–292 contractions. A group isomorphism fixes the labels e and g, so a difference in any one of the three answers suffices to disprove isomorphism of the expanded structures. This proves the lower bound of eight.

```sh
python3 -B reviews/multiplication_input.py --discover
SK_ENGINE=python python3 -B reviews/multiplication_input.py
```

The search syntax, choice of observations, compilation and comparison of tables are supplied outside SK. The selector answers and the final group operations are produced by SK reduction. The two and eight bounds concern these implementations and these interfaces only.
