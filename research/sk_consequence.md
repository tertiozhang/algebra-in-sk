# An SK solver that returns executable counterexamples

[中文例题](../book/zh/which-laws.md#let-sk-decide) · [English example](../book/en/which-laws.md#let-sk-decide) · [Program](sk_consequence.py) · [Tests](check_sk_consequence.py) · [Classification proof](waiting_theories.md)

A closed program **SOLVE** takes a finite list of universally
quantified equations and two syntax trees for a goal. Its background
assumptions are the [two laws of waiting application](waiting_identities.md).
All other equations have only variables and application. It decides
whether the goal follows and, if it does not, returns a concrete
counterexample of minimum cardinality.

The output can be fed to a second SK program **READ**. The number
in the counterexample is **itself the term used to evaluate both
sides**. There is no decoding to a host integer between the two
programs. On positive cases the solver returns a decision. It has
not produced a chain of equational moves. The [proof checker](sk_equations.md)
accepts or rejects such chains separately.

## Example

```text
A     (x y) z      = x (y z)
B     ((x z) z) z  = z
Goal  x z          = z
```

| Premises | SOLVE | Model and input if needed | Two readings | Decision steps | With READ |
|---|---|---|---|---:|---:|
| A | No | J, x = ∞ and z = 0 | ∞, 0 | 4,474 | 4,790 |
| B | No | C₂, x = 2 and z = 0 | 1, 0 | 4,564 | 5,003 |
| A, B | Yes | | | 12,260 | 12,260 |
| B, A | Yes | | | 8,427 | 8,427 |

Each row starts over. The two step columns are independent runs,
both including the solver. On a negative response the first
observation forces the variable label and waiting term. The second
applies the two fields immediately to READ for both syntax trees.
Neither count includes decoding the resulting two normal forms
by the external waiting-number test. The final two rows show that
order can matter even for the same proof obligation. In the first
pass, finding B immediately rules out J. In the finite pass both
premises still contribute to a minimum.

## What the inputs contain

Use the [syntax encoding](sk_equations.md) of the proof checker.
Church numerals are names of variables inside the data, never the
waiting values of those variables. Each premise is a separate
universal law, so names need only be consistent within its own two
sides. Premises form a Church list of pairs.

```text
Var i       a b →* a i
Node l r    a b →* b l r
End         p q →* q
Add u v xs  p q →* p u v (xs p q)
```

The host does no semantic work in preparing such a query. In
particular the payload contains no variable count, depth profile,
search bound, assignment, conjectured model or proof.

## One search in two modes

Compute the limit and support conditions from the
[small model theorem](waiting_theories.md). We need the least depth
where one expression has an occurrence of a letter and the other
does not yet have one. We also need to tell whether either side
misses some letter entirely. We can ask both questions by changing
arguments to the very same SK term.

A path budget is a Scott number.

```text
Zero       a b →* a
Succ d     a b →* b d
Forever    a b →* b Forever
```

Here `Forever = g g` with `g = [h] Succ (h h)`. It can supply another
predecessor every time one is requested. This is an infinite budget
*inside a finite calculation*. No truncation is chosen in advance.
This term plays a different role from [P](waiting_infinity.md), which
represents the infinitely waiting *value* in a counterexample.

REACH asks if label i occurs within d more left turns. It compares
a variable label using the [Church comparison](number_choice.py).
At a node it visits the right child with the same budget. If that
fails it can visit the left child only with a predecessor budget.

```text
Reach i d (Var j)    = Equal i j
Reach i d (Node l r) = Or (Reach i d r)
                         (d False ([e] Reach i e l))
```

SCAN visits a source tree. At each occurrence of i it asks REACH
about the *other* tree with the budget carried to that occurrence.
A failure yields the budget and the variable. A success yields no
hit. On descending left SCAN adds one to the budget. On descending
right it keeps the same budget. DIFF combines the hits from both
orientations of this test.

| Initial budget | How to combine hits | What one hit tells us |
|---|---|---|
| Zero | Take a hit of least depth, first on ties | A finite distinguishing input |
| Forever | Keep the first hit | A variable absent on the other side |

In the first row a variable with different minimum depths is
reported on its shallower side at least once, at its minimum
depth. A later occurrence cannot improve this minimum. In the
second row all left paths remain available. The combiner in that
row never compares two infinite budgets. The program never needs
a normal form for Forever. All recursive calls in both tree walks
descend a finite tree, and the numerical comparisons needed elsewhere
are on finite inputs. Hence these calls finish on the stated data.

## The final choice

First test the goal for a missing variable. If one exists, try
the two-point join J. Fold the same missing-variable search over
the premises, stopping after any hit. If none occurs, return this
variable and P. This two-point countermodel is smallest possible.

Otherwise find the goal's least finite discrepancy (d,i). With
no such discrepancy, the goal already holds on all finite waits.
With a discrepancy, fold the finite search over the list of
premises. If any premise has a discrepancy of depth ≤ d, the
chain C_(d+1) is forbidden. So are all larger chains. The goal
follows. In every other case return i and the closed waiting term
W_(d+1) computed by iteration of the [successor B](waiting_numbers.md)
starting from I. The classification proves both completeness and
minimality, independently of how ties between variables are broken.

The final encoding and the evaluator satisfy

```text
Follows       a b →* a
Counter i w   a b →* b i w
Read i w (Var j)    →* Equal i j w I
Read i w (Node l r) →* (Read i w l) (Read i w r)
```

Each unselected variable gets the zero wait I. For a finite
counterexample the two readings are 0 and 1 in some order.
For a join counterexample they are 0 and ∞. To establish that
all the premises hold throughout the model, it would be inadequate
to inspect a single assignment. That step uses the bound and
support tests. The small-instance checks below also evaluate each
premise on every input of the returned model.

## Testing the actual terms

SOLVE contains 2,700 occurrences of S and K. READ has 372. Binding
DIFF once saves 1,431 occurrences in SOLVE compared with inlining
its two uses. Bracket abstraction is done by the host once. The
queries, list folds and production of the answer execute by S and
K reduction. These claims assume well-formed data built by the
constructors above. An arbitrary untyped term can behave differently
when handed the same handlers.

Take every application tree with up to three leaves from x,y,z.
There are 66, giving 4,356 ordered pairs including equal syntax.
For each pair use seven lists of premises. Let q₀ = x and qᵢ₊₁ = qᵢ z.
Let D mean commutativity. A is associativity and B is the third-step
erasure from the opening example. R is right projection, T is
q₂ = q₃.

| Assumptions | Follows | Join witness | Chain witness |
|---|---:|---:|---:|
| None | 288 | 3,576 | 492 |
| A | 390 | 3,576 | 390 |
| D | 780 | 3,576 | 0 |
| R | 1,452 | 0 | 2,904 |
| D, R | 4,356 | 0 | 0 |
| T | 288 | 3,576 | 492 |
| T, B | 414 | 0 | 3,942 |
| **Total** | **7,968** | **14,304** | **8,220** |

The 30,492 decision observations take 222,282,531 leftmost
outermost contractions with shortcuts disabled. Run each again
with the interpreter wired to the result. The two sides disagree
in all 22,524 negative cases. Compare with the separate
[Python classification](waiting_theories.py), check model sizes
and inspect actual tables on the returned cases. Additional tests
exercise 1,056 individual reachability questions, indices to 32
for selected laws, names including `s`, `K` and `resume`, and
budgets exactly on or one contraction below an answer. A short
budget means **unknown**.

```python
from sk_consequence import call, evaluate, observe
from sk_engine import reduce_both

x, y, z = "xyz"
a = (((x, y), z), (x, (y, z)))
b = ((((x, z), z), z), z)
goal = ((x, z), z)
assert reduce_both(observe(call([a, b], goal))) == ("follows", 12260)
assert reduce_both(observe(call([b, a], goal))) == ("follows", 8427)
two_results, steps = reduce_both(evaluate([b], goal))
assert steps == 5003
```

Use the snippet in `research/`. From the repository root run

```sh
python3 -B research/check_sk_consequence.py --all
SK_ENGINE=python python3 -B research/check_sk_consequence.py --all
```

The second command is much slower. The default suite uses a smaller
grid. No priority or general result about implication for arbitrary
axiom systems is claimed.
