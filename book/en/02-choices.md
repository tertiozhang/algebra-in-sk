[Contents](README.md) · [中文](../zh/02-choices.md)

# Lesson 2 · Choosing the right-hand item

**Start with three short names.** `L := K`, `R := S K`, `I := S K K`. The sign `:=` gives a name to the expression on the right. The arrow `→*` allows any finite number of basic steps, including zero.

```text
L x y →* x
R x y →* y
I x →* x
R L I →* I
```

To get the last line, replace x by L and y by I throughout the second line, including the y on the right. R has a fixed spelling. The variables x and y can change. **Selection** depends on position alone. Even an operator can be selected. Now let us check why these names work.

K always chooses the left item. Can we build a right-hand choice using only S and K?

## The second and last basic rule

```text
S f g x → f x (g x)
```

Circle the three inputs. The first, f, receives x. The second, g, receives a copy of that same x. Give the entire package `(g x)` to `f x`.

In the middle expression below, circle both copies of `K S` in red. They came from one input.

```text
S K K (K S) → K (K S) (K (K S)) → K S
```

One move by the S rule is called a **reduction**. A move by the K rule is also a reduction. We now have all the basic rules. If any part of an expression matches a rule, we can keep going. When no part can be rewritten, the expression is in **normal form**. For example, `K S` is already in normal form because K is still waiting for another input.

## Get S to choose the right item

Give S a K first, then two items x and y.

```text
S K x y
→ K y (x y)
→ y
```

Match this with the S rule. Here f is K, g is x, and the last input is y. In the second step K discards `(x y)`. We never have to find out whether the calculation inside would finish.

Give three familiar expressions short names. Read `:=` as “the name on the left stands for the expression on the right.” The arrow `→*` allows any finite number of steps, including no steps.

| Name | Spelling | What happens with inputs |
|---|---|---|
| L, choose left | `L := K` | `L x y →* x` |
| R, choose right | `R := S K` | `R x y →* y` |
| I, give the input back | `I := S K K` | `I x →* x` |

Check the last row yourself. `S K K x → K x (K x) → x`. Expand `R K` and you get the same `S K K`. You can read it as R waiting for its second item or as I ready to return its input.

Expand all the short names. An expression built entirely from S, K and application, with no small letters left to fill in, is a **closed term**. The closed terms we use to combine inputs are also called **combinators**. L, R and I are examples.

## A choice can itself be chosen

```text
L R L →* R
(L R L) moon sun →* R moon sun →* sun
```

The first line returns an action. The second puts it to work. A term can be an input in one place and receive inputs somewhere else. We call a term an **operator** when it takes inputs and produces a result.

## Try it

1. Write out the two steps of `S K S K`.
2. What does `(R K S) K K K` select first? What happens next?
3. A reader writes `S f g x` as `f x g x` after one step. Which grouping went missing?

<details><summary>Check your reasoning</summary>

1. `S K S K → K K (S K) → K`.
2. `R K S →* S`, leaving `S K K K →* K`.
3. It should be `(f x) (g x)`. Without the parentheses on the right we read `((f x) g) x`. The final x goes to a different recipient.

</details>

---

← [Reading an expression](01-reading.md)　 · 　[Keeping two things together](03-pairs.md) →
