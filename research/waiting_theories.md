# Two small kinds of subalgebra decide every extra law of waiting application

[Example](../book/en/which-laws.md) · [中文示例](../book/zh/which-laws.md) · [Solver](waiting_theories.py) · [Independent table checks](check_waiting_theories.py)

Start with **any** nonempty set with one binary operation satisfying
the [two laws of waiting application](waiting_identities.md).

```text
I    x x          = x
H    (x y) (z t)  = z ((x z) (y t))
```

We can add any family of universally quantified equations built from
variables and application. What then follows? Here is an example.

* To impose associativity it suffices to require `x z = (x z) z`.
  Three applications instead of four. No additional equation of
  smaller cost will do.
* It suffices to look for two kinds of obstruction to a proposed
  conclusion. One is a finite list of consecutive waiting
  numbers. The other is the two-element join semilattice.
* At least one occurs **as a subset closed under the given operation**
  inside any countermodel, however large it is. This yields a complete
  classification of the equational subclasses and a smallest
  countermodel procedure.

The statements are relative to I and H. We consider laws required
for all inputs, one law at a time. A conditional equation whose
hypotheses hold only at the assignment in question would be a
different problem. There are no constants in the language. In
particular, the names 0 and ∞ below only describe elements of models.

## Two tests on an equation

Write Cₙ for the elements 0 through n with product
`i j = max(i−1,j)`. Write J for {0,∞} with product maximum. In
both cases juxtaposition is literal SK application read as a
[waiting number](waiting_numbers.md). For ∞ use the [self-returning
term P](waiting_infinity.md). It is also possible to use just the
multiplication tables.

For a variable a in a term T, let d(T,a) count the fewest left turns
to an occurrence of a, with d = ∞ for absence. For an equation T = U
record two facts.

* **Limit** d is the least of the *smaller* depths at letters where
  the two depths differ. Put d = ∞ if there is no difference.
* **Support** e is 1 if both sides use the same set of letters and
  0 otherwise.

Then Cₙ satisfies the equation exactly when n ≤ d. Indeed every term
evaluates to the maximum of the contributions of its letters, each
input reduced by its minimum number of left turns. At least its last
letter contributes a nonnegative value. When n ≤ d the contributions
that differ cannot be positive. When d < n put d+1 at one label
realizing the difference and 0 elsewhere. One side gives 1 and
the other 0. In J the result is ∞ exactly when some letter present
takes the value ∞, so J satisfies the equation exactly when e = 1.

For a family of extra equations take the minimum of their limits N
and the conjunction E of their support flags. The empty family gives
(∞,1).

**Decision rule.** A proposed consequence with pair (d,e) follows
if and only if

```text
N ≤ d      and      E ≤ e .
```

If E = 1 and e = 0 use J. Give a missing letter the value ∞ and
the rest 0. Otherwise, if N > d use C_(d+1) with the single positive
input just described. Both choices satisfy every premise. We prove
sufficiency and minimality next.

<a id="chains"></a>

## How to extract a chain from an arbitrary operation

Let A be any model of I and H. Take two of its elements x,z. Set

```text
u = z x,       q₀ = x,       qᵢ₊₁ = qᵢ z .
```

By the [completeness of the depth test](waiting_identities.md),
the following are identities in **every** such A. Check the two
depths on the two sides. In the first equation the depth of x
is min(i+1,j) and that of z is zero.

```text
qᵢ qⱼ = q_min(i+1,j)     for i,j ≥ 1
u qⱼ  = q₁              for j ≥ 1
qᵢ u  = u               for i ≥ 1
u z   = q₁
z qᵢ  = qᵢ              for i ≥ 1
```

If qᵢ = qⱼ for 1 ≤ i < j, then
`qᵢ = qᵢ qⱼ = qᵢ₊₁`. The orbit stays fixed from i on. If u equals
some qᵢ, application to z gives q₁ = qᵢ₊₁, hence q₁ = q₂.

Consequently, if qₙ differs from qₙ₊₁ for n ≥ 1, the following list
consists of distinct elements.

```text
qₙ₊₁, qₙ, …, q₁, u
```

Label the list in order starting at 0. The displayed multiplication
rules say that it is closed and its table is **exactly C_(n+1)**.
Conversely in C_(n+1) take x = n+1 and z = 0 to witness the difference.
For the first step, any noncommuting pair gives C₁ on q₁ and u.
Thus absence of C₁ means commutativity.

For associativity the [exchange and distribution rules](waiting_identities.md)
or just the depth test give

```text
(x y) z = y ((x z) z) = y q₂
x (y z) = y (x z)     = y q₁ .
```

If these results differ then q₂ and q₁ differ, so q₂, q₁, u
are the promised C₂, constructed from x and z alone. Conversely
setting y = z in associativity gives q₂ = q₁ by I. Thus forbidding
exactly this three-point obstruction is equivalent to associativity.

## Reading all the laws of a particular model

Let r be the largest index of a chain Cᵣ inside A, or ∞ if the
indices are unbounded. The index starts at zero since every singleton
is closed. For finite r let s = 1 if J occurs inside A and 0 otherwise.

If r is unbounded, every equation which fails on the finite waits
already fails inside A. The rest are consequences of I and H. This
does not require a copy of the entire infinite waiting algebra or
even a copy of J.

If r = 0, commutativity and exchange give associativity, hence a
semilattice. Any two different elements a,b have a product distinct
from at least one of them. Pairing that element with the product
gives J. Thus either A is a singleton or its equations are exactly
the equal-support equations.

Suppose 1 ≤ r < ∞. The chain construction forces qᵣ = qᵣ₊₁
for **every** x,z. If qᵣ differs from z then {z,qᵣ} is J since both
products give qᵣ. Hence without J we also have qᵣ = z.

Recall the [normal form](waiting_identities.md). The rightmost letter
z has depth 0. Each other letter x with depth i ≥ 1 gives a left
factor qᵢ₋₁ acting on a suffix ending in z. Exchange lets us move
that factor right until it acts on z itself, giving qᵢ. For i ≥ r
we may therefore do one of two things.

* With J, replace qᵢ by qᵣ. This retains the letter x at depth r.
* Without J, replace qᵢ by z. This removes that occurrence of x.

Reorder the remaining factors by exchange. Thus all terms with
matching depths below r, and matching supports when s = 1, become
equal in A. The converse is witnessed inside Cᵣ and J. Equivalently
**A satisfies (d,e) exactly when r ≤ d and s ≤ e**. In the
unbounded case use the convention (r,s) = (∞,1) for the equational
theory, irrespective of whether J actually occurs.

This proves the decision rule. If any countermodel exists, some
distinguishing C_(d+1) or J occurs inside it. A singleton cannot
refute any equation. Choosing J whenever possible, and otherwise
C_(d+1), therefore minimizes cardinality. The chosen countermodel
need not occur in *every* countermodel when both kinds could refute
the conclusion. Each countermodel contains at least one of the
permitted obstructions.

## All the equational subclasses, with shortest additional laws

In universal algebra, a subclass specified by extra equations is
called a subvariety. In this case there are exactly two for each
finite limit, with a common top. Inclusion increases to the right
and from the lower row to the upper one.

```text
(0,1) ─── (1,1) ─── (2,1) ─── (3,1) ─── …
  │         │         │         │                (∞,1)
(0,0) ─── (1,0) ─── (2,0) ─── (3,0) ─── …
```

The diagram describes classes of models. A smaller class satisfies
more laws. Intersecting classes takes the smaller of the two limits
and the conjunction of the two flags. For any finite limit n the
following table gives a defining extra law, the smallest possible
number of applications across *all extra laws*, and a smallest
single generating model. A generating model here means one having
exactly the common identities of the class.

| Pair | Extra law | Cost | Generator |
|---|---|---:|---|
| (0,0) | x = z | 0 | singleton |
| (0,1) | x z = z x | 2 | J |
| (n,0), n ≥ 1 | qₙ = z | n | Cₙ |
| (n,1), n ≥ 1 | qₙ = qₙ₊₁ | 2n+1 | Cₙ with ∞ adjoined |
| (∞,1) | none | 0 | all finite waits together |

Adding ∞ preserves the old products and absorbs either input.
Such an algebra contains Cₙ and J. It cannot contain a larger
waiting chain since any pair involving ∞ commutes, whereas two
distinct finite waits never commute. The chain construction
requires at least n+1 elements for the finite limit n, and one more
if the model must contain J. These examples achieve the bounds.
The full class needs unbounded chains. Distinct pairs have different
common identities since the depth and support conditions can be
tested by the displayed laws.

To see optimality, some law in a defining family for a finite limit
must attain this minimum depth. A variable at depth n needs at
least n applications on its side. If supports must agree then it
has to occur on the other side too, at depth at least n+1. For
the case (0,1), a one-application equation with matching supports
could only be idempotence up to renaming, which imposes nothing
new. For (0,0) distinct variables already suffice.

### How many shortest choices?

Count nonredundant single additional laws up to variable renaming
and reversal. At (n,0) the optimal one is unique. For n ≥ 1 a
variable at depth n uses the whole budget. The other side is the
single letter z. Every shallower position must also be z. At either
limit-zero pair the shortest nonredundant law is unique.

At (n,1) with n ≥ 1 both sides must be fully left-associated strings.
A path with n left turns in a tree with exactly n applications uses
all the internal nodes, leaving just one letter off each turn.
The first letter on both sides is the same variable x, which
cannot occur again. Starting from the right, compare positions
0 through n−1. At any one position, a new letter must be introduced
on both sides together, or else both letters must have appeared
earlier in this right-to-left scan. They are then freely and
independently chosen from the old letters.

Let a(j,k) count partial pairs after j positions with k other
letters introduced. Start with a(0,0) = 1 and zero elsewhere.
Use zero for out-of-range indices. The recurrence and total are

```text
a(j+1,k) = k² a(j,k) + a(j,k−1)
count(n) = sum over k of k a(n,k).
```

The last factor k chooses the extra letter in the longer string
at depth n. It must be old and cannot be x. The unequal lengths
already fix orientation. For n = 1 through 10 the counts are

```text
1, 3, 14, 89, 737, 7696, 98093, 1490687, 26542518, 545598045.
```

Thus a compact formula can replace a search over hundreds of
millions of optimal answers even at n = 10. All these presentations
define the same theory. The calculation counts binary applications in identities.
It does not minimize lengths of SK implementations.

## Term functions and the scope of the classification

For k ≥ 1 variables, exactly one last letter has depth 0 when
n ≥ 1. Each other letter can have depth 1 through n−1, or be
hidden at the limit. When E = 1 distinguish that last case from
absence. Every choice occurs by the normal form construction.
The number of k-ary term functions in a generating model is

```text
(n,E), n ≥ 1       k (n+E)^(k−1)
(0,1)              2^k − 1
(0,0)              1
```

A particular model with that theory has the same count. For example
(1,1) and (2,0) agree for every k on the **number** of operations
and still disagree on associativity. In particular (1,1) allows
∞ alongside 0 and 1, while (2,0) uses 0, 1 and 2. The classification
describes equations. Distinct isomorphism types may belong to the
same class. Adding other SK operations changes the question.

## Reproduction and separate checks

```python
from waiting_theories import classify, refute

x, y, z = "xyz"
assoc = (((x, y), z), (x, (y, z)))
short = ((x, z), ((x, z), z))
assert refute([assoc], short) is None
assert refute([short], assoc) is None
assert refute([], assoc).model.elements() == (0, 1, 2)
assert refute([assoc], ((x, z), z)).model.join
assert classify([assoc]).limit == 1
```

Run the Python example in `research/`. The solver uses the depth
and support tests proved above. No table search is needed to decide
an implication. For an independent test of the proof, enumerate
operation tables up to five elements.

* I fixes the diagonal. Contraction makes each row an idempotent
  map. Exchange makes any two rows commute under composition.
  Generate such rows, keep compatible lists and check H on all
  quadruples. Through size four also try **all** tables with the
  prescribed diagonal, including 16,777,216 at size four.
* Group by simultaneous permutations of inputs and outputs. On one
  table from each orbit try every possible embedding of each Cᵢ
  and J and compare with the orbit extraction procedure.
* Start with the three projections. Close under application both
  as vectors of outputs on **all** triples and as clipped depth
  profiles. Require a bijection in both directions throughout
  closure. This checks the whole three-variable term algebra for
  each table.

| Size | Labelled tables | Up to renaming | Ternary term functions summed over representatives |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 |
| 2 | 3 | 2 | 10 |
| 3 | 25 | 6 | 53 |
| 4 | 393 | 25 | 341 |
| 5 | 9,776 | 121 | 2,229 |

There are 10,198 tables and 155 representatives. The check of
shortest additional laws tries 253,799 pairs of bracketed words
over arbitrary variable partitions, with the shorter side first.
It covers all costs through five and equal supports at costs six
and seven. At the latter costs unequal supports were excluded
deliberately. It recovers the ten bounded optima in that range.
The specialized generator also checks all its solutions through
n = 6 for the equal-support case.

Finally, test the 26 proposed generators with n = 0 through 12.
Check 780 implications against tables and 1,833 products by actual
application of closed SK terms. The 1,638 finite answers require
the advertised pure action and no earlier exposure. For the 195
infinite cases we choose the specific term P. Supply enough letters
to expose the right input even if the left wait is 12, and require
the [proved self-returning normal form](waiting_infinity.md).
A fixed ten arguments would be insufficient here. These are finite
cross-checks of the construction. The general classification and
lower bounds are mathematical arguments.

```sh
python3 -B research/check_waiting_theories.py --all
SK_ENGINE=python python3 -B research/check_waiting_theories.py --all
```

The two runs switch reducers for the SK products. They share the
table enumeration, which is independent of the SK reducer.
