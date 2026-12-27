[Contents](README.md) · [中文](../zh/reading-one.md) · [Start with natural numbers](natural-numbers.md)

# Two ways to write one, one operator to try

Recall `I := S K K`, `0 := K I`, `B := S (K S) K` and successor `N := S B`. Give a numeral two inputs `f` and `x`. Count the layers of `f` around `x`.

```text
I f x →* f x
S B 0 f x →* f x
K I f x → I x →* x
K (S B 0) f x → S B 0 x →* S (K x) I
```

Both of the first two lines read as one. Now put the same `K` on their left. Line three reads as zero. Line four leaves an `S` with two arguments waiting for a third, and nothing inside it can take a step. We cannot read a number from this result.

## What makes one special?

The `K` discards `f`, so each spelling gets only one input, `x`. The first spelling `I` can already hand that input back. The second, `N 0`, needs one more.

Think of a program for two. It must give the outer `f` the entire expression `f x` as **one argument**. Suppose that, after receiving just `f`, it has already exposed `f` on the far left. The next input `x` would then stay separate at the very end. Our letter `f` has no rule to pull that `x` inside the parentheses. So we could never get `f (f x)`. The same argument works for three and up. Zero must return `x` itself, so it must also wait for `x`.

Now allow any SK program to use the numeral many times, even as an operator. Count a result as successful only if it consists entirely of free letters and applications. Under this convention **all spellings of a given number are interchangeable for zero, two, three and up**. For one we need one extra fact. Does the program already return its first input when given that input alone? The [general proof](../../research/number_contexts.md) explains why copying and discarding preserve this test.

## Try it

Replace the outer `K` above by `B I` and supply two inputs again. Can we now read a number in both cases?

<details>
<summary>Show the answer</summary>

`B I u f x →* I (u f) x →* u f x`. Substituting `I` and `N 0` for `u` gives one both times. Although `u f` appears in parentheses, an `x` is still waiting outside. There is no need to finish the inner calculation on its own.

</details>

[Replay both editions of the four lines](../../research/number_contexts.py)
