[Contents](README.md) · [中文](../zh/08-counting.md)

# Lesson 8 · What can a number do?

[New to SK? Start with natural numbers](natural-numbers.md) for the definitions and a calculator. The two lessons give different SK terms for addition with the same counting behavior.

Let `f` stand for a move and `x` for a starting point. On the right of each arrow, start at x and work outwards. Draw a mark for each f you pass. The first three lines show how we will write zero, one and two. The next four give these numbers to other operators, and even to themselves.

```text
0 f x →* x
1 f x →* f x
2 f x →* f (f x)
A 2 1 f x →* f (f (f x))
B 2 1 f x →* f (f x)
2 2 f x →* f (f (f (f x)))
8 f x →* f (f (f (f (f (f (f (f x)))))))
```

Cover the right side of the fourth line. A joins two batches of moves. Do one move, then two more. How many marks did you make? In the fifth line B is the composition operator from Lesson 6. It takes a batch of one move and repeats that batch twice.

## Checking the counts with S and K

Set `0 := K I`, `1 := I` and `2 := S B I`. Use `I y →* y` from Lesson 2 and `B g h x →* g (h x)` from Lesson 6.

```text
0 f x → I x →* x
1 f x →* f x
2 f x → B f (I f) x →* B f f x →* f (f x)
```

Here “one” and “give it back unchanged” share an expression. Give it f alone and you get f back. Supply x next and f acts on x once.

To write the next number, wrap one more f around the result. Use bracket abstraction from Lesson 5 to turn f and x into inputs. For example, `3 := [f]([x](f (f (f x))))`. These representations of natural numbers by repetition are called **Church numerals**. To compare two such representations, leave f and x as distinct placeholders. Count the layers of f around x after reduction.

## How composition gives multiplication

Name the addition operator `A := [m]([n]([f]([x](m f (n f x)))))`. We can put different counts in place of m and n. Compare the parentheses in these two lines.

```text
A m n f x →* m f (n f x)
B m n f x →* m (n f) x
```

The first line starts at x, does n moves inside the parentheses, then m more outside. Putting the batches end to end gives **addition**. The second line makes a new move `n f`. Each use of it does n copies of f. Repeating the whole batch m times gives **multiplication**. Both arguments work for any natural numbers represented this way.

We can even use `2` itself as the action to repeat.

```text
2 2 f x →* 2 (2 f) x →* (2 f) ((2 f) x) →* f (f (f (f x)))
```

So we can write `4 := 2 2` and then `8 := B 2 4`. We will use these short names below.

## Why flipping a sheet cannot tell 2 from 8

Try the flip N from Lesson 6. Both `2 N L` and `8 N L` return L. Starting on R also brings us back to the same side. Try a different move on the four cards from Lesson 3. Move the second slot into the first. Flip the old first slot and put it in the second.

```text
F := [p](C[p R,N (p L)])
F C[u,v] →* C[v,N u]
```

Put `C[u,v]` in place of p. By Lesson 3, `p R` reads v and `p L` reads u. That puts `N u` in the second slot. For example, a red circle starts with two Ls. Flipping one of them gives a red square.

| Moves so far | Current card | Color and shape |
|---|---|---|
| 0 | `C[L,L]` | Red circle |
| 1 | `C[L,R]` | Red square |
| 2 | `C[R,R]` | Blue square |
| 3 | `C[R,L]` | Blue circle |
| 4 | `C[L,L]` | Red circle |

Four moves take us back to the start. Another four bring us back again. So `2 F C[L,L]` gives a blue square and `8 F C[L,L]` gives a red circle. Changing f reveals a difference the flip could not show.

**Could three cards do it?** Give each card exactly one next card in the same set. Write down the start and the next three cards. With four places and only three cards, some card must repeat. At the first repeat, the earlier copy appeared by move 2 at the latest. From that earlier visit the path goes round a loop of one, two or three moves. The six extra moves from 2 to 8 make a whole number of trips around any of those loops. No move on at most three cards can distinguish these counts. The table shows that four cards suffice.

## Try it

1. Use the flip N for f and start at L. Where do `0 N L` and `1 N L` take you?
2. Work out `A 2 0 f x` and `B 2 0 f x`. Which one makes f act twice?
3. To tell one move from three, would two cards suffice? Can you do it with three?

<details><summary>Check your reasoning</summary>

1. Zero moves leave us at L. One move takes us to R.
2. `A 2 0 f x →* 2 f (0 f x) →* f (f x)`. Meanwhile `B 2 0 f x →* 2 (0 f) x →* x`. Two batches of zero moves still give zero moves.
3. With two cards we enter a loop by move 1. Its length is one or two, so two more moves return to the same card. With three cards try `a → b → c → a`. Starting at a, one move reaches b and three return to a.

</details>

[Check the opening calculations](../../research/book_replay.py) · [Try eight symmetries](https://tertiozhang.github.io/algebra-in-sk/square.html#iteration)

---

← [A finite expression with no last entry](07-infinity.md)　 · 　[Back to contents](README.md) ↑
