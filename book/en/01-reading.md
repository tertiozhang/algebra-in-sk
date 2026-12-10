[Contents](README.md) · [中文](../zh/01-reading.md)

# Lesson 1 · Reading an expression

**Start with a calculation.** Think of x and y as cards. Read `→` as “take one step.” K takes two items and keeps the first. In the second line the entire group in parentheses is the first item.

```text
K x y → x
K (K x y) z → K x y → x
```

Put a moon in place of x, a sun in place of y and a star in place of z. The second line takes two steps to reach the moon. Change the cards and see which positions determine the result. We call x, y and z **variables**. They let one line describe many calculations.

Put two cards on a table, a moon on the left and a sun on the right. Ask a friend to follow one instruction.

> When you see K, take the next two items. Keep the first and discard the second.

Here is a short record of the move.

```text
K moon sun → moon
```

Read the arrow as “rewrite in one step.” You need no arithmetic. All you have to find is the pair of items that K receives.

## What counts as one item?

Cover the inside of the parentheses with your finger. In `K (K moon sun) star`, the outer K receives the whole package `(K moon sun)` first and the star second. One possible route is

```text
K (K moon sun) star
→ K moon sun
→ moon
```

You can also make the first move inside the package.

```text
K (K moon sun) star
→ K moon star
→ moon
```

The two routes meet here. One example cannot tell us whether every computation stops.

## Spaces and parentheses

A complete piece of writing in our game is an **expression**, also called a **term**. We write `f x` to give x to f. This move is called **application**. When several items appear in a row, group the left pair first.

```text
K moon sun      means ((K moon) sun)
K (moon sun)    means (K (moon sun))
```

The first line gives K two items. The second gives K just one, so K is still waiting. Parentheses tell us how to group items. Where we make the first move depends on which parts already match a rule.

## Take away the pictures

The moon and sun are practice labels. Our game needs just two basic symbols, `S` and `K`, and a way to put two terms together. Parentheses make the grouping visible. Let x and y stand for any two terms. Here is our first rule.

```text
K x y → x
```

Within one rule, every occurrence of the same small letter stands for the same whole term. Put `S K` in place of x and `K` in place of y. We get `K (S K) K → S K`. The small letters are places for us to fill in.

**Check yourself**　Can you point to both inputs of K before making a move?

## Try it

1. What remains after one step of `K K S`?
2. Can you use the K rule anywhere in `K (K S)`?
3. In `K K S S`, what happens to the last S?

<details><summary>Check your reasoning</summary>

1. `K K S → K`. We kept the second symbol, which happens to be another K.
2. Each K has only one input. Neither has the two it needs.
3. Group it as `(K K S) S`. Rewrite the part in parentheses to get `K S`. The last S waited outside all along.

</details>

---

[Choosing the right-hand item](02-choices.md) →
