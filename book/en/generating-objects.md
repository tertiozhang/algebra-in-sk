[Contents](README.md) · [中文](../zh/generating-objects.md) · [Previous section](group-operations.md)

# What can two objects make together?

We want a and b together to be able to produce c. Neither a nor b should suffice on its own. There is a catch. If c is a particular SK expression, a program could just return that expression without looking at the inputs.

So we test the very same program twice. In the definitions below take v = S in the first test and v = K in the second. We give the program objects such as a and b. It must produce the corresponding c, down to its exact normal form. We use v to define the objects and never supply v as a separate input.

```text
I := S K K
R := S K
C[p,q] := S (S I (K p)) (K q)
a v := C[S (K K) K, C[R (K (K v)), R (K (K (K (K v))))]]
b v := C[K K, C[R (K v), R (K (K (K v)))]]
c v := C[K (K I), C[R (K v), R (K (K v))]]
Mix x y := C[K (K I), C[y R K, x R K]]
Choose m x y := x K (y K x (m x y) y) (y K (m y x) x y) x
```

## Make c once

`C[p,q]` holds a pair. Since `C[p,q] h →* h p q`, feeding it K gives the left entry and feeding it R gives the right entry. In each of our three objects the left entry tells us which object we have. The right entry holds two smaller expressions. Call `R (K v)` by the short name T₀ and increment the index for each extra layer of K.

| Object | Supply K and three options | Supply R |
|---|---|---|
| a | First option | C[T₁,T₃] |
| b | Second option | C[T₀,T₂] |
| c | Third option | C[T₀,T₁] |

The first piece of c occurs in b. Its second piece occurs in a. Take them in that order and assemble c. We use the same v throughout each test.

```text
b R K →* T₀
a R K →* T₁
Mix a b →* C[K (K I), C[T₀,T₁]] = c
```

Switching v from S to K changes both T₀ and T₁. The program that retrieves them stays the same. After expanding Mix to pure SK, each test takes exactly 60 steps.

## Why is a alone insufficient?

You could write `R (K S)` into the program. It would be T₀ the first time, but the second time you need `R (K K)`. Can you extract v from the T₁ in a and rebuild T₀? Look at what happens when such a piece receives an argument.

```text
R u x = S K u x → K x (u x) → x
```

An intact piece can be passed around or copied. Once it is applied, the part containing v lands in the argument that K discards. Even if many steps happen inside that argument it still gets discarded. Tracking every copy proves that a T₀ which changes with v has to come from a T₀ in the inputs. There is none in a. Similarly b lacks T₁. This applies to SK programs of any size. [Step-by-step proof](../../research/closure_presentations.md)

## From one successful computation to an operation

Checking `Mix a b` alone would be risky. For instance `Mix a a` packs two copies of T₁ and produces an object outside our set. We want an operation that works on every pair of objects. Swapping the inputs or moving parentheses should preserve the result. And a and b together should actually generate c.

The search lists the permitted answers on each row. Two copies of a allow only a. With a and b we may return a, b or c. With a and c we may return a or c. Combining the nine choices gives 144 tables. Of these, 12 allow swapping and 7 also allow changing parentheses. Requiring a and b to generate c leaves just this table.

| ⋆ | a | b | c |
|---|---|---|---|
| a | a | c | c |
| b | c | b | c |
| c | c | c | c |

You can infer the missing entries yourself. Since a ⋆ b = c and a ⋆ a = a,

```text
a ⋆ c = a ⋆ (a ⋆ b) = (a ⋆ a) ⋆ b = a ⋆ b = c
```

Try deriving b ⋆ c the same way. Draw c above a and b. The product is the lowest point at or above both inputs. This operation is called **join** and the structure is a **join-semilattice**.

The expression `Choose Mix` at the start of the lesson implements the whole table. Let the first object select a branch and consult the second object as needed. Equal inputs can return themselves, and a c can be returned directly. Only when a meets b must we assemble something. Knowing what can be made from what already saves a lot of searching.

[Check the displayed expressions and all 144 tables](../../research/closure_presentations.py) · [Construction for arbitrary finite generation rules](../../research/closure_presentations.md)
