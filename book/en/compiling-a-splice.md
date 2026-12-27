[Contents](README.md) · [中文](../zh/compiling-a-splice.md) · [First read the majority test](majority-test.md)

# A program that computes another program

Extend the grid down and to the right. Number rows and columns from 0, so (7,3) means row 7 and column 3. We want one SK program to receive another SK program H and produce a short expression J that does the same job. Here are the symbols for this lesson.

```text
I := S K K
R := S K
C[p,q] := S (S I (K p)) (K q)
F x y := C[x K,y R]
G x y := C[y K,x R]
U := S (K K)
H x y z := F (F x y) z
J := U F
```

A point is `C[row,column]`. Each coordinate carries its number and a [piece that varies with the presentation](generating-objects.md). For now all we need is that `x K` extracts the row and `x R` the column. F takes the row of its first point and the column of its second. G reverses the roles. H performs one splice and then another.

```text
H (7,3) (1,4) (9,2) →* (7,2)
J (7,3) (1,4) (9,2) →* (7,2)
```

The column supplied by the middle point is immediately overwritten. We can skip the middle point by delaying the second argument of F by one place. That is exactly what U does. Each arrow below is one ordinary S or K step.

```text
U F x y z → K K x (F x) y z → K (F x) y z → F x z
```

## How do we get from H to J?

First establish that the action of H can indeed be expressed with variables and F alone. In this example its definition tells us that. For unfamiliar programs, [the previous lesson](majority-test.md) gives another test, with [a version for arbitrary grids](../../research/splice_compiler.md).

Supply three distinct diagonal points. Each carries its input position in both coordinates. The two numbers we read at the end tell us whose row and whose column to keep.

```text
H (0,0) (1,1) (2,2) →* (0,2)
EXTRACT 3 H →* C[0,2]
DIRECT 3 H →* J
```

`EXTRACT` and `DIRECT` are fixed programs written using S and K alone. Here 3 is the number of inputs. We count positions from zero, so 0 and 2 designate the first and third. The first program returns a pair of natural numbers. The second uses them to build J. Once we have reached J, the result is ready to receive three new points. [Expand every symbol](../../research/splice_compiler.md#definitions)

A single diagonal observation can mislead us. Imagine an operation that treats rows and columns separately. When the first two numbers agree, take that number. Otherwise take the third. On three distinct diagonal points it appears to take the third point. Given (0,0), (0,0), (1,1) it returns (0,0) instead. This is why we first establish the scope of the rule mathematically and only then read the positions off a single computation.

## What does this save?

| | S and K leaves | Steps per call |
|---|---:|---:|
| H | 76 | 64 |
| J | 39 | 40 |

`DIRECT 3 H` takes 1,643 steps to produce J. We save 24 steps per use, so the first net saving occurs on call 69. This assumes we retain J. Recomputing `DIRECT 3 H` on every call removes that benefit.

For this translation, any splice expression with at least three variable occurrences loses at least 37 S or K leaves and saves at least 24 steps per call. H attains both bounds. The guarantee uses the chosen points, the specific definition of F, the way variables are translated into SK, and the reduction order.

[Proof](../../research/splice_costs.md) · [SK programs and counts](../../research/splice_compiler.py)
