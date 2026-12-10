[Contents](README.md) · [中文](../zh/06-groups.md)

# Lesson 6 · When actions become objects

**Pass one action to another.** Let `B := S (K S) K` and `N := C[R,L]`. Use the first line as a shortcut, then see what it says about flipping a card.

```text
B f g x →* f (g x)
N L →* R
N R →* L
B N N L →* L
B N N R →* R
```

Take both f and g to be N. Then `B N N L` reduces to `N (N L)`. Work from the inside, first `N L →* R`, then `N R →* L`. Starting at R reverses these two moves. Joining actions is called **composition**. Being able to undo an action is one of the group properties we will check below.

Write L on one side of a piece of paper and R on the other. Allow two actions.

- Stay. Leave the paper as it is. The term I does this.
- Flip. Turn the paper over. The term `N := C[R,L]` from Lesson 3 does this.

Flip once, then flip again. The paper in your hand has just told you something about **combining two actions**.

## When are two actions the same?

In this lesson we observe two starting states. Two programs count as the same action if they agree when started at L and also agree when started at R. Write `≈` for this agreement. Each program must send both starting states back to L or R.

| Action | Start at L | Start at R |
|---|---|---|
| I | L | R |
| N | R | L |
| Flip twice | L | R |

Flipping twice and staying are the same action. Their programs may be spelled differently. If we change which starting states are allowed, we must check again.

## Put the actions themselves in a table

Write `f ∘ g` for doing g first, then f. Why read the right side first? Put in a starting state x and you see `f (g x)`. The action g takes x directly. Joining actions this way is called **composition**.

We can write the joining operation itself as a fixed SK term.

```text
B := S (K S) K

B f g x
→ K S f (K f) g x
→ S (K f) g x
→ K f x (g x)
→ f (g x)
```

So `B N N` can take a further input. It satisfies `B N N ≈ I`. Replace f by another program that agrees with it on both starting states. The result stays the same because g can only return one of those two states. Replacing g by an equivalent program works too. This lets us use just the names of actions in the table.

| ∘ | I | N |
|---|---|---|
| I | I | N |
| N | N | I |

For example, the second row and first column give `N ∘ I`. Stay first, then flip.

## When do we have a group?

A collection of actions with an operation satisfying the following requirements is an example of a **group**. Requirements we adopt as part of a definition are called **axioms**. For a particular example, we must check every one.

1. **Closure.** Every entry in the table is still I or N.
2. **Associativity.** Grouping three actions either way gives the same result. Both `(f ∘ g) ∘ h` and `f ∘ (g ∘ h)` send any starting state x to `f (g (h x))`.
3. **Identity.** Putting I on either side leaves the other action unchanged. Read the first row and first column.
4. **Inverses.** Each action has a partner that restores I in both orders. I can be its own partner, and so can N.

This group has two members. By turning a piece of paper over you have reconstructed a **group of order two**. Here “order” counts how many members belong to the group.

## Try it

1. Which action is three flips? Give the results for both starting states.
2. Add an action `D := K L` that always leaves L facing up. Can it have an inverse? Try any action that sees only the current side of the paper.
3. Someone says the table is wrong because `B N N` and I have different spellings. Where did their choice differ from ours?

<details><summary>Check your reasoning</summary>

1. It is N. L goes to R and R goes to L. We can skip the first two flips together.
2. No. D sends both L and R to L. The next action sees the same L in both cases and cannot restore two different starting states.
3. They compared spellings. Our table compares results on both starting states. Both questions make sense once we specify which one we mean.

</details>

---

← [Building an operator from a requirement](05-making.md)　 · 　[A finite expression with no last entry](07-infinity.md) →
