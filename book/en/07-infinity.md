[Contents](README.md) · [中文](../zh/07-infinity.md)

# Lesson 7 · A finite expression with no last entry

**Read four entries first.** M stands for one fixed expression we will build in this lesson. Each R moves forward once. The final L reads the current entry.

```text
M L →* L
M R L →* R
M R R L →* L
M R R R L →* R
```

These lines cover only four readings. To see why we can always read further, we need the stronger rule `M R R →* M`. Once two moves take us back to the original expression, we can shorten any reading by removing pairs of moves. This is a **periodic sequence**. Its contents repeat at a fixed interval.

Imagine a row of boxes. The first slot of each box holds a slip marked L or R. Its second slot holds the next box. You want to read the third slip. Do you need to know where the last box is?

## Read one slip or move along

Lesson 3 gave us the tools. For a box p, `p L` reads the current slip and `p R` gets the next box. Try a short example first.

```text
P := C[L,C[R,K]]
P L →* L
P R →* C[R,K]
P R L →* R
```

The final K is just a filler. We count only the first two boxes as entries here. To keep reading, we need a way to make more boxes appear.

## Let an expression supply itself again

Remember `[x]` from Lesson 5? It turns an expression containing x into an operator that accepts x. Copy the following two lines. Look closely at the second line. Its right side uses only W, which we have already defined.

```text
W := [x](C[L,C[R,x x]])
M := W W
```

This description is finite. Expand the first line using the table in Lesson 5 and you can write W with just S, K and parentheses. For the second line, copy it twice.

Whatever W receives goes into both places marked x. This time it receives W. Here is what happens.

```text
M
→* C[L,C[R,W W]]
   C[L,C[R,M]]
```

The last two lines show the same expression. We have written M as shorthand for the final `W W`. Now repeat the move just inside the innermost M.

```text
M
→* C[L,C[R,M]]
→* C[L,C[R,C[L,C[R,M]]]]
→* …
```

Each round adds two boxes and leaves another M at the end. You can ask for another round, and another. Whatever finite number of boxes you ask for, we can unfold more. This is what **unbounded** means here.

## Can we finish the question in front of us?

We can read without copying the entire row.

```text
M L     →* L
M R L   →* R
M R R   →* M
```

The last line is the key. Two moves forward return us to the same starting point. To read the fifth slip, move four times and then read the current slip.

```text
M R R R R L
→* M R R L
→* M L
→* L
```

However far away your chosen position is, cross out forward moves in pairs. Eventually you have either no R left or a single R. The first two lines already tell us the answers. This reasoning covers **every specified finite position**. Reading the first five slips alone would not establish that.

## What we read can act again

```text
(M L) moon sun   →* L moon sun →* moon
(M R L) moon sun →* R moon sun →* sun
```

The same M can keep unfolding and also answer a finite question. The slip we read even carries a choice we can put to work.

We have shown that unfolding can continue indefinitely and that every finite position can be read. Exhibiting one endless route does not by itself prove that every route runs forever. Our example has a repeating pattern. We have made no claim that every imaginable infinite sequence has a finite description.

## Try it

1. What is on the sixth slip? Which of the moon and sun will it choose?
2. Change the two boxes inside W to `C[R,C[R,x x]]`. What will you read each time? Why can you still move forward?
3. Someone reads the first six slips and insists the seventh must follow the pattern. Can you make a row with the same first six slips and a different seventh?

<details><summary>Check your reasoning</summary>

1. Move five times. Cross out two pairs of R, leaving `M R L →* R`. It chooses the sun.
2. Every slip says R. Two moves still return the new starting term because we kept the final `x x` intact.
3. Yes. Take the all-R row from the second exercise and put the six slips L, R, L, R, L, R in front of it in that order. Its seventh slip is now R. The original seventh slip was L. Finite observations cannot replace a proof about the construction.

</details>

## A challenge before counting

In Lesson 1 we asked which two items K received. Now try asking the question in reverse. What inputs could give us a behavior we want? Build a row repeating “left, left, right.” Write down your W and find an argument that covers every position.

<details><summary>See one construction</summary>

Set `W := [x](C[L,C[L,C[R,x x]]])` and `M := W W`. The first three slips are L, L, R, and `M R R R →* M`. Cross off forward moves in groups of three. At most two moves remain, so we land on one of the three slips we already checked.

</details>

---

← [When actions become objects](06-groups.md)　 · 　[What can a number do?](08-counting.md) →
