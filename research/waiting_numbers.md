# Numbers from waiting for arguments

[中文入门](../book/zh/waiting.md) · [English lesson](../book/en/waiting.md) · [Analyzer and constructor](waiting_numbers.py) · [Checks](check_waiting_numbers.py) · [Infinite waiting](waiting_infinity.md)

A program already has an observable property before we teach it to
count. How many arguments must it receive before it exposes an input
at the head? Use that property as a natural number. One can then
classify **all** numerical operations expressible on this representation,
including partial ones. No bound on the size of an implementing SK
program enters the statement.

## Reading an expression

Supply distinct inert letters in order. A closed U represents n if

1. the first prefix exposing a free head has length n+1, and
2. `U a₀ … aₙ →* a₀ … aₙ`, with application associated to the left.

The head is the leftmost atom of the application. The second condition
requires the entire normal form. The first only needs head reduction.
K, for example, exposes its first input upon getting two but discards the
second. It represents no number in this convention. Terms denoting
the same number may have different normal forms, or no normal form
without arguments.

```text
I = S K K                 B = S (K S) K
W₀ = I                    W_(n+1) = S (K Wₙ)
B u →* S (K u)            W_(n+1) x y →* Wₙ (x y)
```

Induction proves that Wₙ represents n. With one argument the successor
is still an underapplied S. Given at least two, it passes the first
two as one argument to Wₙ. This also works for arbitrary representatives
inside B. The [general action theorem](number_contexts.md) applies
with first depth n+1 and pure answer `a₀ … aₙ`. In testing for a pure
answer, a marked occurrence of this number needs n+1 arguments and
then acts like I on the whole available stack. Any two implementations
are interchangeable for such tests.

Knowing which prefixes produce the required pure tree determines the
number. A success at one length persists at larger lengths by appending
the extra letters. Conversely, if the head was exposed sooner, those
extra letters could only be a separate trailing suffix. Removing the
suffix from a successful reading would give a success already at that
earlier exposure. Thus the least successful positive length, minus one,
is exactly our reading. If no length succeeds the value is undefined
in the finite convention.

## Some arithmetic is already there

Let m and n also stand for arbitrary representatives of their values.
Write ≃ for equality of the resulting numerical readings.

```text
m n       ≃ max(m−1, n)
B m       ≃ m+1
m I       ≃ max(m−1, 0)
B m n     ≃ max(m, n)
S I I m   ≃ m
```

For `m n` with r fresh arguments, m sees r+1 arguments and n sees r.
They require `r ≥ m` and `r ≥ n+1`. The least r is therefore
`max(m,n+1)`. The successor and the other identities follow at once.
The last one uses self-application. In particular application on this
carrier is total and idempotent. Its order matters. Applying 2 to 1
reads as 1, applying 1 to 2 reads as 2.

The **same** B computes multiplication on [Church numerals](../book/en/natural-numbers.md).
If a Church numeral U reads as n, `U B I` reduces to the literal normal
form Wₙ by substitution in its open action. There can be no uniform SK
conversion back. Shortening any waits preserves every existing pure
answer, since all previously enabled identity actions still see enough
arguments. In particular any total pure readout on waiting numbers is
constant, by comparison with the all-zero input. A conversion back
would yield different pure trees on appending f and x. Even a total
zero test returning one of two inert letters is impossible.

## Exact classification

Let H be any closed SK term with k numerical inputs. A point is in
its domain if `H W_(n₁) … W_(nₖ)` represents a finite number. The
definition is independent of the particular representatives.

**Theorem.** The domain can be empty. Otherwise there is a number c,
a subset J of input positions, an integer shift aᵢ ≤ c for each
i in J, and bounds uᵢ which are natural numbers or infinity. Exactly
the following partial functions occur.

```text
Domain          nᵢ ≤ uᵢ for every i
Output          max({c} ∪ {nᵢ + aᵢ | i in J})
Restriction     if c = 0 every bound is infinite
```

Omit any shifted input dominated by c on its whole allowed range.
After this convention the description of a nonempty map is unique.
The zero tuple gives c and the domain determines each bound. Drive
one coordinate alone high enough to exceed c if possible. The excess
over that input recovers its shift. A coordinate that can never lift
the result above c has been omitted.

### Deriving the formula from a single run

Assume some finite reading exists. Replacing all input delays by zero
preserves the successful pure tree at the supplied arity, hence there
is a reading at zero. Call it c. Use exactly c+1 fresh arguments there
and mark the inputs as identity atoms. Follow normal order, counting b,
the available arguments every time a marked input is reached.

There are two kinds of visits.

* **Before the first free head.** Appending t further letters to the
  original term adds t arguments at every such visit. The same redexes
  fire, with all the extra letters left at the end of the stack. At a
  visit to input i, the new wait nᵢ fits precisely if `nᵢ+1 ≤ b+t`.
* **Inside a child of that head.** Once the head is a free letter it
  cannot send new arguments down into its children. Every previous
  child is unchanged and the new children are just fresh letters.
  The condition at each original visit is `nᵢ+1 ≤ b`, independent of t.

These inequalities suffice because every successful marked rule leaves
the same application as the identity step. They are necessary because
the first missed visit leaves an underapplied combinator in a required
position. No smaller reading than c is possible, since it would also
work at the zero tuple.

The least `b−1` in the second group for each input is uᵢ. With no such
visit there is no bound. If c = 0 the zero answer is the single letter
a₀ and has no children at all. In the first group let bᵢ be the minimum
b for i. The least possible increase t is

```text
t = max({0} ∪ {nᵢ + 1 − bᵢ | there is a root visit to i})
```

Adding c gives the theorem with `aᵢ = c+1−bᵢ ≤ c`. In particular a
single additional argument serves **all** root visits at once.
Repeated uses of a variable do not add their waits.

### Realizing every description

Use W_c for the constant, repeated B or application to I for the
shifts, and binary B for maximum. Truncating negative intermediate
values at zero leaves the final answer unchanged. Call this total
program T. K as a constant result realizes the empty domain.

For a proper bound u define the following expression for guarding a
single child. In `Kᵘ z` the K applications are nested to the right.

```text
Guard(n,u,z) = n (Kᵘ z) I … I      with u copies of I
```

With no further arguments, this returns z for n ≤ u. If n > u, it
cannot expose a free head. Nest one such guard for each finite bound
around a fresh b to give g(b). The new program, with its number
arguments suppressed, is

```text
[a b] T a (g(b))
```

Use bracket abstraction without eta for those final two letters.
The positive floor c guarantees that the intended result will receive
at least two probes. No earlier probe can succeed. From two probes on,
T first exposes the initial letter with the guarded second letter as a
separate child, exactly as prescribed by its open action. This child
cannot borrow later arguments. It passes precisely on the stated
box. Finally abstract over the numerical inputs. This constructs a
finite witness for each description and completes both directions.

## What is lost and what survives

* A total operation is a maximum of a constant and shifted individual
  inputs. Increasing every input by one increases the result by at most
  one. Ordinary addition violates this immediately. Multiplication
  violates it along the diagonal as well.
* Minimum is impossible even though it satisfies that growth bound.
  Its value is zero on both coordinate axes, so neither coordinate
  could have an active shift. That would give zero also at (1,1).
* Every total operation preserves coordinatewise binary maximum. The
  converse needs care. For instance doubling preserves maximum but
  grows too fast.
* Returning zero **anywhere** forces c = 0 and hence totality. There
  is no analogous restriction on returning one. A shortest example
  of a nonempty proper domain over the alphabet S, K, m, n is
  `S B (K m)`, of seven leaves. On fresh x and y this reduces to
  `x (m y)`. Only m = 0 permits a numerical reading, which is 1.
  The six-leaf exclusion is checked below. Count an input occurrence
  as one leaf in this open syntax.

## Reading a program and building it again

Run Python in `research/`. In the kernel the two combinator atoms
are lowercase s and k. Use the imported constants to avoid confusion.
The names m and n below stand for numerical inputs.

```python
from waiting_numbers import B, I, Profile, analyze, app, classify

t = app(B, (B, "m"), ("n", I))
r = analyze(t, "mn", trace=True)
assert r.profile == Profile(1, (1, -1), (None, None))
assert r.profile(2, 8) == 7
assert classify(r.profile.program(), 2).profile == r.profile

p = Profile(1, (1, -1), (2, None))
assert p(2, 8) == 7 and p(3, 8) is None
assert classify(p.program(), 2).profile == p
```

The analyzer performs the all-zero calculation with an initially
empty list of probes. At a partial root it supplies just enough new
letters to proceed. Each earlier step remains the same with those
letters on the stack from the beginning. If a root visit occurred
when s letters had been supplied and b arguments were available,
its contribution to the shift is `s−b`, since later letters increase
both counts equally. The example sees 2 and 1 at the m visit, 2 and
3 at the n visit. Hence `max(1,m+1,n−1)`. The second example also
requires m ≤ 2.

At the first free head, the head must be the first probe and the
number of arguments must be one less than the number of supplied
probes. Each child must return the corresponding remaining letter
with no arguments. A mismatch cannot be repaired by appending
letters. A finite contradiction at zero proves an empty domain.
Nontermination is possible. An exhausted budget returns `unknown`
and no profile. The constructor, analyzer and external proofs play
separate roles. The emitted programs themselves use only S and K.

## Evidence and its limits

```sh
python3 -B research/check_waiting_numbers.py --all
SK_ENGINE=python python3 -B research/check_waiting_numbers.py --all
```

The opening, middle and final examples in the two lessons are checked.
Numeral variants through 16 include a spelling whose unused subterm
diverges, and direct abstraction through 5. A constructor test uses
floors 0 through 2, two shifts chosen independently from absent or
−2 through the floor, and two upper bounds chosen independently from
absent or 0 through 3 when the floor is positive. There are 1,541
descriptions and 497 distinct canonical profiles. Each emitted expression
and each closed abstraction analyzes back to its claimed profile.
Ordinary SK on the input square 0 through 5 gives 8,532 exact positive
reads and 9,360 finite negative checks through output 8.

The syntax census counts all ordered trees over S, K, m, n with one
through six leaves, including those ignoring one or both inputs.
It counts syntax before any reduction. At the all-zero input, charge
one step per S, K or marked identity rule. Within 128 steps the results
are as follows.

| Outcome | Trees |
|---|---:|
| Total, 95 distinct operations | 40,771 |
| Nonempty proper domain | 0 |
| Empty domain directly certified | 146,979 |
| No decision within the step bound | 46 |
| Total | 187,796 |

The 46 unresolved trees become eight distinct closed expressions
at zero. The [infinite-wait certificates](waiting_infinity.md) put
36 cases in the self-application family DD, four in CC, four in P
and two in Q. All eight expressions lack any finite reading, so the
46 have empty domain by monotonicity. **All nonempty domains in this
six-leaf census are total.**

Independently, on each of the 187,750 directly classified trees use
ordinary S and K on the input square 0 through 3, with a second spelling
for positive n. Check both the prescribed output and absence of an
earlier head for each positive case. In negative cases try seven probes,
which rules out readings 0 through 6 if the normal form is wrong.
With a limit of 256 steps per read both backends give 652,336 positive
matches and 2,351,664 such finite exclusions, with no remaining budget
stops in these replays. Finitely many negative probes alone cannot
prove an empty domain. That conclusion uses the head argument.
