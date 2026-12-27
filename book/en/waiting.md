[Contents](README.md) · [中文](../zh/waiting.md) · [Two ways to write one](reading-one.md)

# Counting how many more inputs a program needs

Recall `I = S K K` and `B = S (K S) K`. Feed three expressions distinct letters x, y, z in order. The only rules are `K p q → p` and `S p q r → p r (q r)`.

```text
I x →* x
B I →* S (K I)
S (K I) x y → K I y (x y) → I (x y) →* x y
S (K (S (K I))) x y z →* S (K I) (x y) z →* x y z
```

Give I one letter and that letter comes to the front. Give `S (K I)` one letter and the head is still S. It needs one more. The last expression needs yet another.

| Name here | Definition | Fewest letters needed | Number read |
|---|---|---:|---:|
| W₀ | `I` | 1 | 0 |
| W₁ | `S (K I)` | 2 | 1 |
| W₂ | `S (K (S (K I)))` | 3 | 2 |

Wait until a letter first comes to the front. At this point the result must reduce to the original letters in order, associated to the left as in `x y z`. If it does, count how many letters we had to give **after the first**. K, for example, discards the second letter and therefore fails this convention.

## What happens when we put two numbers together?

Since `B u →* S (K u)`, the term `B Wₙ` needs exactly one more input. Now try `W₂ W₁`. The left term W₂ originally needed three inputs. W₁ has already taken up one position. Another x and y are enough.

```text
W₂ W₁ x y →* W₁ x y →* x y
W₁ W₂ x y →* W₂ x y
W₁ W₂ x y z →* W₂ x y z →* x y z
```

The first line reads as 1. The second is still waiting for another input. Reversing the order gives 2. In general take one off the left number m, stopping at zero, then choose the larger of that result and the right number n. Increasing m beforehand cancels the decrease.

| Operation | SK expression | Example |
|---|---|---|
| Successor | `B m` | 2 becomes 3 |
| Predecessor | `m I` | 2 becomes 1, and 0 stays 0 |
| Maximum | `B m n` | 2 and 3 give 3 |

Here m and n denote terms read by this convention. On [Church numerals](natural-numbers.md) the very same B gives 6 on 2 and 3. We can go from one representation to the other. Ask a Church numeral u to apply B repeatedly starting from I. The expression `u B I` produces the corresponding W.

## Can we add two numbers written this way?

No fixed pure SK program can implement ordinary addition under this input and output convention. Here is the key idea. An extra letter supplied to the result makes one more argument available at **every** visit to an input along the main head calculation. That one letter helps many waits. If we increase both inputs by one, a program that always returns a number can increase its result by at most one. Addition would have to increase it by two.

There is a second limitation. Once the program returns a particular tree of letters, shortening the waits cannot change those letters. So no program can always return the first option at zero and the second at positive numbers. A representation can store information that these two rules cannot read out in a requested form.

## What if it keeps waiting?

Take `M = S S K`, so that `M u v →* u v u`. Set `P = M (K M)` and try one input.

```text
P x = M (K M) x →* K M x (K M) → M (K M) = P
```

After each letter the expression can return to itself. No finite supply of letters exposes an input at the front. This expression has just seven occurrences of S or K. With waiting as our measure, we can read it as ∞. We can still compute `K I P x →* x`, since K discards P first.

[Full classification and construction](../../research/waiting_numbers.md) · [Why seven is minimal](../../research/waiting_infinity.md) · [Replay the opening](../../research/check_waiting_numbers.py)

[Next lesson · If every finite input agrees, what about ∞?](extending-waits.md)
