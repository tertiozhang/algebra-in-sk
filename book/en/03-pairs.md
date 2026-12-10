[Contents](README.md) · [中文](../zh/03-pairs.md)

# Lesson 3 · Keeping two things together

**Read a box first.** In `C[u,v]`, put u in the first slot and v in the second. Give the box a question q.

```text
C[u,v] q →* q u v
C[u,v] L →* u
C[u,v] R →* v
```

Take q to be R in the first line. This gives `R u v`. Apply the right-hand choice from Lesson 2 and v remains. Use L instead and you get u. These two independent readings let the expression represent an **ordered pair**. We will now check the first line by expanding C into S and K.

Put the color red and the shape circle into a box. Ask for the color and out comes red. Ask for the shape and out comes a circle. How can we build that box with S and K?

Let u be red and v a circle. The box can pass both to q and leave the choice to q. How do we build that action?

## Work backward from the result

The grouping of `q u v` is `(q u) v`. S can send q to both sides. The right side should always return v, so use `K v`. The left needs `q u`. A second S will do the job.

```text
S I (K u) q
→ I q (K u q)
→* q u
```

Put the two sides together. The brackets and comma remind us where to fill in u and v.

```text
C[u,v] := S (S I (K u)) (K v)
```

Check it step by step. In the second line the outer S has already handed q to both sides.

```text
C[u,v] q
→ (S I (K u) q) (K v q)
→* (q u) (K v q)
→ q u v
```

Expanding a name costs no reduction step. This gives us both readings we wanted. A box that remembers which item came first is called an **ordered pair**.

## Four cards from two symbols

Keep color in the first slot and shape in the second. Each slot has two possibilities. Let L and R also serve as contents.

| Card | Expression | Ask L for color | Ask R for shape |
|---|---|---|---|
| Red circle | `C[L,L]` | L (red) | L (circle) |
| Red square | `C[L,R]` | L (red) | R (square) |
| Blue circle | `C[R,L]` | R (blue) | L (circle) |
| Blue square | `C[R,R]` | R (blue) | R (square) |

Read across a row. For example, `C[R,L] R →* R R L →* L`. In the second slot L means circle. Elsewhere the same L may mean red or act as a question.

## Try it

1. A card returns R when asked L and R when asked R. Which card is it?
2. Let `N := C[R,L]`. Work out `N L` and `N R`. Why might we call N a flip?
3. What does `C[C[L,R],R] L R` finally return? Sketch two nested boxes first.

<details><summary>Check your reasoning</summary>

1. Both slots hold R. It is the blue square.
2. `N L →* L R L →* R` and `N R →* R R L →* L`. On the two inputs L and R, N always returns the other one.
3. `C[C[L,R],R] L R →* C[L,R] R →* R`. Open the first slot of the outer box, then the second slot of the inner one.

</details>

---

← [Choosing the right-hand item](02-choices.md)　 · 　[The laws two choices share](04-laws.md) →
