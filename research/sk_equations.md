# Checking an equational proof with one closed SK term

[中文示例](../book/zh/two-laws.md#proof-as-input) · [English example](../book/en/two-laws.md#proof-as-input) · [Definitions](sk_equations.py) · [Tests](check_sk_equations.py) · [Library study](sk_lemma_library.py)

The [basis search](waiting_identities.md) produces equational
derivations in Python. Here an SK expression checks a derivation.
It takes the two endpoints and a list of instructions. **No**
intermediate expressions, matching substitutions, numerical profiles
or expected answers accompany the instructions.

In the main example the two trusted rules, called Id and H, are

```text
Id   x x         = x
H    (x y) (z t) = z ((x z) (y t)).
```

Application in the equations denotes the operation on waiting
numbers. We use *another* application of SK to process the syntax
of those equations. The distinction is essential. The expressions
x and x x have the same numerical reading, but an empty proof
between them must be rejected because their syntax differs.

## The input to the program

Quote a term using a distinct Church numeral for each variable.
The two endpoints share the same labels. A variable called s or
K in an equation is an ordinary label. The checker recognizes
no variable names. Its constructors obey

```text
Var i     a b   →*  a i
Node u v  a b   →*  b u v
```

The two labels `valid` and `invalid` supplied to observe the final
answer are inert. The program, the endpoints and the proof itself
are closed before these observations. Use K and K I as the two
selectors for truth and falsity.

`SAME` compares syntax. On a variable, the second input must be a
variable with the same [numerical label](number_choice.py). On
a node it must be a node whose two children pass corresponding
recursive comparisons. The recursion is carried by self-application
of a worker and terminates on finite trees by descent into the
first tree. Failed branches select falsity without evaluating the
unused continuation.

## A move as a program

A move contains a rule name, its direction and an address written
from the root using L and R. A root move f takes a continuation j
and the current tree u. On a successful match it returns j applied
to the new tree. On failure it returns falsity. For example,

```text
Id⁺ j (Node a b)  →* SAME a b (j a) false
Id⁺ j (Var i)     →* false
Id⁻ j a           →* j (Node a a)
```

`compile_rule` takes only the rule pattern and its replacement.
It walks the pattern in a fixed order. Each application in the
pattern generates a case distinction rejecting variables. A first
pattern variable binds the encountered subtree. Another occurrence
requires `SAME` with that binding. When the pattern is exhausted the
generated term constructs the replacement, using those bindings.
For example H backwards checks the two copies of z for syntactic
equality. The compiler accepts equations with the same set of
variables on each side, so neither direction needs to invent a
missing subtree.

The two address operations lift a checked action under one child.

```text
Left  f j (Node a b) →* f ([w] j (Node w b)) a
Right f j (Node a b) →* f ([w] j (Node a w)) b
```

Both reject a variable. An instruction is a fold over the available
operations. At the root select one of the two directions of each
rule. Each L or R applies the corresponding lift to the remaining
instruction. The program supplies the operations. All instructions
in one proof use the same menu.

The proof is a Church list. It folds these instructions onto the
continuation `SAME goal`, then applies the result to the start.
For a proof p the code specializes this scheme to closed S and K
by [bracket abstraction](clock_bit.py).

```text
Step u        = u Id⁺ Id⁻ H⁺ H⁻ Left Right
Check a b p   = p Step (SAME b) a
```

The construction proves by induction on patterns, addresses and
instruction lists that the result selects acceptance exactly when
every specified step is valid and the computed last tree equals
the goal. Each finite well-formed input has a finite computation.
An implementation budget stop is still unknown.

This result assumes the displayed data encodings. The host assigns
variable labels, builds the syntax and instruction data, and
specializes the rule compiler to the stated axioms. An arbitrary
untyped SK term masquerading as a proof could ignore its handlers.
The checker does not authenticate arbitrary executable input. It
checks a derivation from the supplied axioms. Their mathematical
validity and completeness were proved separately.

## Try it

Run in the research directory.

```python
from sk_equations import kernel, run
from waiting_proofs import Move, Proof

x, y = "x", "y"
moves = (Move("I", reverse=True), Move("H"), Move("I", "RL"), Move("I", "RR"))
def example(steps):
    p = Proof((x, y), (x, (x, y)), steps)
    return run(kernel().call(p))

assert example(moves).value == "valid"
assert example(moves[:-1]).value == "invalid"
```

The checker has 2,239 S and K occurrences. The complete example
before observing it has 2,574, including 185 in the list. The forward
calculation uses 1,715 leftmost outermost contractions. Removing
the last instruction gives rejection in 1,301. Reversing the complete
proof and exchanging its endpoints gives acceptance in 1,753.

The other three [shortest bases](waiting_identities.md) use the same
compiler with a different H. For each basis, use C for contraction,
E for exchange and D for right distributivity. The proofs below
are fully expanded to just two rules.

| Second law | Checker size | C steps | E steps | D steps |
|---|---:|---:|---:|---:|
| `(x y) (z t) = z ((x z) (y t))` | 2,239 | 1,753 | 10,320 | 15,387 |
| `x ((y z) t) = z ((y x) (x t))` | 2,251 | 12,061 | 73,203 | 194,746 |
| `x ((y z) t) = z (x ((y x) t))` | 2,273 | 9,402 | 51,629 | 195,023 |
| `x ((y z) t) = z (z ((y x) t))` | 2,223 | 3,786 | 39,062 | 101,244 |

For each of the 1,018 moves across these twelve proofs, independently
reverse it, swap Id and H, descend one extra left edge or remove the
move. On these particular proofs all 4,072 changes cause rejection.
The Python syntactic checker agrees on every one. Changing an
instruction need not invalidate a proof in general. We also compare
all 4,356 ordered pairs of syntax trees through three leaves over
three variable names. Exact-budget tests require both acceptance
and rejection to become unknown at one step less.

## Does a reusable proof pay for itself?

The [previous move count](waiting_identities.md) treats every
reference as one move. Now charge for the SK machinery that actually
checks it. Four possible additions to the first basis are C, E,
D and the absorption law `x ((x z) z) = x z` called drop.

A package is a **single closed SK term**. With no additions the
primitive kernel checks the whole batch. With a nonempty library
there are two phases.

1. The primitive checker checks the statement and fully inlined
   proof of every selected lemma. No added rule is available here.
2. Acceptance selects a second checker for the batch. It has compiled
   matchers for the selected statements. Every unselected lemma has
   been expanded in the proofs. Rejection in the first phase returns
   rejection for the whole package.

The builder takes each extra rule and the endpoints of its validation
proof from the same statement. The list of allowed rules is a trusted
compiler input. There is no new mathematical premise in the first
phase. Both kernels, both sets of endpoints, all proof data and the
batch control code count toward length. The [implementation](sk_lemma_library.py)
counts every S and K before supplying the two observation letters.
It then counts S and K contractions through the final choice with
no shortcut substitutions. Python generation, proof discovery,
compilation time, storage compression, peak memory and elapsed time
are outside these two metrics.

### Choosing rules

One four-letter word supplies the five possible parenthesizations
as an independent package. Each proof goes from its tree to the
[canonical form](waiting_identities.md). We compare all 65 ordered
subsets of the four lemmas. The two primitive rules stay first.
The selection set consists of the six words with two occurrences
each of x and y. Its 30 proofs give two different choices.

| Ordered library | Total SK leaves | Total contractions |
|---|---:|---:|
| None | 279,242 | 2,780,668 |
| D, E | **77,578** | 253,724 |
| C, D, E | 83,112 | **252,046** |
| C, E, D, drop | 101,008 | 328,866 |

The last row is the fixed order of the proof generator. A longer
instruction menu changes the cost of a reference. With N handlers
and zero-based index i, the single-handler selector produced by
the stated abstraction algorithm has `3N−5−2i` leaves for all
the rule slots. There are N−i−1 trailing abstractions giving nested
applications of K. Abstracting the selected argument removes the
first wrapper by eta and adds three leaves per further wrapper.
The i earlier binders add one K each. Applying the isolated selector
to N letters takes the same number of contractions.

Moving a lemma one position later moves its two direction slots by
two positions. Each of its references then saves four leaves.
Consequently the best length for a fixed subset places the most
frequent references last. The full sweep also tests the predicted
four-step difference per shifted reference in actual computations.
For all 75 four-letter words using every name of an initial alphabet
of size one through four, all 65 orders and subsets per word, the
change in contraction count on reordering a fixed subset matched
the change in length. This timing observation concerns these valid
encoded proofs. There is no such charge for a rule in an unvisited
part of a rejected proof.

### A separate test with more letters

Before evaluating the following cases we fixed the two selected
libraries and the two controls. Take every word of length five
using all of a,b,c,d or all of a,b,c,d,e. The two families contain
240 and 120 words respectively. Check **all 14** parenthesizations
per word. For each word group them by the size of the root's left
subtree, using three groups. Size 1 gives five proofs, sizes 2 and 3 together
give four, and size 4 gives five. Each group starts from scratch,
including library validation. There are 1,080 independent packages
and 5,040 proofs per plan.

| Ordered library | SK leaves | Contractions |
|---|---:|---:|
| None | 93,726,264 | 1,100,558,140 |
| D, E | **16,100,608** | **54,922,632** |
| C, D, E | 17,470,616 | 56,154,376 |
| C, E, D, drop | 20,981,016 | 70,325,240 |

D and E together use about 17.2% of the original leaves and 5.0%
of the contractions. C helped slightly on the selection batches
but costs about 2.2% more contractions on these new batches than
D and E alone. Only the four frozen plans were compared here.
The improvement is relative to inlining the **same derivations**.
It is sensitive to the chosen proof generator, spelling of the
rules, variable repetition and package size. Searching directly
for shorter derivations might change the comparison. Nothing in
the test makes a 20-fold claim about elapsed time or about other
mathematics.

```sh
python3 -B research/check_sk_equations.py --all
python3 -B research/sk_lemma_library.py --all
```

Set `SK_ENGINE=python` to replay with the Python reducers.
The second full run involves over a billion contractions.
The standard verification suite uses smaller tests.
