# What if we also require associativity?

[Contents](README.md) · [Previous lesson](two-laws.md) · [中文](../zh/which-laws.md)

Keep the [two laws](two-laws.md) from the last lesson. Now ask for
one more thing. When we put three numbers together, both choices of
parentheses should give the same answer. This is **associativity**,
written `(x y) z ≈ x (y z)`. Which waiting numbers can we keep?

## Are two numbers enough?

We use our [waiting numbers](waiting.md). Every symbol here can be
expanded into a term using just S, K and parentheses.

```text
I = S K K           M = S S K
0 = I               ∞ = M (K M)
1 = S (K 0)         2 = S (K 1)
```

On putting two numbers together, reduce the wait on the left by one
and take the larger of that and the wait on the right. Start with just
0 and 1. After losing one step the left wait can never beat the right.
So **`x y ≈ y`**. With three numbers we get the last one, z, for
both choices of parentheses. Associativity holds.

Try adding 2. Set x to 2 and both y and z to 0.

```text
(2 0) 0  ≈  1 0  ≈  0
2 (0 0)  ≈  2 0  ≈  1
```

One counterexample suffices. The enlarged system fails our requirement.

## Try a different term in the third spot

Keep 0 and 1, and take ∞ as the third number. It can keep waiting
forever. One step less still leaves ∞. Whenever ∞ occurs, the result
is ∞. All old entries stay the same. Choose the row with the left input
and the column with the right input.

| Left ＼ Right | 0 | 1 | ∞ |
|---|---|---|---|
| **0** | 0 | 1 | ∞ |
| **1** | 0 | 1 | ∞ |
| **∞** | ∞ | ∞ | ∞ |

If ∞ occurs among three inputs, both bracketings give ∞. We already
checked the case without ∞. This proves associativity for the new
three-element system.

What happened to `x y ≈ y`? Set x to ∞ and y to 0. The left side
gives ∞ and the right gives 0. **Which laws we want to keep changes
which extensions we can use.** Requiring both associativity and
returning the right input would rule out this table.

## Can we handle all extra requirements at once?

Suppose a binary operation obeys the two laws from the last lesson.
Even if we have never seen its elements before, we can ask two questions.

1. How long a list of elements can we find that behave together exactly
   like the consecutive waiting numbers 0, 1, 2, …?
2. Can we find two different elements with one winning whenever it
   appears, like 0 and ∞ in the table above?

If the lengths have no upper bound, we can test laws on all the finite
waits. If there is a bound, the second question also checks whether
a letter appearing on only one side can matter. The answers settle
**every equation using only letters and application**, however long.

For example, associativity holds exactly when there is no triple
behaving like 0, 1, 2. The displayed counterexample proves one
direction. For the converse we can extract such a triple from any
failure of associativity. See the [small model construction](../../research/waiting_theories.md#chains).

[Replay in SK](../../research/check_waiting_theories.py) · [Decide extra laws and find smallest countermodels](../../research/waiting_theories.py)

<a id="let-sk-decide"></a>

## Give the question to an SK term

Which known laws would guarantee a new one? A below is associativity.
B says that appending three copies of z to x returns z. Our goal G
would do the same with just one z. A, B and G are local names for
equations.

```text
A    (x y) z ≈ x (y z)
B  ((x z) z) z ≈ z
G        x z ≈ z
```

As in the lesson on [proofs as inputs](two-laws.md#proof-as-input),
first record the syntax on both sides of each equation. Now supply
only the known equations and the goal, without proof steps or a list
of candidate numbers. The solver itself has 2,700 occurrences of S or K.

| Assume | Does G follow? | Solver result |
|---|---|---|
| A | No | Use 0 and ∞, giving x the value ∞ and z the value 0 |
| B | No | Use 0, 1 and 2, giving x the value 2 and z the value 0 |
| A and B | Yes | Both possible kinds of obstruction are ruled out |

We can feed the ∞ from the first row and the 2 from the second
directly into another SK term. It puts the number in place of x,
puts 0 in place of z, and evaluates both sides. The first pair of
answers is ∞ and 0, the second 1 and 0. We must also check that
**all inputs** in the indicated table satisfy the assumed law. In
the first table taking the maximum is associative. In the second,
even the longest wait is only 2. After appending three copies of z
the influence of x must have disappeared.

We can prove the last row by hand. Use A to change parentheses,
then collapse a repeated z. Do this twice.

```text
((x z) z) z  ≈  (x z) (z z)
             ≈  (x z) z
             ≈  x (z z)
             ≈  x z
```

B tells us that the initial expression equals z. Thus the final
`x z` equals z too. The solver's positive answer comes from a
classification of all possible counterexamples. The four moves
above are a separate derivation for the reader to check.

[SK definition](../../research/sk_consequence.py) · [Why no counterexample can escape](../../research/sk_consequence.md)

<a id="minimum-premises"></a>

## What changes when we add a premise?

A and B together gave us G. Dropping either one lets a counterexample
through. Now add a third premise C.

```text
C    x (y z) ≈ z
```

Replace y with z in C to obtain `x (z z) ≈ z`. Collapse the two copies
of z to get `x z ≈ z`. This time C suffices by itself. The old proof
is still valid, but it uses one more premise than we need.

Two SK terms take on this problem. The first picks both A and B
when given just those two. Given A, B and C, it picks C alone.
The second checks the selection independently, testing both that
the conclusion follows and that no smaller selection works. We are
counting **the number of extra premises**. Their lengths and the
number of computation steps are separate measures.

In fact, keep the [two starting laws](two-laws.md) and allow only
letters and application in each universal equation. **At most two
extra premises are needed for any equation that follows.** We need
to rule out at most two kinds of counterexample. One premise suffices
to rule out each kind. If the same premise rules out both, as C does
here, it is all we need.

[Why two always suffice](../../research/sk_premises.md) · [Selection](../../research/sk_premises.py) · [Independent checking](../../research/sk_certificate.py)

<a id="write-a-new-law"></a>

## Can we write one new law to replace both premises?

We already derived G from A and B. Now start with just G. It says
that joining two things always gives the one on the right. Apply
that rule to both sides of A and to the left side of B.

```text
(x y) z      ≈ z
 x (y z)     ≈ y z ≈ z
((x z) z) z  ≈ z
```

Both sides of A give z, and so does the left side of B. Keeping G
is enough to recover both laws. **Picking from the original list
takes two laws. Writing a new one takes just one.**

Count how many times two things are joined. A takes two joins on
each side. B takes three on the left and none on the right. That
makes seven in all. G takes just one. With no joins we could only
write laws like `x ≈ x` or `x ≈ z`. The first holds everywhere.
The second makes everything equal. G can hold on two distinct
objects and it fails in the table that takes the larger of two
values. Neither zero-join law could replace G.

An SK expression called SHRINK takes a list containing A and B and
writes a new list containing just G. A second expression, OPTIMAL,
checks that the two lists have the same consequences and that no
shorter list in this measure could do the job. We still keep
the [two starting laws](two-laws.md).

[The two programs](../../research/sk_law_compression.py) · [Why the answer is shortest and how to check it with fewer steps](../../research/sk_law_compression.md)
