[Contents](README.md) · [中文](../zh/group-operations.md) · [Back to Lesson 6](06-groups.md)

# What can a multiplication table leave out?

Four cells describe multiplication in a group of two elements. What else can you learn by giving another program the SK expression for multiplication? Here are the abbreviations for the whole lesson. Start with just the first three lines.

```text
I := S K K
R := S K
Read x := x K K I
E f x := f x x
Test f x := f (K x) x x
AA := S (S S) S R
AP := I
PA := S (S R) K
PP := S (K K) (S (S S) S R)
Q1 f := f K K K (R S)
Q2 f := f (K (K S)) S K R K
Q3 f := f S (S R) R R S K
```

## First question. Why can only two actions stay inside all three pairs?

A and P are local names for the two objects in each row.

| Carrier | A | P |
|---|---|---|
| One | `R R` | `R` |
| Two | `R K` | `K (R K)` |
| Three | `R S` | `K (R S)` |

Each row gives these reductions for arbitrary u and v.

```text
A u →* u
P u v →* v
Read A →* K K I → K
Read P →* K I
```

In row One, `P P` is exactly `R R`. In row Two, `P P` is `K (R K) P`, which takes just one step to `R K`. The same calculation works in row Three. So `P P →* A` in each row.

Give a program one element and ask for an element of the same row. Name the action by its two outputs, first on A, then on P.

| Action | What it does to x | One | Two | Three |
|---|---|---|---|---|
| AA | `x x` | AA | AA | AA |
| AP | `x` | AP | AP | AP |
| PA | `x (K x)` | outside | PA | PA |
| PP | `K (x x)` | outside | PP | PP |

Try PA. In rows Two and Three, `A (K A) →* K A` gives P and `P (K P) →* A`. But in row One, `K A` lies outside both entries. It can still select the second of two arguments. **The task asks for the exact normal form written in the row.**

Could a longer program make PA work everywhere? The [proof by following the inputs](../../reviews/group-extensions.md) shows that any single program taking just one element and working in all three rows must return A on input A. Its outputs agree by label across all rows. That leaves just AA and AP.

## Second question. What does the multiplication table add?

Give each row a group multiplication f. Call the identity e, and call the other element g. All we need is the table from [Lesson 6](06-groups.md).

| f | e | g |
|---|---|---|
| e | e | g |
| g | g | e |

For either input, `E f x = f x x` returns e. Compare that with `x x`. The first uses group multiplication. The second applies an SK expression to itself.

In the 62 implementations, row One always has e = A. Each of the other rows occurs with both choices of e. For now require the answer to stay the same if someone replaces the multiplication program with any implementation of the same table on the same elements.

- When e is A, all three rows must work together. Choose AA or AP.
- When e is P, only rows Two and Three have to work together. Choose any of the four actions.

Make these choices independently and call them U and V. One expression combines them.

```text
Choose f x := Read (E f x) (U x) (V x)
```

When e is A, Read returns K, keeping the answer from U. When e is P, Read returns `K I`, keeping the answer from V. There are **2 × 4 = 8** possibilities. Why can the first group have no more? A single multiplication program happens to work with e = A on all three rows. Hold that program fixed and we are back at the first question.

## Third question. What does the multiplication program add?

In row Two, put `g = K I`. Both programs below give a group with identity I. The four products in the same order are I, g, g, I.

```text
V  := S (K S) S
F₁ := S V (K K)
F₂ := S (S S V) K

Test F₁ g = F₁ (K g) g g →* g
Test F₂ g = F₂ (K g) g g →* I
```

Why can we see a difference? The first argument `K g` is outside row Two. The original four cells never asked this question. Now the program may use f directly. Its final answer must still be a member of the input row.

Q1, Q2 and Q3 in the opening block are three questions found by a search. Give each question f and two fresh symbols a and b. Each time one symbol survives. Write down the three answers in order. They separate the implementations into eight groups. Try this with the two programs above.

| f | Q1 | Q2 | Q3 |
|---|---|---|---|
| F₁ | b | a | a |
| F₂ | a | b | b |

In [the complete list](../../reviews/group-extensions.md#multiplication-input), three of the groups include a multiplication program that occurs in all three rows. Each allows two choices. Five groups occur only in rows Two and Three. Each allows four choices. The three answers can direct the program to the appropriate choice for each group. This gives

$$2^3 \times 4^5 = 8{,}192.$$

**We are counting how one program acts across the entire collection.** On any one pair of elements there are still only four tables that take one element and return one element. The 8,192 possibilities appear when we compare the behavior across many implementations.

## Try it

We want A on row One, P on row Two and A on row Three, whatever the input. Is having the concrete multiplication f enough to do this?

<details>
<summary>Show answer</summary>

No. Rows Two and Three share a multiplication program. Fix it. Using K in `R K` and S in `R S` does not let the resulting program tell those two representations apart by returning different labels. See the [argument for agreement within a group](../../research/group_capacity.md).
</details>

[General case and measurements](../../research/group_capacity.md) · [Replay the definitions](../../research/group_capacity.py)
