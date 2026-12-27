# Realizing a finite closure system with two SK presentations

[Worked examples](../book/en/generating-objects.md) · [中文教材](../book/zh/generating-objects.md) · [Construction and checks](closure_presentations.py) · [Preceding two-element calculation](group_capacity.md)

**Question.** Can we start with rules saying which objects can be made from which other objects, then choose SK expressions that enforce those rules? For a finite nonempty set of labels the answer is yes, provided we require one program to work on two presentations and take the output to be an exact normal form. No tag-inspection primitive, type system, new rewrite rule or term-size restriction is used.

Suppose the only nontrivial generating rule on three labels is that a and b together can supply c. Neither can supply c alone, and knowing c does not supply a or b. The construction below produces two SK representations of these three labels. Among the operations on them we recover a unique commutative associative product with exactly this closure. The general statement explains why examining a finite number of tables suffices, even though the space of SK programs is infinite.

## Statement

Let D be a finite nonempty label set and C a family of subsets containing D and closed under intersection. The closure of U is the intersection of the members of C containing U. This includes the empty input, whose closure need not be empty. Equivalently one may start with implications between finite sets and single labels and take all subsets satisfying them.

**Representation theorem.** We can effectively give each label d two closed SK normal forms $E_0(d),E_1(d)$, injective within each presentation, with the following properties.

1. A single reader selects the branch corresponding to d in either presentation.
2. For any finite list of input labels with set of distinct labels U, an output d can be obtained by one closed SK term in both presentations **if and only if** $d\in \operatorname{cl}(U)$. The program is given one presentation at a time, with no extra identifier.
3. A whole n-argument table is induced by one such term exactly when each row passes this test. The row choices are independent. The condition is also equivalent to preserving every member of C.
4. If both outputs are members of their respective carriers, their labels automatically agree. The program cannot use the choice of presentation as a hidden argument.

In item 2 we ask for a witness on the specified tuple. Item 3 asks for a term working on every tuple. In both cases the required path is

$$
H\ E_w(d_1)\cdots E_w(d_n) \longrightarrow^* E_w(d),\qquad w\in\{0,1\}.
$$

Only the ordinary rules `K x y → x` and `S x y z → x z (y z)` are allowed. All applications associate to the left. Empty input means a closed term reducing to the requested constant in both presentations. With one presentation any stored closed object can be returned as a constant. This explains why a second presentation is needed to realize a proper restriction on generation when constants are included.

## Why closure appears in the first place

For arbitrary fixed presentations, define the set generated from U by the labels that one program can return on the same ordered list of U in each presentation. This relation is extensive by projection, monotone by ignoring arguments, and idempotent by composing witnesses. Bracket abstraction supplies the closed terms for projection and composition. Permuting or repeating arguments does not change the set. Thus any such generation rule is a closure operator.

Whenever one reader can select by label in all presentations, we can combine a separate witness for each row into a single finite decision tree. An unselected branch need not terminate. The tree uses substitution into the open reduction of the selector to the chosen argument. Consequently the closure operator describes **all** common tables with corresponding outputs. This observation is independent of the construction below.

## Building the presentations

### Which information is needed?

Take the proper closed sets M that are maximal among closed sets avoiding at least one particular label. Number them $M_0,\ldots,M_{r-1}$. These are the meet-irreducible closed sets. For each label d define

$$J(d)=\{j:d\notin M_j\}.$$

The following criterion is elementary.

$$
d\in\operatorname{cl}(U)
\quad\Longleftrightarrow\quad
J(d)\subseteq\bigcup_{u\in U}J(u).
$$

A missing index j gives a closed set containing all the inputs but omitting d. In the other direction extend any closed set witnessing exclusion to a maximal one still avoiding d. Finiteness guarantees such an extension. No selected set can be discarded. If M is maximal avoiding d, every strictly larger closed set contains d, so intersecting larger sets cannot recover M. This minimality concerns the chosen method of using one independently supplied marker per intersection generator. It gives no lower bound on arbitrary SK description length.

### Ordinary SK terms for the markers

Write `I = S K K`, `R = S K`, and define

```text
b(j,0) = K applied as a unary constructor j+1 times to S
b(j,1) = K applied as a unary constructor j+1 times to K
T(j,w) = R b(j,w)
```

For example, `T(0,0) = S K (K S)` and `T(0,1) = S K (K K)`. Use right-nested unary constructors, so two copies mean `K (K S)` in the first presentation. All the markers are distinct normal forms. None contains another. With any argument every one acts as the identity.

```text
T(j,w) x → K x (b(j,w) x) → x
```

The choice of w changes the expression but leaves this action intact. A program can preserve the original expression by passing it on untouched.

### Pack an object and read it

Use the concrete pair normal form

```text
⟨p,q⟩ = S (S I (K p)) (K q)
⟨p,q⟩ h →* h p q
```

Let $L_d$ be the selector for position d from a list of $|D|$ arguments. For zero-based position i, first construct the selector for position zero from $|D|-i$ arguments, then surround it by i unary K constructors. The initial selectors for one and two arguments are I and K. For each additional argument replace the preceding selector v by `S (K K) v`. These are closed normal forms.

Pack the markers for $J(d)$ in increasing order using right-nested pairs, with a bare final field and K for the empty list. Set

$$E_w(d)=\langle L_d,\operatorname{pack}(T(j,w):j\in J(d))\rangle.$$

The term $E_w(d)\ K$ reduces to the selector. Applying the element to R exposes the fields. Successive uses of R and K extract the requested marker. The pair and selector skeletons contain no occurrence of `R (K t)`. All the subtrees of that shape in any encoding are exactly the specified markers. In particular an I occurring in the skeleton is `R K`, which is different.

To produce d from U, copy every needed marker from an input that has it. Place the extraction expressions into the fixed skeleton for d and abstract the input names. By the criterion above all the fields can be supplied. The same term yields the precise normal form in both presentations. This proves sufficiency, including the case with no markers.

## Why a missing marker cannot be made by computation

A program may mention every marker in its own source. The key point is where it can obtain a marker that **changes with the presentation**. The following argument tracks a successful path of arbitrary length. It is a generalization of the [two-element proof](../reviews/group-extensions.md).

In presentation 0 mark just the input occurrences of $T(j,0)$ as whole subtrees with their index j. Give the program's own occurrences no mark. At each stage consider a second tree obtained by replacing surviving marks by $T(j,1)$. We will sometimes also flag a saturated subtree `K x v` and interpret it in the second tree by the interpretation of x alone.

* An ordinary step treating the marks and flags as subtrees is mirrored directly, including any copying and erasing.
* No step can occur inside an intact mark. The only contraction using part of it in the fixed head of a rule is `T(j,0) x → K x (b(j,0) x)`. Flag the entire result. The other tree performs the two steps `T(j,1) x′ →* x′` with the interpreted x.
* Under a flag, mirror steps in the retained argument, ignore steps in the discarded argument, and take zero steps when contracting the flag itself. A saturated K redex cannot be a proper part of the fixed head pattern of a larger rule instance. Thus these cases also handle nested flags, including steps below a discarded argument.

This is an induction on the given finite path. Every step is simulated by zero or more ordinary steps. The flags and marks are proof annotations only. At a normal endpoint all flags are gone. Replacing surviving whole markers preserves normality because each has the same partially applied S head and a normal interior.

If the endpoint in presentation 0 is $E_0(d)$, its surviving marks can occur only in the designated fields. The selector is unchanged in the second tree. By [uniqueness of SK normal forms](step_intervals.md), if the required output in presentation 1 exists, it has the same label d. Every slot of $E_0(d)$ must have changed from $T(j,0)$ to $T(j,1)$, so each must have carried a surviving mark. No index could have appeared unless some input supplied it. This proves necessity and agreement of labels without any fixed reduction strategy.

In particular, a program cannot solve the problem by storing the two output terms as constants and then deciding which presentation it is seeing. This proof uses exact normal forms. If the result is compared only after applying a marker to one argument, both markers act alike and the obstruction can disappear.

## Counting and solving a system of laws

For a fixed set U of k input labels, the number of length-n rows using exactly those labels is the number of surjections

$$
s(n,k)=\sum_{j=0}^k (-1)^{k-j}{k\choose j}j^n .
$$

By independent choice, the total number of common tables is

$$
N_n=\prod_{U\subseteq D} |\operatorname{cl}(U)|^{s(n,|U|)}.
$$

Take $0^0=1$ also in the inclusion-exclusion sum. In particular $N_0=|\operatorname{cl}(\varnothing)|$. This counts functions on labels, which can each have many SK implementations. An admissible table preserves every closed set because the inputs generate a subset of each closed set that contains them. Conversely apply preservation to the closure of each input row to get the criterion. For a nullary operation preservation means belonging to each closed set.

For D = {a,b,c} take every subset except {a,b} to be closed. The four sets M in order are {a}, {b}, {a,c}, {b,c}. Then

| Label | Required indices |
|---|---|
| a | 1, 3 |
| b | 0, 2 |
| c | 0, 1 |

There is no common constant. The only unary table is the identity. For binary inputs the three diagonal rows are forced. The two orders of a,b each allow three answers, the two orders of a,c and of b,c each allow two. The result is $3^2\cdot2^4=144$. Even before solving any further laws, this leaves just 144 of the $3^9=19{,}683$ tables one could implement on a single presentation.

The program constructs and replays every one of the 144 on both presentations (2,592 applications), then filters them. Commutativity leaves 12. Adding associativity leaves 7. Requiring the closed subsets under the resulting product to be exactly the original family leaves one. This last condition forces $a\star b=c$. Otherwise {a,b} would be closed. Now the diagonal and associativity give

$$
a\star c = a\star(a\star b) = (a\star a)\star b = c.
$$

The same holds for b. This determines the entire operation, the join with a and b below c. The example was chosen by hand. The table is derived from the restrictions. Its expected value is used in a regression assertion only after the search.

The generic compilation of that table takes 597 S/K leaves and 105–115 contractions per application. Reusing a two-input builder and returning inputs directly where possible gives the [textbook implementation](../book/en/generating-objects.md), with 170 leaves and 43–146 contractions. Shortening the description does not guarantee a smaller worst-case cost. The latter implementation is hand-written. The test reads both editions, expands the symbols, and checks all 18 evaluations against the searched table.

## Checks and limits

```sh
python3 -B research/closure_presentations.py
python3 -B research/closure_presentations.py --all
SK_ENGINE=python python3 -B research/closure_presentations.py --all
```

The default checks every intersection-closed family on one to four labeled objects, requiring the whole set and allowing the empty set either to occur or to be absent. It compares direct intersections with marker accounting, checks the irredundancy of the selected sets, and compares the formula for arities 0–2 with multiplication over individual rows. It also replays every positive support/label pair up to size three in both presentations. The option `--all` includes size four in this last step.

| Labels | Systems | Reachable pairs | Excluded pairs | SK applications with full replay |
|---:|---:|---:|---:|---:|
| 1 | 2 | 3 | 1 | 6 |
| 2 | 7 | 40 | 16 | 80 |
| 3 | 61 | 1,008 | 456 | 2,016 |
| 4 | 2,480 | 106,212 | 52,508 | 212,424 |

On four labels, the counts by number of markers from zero to seven are 1, 15, 105, 400, 803, 782, 340, 34. The four-label witness applications alone use 14,880,560 individual S/K contractions in total and at most 287 per application under leftmost outermost reduction. The limit was 10,000 per witness. The two execution backends agree. Exclusions use a closed set containing the support but missing the target, together with the necessity proof. No timeout is used as a certificate.

**What was supplied?** The initial generation rules, label selectors and SK representation scheme. We deliberately enforce a restriction by requiring transfer between two presentations. This is a construction for finite sets. It does not say that arbitrary fixed SK encodings already carry a uniform reader, that every mathematical operation should preserve just these sets, or that compile time is small. The explicit decision tree can have exponentially many leaves in the arity.

**Relation to existing mathematics.** The use of meet-irreducible closed sets to present finite closure systems is standard. See [Computing the D-base and D-relation of finite closure systems](https://isaim2024.cs.ou.edu/papers/ISAIM2024_Vilmin_etal.pdf). The positive-arity table property, taking the common operations as basic operations, is related to the definition of a semi-primal finite algebra in [Kurz, Poiger and Teheux, Definition 2.1](https://orbilu.uni.lu/bitstream/10993/57052/1/KPT_SemiPrimalPaper.pdf#page=3). Indeed the nonempty subalgebras are the nonempty closed sets. If U is nonempty and fails to be closed, apply the table criterion to a listing of U and return a missing label on that row, using a projection elsewhere. Our question is how to enforce the restrictions with ordinary SK reductions on two concrete presentations. We make no claim of historical priority.

**Next question.** Suppose the generating rules themselves came from a known operation. Can the original operation be recovered? In general the answer requires more information. The three-point search above uses commutativity and associativity. For other examples, one can ask that an operation commute with maps between structures, then measure how many tables remain.
