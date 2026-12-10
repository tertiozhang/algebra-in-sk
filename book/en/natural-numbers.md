[Contents](README.md) · [中文](../zh/natural-numbers.md) · [Try the calculator](https://tertiozhang.github.io/algebra-in-sk/#numbers)

# Start with natural numbers

Put your finger on a square called `x`. Let `f` mean “move one square to the right.” Read each result from the inside out. Start at `x` and move once for each `f` you pass.

```text
0 f x →* x
1 f x →* f x
2 f x →* f (f x)
```

Try a different action, such as clapping. The counts stay the same. **In this representation a natural number tells you how many times to repeat an action.** These expressions are called Church numerals. We start counting at zero.

## What the symbols stand for

`u v` gives `v` to `u`. Read `u v w` as `(u v) w`. We use `:=` to name the expression on the right. A single step is written `→` and zero or more steps are written `→*`. There are just two basic rules.

```text
K a b   → a
S a b c → a c (b c)
```

The letters `a`, `b` and `c` are places where any expression can go. The left column defines names. The right column shows what happens when you supply inputs.

| Definition | What happens |
| --- | --- |
| `I := S K K` | `I x →* x` returns the input |
| `B := S (K S) K` | `B g h x →* g (h x)` does h first, then g |
| `N := S B` | `N n f x →* f (n f x)` takes one more step |
| `A := B S (B B)` | `A m n f x →* m f (n f x)` joins two counts |

```text
0 := K I      1 := I      2 := N 1      3 := N 2      …
m + n := A m n            m × n := B m n
```

For example, expanding every name in `2` gives `S (S (K S) K) (S K K)`. To read the number, give it `f` and `x`. Check a few short calculations first.

```text
S K K x → K x (K x) → x
0 f x   = K I f x → I x →* x
1 f x   = I f x →* f x
N 0 f x →* f (0 f x) →* f x
```

How can `N 0` and `I` both represent one? Keep `f` and `x` as distinct placeholders and use only the S and K rules. If both results have the same number of applications of `f` around `x`, we read them as the same natural number. Here each result has exactly one.

## Two calculations with the same numbers

```text
2 + 3 := A 2 3
A 2 3 f x →* 2 f (3 f x)
          →* 2 f (f (f (f x)))
          →* f (f (f (f (f x))))

2 × 3 := B 2 3
B 2 3 f x →* 2 (3 f) x
          →* 3 f (3 f x)
          →* f (f (f (f (f (f x)))))
```

First walk three squares and then two more. You reach five. Now treat “walk three squares” as a single action. Repeat it twice and you reach six. **The very same `B` that composes actions also multiplies these numbers.**

## Why it works for other numbers

<details>
<summary>Follow the derivations for successor, addition and multiplication</summary>

```text
B g h x →* S (K g) h x →* g (h x)

N n f x →* B f (n f) x →* f (n f x)

A m n f x →* S (B B m) n f x
          →* B B m f (n f) x
          →* B (m f) (n f) x
          →* m f (n f x)

B m n f x →* m (n f) x
```

The derivation leaves `m` and `n` unspecified. Zero gives no applications of `f`. Each use of `N` adds one, so this construction gives a term for every natural number. For any two such counts, `m f (n f x)` joins the two batches and `m (n f) x` repeats a batch of n actions m times. This includes the cases where either count is zero.

</details>

[Try setting the second number to zero](https://tertiozhang.github.io/algebra-in-sk/#numbers). How many applications of `f` survive addition? What about multiplication? The calculator offers inputs from 0 to 5 to keep the examples small. Open “Expand into S and K” to check each step.

[Continue to Lesson 8](08-counting.md) to give one number to another. That lesson builds a different addition term by bracket abstraction. Both terms give `m f (n f x)`.
