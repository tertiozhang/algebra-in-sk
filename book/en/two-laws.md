[Contents](README.md) · [中文](../zh/two-laws.md) · [How to read a wait](waiting.md)

# Are two laws enough?

Put two waiting numbers next to each other and you get another waiting number. Try this with the 1 from the previous lesson, written `S (K I)` with `I = S K K`.

```text
S (K I) (S (K I)) a b →* S (K I) a b →* a b
```

On the left we give a and b to two copies of 1 applied to each other. In the middle we give them to a single 1. Both need the second letter before returning `a b`, so they have the same reading. Remove a and b and we have two different expressions, both already in normal form.

From now on, `≈` means **the same numerical reading**. The arrow `→` still means one actual S or K step.

## From two numbers to any number of them

Take one off the left number, stopping at zero, then keep the larger of that result and the right number. This lets us check two laws. The letters stand for arbitrary waiting numbers.

```text
x x              ≈ x
(x y) (z t)      ≈ z ((x z) (y t))
```

The first law says that applying a number to itself leaves its value unchanged. The second switches the two middle letters and applies z once more. Why does this work? On the left, x loses two, y and z each lose one, and t stays as it is. We keep the largest result. On the right, z occurs twice but loses one in both places. Entering the same value twice cannot change the maximum.

Put x in place of z and y in place of t in the second law. Start from a small expression, using the first law backwards.

```text
x y  ≈ (x y) (x y)
     ≈ x ((x x) (y y))
     ≈ x (x (y y))
     ≈ x (x y)
```

So applying a number twice in succession has the same effect as applying it once. We never chose any particular numbers. The argument works for every x and y.

## How can we test another law?

Read the parentheses. Each time you go into the left part of an application, count one loss. Going right costs nothing. If a letter occurs several times, keep its smallest loss. That occurrence contributes its largest value.

| Expression | Loss for x | Loss for y | Loss for z |
|---|---:|---:|---:|
| `(x y) z` | 2 | 1 | 0 |
| `x (y z)` | 1 | 1 | 0 |
| `y (x z)` | 1 | 1 | 0 |

Every column agrees in the last two rows, so their readings always agree. The first row differs. Set x to 2 and both other numbers to 0. The first row reads as 0 and the second as 1. This gives a counterexample.

**For expressions made of variables and application alone, this test always decides the question.** If the two sides use different variables, make a variable occurring on just one side large enough to tell them apart. When every least loss agrees, the two laws above can turn both expressions into the same spelling, step by step. The result does not cover adding S or K as extra numerical constants or changing the reading convention.

Count the applications on both sides of both laws. The first law costs one and the second costs seven. Any set of equations from which every such law follows needs at least eight. Search and proof give exactly four equally short answers, counting renamings and reversals of an equation just once.

[Why this works and why eight is optimal](../../research/waiting_identities.md) · [Generate a proof](../../research/waiting_proofs.py) · [Check each step](../../research/check_waiting_identities.py)

<a id="proof-as-input"></a>

## Give the proof to SK as well

Return to the four steps from `x y` to `x (x y)`. Supply the checker with the start, the goal and four instructions. It must compute each result itself. Call the first law Id and the second H.

| Law | Where to use it | Result |
|---|---|---|
| Id backwards | Whole expression | `(x y) (x y)` |
| H forwards | Whole expression | `x ((x x) (y y))` |
| Id forwards | Right then left | `x (x (y y))` |
| Id forwards | Right then right | `x (x y)` |

The checker must tell the spellings `x` and `x x` apart even though they read as the same number. We can store the spelling of one expression in another. Use [brackets](05-making.md) and give each letter a [Church numeral](natural-numbers.md).

```text
V i   = [a b] a i
N u v = [a b] b u v
x     ↦ V 0
y     ↦ V 1
x y   ↦ N (V 0) (V 1)
```

Give a record two actions a and b. A letter sends its number to a. An application sends the two records for its children to b. This lets the checker go right and then left, compare the exact spellings of two children and put the changed part back in place.

The checker itself expands to 2,239 occurrences of S and K. Give it the start, the goal and the instructions, followed by two different free letters for acceptance and rejection. With all four instructions it selects acceptance after 1,715 leftmost outermost contractions. Remove the final instruction and it selects rejection after 1,301 contractions. The law still holds. The shorter proof did not reach the requested goal.

[The checker in SK](../../research/sk_equations.py) · [Proofs as inputs and the cost of reuse](../../research/sk_equations.md)
