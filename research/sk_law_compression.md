# Replacing many laws by one, with a certified cost for two evaluation orders

[First example](../book/en/which-laws.md#write-a-new-law) · [中文例题](../book/zh/which-laws.md#write-a-new-law) · [Compiler and verifier](sk_law_compression.py) · [Cost certificate](parametric_steps.py) · [Replay](check_sk_law_compression.py)

Here are two different tasks. Fix the two [waiting laws](waiting_identities.md)
and require every extra equation to hold for **all** assignments. Use
only variables and the binary operation, with no constants.

* Which premises can we keep from a given list? [CORE](sk_premises.md)
  may need two to give the whole theory.
* If we can **write a new equation**, how short can we make it?
  A closed SK term takes the same list and writes at most one equation.
  Another term checks its equivalence and optimality.

For instance, the two extra laws below are both needed if the goal is
`x z ≈ z`. Yet that goal itself suffices as a replacement for both.

```text
A    (x y) z ≈ x (y z)
B  ((x z) z) z ≈ z
```

A and B together cost seven applications. The output costs one.
Any zero-cost equation is either redundant or forces all elements
equal. J satisfies the background but violates the proposed
replacement, so the replacement is not redundant. The two-element
right projection satisfies the replacement without making all
elements equal. The general lower bound
below covers every list.

## What is minimized

First minimize the total number of binary application signs on the
two sides of all **extra** equations. On ties minimize their number.
In particular, the empty list costs zero, as does the single equation
`x ≈ z`, but these can specify different theories. The SK leaf counts
and execution costs of our own programs are separate measurements.

Write Cₙ for 0 through n with product `max(i−1,j)`, and J for the
two-element maximum operation. The [classification](waiting_theories.md)
gives a complete signature for a list. Let n be the largest chain
index on which all its rows hold, or ∞ when there is no bound. Put
e = 1 if all rows hold on J and e = 0 otherwise. Define q₀ = x
and qᵢ₊₁ = qᵢ z.

| Signature | Output | Cost |
|---|---|---:|
| (∞,1) | empty | 0 |
| (0,0) | x ≈ z | 0 |
| (0,1) | x z ≈ z x | 2 |
| (n,0) for n ≥ 1 | qₙ ≈ z | n |
| (n,1) for n ≥ 1 | qₙ ≈ qₙ₊₁ | 2n+1 |

Two lists have exactly the same consequences iff their signatures
agree. For a finite cutoff n some row must first differ at depth n,
where depth counts the least number of left turns to a letter.
Reaching that depth costs at least n applications. If the row
must also hold on J, then the same letter occurs on the other
side at depth at least n+1. At n = 0, equal supports and a real
difference require at least two distinct letters on **each** side.
These are lower bounds even with additional rows, and the table
attains them. An unbounded list has equal depths everywhere and
therefore also holds on J.

## Generating and checking a law inside SK

`SHRINK` has 2,751 S and K leaves. It folds the list twice using
the [discrepancy scanner](sk_consequence.md), once for the least
finite difference and once for a missing letter. The result selects
the row of the table. A recursion builds qₙ from x by attaching z.
The output uses the original list format. It can go directly into
another invocation or into the consequence solver.

`OPTIMAL` has 3,622 leaves. It receives two encoded lists. It accepts
even a different shortest presentation. It does not call the scanner.

* For an empty output, test each input row on Cₕ with h equal to the
  total number of its leaves. Any finite discrepancy would already
  show up here, since its depth is smaller than h.
* For one output row, count its applications m. Test the two lists
  for agreement on J. If J fails, set n = m. If J holds, cost 2
  requires n = 0 and an odd cost at least 3 requires n = (m−1)/2.
  Reject any other cost in this branch.
* Require **each list** to hold on Cₙ and fail on Cₙ₊₁. For a list
  to fail, one row failing suffices. More than one output row can
  never be optimal with our tie rule.

These are arithmetic tests on finite models. The [evaluator](sk_certificate.py)
assigns a single letter the largest value and gives all other
letters zero, checking all such choices. This works because each
term value is the maximum of the contributions from individual
letters. The proof invoking the classification is external. The
two SK programs implement the construction and decision procedures.
They assume well-formed finite encoded lists.

## How expensive is it to check a generated law?

Let Lᵣ be r copies of an already known law
`H   (x y) (z t) ≈ z ((x z) (y t))` followed by A and B above.
Use a second parameter s for the list fed to the compiler. Extra
copies do not change the theory. We keep r and s distinct to find
out which cost comes from rereading a computation.

Count one step per S or K contraction on the unshared syntax tree.
Use leftmost outermost reduction, with no shortcuts. In the second
order only, first reduce the indicated subterm by the same rule to
its full normal form, then resume with that form in place. Both orders
use only SK rules. Neither reads the list out to Python and rebuilds it.

```text
Direct   OPTIMAL Lᵣ (SHRINK Lₛ) yes no  →*  yes
Steps    253083 + 280044 r + 335764 s + 320502 r s

First    SHRINK Lₛ                     →*  W
Steps    10746 + 15262 s
Then     OPTIMAL Lᵣ W yes no            →*  yes
Steps    37841 + 75672 r
```

W is a fixed 60-leaf normal form encoding the single law `x z ≈ z`.
Setting r = s gives 253083 + 615808 r + 320502 r² versus
48587 + 90934 r. Here are literal replays.

| Extra rows on both sides | Direct | In two stages |
|---:|---:|---:|
| 0 | 253,083 | 48,587 |
| 1 | 1,189,393 | 139,521 |
| 2 | 2,766,707 | 230,455 |
| 3 | 4,985,025 | 321,389 |
| 4 | 7,844,347 | 412,323 |

## Why these polynomials are exact for every r and s

[The certificate procedure](parametric_steps.py) works with a symbol
`Repeat(r,F,A)` for F applied r times to A. Here F prepends H and
A in this notation is the fixed tail list. Neither F nor the seed
contains a repetition symbol. A symbol can be copied into function
arguments by S.

When a repetition reaches the head with pending arguments Γ, take
a fresh inert marker u and test **one** iteration `F u` on Γ. Demand
that it return u as head with the **entire original argument stack**
unchanged, including every other marker and repetition. A run to
a fresh head did not inspect that head earlier. Substituting any
remaining tail therefore replays the same steps before reaching it.
Induct on the repetition count, starting with the seed at zero.
The cost of this part equals the count times the cost of the test,
and the computation continues with the seed on Γ.

The test may itself ask for a repetition in Γ. Certify such a request
by the same rule, with a new marker. A successful run produces a
finite tree of tests. Induction from the innermost tests outwards
justifies multiplication even when two occurrences use the **same**
parameter. Ordinary contractions add their unit costs. At an inert
or underapplied head, reducing the children in order completes the
normal form. A changed stack, an unresolved head test, or a budget
limit yields no certificate.

For the direct execution the ordinary outer trace uses 253,083
contractions. It makes 44 standalone requests costing 7,631 s each.
There are three tests for r. Their ordinary parts cost 22,859,
127,984 and 129,201 steps. The tests together make 42 more requests
costing 7,631 s each. Thus the mixed term is exactly
42 × 7,631 r s. Precomputing W removes all those nested requests.
The numbers come from the finite open replays. No regression on
sample lengths is involved.

A long list of repeated premises is a controlled example. No speed
claim about arbitrary solvers, arbitrary inputs or elapsed time
follows. In other problems forcing a discarded argument may diverge.
Even here a run outside a step or memory budget remains unknown.

## Reproduction

```sh
python3 -B research/check_sk_law_compression.py --all
SK_ENGINE=python python3 -B research/check_sk_law_compression.py --all
```

The larger grid takes all ordered lists of length zero to three
from nine laws, allowing repetition. Across 820 lists the sum of
application counts changes from 7,860 to 935. Among 261 further
candidate checks, 24 pass and 237 fail. The tests include equivalent
but longer alternatives, both directions of implication for the
worked examples, and a second compression. The two largest direct
replays use two iterative Python traversals even on a native build,
to avoid a native workspace limit. The symbolic replay is a separate
Python implementation. The suite also checks rejection of a prefix
that reaches the correct marker after consuming a stack argument.
