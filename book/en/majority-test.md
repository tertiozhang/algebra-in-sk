[Contents](README.md) · [中文](../zh/majority-test.md) · [Generating objects](generating-objects.md)

# A new operation recognizes everything an older language can express

Place four objects in a square. To match the symbols below, a and b form the first column, c and d the second.

| | Left | Right |
|---|---|---|
| Top | a | c |
| Bottom | b | d |

Our old language allows one operation. Write `x ⋆ y` for the point in the row of x and the column of y. For example `b ⋆ c = d`. You may repeat inputs and place parentheses freely. There are no named constants.

Now someone gives you a long SK program H. All you know is that it returns one of the four points on every input tuple. **Could you express what it does in the old language?** The length of the program offers little help. A new operation gives a test that settles the question.

## Try it on the square

The new operation M takes three points. Pick the row containing a majority of the three, and the column containing a majority. For instance `M a b d = b`. Both b and d are on the bottom, and both a and b are on the left.

If H takes two points, lay out three rows of two points. Try these two calculations.

```text
M (H a c) (H b a) (H d b)
H (M a b d) (M c a b)
```

The first runs H on each row and then M. The second runs M on each column and then H. Try every filling of the six places, allowing repetitions. A pass requires **the same answer every time the two orders are compared**. If H takes five points, use three rows of five instead. This condition says the two operations commute with one another. H itself need not satisfy `H x y = H y x`.

There is one more requirement. The row and column of the answer must each occur among the inputs. The two SK presentations in the next section enforce this automatically. [The previous lesson](generating-objects.md) explains why a single fixed encoding would allow a program to bypass such a restriction.

## The actual expressions

Take v = S in one presentation and v = K in the other. Give H and M just the points of the current presentation, with no extra argument v. A, B, P and Q abbreviate four subexpressions in the last line. Substitute them in parentheses before expanding M.

```text
I := S K K
R := S K
C[p,q] := S (S I (K p)) (K q)
a v := C[S (K K) (S (K K) K), C[R (K (K (K v))), R (K (K (K (K v))))]]
b v := C[K (S (K K) K), C[R (K (K v)), R (K (K (K (K v))))]]
c v := C[K (K K), C[R (K v), R (K (K (K v)))]]
d v := C[K (K (K I)), C[R (K v), R (K (K v))]]
A := z K x y x y
B := z K x x y y
P := z K y x y x
Q := z K y y x x
M x y z := x K (y K x A B z) (y K P x z B) (y K Q z x A) (y K z Q P x)
```

`x K` selects one of the next four options. The objects a, b, c and d select the first, second, third and fourth respectively. In `M a b d`, a selects the first group and b selects A. Inside A, z is d, so it selects the fourth option y, namely b. The test reads M from both editions of the lesson, compares it with the synthesized SK program and checks all 64 input triples on both presentations.

## Why does a single test suffice?

In any expression in the old language the leftmost input supplies the row, and the rightmost supplies the column. With n inputs we have precisely n × n different operations. Each passes the test. Selecting the row of a given input commutes with taking majorities of those rows, and likewise for columns.

For the converse, watch the row of the output of H. Start with all inputs at the top. Move them one at a time to the bottom without changing any column. The output starts on top and ends at the bottom. Pick a step when it changes from top to bottom. Call the two successive input lists U and V. They differ only in the row of their i-th point.

Take any new list W. Lay out U, V and W as three rows and apply M down each column. U and V agree everywhere except in the row of point i. The result must be U or V, chosen by the row of point i in W. Applying H next therefore gives the row of that i-th point.

Reverse the order. Apply H to each of U, V and W. The first two outputs are one on top and one on the bottom, so the majority row equals the row of H on W. The test requires the two calculations to agree. Thus **on every W the output row follows the same input i**. Repeat for columns to get a fixed j. We can now write H as `xᵢ ⋆ xⱼ`.

## Does M itself pass?

Try these nine points. Row majorities give d, d and a, followed by d. Column majorities give d, a and a, followed by a.

```text
d d a
d a d
a a a
```

So M lies outside the old language and can still characterize exactly what that language expresses. No single two-input test operating under the same presentation requirement can do this. Among three-input tests unchanged by reordering their inputs, M is the only one that works.

[Proof and search space](../../research/rectangle_tests.md) · [Code and checks](../../research/rectangle_tests.py)
