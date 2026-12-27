# Solving for all ways to realize a specified open action

[Solver](action_laws.py) · [Ordinary SK cross-check](check_action_laws.py) · [Why exposure depth suffices](number_contexts.md) · [General bounded solver](equation_holes.md)

## One question, infinitely many programs

Suppose three unknown operators F, G and H are each required to return
`x y z` on three distinct fresh letters x, y and z. They may accept
their first input earlier. For example `I x →* x`, so I meets the
requirement. Now add two more equations.

```sh
python3 -B research/synthesize.py --actions F,G,H \
  'F(x,y,z)=x(y,z)' 'G(x,y,z)=x(y,z)' 'H(x,y,z)=x(y,z)' \
  'F(x,G(y))=x(y)' 'F(K,z,H(w))=z' --trace
```

Use the first depth at which each operator exposes a free head. Each
initial law allows 1, 2 or 3. The fourth equation gives F two arguments.
It reduces to `x (G y)`. With x inert, G receives only one argument.
The fifth gives F three arguments, then K discards `H w` untouched.

| Unknown | What the last two laws require | Possible depths |
|---|---|---|
| F | Expose its head at two and at three arguments | 1 or 2 |
| G | Return y with just one argument | 1 |
| H | No demand, even though it occurs in the fifth law | 1, 2 or 3 |

The joint answer has **6 of 27 depth profiles**. Each describes infinitely
many closed SK terms. For instance, place a term inside `K term u`
for any closed u. The head step discards u in every call. The
classification concerns the observation made by the equations.

## Exact scope

Use `--actions` as the first option. For **each unknown** X include
at least one law `X(x₁,…,xᵣ)=p` where the arguments are distinct free
letters and p uses only those letters and application. Every further
law must have a pure free-letter tree on at least one side. On the other
side, S, K, free letters and the unknowns can occur in any combination.
The equality asks for reduction to the pure target, equivalently
convertibility to that normal form. The equations share one binding
per unknown. Spelling and application grouping follow the
[common parser](equation_terms.py).

An equation such as `F(x,x)=x` can serve as an additional constraint.
It alone cannot specify the open action of F on distinct arguments.
For the ordered pair problem `F(G(x,y))=x`, `H(G(x,y))=y`, the
constructor's action remains to be found. Use the general solver
without this option. The new mode explicitly rejects inputs outside
its scope.

## Why the surviving depths form a single box

Choose the longest specified open action for each operator and keep
**every** law, including the other specified actions. The
[exposure argument](number_contexts.md) gives a minimum depth m, a
maximum r, and a prefix expression q satisfying

```text
X x₁ … xᵣ  →*  q x_(m+1) … xᵣ
```

Run each comparison only at the minimum depths. On demanding X with b
arguments, record b and replace X applied to the first m arguments by q
with those arguments inserted. Leave the others on the stack. The same
replacement at any legal depth d up to b would leave **the identical
spine**, because the extra formal arguments pass straight through.
This is why subsequent demands still mean the same thing.

For each X, intersect its original interval with all upper bounds
`d ≤ b` collected on actual visits. For an unused operator the
interval stays intact. If the run succeeds, every choice in this
Cartesian product follows the very same successful calculation.
Outside the product the first violated demand leaves a required
partial combinator head, which cannot match the target. This is a
special situation where no correlation is lost by reporting separate
intervals. A general system of equations need not have this property.

A wrong rigid head, wrong number of children, missing argument or
proved infinite head path at the minimum depths excludes every
implementation, by monotonicity of pure answers. One such contradiction
settles the joint problem even if another equation ran out of steps.
If some equations remain unresolved and none is contradicted, the
answer is **unknown**. No count or certified example is returned.
There is no claim of a terminating decision procedure.

## A certificate for some infinite head paths

The calculation at one required position can revisit an earlier head
with a longer argument list. Some of that list may never have mattered.
For each step let b be the stack length before the step and a the
arity consumed. Over a nonempty head segment let u be the least
`b − a`. The last u arguments from the beginning remain untouched
throughout the segment. This follows by induction since each step
removes only a leading block and pushes new arguments at the front.
If the initial length was b₀, the first `k = b₀ − u` arguments suffice
for the entire segment.

Check three things at its end.

1. The head is the initial head again.
2. There are at least b₀ arguments.
3. The first k arguments coincide with the original first k.

Removing the untouched tail then gives a reduction of the initial
prefix back to itself with zero or more additional arguments. This
sequence of head steps can run forever. The abstraction theorem
therefore rules out any pure answer in this position.

The second condition is essential. For `G a → a`, `G G G x` steps to
`G G x`. The initial `G G` seems to recur, yet its new argument came
from the unused tail. The term eventually returns x. A regression
constructs the repeated arguments by copying a single input.

For a growing example, let `F a b → b a a`, let `u = S F`, and
supply two further arguments x, y. The rules below use the earliest
implementation. Once the repeated prefix appears, no trailing
arguments need to be inspected.

```text
F u F x y  ↦  F u u x y  ↦  u u u x y
u u u      ↦  F u (u u)  ↦  u u u u
```

The implementation keeps up to 32 preceding heads per required
position, retaining at most 32 leading arguments per checkpoint. It
requires the same argument objects in memory. These sufficient tests
can miss a repetition. They never turn bare budget exhaustion into a
contradiction.

## Generating the programs

For the earliest depth, abstract q over its m arguments, using the eta
shortcut. It cannot expose its head any earlier than m. Call this A.
For a later depth d use the following pure SK terms.

```text
I = S K K
W₀ = I
W_(n+1) = S (K Wₙ)
W_(n+1) a b →* Wₙ (a b)
```

By induction Wₙ needs n+1 arguments to expose the first letter and
returns the left-associated application of all of them. Thus `W_d A`
waits for d more arguments before handing all of them to A. If A is
I, use `W_(d−1)` directly. This is an explicit construction of each
admissible depth. A second construction abstracts the entire
d-argument body without eta. Its more literal terms provide
independent witnesses in the tests.

For the latest corner of the example, the solver gives F = W₁,
G = W₀, H = W₂. The symbolic run uses seven steps, each firing one
primitive or one specified action. The next table counts only ordinary
S and K steps with expanded terms, in equation order.

| Construction | Total leaves across F, G, H | Steps per equation | Total steps |
|---|---:|---|---:|
| Direct abstraction without eta | 50 | 12, 2, 30, 14, 13 | 71 |
| Waiting terms | 15 | 4, 2, 6, 6, 5 | 23 |

This comparison uses the same depth profile in both rows. It is one
example. Neither construction claims shortest terms. The solver
replays the latest corner and reports any inconclusive individual
replay separately. `--steps` limits the symbolic run per equation,
and `--replay` limits each ordinary check.

## Reproduction and controls

```sh
python3 -B research/check_action_laws.py --all
SK_ENGINE=python python3 -B research/check_action_laws.py --all
```

* For the five equations the tests construct all 27 profiles twice
  and compare the predicted six survivors with ordinary normalization.
  They also run [the three bounded strategies](synthesize.py) on
  bodies up to three leaves, no additional parameters, 128 steps.
  Each library has 430 terms, of which five have the required action
  at depth 1, one at depth 2 and none at depth 3. There are
  `430³ = 79,507,000` possible assignments before pruning. All three
  return the same `6 × 5 × 6 = 180` triples, in four profiles.
  Enumeration uses 1,362 cached law checks, the two strategies with
  holes use 142 each. The bounded solvers do not evaluate every triple.
  The two missing profiles require H at depth 3.
* For a separate deliberately factored system with 48 operators,
  96 equations narrow `3⁴⁸` possibilities to `2⁴⁸` in 96 symbolic
  steps. This measures representation of a family of solutions,
  with no list of its members materialized.
* On three free letters, take every application tree through five
  leaves as an action. For all 3,979 resulting action/depth choices,
  both constructions give the correct first depth and exact target.
* For a separate check use `F(a,b,c)=b(a,a,c)` and
  `G(a,b,c)=a(b,c)`. Generate all trees t through five leaves over
  S, K, F, G, x containing F or G, and ask for `t x y →* x y`.
  Of 43,282 contexts, the minimum-depth run at 128 symbolic steps
  accepts 2,355, refutes 40,908 and leaves 19 unknown. The prefix
  certificate accounts for 451 of the refutations, each separately
  replayed with loop detection disabled to confirm the earlier timeout.
  Compare all six concrete profiles per context by ordinary SK with
  2,048 steps each. There are 256,402 conclusive comparisons, all in
  agreement, including 11,316 positive cases. The other 3,290 have
  at least one inconclusive side and supply no confirmation. All
  11,316 predictions of success are among the conclusive comparisons.

## Can we settle the last nineteen?

In the full test, take one actual SK implementation of each operator
at its minimum depth. For each of the 19 inconclusive contexts, build
a [finite tree grammar](cube_certificate.py) for this concrete SK
source and verify the following independently of the generator.

* The language of the root contains the source and excludes `x y`.
* In every state a possible K redex can be replaced by its first argument
  in that same state. Every possible S redex has a production for its
  contractum in that state, allowing the same third argument in both
  new subtrees.

Closure at any position follows by following the parent productions
back up the tree. Thus the language contains every reduct of the source
and no path can reach the target. Monotonicity transfers the exclusion
from these earliest implementations to **all** implementations of the
two stated actions. The 19 certificates total 1,971 states and 4,434
productions, counted separately. They show non-reachability, without
having to decide whether each term has a normal form.

This closes the 43,282-context experiment. The inexpensive solver still
reports these nineteen as unknown on its own. The extra certificate
search runs in the full test. It has no general success guarantee.

Raw SK replay, symbolic steps, the number of profiles and the number
of bounded syntax trees count different things. The general result
comes from the argument above. No timing ratio follows from these counts.
