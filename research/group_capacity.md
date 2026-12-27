# How many operations can one program supply across a collection of groups?

[Worked lesson](../book/en/group-operations.md) · [中文教材](../book/zh/group-operations.md) · [Code](group_capacity.py) · [Original group search](joint_groups.py) · [Two and eight distinguishable classes](../reviews/group-extensions.md)

Give the same closed SK term one input element and require one output element. It might return its argument or apply the argument to itself. If it can also take the multiplication program as an argument, the choices depend on whether replacing that program by a different implementation of the same table may change the answer.

We count **families of operation tables**. A family assigns one table to each concrete implementation. It counts once even if many closed terms realize it. Two terms count differently if there is at least one implementation and input tuple on which the returned normal forms differ. All outputs must be members of their original carriers by literal SK reduction. We count neither program strings nor isomorphism classes.

For the 62 implementations from the original search, the exact answers are

| Information and requirement | One element | Two elements | n elements, n positive |
|---|---:|---:|---:|
| H receives only elements | 2 | 8 | $2^{2^n-1}$ |
| H also receives f, with the same answer required for the same table on the same carrier | 8 | 128 | $2^{2\cdot 2^n-1}$ |
| H also receives f, with no replacement requirement | 8,192 | 536,870,912 | $2^{8\cdot 2^n-3}$ |

The middle count even holds if each example's multiplication may be replaced by **any** closed SK term reducing to that table. For the last count we keep the actual 62 implementations. Enlarging that collection would change the question. No type inspection, program index, inverse program or external equality test is passed to H.

## What is fixed

Write `I = S K K` and `R = S K`. The three carriers have the following local names for their two elements. We retain the exact normal forms.

| Carrier | A | P | Permitted identities in the collection |
|---|---|---|---|
| C | `R R` | `R` | A |
| B(K) | `R K` | `K (R K)` | A, P |
| B(S) | `R S` | `K (R S)` | A, P |

A selects its argument, and P selects the second of two arguments. In each row define

```text
Read x = x K K I                 Read A →* K     Read P →* K I
Self x = x x                     Self A →* A     Self P →* A
E f x  = f x x                   E f x →* e
```

The last line uses the ordinary group of order two, with identity e. The first two lines use the actual SK representations. There is a second way to make P on either B carrier, namely `K (x x)`. On C this returns a normal form outside the carrier.

We use three previously established facts. The first two are about finite searches and their witnesses. The third includes a general restriction on arbitrary SK terms.

1. The 62 answers give 31 different pairs of carrier and multiplication program. Each pair has both identity programs `S K K` and `S K S` as its inverse. Each of 14 distinct multiplication terms works on both B carriers. Three also work on C with e = A. The [replay](group_capacity.py) regenerates the groups, rechecks every product and checks these incidences.
2. Three [common tests](../reviews/group-extensions.md#multiplication-input) of f leave a or b on two fresh symbols a and b. Their eight response codes identify eight different open normal forms of `f X`. Each code has a single A/P role for e. The three codes that occur on C are `aba`, `abb` and `bba`. The remaining five occur on the two B carriers only.
3. On the three carriers, a fixed SK operation taking only elements must give the same A/P table everywhere and preserve the all-A tuple. The [marked-reduction proof](../reviews/group-extensions.md) follows the copies of its inputs. For an operation also taking f, there is still agreement by A/P label **within each code**. The latter follows by translating S and K into λ-terms. Every f here has the shape `S U V`, so it has a translation β-convertible to that of `λX. f X`. Equal open normal forms therefore give β-convertible translations of f. The labels A and P have distinct λ normal forms in all three carriers. A fixed program preserves β-convertibility, which rules out opposite labels on corresponding inputs. This uses [confluence of β-reduction](https://builds.openlogicproject.org/content/lambda-calculus/church-rosser/church-rosser.pdf#page=5). We only use the translation for this upper bound.

The earlier proof about A and P is essential. The fact that two results have the same λ reading alone would not guarantee that either one is a member of a particular carrier.

## Why the counts are exact

Let $m=2^n$ be the number of rows in an n-argument table. One table can be built from the following elementary decisions. Branch on `Read` of each argument. To return A use `Self` of the first argument. To return P, choose an input that read P. If there is no such input, the row is all A. On the two B carriers one can then use `K` applied to the first input. With C present this last step is unavailable, and the marked-reduction proof rules out every alternative on that row. Bracket abstraction turns this recipe into a finite closed term.

### Elements alone

The one common table must return A on the all-A row. The other $m-1$ choices are independent by the construction above. This gives $2^{m-1}$ families.

### Invariance under replacing f by an implementation of the same table

Fix e = A. There exists a **single** multiplication program realizing this table on all three carriers. Substituting it into H turns H into a fixed element-only program. Thus every realization asking for the same A-identity table must agree, with one forced row as above.

Fix e = P. Only the two B carriers have this case. They share a concrete multiplication program. Agreement by label follows from the third fact above, and all m output labels can be assigned freely. Requiring invariance across different programs on the same carrier extends both conclusions to every f in its table class.

Conversely choose two operations U and V from those two collections. Select them using

```text
H f x₁ … xₙ = Read (f x₁ x₁) (U x₁ … xₙ) (V x₁ … xₙ)
```

The only call to f has valid element arguments. It gives e under **every** correct implementation of that table. Hence $2^{m-1}\cdot 2^m=2^{2m-1}$ families, even under arbitrary replacement. Receiving e instead of f gives exactly the same possibilities. This is stronger than merely exhibiting eight unary witnesses.

### Access to the actual multiplication program

Each of the eight response codes admits one A/P table. For the three codes containing C, fix a single concrete f that works on all three carriers. Its all-A row must return A. The other five codes are supported only on B carriers and have no forced row. This gives at most $2^{3(m-1)+5m}$ families.

For the converse, build one operation per code and route f through the three questions. At a leaf store `K U` for the chosen operation U. At a branch with test Q and continuations L and V, use

```text
Branch = S (S Q L) V
Branch f →* Q f (L f) (V f)
```

The same f is passed into the selected continuation. Since each test has an open reduction to one of its two arguments, substitution gives the required path without evaluating the other branch. The construction realizes every assignment. This proves $2^{8m-3}$ for all positive n. A common constant with no element input is impossible here since two disjoint carriers share f.

## A reusable counting argument

Here is the part that does not depend on these particular multiplication programs. Consider any collection of two-element carriers with local labels A and P, a uniform two-way reader, and a uniform element-only program that returns A. Permit an extra program input. Suppose that

* the implementations fall into k nonempty classes that a finite SK decision tree can distinguish from that input, and
* every admissible operation has the same A/P table throughout each class.

Call a class restricted when no program working throughout that class can return P from its program input and one A. In this test require the result only for that all-A input. Write r for the number of restricted classes. For every positive n the exact number of families is

$$2^{k 2^n-r}.$$

Indeed, any operation returning P on an all-A tuple would give a unary witness by repeating its input. Conversely the only row where a requested P cannot come from an existing argument is the all-A row. On unrestricted classes use the unary witness on that row only. On all other rows, returning A or choosing an existing P suffices. The supplied reader and decision tree combine the independent choices. Unused branches need not terminate. This proof uses actual finite SK reduction paths and does not provide a general decision procedure for finding the classes or resolving nonexistence.

The three interfaces here have $(k,r)=(1,1),(2,1),(8,3)$. The witnesses and upper bounds establish the hypotheses in each case. In the middle case the two-way test reads the identity obtained from a valid element x. Equivalently, e itself can serve as the extra program input. The result is a statement about these interfaces. Changing the carriers, admissible observations or equality relation requires checking the hypotheses again.

## What ran

The definitions in the first text block of both [Chinese](../book/zh/group-operations.md) and [English](../book/en/group-operations.md) lessons are read directly. The checker compares all text blocks across languages, tests the opening terms and replays the example where the multiplication programs disagree. The group search and the three questions determine which carriers occur in each class. The compiler receives the chosen tables as data at construction time. At evaluation time H receives just the promised SK arguments.

```sh
python3 -B research/group_capacity.py
SK_ENGINE=native python3 -B research/group_capacity.py --all -j 4
SK_ENGINE=python python3 -B research/group_capacity.py --all -j 3
```

The native command requires the [optional C extension](../native/README.md). The default run checks all eight invariant unary families on 496 applications and a sample of 20 program-dependent unary families. Both modes also check all 128 invariant binary families on 15,872 applications and test each of the 29 freely adjustable binary outputs in isolation on another 3,596 applications. The $2^{29}$ binary families were not enumerated.

The full runs built all 8,192 unary families. Each program was tested on both inputs of all 31 distinct carrier and multiplication pairs. Both backends checked 507,904 applications and counted 44,511,232 S/K contractions, with 64–118 per call and a budget of 5,000. The generated programs had 205–244 S/K leaves before receiving f and x. These measurements cover that compiler and leftmost outermost tree reduction. They exclude search, compilation, repeated checking and any cost for names. They make no minimality claim.

One question remains. Requiring the same answer when f is replaced by an implementation of the same table still allows the choice of a particular concrete label A. What happens if an operation also has to respect **maps between mathematical structures**?
