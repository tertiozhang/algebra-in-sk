[Contents](README.md) · [中文](../zh/extending-waits.md) · [How to read a wait](waiting.md)

# If every finite input agrees, what about ∞?

Keep `I = S K K` and `B = S (K S) K`. The letter m stands for the SK spelling of a number. Start with two expressions.

| Name | Expansion |
|---|---|
| U(m) | `S B (K m)` |
| V(m) | `m (S B (K m))` |

V puts one more m in front of U. First give U two letters.

```text
S B (K m) x y → B x (K m x) y →* x (K m x y) → x (m y)
```

The first letter x has appeared. To read 1, we still need the expression `m y` in parentheses to return y.

## Start with finite numbers

Zero is I. Substitute it into both expressions.

```text
S B (K I) x y →* x (I y) →* x y
I (S B (K I)) x y →* S B (K I) x y →* x y
```

Both read as 1. For any positive number, `m y` needs at least one more argument. Giving the whole expression a z leaves us with `x (m y) z`. The z cannot reach inside the parentheses. U has no reading, however many more letters we give it.

As long as the leading m of V waits for finitely many arguments, we can supply enough letters for m to return U and those letters in order. We then meet the same obstacle. The two expressions agree on every finite number, including where both readings are undefined.

## Change just the input

Take `M = S S K` and `P = M (K M)`. In the previous lesson we saw that `P t` can return to P for any t. Read a wait that never exposes an input as ∞ and substitute P.

```text
S B (K P) x y →* x (P y) →* x P
P (S B (K P)) →* P
```

In the first line x has appeared, ruling out an infinite wait. Yet `x P` cannot return `x y`, so the reading is undefined. In the second line P absorbs the entire U and keeps waiting.

| Input | Reading of U | Reading of V |
|---|---|---|
| 0 | 1 | 1 |
| Any positive integer | Undefined | Undefined |
| ∞ | Undefined | ∞ |

Each undefined reading has a reason. Running out of steps would leave the answer unknown.

A search grouped expressions by their behavior on all finite inputs and found this pair. Counting each S, K and m once, their sizes are 7 and 8. No shorter pair works if at least one finite input must give a number. In fact, if both expressions return the same number on **every** finite input, adding this ∞ can never separate them. The row for positive integers matters.

[General proof](../../research/waiting_extensions.md) · [Search for a smallest pair](../../research/unary_census.py) · [Replay](../../research/check_waiting_extensions.py)

[Next lesson · Are two laws enough?](two-laws.md)
