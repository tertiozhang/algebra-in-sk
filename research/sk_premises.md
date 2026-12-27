# Every consequence needs at most two extra premises

[中文例题](../book/zh/which-laws.md#minimum-premises) · [English exercise](../book/en/which-laws.md#minimum-premises) · [Selection](sk_premises.py) · [Arithmetic checker](sk_certificate.py) · [Tests](check_sk_premises.py)

Suppose we already have the [two basic laws of waiting application](waiting_identities.md).
All additional assumptions and the goal are separately universal
equations over one binary operation with no constants.

**Theorem.** Whenever a goal follows, it follows from at most two of
the extra premises. The bound is sharp. Even the entire family has
an equivalent subfamily of at most two of its members. This last
statement also holds for infinite families.

We build a closed SK term to find a smallest selection for a given
goal and another to verify it. If there is no proof, the first
returns a smallest countermodel with a distinguishing input and
the second checks that answer too. Only finite lists and well-formed
encodings are inputs to the programs. The general implication
theorem used to justify the certificates is proved separately.

## The two obstacles

Recall the [classification](waiting_theories.md). Cᵣ is the table
of waiting numbers 0 through r. J is the two-point join table on
0 and ∞. For an equation G changing any depths, write d for its
first discrepancy. This gives the following exact checklist.

1. G fails in C_(d+1) and every larger chain. Find a premise that
   also fails in C_(d+1), excluding that whole range.
2. If G has different letter sets on the two sides, G also fails
   in J. Find a premise that fails in J.

By the small-subalgebra theorem these are all the requirements.
An equation without a discrepancy already follows from the basic
laws. If a required table remains possible it is a countermodel.
Otherwise use a single premise if one excludes all required tables.
If none does, take one premise per table. A minimum selection then
has size two.

For the entire family, select an equation attaining the least finite
limit and, if needed, any equation changing the letter set. Every
other premise follows from these. When all limits are infinite no
premise is needed. The minimum, when finite, is attained even if
the original family is infinite.

### A sharp example

```text
A    (x y) z       = x (y z)
B    ((x z) z) z   = z
C    x (y z)       = z
G    x z           = z
```

G fails on C₂ and J. A excludes C₂ and allows J. B excludes J
and allows C₂. A and B together imply G, and neither works alone.
If we add C, the new premise excludes both. Put y = z in C and
use idempotence to see G immediately. The original argument remains
sound. Its two references are now more than necessary.

## What the search returns

CORE has 3,491 S and K occurrences. It reads the same quoted syntax
as the [counterexample program](sk_consequence.md). A certificate
selects one of four continuations.

| Data | Meaning |
|---|---|
| Base | No extra premises needed |
| One d i | At the indicated depth, premise i suffices |
| Pair d i j | Premise i rules out the chain, premise j the join |
| Counter i h | Set variable i to the top of Cₕ, with h = 0 reserved for J |

In the first three forms the premise indices and depths are Scott
numbers starting at zero. For Counter the variable label i is a
Church numeral and h is a Scott number. The one-point chain cannot
separate any terms. The [executable version](sk_premises.py) of a
negative answer replaces h with Wₕ or P, giving the program that
can actually be applied to the other SK values. The number h is
kept in the certificate for checking. The [impossibility of reading
arbitrary waits back uniformly](waiting_numbers.md) makes this
distinction useful.

CORE computes the goal's discrepancies by the two syntax scans.
When only the chain matters it stops at the first sufficient
premise. When both tables matter the list is folded into a function
of the current position and two optional saved positions. A row
ruling out just one table updates that slot. A row ruling out both
finishes the search immediately. Otherwise, on reaching the end,
two filled slots give a pair. An empty slot gives a counterexample,
preferring J when both are possible.

## Independent verification by finite arithmetic

The checker does not use the selector, the discrepancy scans or
the Python solver. It shares the syntax and numeral conventions
and the underlying S and K rules. It computes table outputs
arithmetically using Scott naturals for the values. For Cᵣ use
`max(pred(a), b)` with predecessor stopped at zero. For J use
`max(a, b)` on 0 and 1.

**Why just one nonzero variable at a time?** On Cᵣ, give one letter
the value r and all others zero. The answer is r minus its least
depth, clamped at zero, treating absence as zero contribution. A
positive result identifies the exact depth. A zero result says
that letter cannot contribute a positive value anywhere on this
table. As the whole answer is the maximum of the contributions,
two terms agree on the table exactly when they agree on each such
test. For J the same tests determine presence. The checker visits
every label in both syntax trees, allowing repeated tests.

The two versions of the checker are built from the same arithmetic.

* **SOUND**, with 3,469 leaves, verifies the sufficiency of the
  supplied reason or the validity of the counterexample.
* **CHECK**, with 4,401 leaves, also requires the exact first
  discrepancy for One and Pair, and checks that no smaller number
  of premises or countermodel elements could work.

Here are the checks in detail.

* **Base.** Test G on Cₘ with m the total number of leaves in the
  goal. Any discrepancy would have depth strictly below m.
* **One or Pair.** Check G on C_d and check that the first referenced
  row fails on C_(d+1). If G fails on J require a referenced row
  ruling it out. A Pair always has to exhibit that second row.
  Every referenced index is looked up in the original list.
  The strict checker also requires G to fail on C_(d+1), proving
  that no empty proof could work. For a pair, require G to fail
  on J and verify that each original premise holds in at least
  one of J and C_(d+1). This eliminates *every* possible one-row
  proof and implies that the two selected indices differ.
* **Counter.** Check every premise on the whole claimed model and
  evaluate G on the supplied distinguishing input. J already has
  minimum size. For Cₕ, the strict checker requires G on C_(h−1)
  and, if h > 1, rules out a smaller counterexample in J. C₁ and
  J may tie. The subalgebra theorem excludes every smaller model,
  even one whose table has a different shape.

A certificate is a finite argument using the small-model theorem.
It does not list individual equation replacements. For that purpose
see the [move checker](sk_equations.md). The measure here is the
number of selected extra premises, regardless of their lengths or
the cost of using them.

## Actual runs

All indices below start at zero. Steps count leftmost outermost SK
contractions. The two columns count different complete expressions.
The first observes all fields of CORE. The other passes the **unevaluated
call** to CHECK and observes the resulting Boolean, without extracting
or re-encoding a certificate in between.

| Extra premises for G | Output | CORE observed | CHECK applied to CORE |
|---|---|---:|---:|
| A | Counter 0 0 | 10,027 | 20,591 |
| B | Counter 0 2 | 5,170 | 17,628 |
| A, B | Pair 1 0 1 | 13,244 | 37,973 |
| B, A | Pair 1 1 0 | 13,244 | 37,973 |
| A, B, C | One 1 2 | 15,683 | 21,371 |
| C, A, B | One 1 0 | 4,591 | 9,981 |

Adding C at the end makes search more expensive here even as the
selected proof uses fewer premises. Put C first and both costs
fall. Give the old Pair 1 0 1 to the two checkers with A,B,C.
SOUND accepts in 5,288 steps. CHECK rejects in 25,905 because a
one-row proof is now possible. A counterexample on C₄ for failure
of associativity with no extra premises also passes SOUND but
fails CHECK. C₂ already suffices.

### Cross-checks

Use the two defining laws at each limit 0 through 3 and H, nine
equations in all. Choose a goal from these and take all ordered
lists of length zero through three with repetitions allowed.
For each of the 7,380 queries compare the SK answer to explicit
table evaluations and a Python search through actual subsets.
Pass the original SK call to the checker and independently convert
its result to the executable form.

| Output | Count |
|---|---:|
| Base | 820 |
| One | 4,560 |
| Pair | 320 |
| Counter | 1,680 |

Observing the selections takes 95,220,746 contractions. Checking
the composed terms takes 318,082,158. Both counts use the full selection and minimum requirements.

For a separate test, take two premises and a goal each chosen from
the six laws with limits zero through two. For each of the 216
questions supply 64 candidate certificates, including repeated
and out-of-range indices, varying d from zero through three and h
from zero through four. Compare both checkers against direct
table tests. Of 13,824 offers, 331 pass both, 633 pass only
SOUND, and 12,860 are rejected by both. In particular, passing
only SOUND can also reflect a noncanonical cutoff, even when the
number of premises is already optimal.

These are bounded cross-checks. They do not replace the general
argument above or show that every decision problem has such a
small certificate.

```python
from sk_certificate import verify
from sk_equations import run
from sk_premises import request

x, y, z = "xyz"
a = (((x, y), z), (x, (y, z)))
b = ((((x, z), z), z), z)
c = ((x, (y, z)), z)
goal = ((x, z), z)
old = request([a, b], goal)
assert run(verify([a, b], goal, old)).value == "valid"
assert run(verify([a, b, c], goal, old, strict=False)).value == "valid"
assert run(verify([a, b, c], goal, old)).value == "invalid"
```

Use the snippet in `research/`. From the root run

```sh
python3 -B research/check_sk_premises.py --all
SK_ENGINE=python python3 -B research/check_sk_premises.py --all
```
