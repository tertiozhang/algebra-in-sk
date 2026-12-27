# What a pure observation can remember about a Church numeral

[中文入门](../book/zh/reading-one.md) · [First example](../book/en/reading-one.md) · [Replay](number_contexts.py)

A closed SK term `U` writes the natural number n if `U f x` reduces to
`fⁿ x` on **fresh, distinct, inert** letters. Many different programs
have this reading. Can a higher-order program tell the writings apart?

Our observations demand an exact finite tree made only of free letters
and application. They include reading a numeral, returning a Boolean on
two open alternatives, and much more. A context may contain ordinary S,
K, free letters and any number of copies of the terms under study.
It may use them as operators. A residual S or K anywhere in the answer
disqualifies that answer. Divergence also gives no answer. A finite
timeout leaves the question open.

**Result.** For every fixed natural number other than one there is one
class under all these observations. For one there are exactly two,
ordered by inclusion of successful observations. If two writings of one
both give a pure answer in a context, the answers coincide. A context
can get an answer from one writing and no answer from the other.

This is about success with a specified answer. Syntax, contraction
counts, partial head observations and tests for particular SK normal
forms ask other questions. The proof below is an external mathematical
argument. The conversions near the end are themselves closed SK programs.

## A general action and the first exposed input

In a left-associated application, call the leftmost atom the head and
the ordered list of its current arguments the spine arguments.
Head reduction contracts K with at least two arguments or S with at
least three. Stop at a free head or an underapplied combinator.
For full normal order, subsequently visit the arguments left to right.
We use confluence and the fact that leftmost outermost reduction finds
a normal form whenever one exists. Both apply to SK with inert symbols
by orthogonality and left-normality. See [Klop, *Term Rewriting Systems*,
§§2.1–2.2, in particular Theorem 2.2.10](https://www.cs.tau.ac.il/~nachum/papers/klop.pdf#page=81).

Assume a closed U satisfies one open action

```text
U x₁ … xᵣ  →*  p
```

where r is positive, the letters are distinct and p is an application
tree of those letters alone. Repetition and omission in p are allowed.
Define **d** as the smallest prefix length for which head reduction
exposes a free head. This is well defined and lies in 1 through r.
Indeed, every head step on a shorter prefix is still the first step
with the remaining arguments appended. An infinite such path would
prevent the promised success. Closedness excludes depth zero.

Once the head is free, later arguments stay at the end as new, separate
arguments. Normalize the children of the head. Confluence now forces

```text
U x₁ … x_d  →*  q
p  =  q x_(d+1) … xᵣ
```

where q uses only the first d letters. For a shorter prefix the head
must instead stop at S or K with too few arguments. These head steps
remain valid under arbitrary substitutions for the prefix letters,
and reducing children cannot unlock the missing argument.

Thus possible depths form a whole interval. Starting at r, strip a last
argument `xᵣ` only if it is exactly that letter and occurs nowhere in
the remaining tree. Continue backwards as far as possible. The remaining
arity is the lower endpoint. Every intermediate depth is attained by
abstracting the first d letters from the corresponding q using
[bracket abstraction without the eta shortcut](book_replay.py).
Each individual abstraction is I, `K t` or `S u v`. Supplying a proper
prefix exposes the next such wrapper, whose head still waits even after
substituting earlier arguments. Supplying d arguments gives q. This
also proves that the endpoints describe actual closed terms.

## Why one integer per action suffices in arbitrary contexts

Label the inserted implementations, so they can be tracked even after
copying. Replace a labelled U by an atom with one rule

```text
U a₁ … a_d  ↦  q[a₁,…,a_d]
```

Keep any further arguments in place. Use head reduction, then descend
only under free heads. Reaching an underapplied atom or an underapplied
S or K in such a required position rules out a pure result. This
abstract run has a given pure answer **if and only if** the original
program does.

*From the abstract run to SK.* Every use of the rule expands to a
finite ordinary reduction by substitution into the open action at d.
Reductions inside copies are allowed independently. A finite successful
run therefore has a literal SK realization.

*From SK to the abstract run.* The point requiring care is that a
real implementation might pass a partly evaluated argument onwards,
where it might be erased without ever normalizing. Follow a successful
leftmost outermost run, keeping the following annotations for its
projection.

1. Ordinary applications and S, K, free letters project to themselves
   recursively. A labelled term projects to its atom. Keep an additional
   kind of annotation for a suspended open expression E with an environment
   of annotated arguments. E has a known pure normal form Q in its
   formal letters. The real term is E with the real arguments inserted.
   Its projection is Q with the projected arguments inserted. This
   annotation requires no evaluation of the actual arguments.
2. Ordinary head steps commute with projection, including copying and
   erasure. At a demanded labelled head there must be at least d
   arguments. Otherwise the partial combinator head proved above
   prevents success. With enough arguments run the **open** head steps
   of `U x₁ … x_d` up to the first free head, with the arguments
   substituted. They still follow normal order, since all contracted
   heads before the exposed letter are fixed combinators. This takes
   at least one real step. If the exposed expression is
   `xⱼ E₁ … Eₛ`, each E has a pure normal form given by the corresponding
   subtree of q. Continue with the actual j-th argument and the
   suspended children. Projecting this change performs exactly the
   one abstract rule.
3. When a suspended E is demanded as a head, expose its open head by
   the same procedure. The projected term is unchanged. This exposure
   may take zero steps if E already starts with a formal letter.
   Such bookkeeping cannot run forever. Recursively count one for each
   zero-step exposure, plus the count for its selected argument and
   its suspended child expressions, adding counts across applications.
   Stop the count at ordinary atoms, labelled terms and suspensions
   needing a real step. It is finite by nesting of environments and,
   within one environment, descent to proper subtrees of E. Each
   zero-step exposure reduces it.
4. At a free head the argument count is fixed. Apply the same reasoning
   in order to each required child. No reduction inside a discarded
   argument has been assumed. The finite successful real computation
   thus projects to a finite abstract computation with the same pure
   result.

For implementations of **the same action**, decreasing d preserves
every successful pure answer. In fact, on a stack long enough for both
rules the resulting application trees are identical, by the suffix
formula. A strictly smaller depth succeeds on its own fresh prefix
where the larger one cannot. This proves the exact order, including
contexts that use several implementations more than once.

This gives an [exact classification for a family of simultaneous equations](action_laws.md).

## The exceptional Church numeral

In `fⁿ x` the trailing x can be stripped exactly when n is one.
Zero returns x itself. For n at least two, the final argument is the
whole subtree `fⁿ⁻¹ x`. Hence d is 2 except at one, where it is 1 or 2.

```text
I = S K K           Z = K I       B = S (K S) K
N = S B             R = S K       J = S R
I f →* f            J f x →* f x
N Z f →* S (K f) I                N Z f x →* f x
```

I is early. Both J and `N Z` are late. Putting K on the left gives a
number-reading context which succeeds only for the early class, since
`K U f x → U x`. Compare the two additions `1 + 1` and the two factors
of `1 × 1`. All four independent choices of spelling from I and `N Z`
in each expression return the expected result.

Even normalizing a partial application can be too much work. Set

```text
D = S I I
Loop = S (K D) (K D)
V = N (S (K R) Loop)
V f →* S (K f) (R (Loop f))
V f x →* f x
```

V is a closed normal form of 26 leaves. Its two-input read takes nine
ordinary leftmost outermost steps. The one-input term has **no** normal
form. In the displayed reduct the partial S heads cannot discard the
child `Loop f`, which reduces to `D D`. The head path of
`D (Iᵐ D)` reaches `D (Iᵐ⁺¹ D)` for every m starting at zero. Here
`Iᵐ D` means m nested applications of I to D. Leftmost normalization
and confluence give the claim. The separate 128-step timeout in the
script supplies no proof of it.

## Two closed conversions

We can test a context against **all** writings of n by handing it one
latest representative. To test whether **some** writing succeeds we
can hand it one earliest representative. This does not decide whether
either computation terminates. For a context using several copies,
abstract the context once over a single input.

Use [the predecessor state transition](number_steps.py) with a new seed.
Brackets below use [SK abstraction](clock_bit.py) with the eta shortcut.
The names in each formula have fixed SK definitions.

```text
T = S (K (S I)) K           T a g →* g a
H = S (K T) (T N)           H p g →* g (p N)
Seed = S (S (S (S S)) K) (K Z)
Seed x →* x (K x) Z (x Z)
Seed I →* Z                 Seed N →* I

Late  = [n] n N Z           All  = [c n] c (Late n)
Early = [n] n H Seed I      Some = [c n] c (Early n)
```

Late gives the literal normal form `Nⁿ Z` on every representative of n.
Early gives Z for zero, and `Nⁿ⁻¹ I` for positive n. Indeed, after
substitution of the open numeral action, the states are `Hⁿ Seed`.
At zero we read `Seed I`. For n positive the first use of H with
final I asks the preceding state for N. Each remaining H contributes
one outer N, ending at `Seed N`. All these outputs are normal forms.
Their exposure depths follow from the definition of N and the two
prefix tests. Late and Early have 16 and 44 leaves respectively.

The two seed equations were specified by hand. The shared-hole search
[refine](require_idempotence.py) filled in the seed over closed normal
forms of at most 11 leaves. With 48 symbolic steps per demand it visited
20,111 partial states and cut 8,906 of them. Of 8,796 completed terms,
ordinary replay at 128 steps per equation rejected 3,917, left 4,878
unresolved and verified the printed seed. This is a witness, with no
uniqueness or minimality claim.

<a id="six-pairs"></a>

## Revisiting the six pairs that defeated Boolean tests

The old [choice experiment](choice_depth.md) identified six pairs
which cannot be split into opposite Boolean answers. In its table order,
the first common open actions have the following depths.

| Pair | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Left | 1 | 3 | 3 | 4 | 2 | 2 |
| Right | 2 | 3 | 3 | 4 | 2 | 3 |

For pairs 2 through 5 every pure observation agrees, **including**
whether a pure answer is available. For pairs 1 and 6, the shorter
prefix distinguishes availability in one direction. A total two-valued
classifier still cannot distinguish either pair.

## Reproduction

```sh
python3 -B research/number_contexts.py
python3 -B research/number_contexts.py --all
SK_ENGINE=python python3 -B research/number_contexts.py --all
```

The short run replays the first block in both lessons, the seed actions,
the conversions through 32, and small enumerations. The full run also
recovers the six pairs, synthesizes the seed and counts **raw ordered
trees**, including reducible terms. Budgets apply separately to each
read, with normal forms checked at the exact limit.

| Closed trees of at most 10 leaves | Count at 64 steps |
|---|---:|
| Zero, depth 2 | 377,727 |
| One, depth 1 | 466,498 |
| One, depth 2 | 107,867 |
| Two, depth 2 | 382 |
| Three, depth 2 | 1 |
| Other normal form | 4,865,690 |
| Unknown | 22,641 |
| Total | 5,840,806 |

A second census uses the alphabet S, K, h up to seven leaves, requiring
at least one h and allowing repeated occurrences. Substitute I throughout
or `N Z` throughout, append f and x and try to read a numeral.

| Result | Contexts at 64 steps |
|---|---:|
| Same numeral | 59,754 |
| Early only | 15,967 |
| Neither gives a numeral | 225,914 |
| At least one unknown | 1,406 |
| Total | 303,041 |

The shortest observed distinction is `K h`. The counts are checks of
finite cases. The unbounded conclusion uses the action argument above.
