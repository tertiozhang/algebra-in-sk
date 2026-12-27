# When does agreement on every finite wait survive infinity?

[中文入门](../book/zh/extending-waits.md) · [English lesson](../book/en/extending-waits.md) · [Finite classification](waiting_numbers.md) · [Compiler](waiting_extensions.py) · [Checks](check_waiting_extensions.py) · [Unary census](unary_census.py)

Two SK expressions agree on their **finite restriction** when every
tuple of finite inputs has the same finite reading in both or has no
finite reading in either. This includes agreement on where the partial
function is defined. Keep the expressions fixed. Extend the reading
convention on both inputs and outputs.

* A finite wait n first exposes a fresh head after n+1 letters and
  reduces there to those letters in order, associated to the left.
* An infinite wait ∞ never exposes a free head at any finite arity.
  One spelling is `P = M (K M)`, where `M = S S K` and `P x →* P`.
* Every other behavior is **undefined**. A free head with the wrong
  children is an example. A budget stop only describes the experiment.
  It assigns none of these three outcomes.

These are observations of terms supplied with fresh inert letters.
This convention allows different implementations of each input,
including [a growing implementation of ∞](waiting_infinity.md).

## A complete count

For any finite arity k, consider a finite restriction **realizable by SK**
with at least one finite output. Recall its unique [canonical form](waiting_numbers.md).

```text
domain       xᵢ ≤ uᵢ for each bounded coordinate
output       max(c, xᵢ + aᵢ for each retained shift)
```

Here c is a natural number and each shift is an integer at most c.
A finite bound requires c ≥ 1. Remove each shift with a finite bound
satisfying `uᵢ + aᵢ ≤ c`. The other shifts can affect the answer.

Let A be the set of coordinates with a retained shift. Let H be the
set of bounded coordinates **without** a retained shift. Then there are
**exactly 2^|H|** distinct extended partial functions. Choose any
subset J of H. Evaluate in the following order.

1. If some input in A ∪ J is ∞, the answer is ∞.
2. Otherwise a violated finite bound gives an undefined reading.
   In particular ∞ exceeds every finite bound.
3. Otherwise use the finite formula. The remaining ∞ inputs are ignored.

Every total finite operation therefore has **one** extension, total
also on the enlarged carrier. For partial operations each extra choice
can change an undefined reading into ∞. It cannot change one finite
answer into another. Ordered by inclusion of their graphs, the
extensions form the subset lattice of H. This statement concerns
the specified SK representations and rule for reading results.
It does not limit arbitrary set-theoretic extensions.

## Proof from the order in which inputs are used

First replace every finite numerical input by a marked instruction.
It waits for n+1 arguments, then behaves like the identity on that
stack. This is the [open action theorem](number_contexts.md).
An ∞ input can be replaced by a marked instruction that never fires.
Indeed, take any fixed number of actual arguments and first give
the term that many fresh letters. Until a free head is reached, all
head steps are independent of the contents of those letters. They
either continue indefinitely or stop at an underapplied combinator.
The same holds on substituting the actual arguments. A demanded ∞
instruction thus blocks a pure answer wherever it appears. Undemanded
occurrences may be erased.

We also need the theorem for the weaker observation of **just a free
head**, even if some children never normalize. The projection proof
in the open action theorem may stop at its first free head, before it
visits the children. Alternatively, if the free head has r children,
substitute for that letter a function discarding r arguments and
returning a new letter. This gives a pure answer. No expression that
failed to expose any head could acquire this answer by substitution.
The same reasoning works in the marked calculation. A finite marked
head path can also be expanded directly by the open actions. Thus
the marked and actual tests agree about exposure.

Run the expression on all zeros, supplying letters as needed at the
root. Since the finite restriction has some value, shortening waits
gives a successful finite reading at zero. Write R for the set of input
indices demanded **before the first free head**, excluding demands in
its children. The successful root path is finite.

* If any of these demands meets ∞, every finite supply either stops
  earlier or blocks by that demand. In particular the answer is ∞
  even when a bound in a child would also be violated.
* Otherwise a sufficiently long finite supply passes every root demand.
  Extra letters remain at the end of the stack. The same free head
  appears with the same old children followed by the additional letters.
  No additional letters can help a child. Requiring those children
  to return the prescribed input letters gives exactly the finite
  bounds, also ruling out ∞ at any bounded child demand.

Before removing dominated shifts, each visited root index contributes
one shift. Any root visit on an unbounded coordinate can be detected
by increasing that input alone sufficiently far. Hence
`A ⊆ R ⊆ A ∪ H`. This proves necessity.

## Realizing every allowed choice by substitution

Start with the [finite compiler](waiting_numbers.py). It tests all
bounds inside a child and visits exactly A at the root. Its expression
returns at least c on its finite domain. For each i in J, wrap the
current expression T as follows. The predecessor here is numerical
application to I.

```text
k = max(0, uᵢ − c − 1)
T ↦ (pred^k xᵢ) T
```

On a valid finite input the wrapper contributes at most
`max(0, xᵢ − k − 1) ≤ c` to the maximum, leaving the answer unchanged.
On a finite input outside the domain the wrapper merely delays the
same failed child test. It adds i to R. Iteration gives the selected
extension. To distinguish any two choices, put ∞ in one coordinate of
their symmetric difference and zero everywhere else. This single
test yields ∞ in one case and an undefined reading in the other.
It also proves the assertion about the subset order.

All wrappers are actual SK terms. Changing the implementation this
way preserves the old partial operation. Constructing a new expression
by substitution is separate from evaluating it by ordinary S and K
contractions.

## The case with no finite value anywhere

There are **2^k + 1** extensions of the empty finite map. Either
the all-zero input never exposes a free head, or it does. In the
former case lengthening waits cannot create an exposure, by the same
head argument. The result is constant ∞. In the latter case the
zero root path gives some R. The result is ∞ if a coordinate in R
is ∞, and undefined otherwise. A new finite output would also have
worked at zero.

Constant P realizes the first possibility. For the second start
at K and replace T by `xᵢ T` once per index in R. Finite waits
eventually pass control to K, which discards the second letter.
The all-zero tuple and the k tuples with just one ∞ distinguish
all these functions. For instance `K` and `m K` already give a pair
of sizes 1 and 2 separated by ∞ if one drops the nonempty requirement.

## How short can a nontrivial example be?

Use the unary alphabet S, K, m, counting each occurrence as one
leaf. Each expression stands for a program in m. There is no charge
for a surrounding abstraction, no sharing of subterms and no
restriction to normal forms.

```text
B = S (K S) K
U(m) = S B (K m)           U(m) x y →* x (m y)
V(m) = m (S B (K m))
```

These have 7 and 8 leaves. Both read as 1 at zero and are undefined
at every positive finite input. On substituting P, the first exposes
x but its child never returns y. The second reduces back to P.
[The lesson](../book/en/extending-waits.md) gives the steps.

The search grouped **all** expressions through eight leaves by their
finite restriction, then compared the extensions within each group.
It used the reading convention and the theorem above, without a
target finite table for the pair. The previous finite study had
already exhibited U as a partial map. This census tests minimality
without restricting the shape of either expression.

| Finite domain | Expressions | Distinct finite maps | Distinct extensions found |
|---|---:|---:|---:|
| All | 487,038 | 32 | 32 |
| Nonempty proper part | 37 | 3 | 4 |
| Empty | 2,650,769 | 1 | 3 |

The three proper domains are the intervals 0 through 0, 2 and 3.
All return 1 wherever defined. Of the 31 expressions defined only
at zero, two have size 7 and eight more have size 8 with no root
visit. The other 21 have size 8 and visit m at the root. The four
expressions with bound 2 and two with bound 3 all have size 8 and
no root visit. Thus **42** unordered pairs have sizes 7 and 8 and
**168** have sizes 8 and 8 among the separated nonempty restrictions.
No smaller pair than 7 and 8 is possible, by sum or maximum size.
For the empty restriction, 478,030 are always undefined, 2,168,213
return ∞ just at ∞, and 4,526 always return ∞.

## Keeping the finite search exact

There are `3ⁿ Catalan(n−1)` ordered expressions of size n. The
[generator](number_contexts.py) splits them by the size of their
left child. The [analyzer](waiting_numbers.py) supplies probes at
the root on demand at all zeros. A proved numeric reading gives
a finite profile. A wrong free head or a failed required child
proves the finite domain empty and gives R from the preceding root
visits. Neither test calls an arbitrary cutoff a proof of failure.

Among 3,137,844 expressions, 4,527 remained unknown after 128 macro
steps. All were checked separately, in this order.

| Method | Number |
|---|---:|
| Closed normal form absorbing another argument | 621 |
| Finite head cover | 3,887 |
| Longer numerical run with an ordinary SK witness | 1 |
| Head cover with deeper history | 2 |
| Repeated prefix with at least one head step per period | 14 |
| Absorbing normal form with a longer run | 2 |

The single success is `S S S (S (S S)) S K`, a constant expression
ignoring m. On one fresh x it gives x in exactly **324** leftmost
outermost S or K contractions. Stopping the search at 128 would
have miscounted a genuine solution. The remaining 4,526 have proofs
of non-exposure at zero.

An absorber check reduces the zero instance with up to three fresh
letters to a closed normal form v, then checks `v a →* v`. Any
additional letters are absorbed. Any earlier free exposure would
persist on appending letters, contradicting confluence.

The [head cover](head_cover.py) is a finite grammar of terms plus
a finite set of possible states. A state specifies the term being
inspected and a known initial segment of its argument stack. **Any**
suffix is allowed. The checker verifies membership of the source,
the start state, and closure of every state using only the final
grammar. For an application node it must accept every production,
pushing the argument and possibly forgetting the far end. At S
it must know x, y, z, have a grammar symbol containing all applications
of y to z, and cover the successor with x facing z and that new
symbol followed by the known remainder. The I shortcut has the
exact two-step expansion `S K K x → K x (K x) → x`. There is no
allowed state with a free atom in control.

A useful case is **K with only x known**. With no further argument
it cannot expose a letter. With any further argument it discards
that argument and gives x with an arbitrary suffix. It is sufficient
to cover x with an empty known prefix. This rule resolved ten
remaining cases where the first letter could also be proved to
disappear. Loss of the first letter alone would exclude a finite
number but would leave ∞ undecided. The grammar permits growth.
For each concrete finite term the descent through its left branches
is finite, so a covered state cannot reach a free head. The history
and size limits guide the search only.

The [prefix checker](head_prefix.py) first simplifies arguments when
possible, retaining their original spelling on any cutoff. It seeks
a previously seen leading expression under further arguments.
The checker removes the unused suffix and replays an entire proposed
period on the isolated prefix using ordinary steps, requiring the
same prefix back with zero or more additional arguments. Every period
has a positive number of head contractions. Repeating it excludes
a free head by the [mixed reduction lemma](waiting_infinity.md).
Neither an arbitrary repeated subexpression nor a long trajectory is
enough.

## Reproduction and scope

```sh
python3 -B research/check_waiting_extensions.py --all
python3 -B research/unary_census.py --all
SK_ENGINE=python python3 -B research/check_waiting_extensions.py --all
SK_ENGINE=python python3 -B research/unary_census.py --all
```

The [finite test family](check_waiting_numbers.py) supplies 497
canonical binary profiles. Their 777 extensions were compiled to
closed SK and checked on the square of 0 through 5 plus ∞.
For the empty restriction the checks also include 36 extensions
of arities zero through four, on tuples made of 0 and ∞.
This gives 38,445 ordinary instances, consisting of 11,595 finite
readings, 7,913 absorbing outcomes and 18,937 undefined readings.
A separate four-input example with three independent choices checks
all eight possibilities on 81 input tuples each. The runs include
malformed-certificate controls and both textbook languages.

The numerical proofs apply to arbitrary finite terms and all
representatives under these observations. The enumerated minima
refer to the stated alphabet. The finite cross-checks use specific
representatives. Both engine settings share the symbolic classifier
and certificate logic, so their agreement is a replay check, not
an independent proof of the classification. There is no general
termination decision procedure here.
