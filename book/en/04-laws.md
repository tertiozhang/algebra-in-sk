[Contents](README.md) · [中文](../zh/04-laws.md)

# Lesson 4 · The laws two choices share

**Splice twice.** The notation `p ⋆ q` gives p and q to a splice operator J. In the first line, keep the first slot on the left and the second slot on the right. We build J in the next lesson.

```text
C[u,v] ⋆ C[w,z] →* C[u,z]
(C[u,v] ⋆ C[w,z]) ⋆ C[a,b] →* C[u,b]
C[u,v] ⋆ (C[w,z] ⋆ C[a,b]) →* C[u,b]
```

Cover the answers to the last two lines. The parentheses in the second line give `C[u,z]` first. Those in the third line give `C[w,b]` first. The intermediate results differ, yet both routes end at `C[u,b]`. Agreement after regrouping, with the order unchanged, is called **associativity**. The six variables can hold arbitrary contents. Try colors and shapes next.

Put a red circle beside a blue square. Make a new card by taking the color from the left card and the shape from the right. Guess the result before looking at the picture.

![The red circle supplies the color and the blue square supplies the shape, giving a red square](../../docs/splice.svg)

The red square differs from both inputs. Yet several laws make this operation look a lot like choosing the left card every time or choosing the right card every time.

## Read an operation table

A **set** is a collection of things we agree to consider. Our set contains a red circle, a red square, a blue circle and a blue square. A rule that takes two cards and gives one definite card back is a **binary operation**. The word “binary” counts the inputs.

Write the splice as `x ⋆ y`. The card x on the left picks a row. The card y on the right picks a column. Read the entry where they meet.

| ⋆ | Red circle | Red square | Blue circle | Blue square |
|---|---|---|---|---|
| Red circle | Red circle | Red square | Red circle | Red square |
| Red square | Red circle | Red square | Red circle | Red square |
| Blue circle | Blue circle | Blue square | Blue circle | Blue square |
| Blue square | Blue circle | Blue square | Blue circle | Blue square |

Every entry belongs to the set we started with. We say the set is **closed** under splicing. We can feed a result straight back into another splice.

## From checking examples to proving a law

`Red circle ⋆ Red circle = Red circle`. Here the equals sign means the two cards agree in both color and shape. Could we replace the red circle with any card?

Imagine a card x face down. Use it on both sides. The color comes from that card and so does the shape. Whatever we see when we turn it over, `x ⋆ x = x`. This property is called **idempotence**.

Take three cards x, y and z face down. Parentheses tell us which pair to splice first.

| Expression | Final color from | Final shape from |
|---|---|---|
| `(x ⋆ y) ⋆ z` | x | z |
| `x ⋆ (y ⋆ z)` | x | z |
| `x ⋆ z` | x | z |

All three results agree. The agreement of the first two is called **associativity**. The third row tells us something stronger. We can leave out the middle card entirely. The argument works for any collection of colors and shapes as long as every combination is available. This structure is called a **rectangular band**.

## How much do the laws tell us?

Temporarily let ⋆ mean “always choose left.” All three rows now return x. Try “always choose right” and all three return z. Both choices also satisfy idempotence.

Keep only the equations we just checked and look for operations that obey them. The red square is now an allowed result. Each original choice always returned one of its inputs. Our equations did not preserve that requirement. Here we have taken a step toward **abstraction**. We chose relationships to keep, then looked for new examples that fit them.

## Try it

1. Look up `Blue circle ⋆ Red square`. What if you reverse the inputs?
2. Someone guesses that swapping the two inputs always gives the same result. Must you check the entire table to disprove this?
3. Keep just the red circle and the blue square. Is this smaller set still closed under splicing?

<details><summary>Check your reasoning</summary>

1. Blue square. In reverse order you get a red circle.
2. The first exercise already gave a **counterexample**. A claim about every case fails as soon as one case contradicts it. That settles the question about swapping inputs. Our proof of associativity still stands.
3. The red circle and the blue square produce a red square. It falls outside the two-card set, so closure fails.

</details>

---

← [Keeping two things together](03-pairs.md)　 · 　[Building an operator from a requirement](05-making.md) →
