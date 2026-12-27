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
