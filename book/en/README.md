[中文](../zh/README.md)

# Mathematics from S and K

**Book One · From choosing to counting**

[Prime lab · How much can a number forget?](primes.md)

[After Lesson 6 · What can a multiplication table leave out?](group-operations.md) How can the same task admit 2, 8 or 8,192 different answers?

[What can two objects make together?](generating-objects.md) Can a and b together make c when neither alone can? Use this requirement to find an operation.

[A new operation recognizes an older language](majority-test.md) How can a test that fails on itself recognize every splice?

[A program that computes another program](compiling-a-splice.md) Which splices get shorter, and how much reuse pays for the rewrite?

**[Start with natural numbers](natural-numbers.md)** · [Try the calculator](https://tertiozhang.github.io/algebra-in-sk/#numbers). Read the SK definitions of `0`, `1` and `2`, then step through successor, addition and multiplication.

[Two ways to write one](reading-one.md) What can the same outer K see if both numerals read as one?

[Counting how many more inputs a program needs](waiting.md) Why does B compute maximum here? Can seven symbols keep waiting forever?

[If every finite input agrees, what about ∞?](extending-waits.md) Why can one extra m first make a difference at infinity?

[Are two laws enough?](two-laws.md) Derive every identity of application on waiting numbers.

[What if we also require associativity?](which-laws.md) Add a third waiting number and see which laws survive.

There is a moon card and a sun card on the table. I give you one instruction. When you see K, keep the card on the left. You can already do the first problem in this book.

We start there. You need no algebra, programming experience or software. A pencil, paper and two cards you can turn over will do.

**[Open Lesson 1 · Reading an expression →](01-reading.md)**

## How to read this book

Each lesson opens with a few **calculations in shorthand**. Cover the answer, put in your own inputs and predict what comes out. Expand the short names and check the steps with S and K. Then ask what mathematicians call the action you just performed. Each lesson ends with three exercises. Select “Check your reasoning” to see worked answers. The 中文 link opens the same lesson in Chinese.

Take `R x y →* y` from Lesson 2. R is a short name for `S K`. The variables x and y can change. Ask R to choose between S and K. The shorthand predicts `R S K →* K`. Expand R to see why.

```text
S K S K → K K (S K) → K
```

Those two steps explain “choose the right item.” Short names save ink. To count the actual steps, expand them. The [verification program](../../research/book_replay.py) reads the opening calculations of each lesson in both editions, checks that they match and replays them using the basic rules.

| Lesson | Question | What you will learn to do |
|---|---|---|
| [1 · Reading an expression](01-reading.md) | How many items are inside one pair of parentheses when read from outside? | Locate both inputs of K |
| [2 · Choosing the right-hand item](02-choices.md) | What if our first move only chooses left? | Make three actions with two rules |
| [3 · Keeping two things together](03-pairs.md) | Can one expression hold a color and a shape? | Build an ordered pair |
| [4 · The laws two choices share](04-laws.md) | How can a red circle and a blue square give a red square? | Read a table, give a counterexample and prove a law |
| [5 · Building an operator from a requirement](05-making.md) | Can we write the splice with S and K alone? | Build a program and rule out a family of wrong answers |
| [6 · When actions become objects](06-groups.md) | Why can we skip two flips? | Check every requirement for a group |
| [7 · A finite expression with no last entry](07-infinity.md) | Can we read the fifth slip if there is no last slip? | Prove that every specified finite position has an answer |
| [8 · What can a number do?](08-counting.md) | How can we tell two moves from eight? | Represent natural numbers by repetition, then add and multiply |

## A guide to the notation

| What you see | How to read it | Lesson |
|---|---|---|
| `f x y` | Give x to f, then give y to the result | [1](01-reading.md) |
| `→` and `→*` | One step, or any finite number of steps including zero | [2](02-choices.md) |
| `:=` | Give the expression on the right a short name | [2](02-choices.md) |
| `C[u,v]` | Put u in the first slot and v in the second | [3](03-pairs.md) |
| `=` | Both sides agree under the stated test for equality | [4](04-laws.md) |
| `[x]` | Turn what follows into an operator waiting for x | [5](05-making.md) |
| `f ∘ g` | Do g first and f second | [6](06-groups.md) |
| `≈` | Two actions agree on every input allowed in this lesson | [6](06-groups.md) |
| `2 f x` | Start at x and do f twice | [8](08-counting.md) |

## How this book relates to the research

Our [long-term research agenda](../../README.md#long-term-research-agenda) asks how much mathematics we can rebuild from a few rules. This volume follows one short route. First make objects and operations, then find laws they obey. Finally, reverse the question and look for operations that fit the laws.

Names are local to the lessons where we use them. For example, J means a card splice in Lesson 5. Another experiment may give the letter a different job. None of these names adds a basic reduction rule.

After reading, you can [try the card splice in the interactive atlas](https://tertiozhang.github.io/algebra-in-sk/#splice) or visit the [research notebook in Chinese](../../研究日志.md) for records of successful and unsuccessful experiments. Both are optional.

---

[Reading an expression](01-reading.md) →
