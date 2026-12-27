# Two laws for every identity of application on waiting numbers

[中文入门](../book/zh/two-laws.md) · [Lesson](../book/en/two-laws.md) · [Evaluation](waiting_identities.py) · [Basis search](waiting_basis.py) · [Proof search and checker](waiting_proofs.py) · [Tests](check_waiting_identities.py)

Take [waiting numbers](waiting_numbers.md). Use a single binary
operation, juxtaposition of their SK representatives. Compare the
numerical readings of the outcomes. Allow variables, repetition and
arbitrary parentheses. There are no constants or other operation
symbols in the equations below.

**Result.** Every true identity in this language follows from

```text
I     x x          = x
H     (x y) (z t)  = z ((x z) (y t))
```

by substitution, rewriting in a context and reversal. These are
equalities of readings. For example two different SK normal forms
can give the same reading. The label I here names idempotence.
Counting the occurrences of the one binary operation on both sides
of all axioms, the cost is 1 + 7 = **8**. Nothing cheaper suffices.
Up to variable renaming, ordering the axioms and reversing equalities,
there are **exactly four** bases of that cost. The minimum number
of axioms is two.

These results hold both on finite waits and on the carrier enlarged
by [infinite waiting](waiting_extensions.md). They concern universal
equations. They do not assert that every structure satisfying I and
H is isomorphic to a set of waits. For example the two-element join
semilattice satisfies both. Distinct finite waits never commute.

## A decision test and a smallest distinguishing input

For numerical values the operation reads as

```text
m n = max(m−1, n).
```

For ∞ put ∞−1 = ∞. In a binary tree T, let d(x) be the least number
of left turns on any path to x. Leave a missing variable at infinite
depth and omit its contribution. Exactly one variable has depth
zero, the last letter. By induction the result is

```text
max { value(x) − d(x) | x occurs in T }.
```

At an application all contributions on the left lose one, and the
rightmost letter already contributes a nonnegative value. The formula
proves I and H. For H, the losses in order x,y,z,t on **both** sides
are 2,1,1,0.

Two expressions define the same operation exactly when these depth
maps agree. If some variable has depths d < e, set its value to d+1
and all other inputs to zero. The readings are 1 and 0. Take the
least such d in either direction. No assignment with a smaller maximum
input distinguishes the expressions, since all differing contributions
would then be nonpositive. Thus finite inputs suffice even when ∞
is allowed. For example 2,0,0 distinguishes `(x y) z` from `x (y z)`.

## A hand derivation of three useful rules

Write the following as C, E and D.

```text
C     x (x y)      = x y
E     x (y z)      = y (x z)
D     (x y) z      = (x z) (y z)
```

Putting z = x and t = y in H gives C using I. Putting z = x alone
in H now gives left distributivity `(x y) (x t) = x (y t)`. Putting
y = x in H and using left distributivity gives

```text
x (z t) = z (x (z t)).
```

In particular z fixes any result of the form `x (z t)`. Write
A = (x y) (z t) and B = (x z) (y t). Applying H in the two orders
gives A = z B and B = y A. Thus
`A = z (y (z B)) = y (z B) = B` by the preceding fixed point rule.
This is the medial law. Taking t = z in it gives D.

Finally let w = y (x t). It is fixed on the left by y using C and by
x using the fixed point rule. Therefore
`(x y) w = (x w) (y w) = w w = w` by D and I. Also `y (x y) = x y`.
Apply H with equal first two inputs and use left distributivity.

```text
x (y t) = y ((x y) (x t))
        = (y (x y)) (y (x t))
        = (x y) w
        = y (x t).
```

This proves E. The program also found proofs of C, E and D without
these waypoints.

In standard terminology a single idempotent medial operation gives
a binary *mode*. For the terminology and the role of a semilattice
term, see [Kearnes, *Semilattice Modes I*, introduction](https://math.colorado.edu/~kearnes/Papers/semiI.pdf).
Here there is **no** commutative binary term in application alone,
since just one of its variables has depth zero. Maximum becomes
available when the additional SK term B is allowed. The proofs here
use the displayed laws directly. No historical priority claim is
intended.

## Why no further axioms are needed

Fix the last variable z. Put R(u) = u z. Write a term as the list
of left factors along its right edge, ending in z. For example
`a (b (c z))` has factors a,b,c. E swaps adjacent factors.

Consider one factor u v followed by a suffix W ending in z.
Exchange it past the factors of W until it faces z. By D it splits
into u z and v acting in order on z. Exchange both back to get

```text
(u v) W = (u z) (v W).
```

D also says R preserves products. Thus a factor R^k(u v) splits
into R^(k+1)(u) and R^k(v). Recursing on the two proper subtrees
leaves one factor R^(d−1)(x) per nonfinal occurrence of x at left
depth d. Powers of z collapse by I, and factors z can move to
the end and disappear there.

Repeated equal factors merge by C. To remove a higher power of the
same variable, first observe

```text
u ((u z) z) = (u z) (u z) = u z.
```

Exchange and I prove this rule, called *drop*. It removes a power
one above another. For a larger gap k, start with u and R^k(u)
at the end of the list. Exchange them, insert R(u) next to u by
reversing drop and exchange to obtain the three factors u, R(u),
R^k(u). The last two now have a smaller gap. Remove the highest
power by induction and then drop R(u).

Sort the surviving factors by variable name. The result is determined
by the least depths and the final variable, so the depth test and
derivability coincide. This proof is constructive. The program produces
the two paths to the common spelling and reverses the second.
A canonical spelling need not be short.

## Why eight applications are necessary

Each side of a valid identity uses exactly the same set of variables,
by the decision test. A constant binary operation on two points
satisfies every identity with composite expressions on both sides.
It need not be idempotent. Hence a basis must include a variable
on one side of a nontrivial law. This is necessarily a one-variable
law and costs at least one application. Every idempotent operation
satisfies all such laws. We also need at least one multivariable
law, so the number of axioms cannot drop below two.

The following three tables give independent obstacles. A row lists
the results on the columns 0,1,… in that order. The carrier labels
in a table are simply names.

| Table | Rows in order | A law it fails | Assignment in variable order |
|---|---|---|---|
| Parity | 012 / 012 / 102 | C | 2,0 |
| Order | 0113 / 0123 / 0123 / 0223 | E | 0,3,1 |
| Depth | 002 / 012 / 012 | D | 0,2,1 |

All are idempotent. No basis can allow any of them. Consider a term
as a list of left factors ending in one letter. Exactly the final
letters of those factors are at left depth one. By the decision
test, the set of variables other than the terminal variable occurring
at depth one agrees on both sides.

* In Parity, the value 2 at the terminal letter stays 2. Otherwise
  the result flips between 0 and 1 each time a factor ends in a
  letter assigned 2. A factor itself evaluates to 2 precisely when
  its last letter is 2. To fail here, one side must **repeat** some
  nonterminal variable at depth one.
* In Order, a terminal 0 or 3 stays fixed. Starting at 1 or 2,
  the first factor from the left whose last letter is 0 or 3 forces
  the answer to 1 or 2 respectively. All other factors leave the
  two middle values alone. This follows because 0 and 3 can only
  occur as outputs from the same terminal value. Failure requires
  **two distinct nonterminal variables** at depth one on each side.
* In Depth, a terminal 0 or 2 stays fixed. Suppose all variables
  have least depth at most one. At terminal value 1, any assigned
  zero appears at the end of a factor, which then returns zero and
  forces the whole result to zero. Without any zero the result stays
  1. Therefore failure requires a variable of **least depth at least
  two** on both sides.

One law excluding all three needs a terminal letter, two different
depth-one variables and a deeper variable on each side, plus a
repetition on one side. This is at least nine leaves in all, or
seven applications. If different laws exclude the tables, the one
excluding Depth needs at least three leaves on each side. Equality
in that bound would force exactly the same `(a b) c` on both sides,
since the deepest variable is distinct from b and c and the other
positions are determined by their least depths. Hence that law costs
at least five applications. Any further nontrivial multivariable
law costs at least three, since two applications in total would
allow only the identical two-leaf expressions. In either case adding
the necessary one-variable law gives a total of at least eight.

## All four optimal bases

At equality there is just I and one multivariable law with four
leaves on one side and five on the other. In the shorter list of
factors name the two depth-one letters x and z, in order, and the
last letter t. The depth-two variable y must be attached to one of
these factors, replacing v by y v. In the longer list the depth-one
letters must occur in the order zzx, zxz or zxx. An initial x there
would make Order unable to distinguish the two sides, since the
first appearances of x and z would still come in the same order.
Attach y to one of the three positions. This leaves **2 × 3 × 3 =
18** possibilities. The program renames the variables by the first
appearance on the shorter side.

The three tables above and left projection `00 / 11` leave six
possibilities. The table `01134 / 01234 / 01234 / 01234 / 01334`
satisfies two of these while failing E at 0,4,2. This rules out
those two. The four remaining equations all succeed together with I.
The following proof lengths count individual replacements after
inlining the other lemmas. No shortest-proof claim is involved.

| Second law, paired with I | C | E | D |
|---|---:|---:|---:|
| `(x y) (z t) = z ((x z) (y t))` | 4 | 24 | 30 |
| `x ((y z) t) = z ((y x) (x t))` | 29 | 124 | 251 |
| `x ((y z) t) = z (x ((y x) t))` | 21 | 80 | 243 |
| `x ((y z) t) = z (z ((y x) t))` | 9 | 64 | 139 |

The [independent enumeration by size](waiting_basis.py) uses the
known depth test. Generate equal-support identities up to renaming
and side reversal, giving each pair of binary trees the same cost
as in the lower bound. At costs 3 through 7 the counts of valid,
nontrivial multivariable identities are 5, 38, 337, 2,808 and 25,420.
Applying the table tests yields the same four finalists. A valid
law can be too weak to be an axiom for everything. A table satisfying
that law and violating a target is a proof of this weakness. Passing
the table filters alone would establish no completeness result.

## What the program searched and what was supplied

The reading convention, the depth criterion, the target rules
C, E, D, the proof of their sufficiency and the lower bound are
mathematical input. Counterexamples from exploring small tables
were retained as fixed filters. The code enumerates candidate laws
and automatically searches for equational derivations from each
surviving basis. It starts at both ends, reduces duplicates by I and
permits a duplicated node to be matched implicitly. Every such match
is then expanded into ordinary steps of I. Search tries reduced trees
with four through seven leaves as successive limits and stops growing
a search after a frontier reaches the node budget. Failure to meet
would be inconclusive.

A proof step contains the name of an earlier law, a path of left
and right edges and the direction of replacement. The local checker
matches the pattern, enforces repeated arguments and substitutes the
same expressions on the other side. It uses neither numerical depths
nor sample assignments. Every lemma can be expanded into a sequence
using just the chosen two axioms.

### Example

From the research directory, obtain either a derivation or a concrete
assignment witnessing unequal results.

```python
from waiting_identities import x, y, z
from waiting_proofs import Proof, certify, check, derivations, expand, prove

p = prove((x, (y, z)), (y, (x, z)))
check(p, certify(derivations()))
check(Proof(p.start, p.goal, tuple(expand(p.steps))), certify([]))
assert prove(((x, y), z), (x, (y, z))) == {"x": 2, "y": 0, "z": 0}
```

### Evidence

```sh
python3 -B research/waiting_basis.py --all
python3 -B research/check_waiting_identities.py --all --inline
SK_ENGINE=python python3 -B research/check_waiting_identities.py --all
```

All 34,491 trees on x,y,z through six leaves fall into 105 classes.
This gives 25,674,774 unordered pairs of different expressions
with identical readings, counted from class sizes. Each tree was
proved equal to its representative. For every one of the 5,460
pairs of distinct representatives, the two actual SK expressions
were checked at a smallest distinguishing assignment. A separate
enumeration checked all lower input heights for that pair.

The [symbolic reducer](waiting_numbers.py) independently recovers
each predicted shift and the [extension test](waiting_extensions.md)
confirms which infinite inputs matter. The 241,437 further SK
instances are the zero triple and the six triples with just one 6
or ∞ per expression. Both backend settings give the same counts.

The full inlining run checks 17,920,119 individual replacements by I
or H. With checked references to C, E, D and drop, the same constructed
proofs use 820,272 moves and the one-time library uses 37 moves. This
is about 21.85 times fewer moves. It compares the same derivations
with and without reuse. It does not measure serialized bytes, optimal
proofs, SK contraction counts or elapsed time. The finite proof checker
and the search here run in Python. C and the other equations are
mathematical laws *about* this SK representation.

A [closed SK program](sk_equations.md) now also checks these proofs.
It reads the rule names, directions and locations and reconstructs each
intermediate tree. The follow-up measures how many SK contractions
are saved when an entire batch reuses the same checked lemmas.
