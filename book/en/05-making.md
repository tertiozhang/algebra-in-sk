[Contents](README.md) · [中文](../zh/05-making.md)

# Lesson 5 · Building an operator from a requirement

**Check a splice by reading its slots.** Here `J p q` means the same operation as `p ⋆ q` in the previous lesson.

```text
J p q →* C[p L,q R]
J p q L →* p L
J p q R →* q R
```

The second line says that reading the first slot after a splice gives the first slot of the left input. Restore the missing box to see why, `J p q L →* C[p L,q R] L →* p L`. The third line works the same way. Reading a designated slot is called a **projection**. We can check both relationships while p and q are still variables.

Now read the first line backwards. How can we build J from the requirement on the right?

`p L` reads the color of the first card. `q R` reads the shape of the second. Each slot of a pair can hold an expression still waiting to be evaluated.

## Turn a blank into an input

Write `x K` on paper. We want something that takes any x and puts it into that blank. Write `[x](x K)` for the instruction “build an operator that accepts x and produces this expression.” These brackets come before the expression. The brackets in `C[ , ]` hold the contents of a box.

Use the first applicable row, reading from the top.

| What is on the paper | What to build | Why it works when given x |
|---|---|---|
| Just x | `[x]x := I` | Return the input |
| A term u containing no x | `[x]u := K u` | Discard the input and keep u |
| Otherwise split the outer application into f and g | `[x](f g) := S ([x]f) ([x]g)` | S sends the same input to both sides |

This method is called **bracket abstraction**. Each piece we have left to process is smaller than the expression we split, so we eventually reach the first two rows. The operator we build can still be quite long.

```text
[x](x K)
= S ([x]x) ([x]K)
= S I (K K)
```

Test the result with S as an actual input.

```text
S I (K K) S → I S (K K S) →* S K
```

## Handle two blanks in turn

```text
J := [p]([q](C[p L, q R]))
```

Expand C, L, R and I first. Follow the table for the inner q, treating p as a fixed symbol for now. Then process p. Only S, K and application remain. When we run the result, we give it p first, then q, and get the expression we wanted. The third row ensures that every occurrence of a particular blank receives the same input.

Give J the red circle and the blue square.

```text
J C[L,L] C[R,R]
→* C[C[L,L] L, C[R,R] R]
→* C[L,R]
```

We have turned a manual instruction into a term that runs. If our aim is to splice cards, one working expression suffices. Finding the shortest one would require comparing alternatives.

## Can we rule out an unfinished term?

Start a fresh problem. Find an F and a fixed card e such that `F x e →* x` for every card x. We call e a **right identity** because putting it on the right leaves the left item unchanged. The splice itself might fail this new requirement.

Suppose we have only written `F = K □`. The box can hold any one fixed term. Try a red circle and a blue square.

```text
K □ red-circle e → □ e
K □ blue-square e → □ e
```

The same expression remains in both cases, yet we need two different cards back. The same deterministic procedure for reading a card cannot give two different answers here. We can cross out this whole family of candidates. This is **pruning**. A calculation that simply runs out of time has an unknown outcome.

## Try it

1. Build `[x](x x)` with the table, then give it K.
2. Would L work for the right identity problem?
3. If F must be the splice from Lesson 4, can any one card be a right identity for every card?

<details><summary>Check your reasoning</summary>

1. `S I I`. Substitution gives `S I I K → I K (I K) →* K K`.
2. Yes. `L x e →* x` works for any fixed e. The problem only asked for the condition on the right.
3. No. The shape always comes from e. Preserving a red circle requires a circle. Preserving a red square requires a square. No one card does both.

</details>

---

← [The laws two choices share](04-laws.md)　 · 　[When actions become objects](06-groups.md) →
