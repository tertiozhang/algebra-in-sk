[Contents](README.md) · [中文](../zh/natural-numbers.md) · [Try the calculator](https://tertiozhang.github.io/algebra-in-sk/#numbers)

# Start with natural numbers

Put your finger on a square called `x`. Let `f` mean “move one square to the right.” Read each result from the inside out. Start at `x` and move once for each `f` you pass.

```text
0 f x →* x
1 f x →* f x
2 f x →* f (f x)
```

Try a different action, such as clapping. The counts stay the same. **In this representation a natural number tells you how many times to repeat an action.** These expressions are called Church numerals. We start counting at zero.

## What the symbols stand for

`u v` gives `v` to `u`. Read `u v w` as `(u v) w`. We use `:=` to name the expression on the right. A single step is written `→` and zero or more steps are written `→*`. There are just two basic rules.

```text
K a b   → a
S a b c → a c (b c)
```

The letters `a`, `b` and `c` are places where any expression can go. The left column defines names. The right column shows what happens when you supply inputs.

| Definition | What happens |
| --- | --- |
| `I := S K K` | `I x →* x` returns the input |
| `B := S (K S) K` | `B g h x →* g (h x)` does h first, then g |
| `N := S B` | `N n f x →* f (n f x)` takes one more step |
| `A := B S (B B)` | `A m n f x →* m f (n f x)` joins two counts |

```text
0 := K I      1 := I      2 := N 1      3 := N 2      …
m + n := A m n            m × n := B m n
```

For example, expanding every name in `2` gives `S (S (K S) K) (S K K)`. To read the number, give it `f` and `x`. Check a few short calculations first.

```text
S K K x → K x (K x) → x
0 f x   = K I f x → I x →* x
1 f x   = I f x →* f x
N 0 f x →* f (0 f x) →* f x
```

How can `N 0` and `I` both represent one? Keep `f` and `x` as distinct free symbols and use only the S and K rules. If both results have the same number of applications of `f` around `x`, we read them as the same natural number. Here each result has exactly one.

Write `N 0 ⇒ₙ 1` for the reading with fresh f and x. The claim `N 0 →* I` would be false. After expanding the names, `S B (K I)` and `S K K` are different terms and neither can take a step.

[Two ways to write one](reading-one.md) explores what happens with just one input.

## Two calculations with the same numbers

```text
2 + 3 := A 2 3
A 2 3 f x →* 2 f (3 f x)
          →* 2 f (f (f (f x)))
          →* f (f (f (f (f x))))

2 × 3 := B 2 3
B 2 3 f x →* 2 (3 f) x
          →* 3 f (3 f x)
          →* f (f (f (f (f (f x)))))
```

First walk three squares and then two more. You reach five. Now treat “walk three squares” as a single action. Repeat it twice and you reach six. **The very same `B` that composes actions also multiplies these numbers.**

## Why it works for other numbers

<details>
<summary>Follow the derivations for successor, addition and multiplication</summary>

```text
B g h x →* S (K g) h x →* g (h x)

N n f x →* B f (n f) x →* f (n f x)

A m n f x →* S (B B m) n f x
          →* B B m f (n f) x
          →* B (m f) (n f) x
          →* m f (n f x)

B m n f x →* m (n f) x
```

The derivation leaves `m` and `n` unspecified. Zero gives no applications of `f`. Each use of `N` adds one, so this construction gives a term for every natural number. For any two such counts, `m f (n f x)` joins the two batches and `m (n f) x` repeats a batch of n actions m times. This includes the cases where either count is zero.

</details>

[Try setting the second number to zero](https://tertiozhang.github.io/algebra-in-sk/#numbers). How many applications of `f` survive addition? What about multiplication? The calculator offers inputs from 0 to 5 to keep the examples small. Open “Expand into S and K” to check each step.

## What happens when you give zero to a number?

Let a number act on another number. Give `0` to `n`, then read the result with `f` and `x` as usual.

```text
Z := S I (K 0)
Z n →* n 0

Z 0 f x →* 0 0 f x →* f x
Z 1 f x →* 1 0 f x →* x
Z 2 f x →* 2 0 f x →* 0 (0 f) x →* x
```

Zero repetitions leave `f` alone. The first repetition turns `0 f` into `I`, and every later `0 I` still gives `I`. So **`n 0` reads as 1 exactly when n is zero, and as 0 otherwise**. This is a zero test.

Put another number `m` in front to make `m (n 0)`. When will the result be zero?

| | n is zero | n is positive |
| --- | --- | --- |
| m is zero | 1 | 1 |
| m is positive | 1 | 0 |

Only two positive inputs give zero. Read positive as true and zero as false. This operation is called **NAND**. Try other rules under “What can numbers alone decide?” in the [calculator](https://tertiozhang.github.io/algebra-in-sk/#numbers). Each of the four cells can contain 0 or 1, so there are 16 tables. The search found an expression for each using just `m`, `n`, `0` and parentheses.

## Why remember anything to step back?

When we give a number `v` to a number `u`, the expression `u v` uses `v` to transform the action `f` repeatedly. Each transformation multiplies the count by v. Start at one and multiply by v a total of u times. This is written `v^u`. Zero transformations leave one action, so `0 0` also reads as one.

Thus `u v` is zero exactly when u is positive and v is zero. We can work from the inside out and decide whether the whole expression is zero just by knowing which inputs are zero. Changing 1 to 2 never changes this answer. Yet stepping back takes 1 to 0 and 2 to 1. **Applying numbers to numbers alone cannot do that.** Adding sums and products preserves the same restriction.

Build two states in SK. Imagine a free ticket for your first ride. The first ride uses up the ticket. Each later ride adds one to the fare. We agree that stepping back from zero leaves zero.

```text
T := S (K (S I)) K
D := K 0
H := S (K T) (T N)
P := S (S (S I (K H)) (K D)) (K I)

D g   →* 0
T a g →* g a
T 0   →* Z
H p g →* g (p N)
P n   →* n H D I
```

Ask the same two states two questions. The entries are the numbers we read.

| State | Give it I to read the count | Give it N to try adding one |
| --- | --- | --- |
| D, ticket available | 0 | 0 |
| Z, ticket used | 0 | 1 |

Apply `H` to a state `p` and the next reader receives `p N`. On the first ride, `D` ignores `N` and we reach a state that behaves like `T 0`. That term reduces to our zero test `Z`. Each later ride takes `T a` to a state behaving like `T (N a)`. Repeat n times, then read with `I` to obtain the **predecessor**. Here we use short names for states that act alike.

```text
Uses of H    0      1      2      3      4
State        D      Z      T 1    T 2    T 3
Read with I  0      0      1      2      3
```

Choose “Predecessor” in the calculator and change 1 to 2. Then choose “Zero test” to see the same `Z` in its other role. The [research notebook](../../研究日志.md#L2126) gives the search bounds and the proof of minimality.

## Comparing without finding the difference

Can you give one cookie each to five children if you have three cookies? Pair each cookie with a child. Some children still have none when the cookies run out. **Whichever side runs out first has fewer items.**

First try subtraction. `P` steps back once, so `n P m` starts at m and steps back n times. Stepping back from zero keeps us at zero. We call this truncated subtraction and write it `∸`. Read `m ≤ n` as “m is less than or equal to n.” Below, `≈` means that we read the same number on both sides.

```text
m ∸ n := n P m
5 ∸ 3 = 3 P 5 →* P (P (P 5)) ≈ 2
3 ∸ 5 = 5 P 3 ≈ 0
Z (5 P 3) ≈ 1
```

The last line asks whether three cookies are at most five. `Z` tests whether the difference is zero, and 1 means yes. To ask if there are enough for five children, reverse the question to `5 ≤ 3`. The answer is 0.

Now try pairing. We already have everything we need in `T`, `D` and the numeral `0`. Since `T a g →* g a`, two facing copies of T cancel each other.

```text
T a (T b) →* T b a →* a b
0 b       →* 1
T a D     →* D a →* 0
```

So `m T 0 (n T D)` answers `m ≤ n`. Wrap 0 in m copies of T on the left and D in n copies on the right. Try `2 ≤ 3`.

```text
2 T 0 (3 T D)
→* T (T 0) (T (T (T D)))
→* T 0 (T (T D))
→* 0 (T D)
→* 1
```

Each round removes a pair. If the left side runs out first, `0` gives one. If the right runs out first, `T a D` gives zero. In a tie we get `0 D`, which also gives one. That accounts for “or equal to.”

After the two pairs cancel, `0` ignores what remains on the right. We never need to find out how long it is. Let `□` stand for an unfinished expression. We already know the answer to `2 ≤ N (N □)` is yes for every natural number we put in the blank.

[Compare the two methods](https://tertiozhang.github.io/algebra-in-sk/#numbers/compare). Try `5 ≤ 5`, then change the right side to zero. Which method uses fewer S and K steps? The calculator counts individual reductions after expanding the names. On paper we can choose a different reduction order to see the pairs. The [research notebook](../../研究日志.md#L2179) gives the proof and four shortest terms for the pairing rules.

## Less than, equal to or greater than?

Imagine handing out cookies again. When no cookies remain, was there exactly one per child? Look to see whether anyone is still waiting. That last observation separates “too few” from “just enough.”

Keep `T` for pairing and `D` on the right. The old `0` on the left ignored what remained. Replace it with `W u`, where `u` is the answer we want when the left side runs out first.

```text
R := S K                   R a b →* b
V := S (S S) (K R)        V r u →* r R u
W u := S V (K u)          W u r →* V r u
Q m n u := m T (W u) (n T D)
```

Each pair still cancels two copies of `T`. Inspect what remains. The letters `a` and `b` stand for parts we have yet to open.

| Which side runs out first? | Last calculation | Result |
| --- | --- | --- |
| Left, `m < n` | `W u (T b) →* T b R u →* R b u` | `u` |
| Together, `m = n` | `W u D →* D R u →* 0 u` | `1` |
| Right, `m > n` | `T a D →* D a` | `0` |

Set `u` to `2` and the possible results are two, one and zero. Set it to `0` and only a tie gives one. This is an **equality test**. The same `V` can test for zero directly. We have `V n f x →* n R f x`, where `R` and the earlier `0` both return their second input.

## A comparison can choose a computation

We want to select `a`, `b` or `c` in the less, equal or greater case. Each slot can hold any expression. Wrap the first answer in `K` twice and the second once.

```text
C m n a b c := Q m n (K (K a)) (K b) c

C 2 3 a b c →* K (K a) (K b) c →* a
C 3 3 a b c →* 1 (K b) c       →* b
C 4 3 a b c →* 0 (K b) c       →* c
```

Now put the numbers themselves in those three slots.

```text
min(m,n) := C m n m m n
max(m,n) := C m n n n m
```

The smaller number is the **minimum** and the larger is the **maximum**. On a tie either input will do. We can also supply three actions. For example, `C 2 3 N I P` selects `N`. Give that action four and we get five.

[Try the three choices](https://tertiozhang.github.io/algebra-in-sk/#numbers/choose). Select “One of three terms” and make the numbers equal, then change one. Switch between the six-symbol and seven-symbol versions. Which one takes fewer reduction steps?

## Can you put five beans into pairs?

Take two beans at a time from a pile of five. After two pairs, one bean remains. A number that leaves one over is **odd**. A number that pairs up exactly is **even**. Zero leaves nothing over, so zero is even.

Each new bean flips the answer. Our zero test `V` does exactly that. Give it zero and you read one. Give it one and you read zero. Either version below works as `V`. The subscript counts the S and K symbols after expanding all names.

```text
R := S K
V₆ := S (S S) (K R)
V₇ := S I (K R)

V 0 f x →* 0 R f x →* f x
V 1 f x →* 1 R f x →* R f x →* x

Odd  n := n V 0
Even n := n V 1
```

`Odd` asks “Is it odd?” and `Even` asks “Is it even?” One means yes and zero means no. Read `5 V 0` as “start at zero and apply `V` five times.” The successive **readings** are **0 → 1 → 0 → 1 → 0 → 1**. Expand the definitions and use `f x` to read the answers.

```text
Odd  5 f x := 5 V 0 f x →* f x
Even 5 f x := 5 V 1 f x →* x
```

Two flips always bring you back to the same reading. That is why removing pairs leaves the answer unchanged, however large the pile. It also explains why starting at one answers the opposite question.

[Try zero, five and twelve](https://tertiozhang.github.io/algebra-in-sk/#numbers/parity). Computing `Odd 5 f x` takes 61 steps with `V₆` and 46 with `V₇`. At each flip the two versions take six and three steps to reach the same expression. Five flips save fifteen steps. Open “Expand into S and K” to see which rule each step uses.

## Which part should go first?

We used a zero test to flip two numbers. What if we only ask for zero and one to trade places? The search found three shortest solutions, each with five S and K symbols. Call one of them `H`. Recall that `1` stands for `I` and `0` stands for `K I`.

```text
H := S I K = S (S K K) K

H r → I r (K r) → K r (K r) (K r) → r (K r)
H 0 →* 0 (K 0) → 1
H 1 →* 1 (K 1) →* K 1 = 0
```

Each flip gives back the exact expression for the other number, ready for another flip. So `n H 0` tests for odd numbers and `n H 1` tests for even numbers. We can use twelve as `n` because it tells us how often to repeat the flip. The two starting terms cycle between zero and one. Using `H` as a general zero test would fail. For instance, `H 2 f x` stops at `S (K x) x`.

Try two flips. Start on the outside. The rule for `H r` leaves two copies of `r`. Here each copy is an unfinished `H 0`.

```text
H (H 0) →* (H 0) (K (H 0))
        →* 1 (K (H 0))
        →* K (H 0)
        →* K 1 = 0
```

Look at the second line. The first copy has become one, and the copy inside the parentheses still needs work. Go back to the start and do the inside first.

```text
H (H 0) →* H 1 →* 0
```

Both routes give zero. The stars on the arrows can hide many steps. [Switch between the two orders](https://tertiozhang.github.io/algebra-in-sk/#numbers/flip) for `12 H 0 f x`. Starting outside takes 1,575 steps. Starting inside takes 114. The starting expression and the two rules are identical. What changes is when we make the copies.

## Eight beans in groups of three

Pack eight beans into bags of three. You can fill two bags, with two beans left over. The number left over is the **remainder**. Write `8 mod 3 = 2`. Pairing beans used a cycle of two positions. Here we need three.

Wrap `I` in two layers of `K` and call the result `p`. Start at `p`. Each time you put down a bean, give `p` to the current expression.

```text
p := K (K I)
p p       → K I
(K I) p   → I
I p       →* p
```

Label the three positions zero, one and two. Start at the leftmost zero and follow eight arrows. Each arrow here stands for adding one bean.

```text
0 → 1 → 2 → 0 → 1 → 2 → 0 → 1 → 2
```

You land at position two. The SK expression there is `I`. Earlier we used `I` for one. How can this position give us the number two?

Look at the three identical lists of options below. Each outer `K` skips an option. Then `I` takes the next one. The selected number has just enough layers of `K` to discard all the options that follow it.

```text
K (K I) (K (K 2)) (K 1) 0 →* 0
K I     (K (K 2)) (K 1) 0 →* 1
I       (K (K 2)) (K 1) 0 →* 2
```

In the last line, `I` takes `K (K 2)`. The first `K` discards `K 1` and the second discards `0`, leaving `2`. **Give `I` the inputs `f x` and it acts once. Give that same `I` these three options and it selects two.**

### Any positive group size

Let `n` count the beans and `m` be the group size, at least one. This definition builds both the cycle and the options. Recall that `N` adds one more action and `B` composes two actions.

```text
Send a := S I (K a)                    Send a r →* r a
Pack   := S (Send K) I                 Pack i   →* i K i
Fill   := S (S (K S) (S B (K N))) (K Pack)
Fill g i →* g (N i) (i K i)

p := m K I K
t := n (Send p) p
Rem n m := m Fill (K t) 0
```

- `m K I` wraps `I` in m layers of `K`. Give it one more `K` to remove the outer layer. The resulting `p` takes exactly m moves to return to the start.
- `n` repeats “give `p` to the current state” n times to reach position `t`.
- `Fill` starts at zero. Each step advances the count and adds `i K i` to the options. That wraps the number i in i layers of `K`. Finally `K t` discards the count and gives `t` the options in descending order.

```text
Rem 8 3 f x →* f (f x)
Rem 9 3 f x →* x
Rem 8 1 f x →* x
```

[Change the group size](https://tertiozhang.github.io/algebra-in-sk/#numbers/remainder). With groups of one, each bean fills a bag, so the remainder is always zero.

## How many full bags?

Pack seven beans into bags of three. You fill two bags and have one bean left. The number of full bags is the **quotient**. Put the beans back together to check the answer. **7 = 2 × 3 + 1**.

Our cycle tracks how many beans are in the current bag. But after the first, fourth and seventh beans, it lands in exactly the same position. The position alone cannot tell us how many bags we have filled.

Replace the `I` at the center with `Send q`, where q counts the full bags. Recall that `N q` is one more than q.

```text
Send q := S I (K q)           Send q a →* a q
Start m q := m K (Send q) K
Carry m q →* Start m (N q)
```

Start at `Start 3 0`. For each bean, give `Carry 3` to the current expression. If an outer `K` remains, it discards that action. When only `Send q` remains, the next bean fills a bag. Then `Send q (Carry 3)` gives the count to `Carry 3`, which adds one and starts a new lap.

```text
0   K (K (Send 0))
1   K (Send 0)
2   Send 0
3   K (K (Send (N 0)))
4   K (Send (N 0))
5   Send (N 0)
6   K (K (Send (N (N 0))))
7   K (Send (N (N 0)))
```

The left column counts the beans. After beans one, four and seven, one outer `K` remains each time. The counts inside are zero, one and two.

### Getting both numbers in one pass

Let the position choose an answer as before. Each option `Slot i` now accepts the bag count q and returns it together with the remainder i. Use `Pair` to hold two numbers. The letter `h` stands for an action that receives them.

```text
Pair q i := S (Send q) (K i)       Pair q i h →* h q i
Slot i q →* i K (Pair q i)
```

Write the three options by hand using the familiar `2`, `1` and `0`. Let q stand for the bag count after the seventh bean.

```text
K (Send q) (Slot 2) (Slot 1) (Slot 0)
→ Send q (Slot 1) (Slot 0)
→* Slot 1 q (Slot 0)
→* K (Pair q 1) (Slot 0)
→ Pair q 1
```

The outer `K` skips `Slot 2`. The selected `Slot 1` discards the last option, `Slot 0`. The count passes from the center to the selected option. Now we have both the quotient and the remainder.

In the previous section `Fill` supplied numbers. Here `Load` supplies options that accept the bag count. Let `n` be the number of beans and `m` the capacity of each bag, at least one.

```text
Load g i →* g (N i) (Slot i)
t := n (Send (Carry m)) (Start m 0)
DivMod n m := m Load (K t) 0

DivMod 7 3 h     →* h (N (N 0)) (N 0)
DivMod 7 3 K     →* N (N 0)
DivMod 7 3 (S K) →* N 0
```

The first result keeps both numbers. Replace `h` with `K` to take just the quotient or with `S K` to take just the remainder. We build each number up from zero, so `N 0` and the earlier `I` are two ways to write one.

[Try the three buttons](https://tertiozhang.github.io/algebra-in-sk/#numbers/division). For seven beans in groups of three, two separate runs take 404 steps. A single run that returns both numbers takes 205. See the [full SK definitions and proof in Chinese](../../研究日志.md#L2541) for the exact difference.

<details>
<summary>Expand the definitions of Carry, Slot and Load</summary>

```text
I := S K K       B := S (K S) K       N := S B
T := S (K (S I)) K
Carry m := S (S (K (m K)) (S (K T) N)) (K K)
X := S (K S) (S (K K) (Send K))
Y := S (K (S (S (K S) T))) (S (K K) K)
Slot := S X Y
Load := S (S (K S) (S B (K N))) (K Slot)
```

Replace each name by its definition until only S, K, the inputs and parentheses remain. Try `Carry 3 0` first. Can you get `K (K (Send (N 0)))`?

</details>

## Does it divide evenly?

You have eight beans and each bag holds three. If you only want to know whether any beans are left over, you can skip counting the leftovers. Let `a` mean “exact fit” and `b` mean “some left over”. Write `n` for the beans and `m` for the size of a bag. Start with a positive bag size.

```text
I := S K K              T := S (K (S I)) K
Send p := S I (K p)     Cell := S (K K) T
p := m Cell K T I       Step p := S (Send p) (K I)
Test n m a b := n (Step p) K a (K b)
```

There are two shapes to recognize. `K` means we are back at the start. `Cell u` means we are one step away from `u`. Each bean triggers one `Step`.

```text
K a (K b)      → a
Cell u a (K b) →* T u (K b) →* K b u → b

Step p s       →* s p I
Step p K       →* p
Step p (Cell u) →* I u →* u
```

Even a single remaining `Cell` discards its contents and chooses `b`. Try `m = 3`. The term `3 Cell K` adds three layers. The next two arguments `T I` remove one, giving `p = Cell (Cell K)`. The left column counts the beans so far.

```text
0   K
1   Cell (Cell K)
2   Cell K
3   K

Test 6 3 a b →* K a (K b)      → a
Test 8 3 a b →* Cell K a (K b) →* b
```

[Try other numbers](https://tertiozhang.github.io/algebra-in-sk/#numbers/divides). For a bag size of zero, ask the question in terms of multiplication. Can you multiply `m` by some natural number to get `n`? Zero times any natural number is zero. So `Test 0 0 a b` selects `a` and `Test 8 0 a b` selects `b`. No division by zero occurs.

## A finite answer from an endless input

You have just eight beans. Once you know the bag holds at least nine, do you need to know its exact size?

`N` means “one more”. `Dup` applies its input to itself. `Grow` wraps the result in one more `N`. What happens when you give `Grow` to itself?

```text
N := S (S (K S) K)
Dup := S I I
Grow := S (K N) Dup
U := Grow Grow

U →* N (Dup Grow) →* N (Grow Grow) = N U
```

Each time you unfold the term, you get another `N` with the original `U` inside. It takes just 28 copies of S and K to write `U`, yet there is no last layer. Give it to the same test.

```text
Test 8 8 a b →* a
Test 8 9 a b →* b
Test 8 U a b →* b
```

Eight layers leave the answer open. Eight and nine give opposite results. Once we see the ninth layer, we know eight `Cell` layers remain after the first bean. Seven more beans still leave one layer. It selects `b` and throws away the unread part. The input `U` lies outside the natural numbers. We are seeing how the same operation behaves on a new kind of input.

[Step through all 318 reductions](https://tertiozhang.github.io/algebra-in-sk/#numbers/endless) · [Why does any tail work?](../../研究日志.md#L2599)

## Once, twice, four times

The term `U` can always give us another `N`. Could we write it another way? Give the action “add one” to an operation that performs its input twice.

```text
B := S (K S) K       L := S B I
L h x →* B h (I h) x →* h (h x)

R := S (S (K S) (S (K K) Dup)) (K L)
G := S (K (S I)) R
V := G G N
```

Start with `L`. Give it `N` and `L N` adds one twice. Give this new action to `L` and `L (L N)` adds one four times. We use `Dup` from the previous section. Passing `G` to itself keeps the doubling going.

```text
G G h →* h (G G (L h))

V →* N (G G (L N))
  →* N (N (N (G G (L (L N)))))
```

The first expansion gives one `N`. The next gives two more. The following blocks contain four, eight and so on. The action in each block determines the size of the next one. Give `U` and `V` to the same test. The right column counts individual S or K reductions from the short definition of the test.

```text
Test 8 U a b →* b      318
Test 8 V a b →* b      328
Test 9 U a b →* b      365
Test 9 V a b →* b      362
```

[Try changing 8 to 9](https://tertiozhang.github.io/algebra-in-sk/#numbers/blocks). Eight beans require nine layers. Nine beans require ten. That extra layer takes 21 steps for `U` and only 8 for `V`. A ten-step disadvantage turns into a three-step lead.

Both `U` and `V` can keep producing `N`. Here **the choice of representation changes the cost of reaching the same answer**. The [proof](../../研究日志.md#L2673) explains why even a different pure SK expression cannot distinguish the two by their final normal forms.

## Which six takes fewer steps?

Go back to walking six squares on paper. You can take two trips of three squares each, or three trips of two squares each. Give these expressions names.

```text
I := S K K           B := S (K S) K       N := S B
1 := I               2 := N 1             3 := N 2
SixA := B 2 3           SixB := B 3 2

SixA f x →* 2 (3 f) x →* 3 f (3 f x) →* f (f (f (f (f (f x)))))
SixB f x →* 3 (2 f) x →* 2 f (2 f (2 f x)) →* f (f (f (f (f (f x)))))
```

Both give six. Each uses 25 copies of S and K when written out. Each time another `f` appears, record the steps since the last one. We always reduce the leftmost outermost expression that matches a rule, one rule at a time.

| Term | 1st | 2nd | 3rd | 4th | 5th | 6th | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| `SixA` | 14 | 5 | 2 | 7 | 5 | 2 | 35 |
| `SixB` | 14 | 2 | 10 | 2 | 7 | 2 | 37 |

`SixA` finishes first. Now change the question. With just one bean, can you fill bags that hold six beans each and have none left over?

By the second square we know the bag is too big. Look at the first two columns. `SixA` takes 14 + 5 = 19 steps. `SixB` needs only 14 + 2 = 16. Add the same 28 steps for `Test` to each and the order reverses.

```text
Test 1 SixA a b →* b      47
Test 1 SixB a b →* b      44
```

[Switch questions](https://tertiozhang.github.io/algebra-in-sk/#numbers/sixes). Try three beans. Add the first four columns in each row before you look. Will the two terms finish together?

### What if we need every action?

Recall that `u v` reads as `v^u`. The term `2 3` triples the count twice, giving nine. Here `f¹⁸ x` means applying f eighteen times starting at x. The right column still counts reductions.

```text
Nine := 2 3
M := B Nine 2       M f x →* f¹⁸ x          126
W := B 2 Nine       W f x →* f¹⁸ x          129

M 2 f x →* f²⁶²¹⁴⁴ x                2,875,455
W 2 f x →* f²⁶²¹⁴⁴ x                2,863,573
```

When 18 acts as the exponent, each action asks for the remaining work twice. The work to reach the last action is repeated 131,072 times. Reading `W` alone costs three extra steps. Give it `2` and it saves 11,882 steps. Both runs read all 262,144 actions.

This matters when searching for expressions. Keeping only the fastest way to read 18 would lose the faster choice for the next calculation. [See the search limits, counting rules and proof](../../研究日志.md#L2762).

## What changes when we change the base?

Move the parentheses in a sum. Recall that `N` adds one and `A` adds two numbers. In this section we use the local names `P` and `Q` for two ways of writing five.

```text
I := S K K       B := S (K S) K       N := S B
A := B S (B B)   1 := I               3 := N (N 1)

P := N (A 3 1)       (3 + 1) + 1
Q := A 3 (N 1)       3 + (1 + 1)

P f x →* f (f (f (f (f x))))
Q f x →* f (f (f (f (f x))))
```

Both give five. Both take 32 steps to read in full. Look at where the steps go.

| | First | Second | Third | Fourth | Fifth |
|---|---:|---:|---:|---:|---:|
| P | 5 | 18 | 5 | 2 | 2 |
| Q | 18 | 5 | 2 | 5 | 2 |

Now calculate `2⁵`. The **base** is 2, so we double the count each time. The **exponent** is 5, so we double five times. Give `2` to P or Q. Each doubling repeats the remaining work twice. From left to right we pay the costs in the five columns 1, 2, 4, 8 and 16 times.

```text
P    5 × 1 + 18 × 2 + 5 × 4 + 2 × 8 + 2 × 16 = 109
Q   18 × 1 +  5 × 2 + 2 × 4 + 5 × 8 + 2 × 16 = 108

P 2 f x →* f³² x        109 + 217 = 326
Q 2 f x →* f³² x        108 + 217 = 325
```

Both calculations also pay for the doubling itself. It takes 7 steps each time and happens 1 + 2 + 4 + 8 + 16 = 31 times. That accounts for the extra 217 steps. Q finishes one step sooner.

Change the base to three. The copy counts now run 1, 3, 9, 27 and 81. Try working out the totals from the table.

```text
P 3 f x →* f²⁴³ x       320 + 1,452 = 1,772
Q 3 f x →* f²⁴³ x       348 + 1,452 = 1,800
```

Now P saves 28 steps. Look at the fourth column. P needs two steps and Q needs five. That difference counts eight times with base two and twenty-seven times with base three. **How we use five determines how often we repeat the later work.**

[Change the base and replay the steps](https://tertiozhang.github.io/algebra-in-sk/#numbers/fives) · [Which expressions can the search safely discard?](../../研究日志.md#L2831)

## What if the exponent is another power?

```text
I := S K K      B := S (K S) K      N := S B
A := B S (B B)  2 := N I            3 := N 2

J := I (I (I (I I)))
X := N (B I (N J))
Y := A I (N (2 I))
```

`I` gives back its input. Peel off the four outer copies of `I` in `J` and one `I` remains. In `2 I`, giving something back unchanged twice has the same effect as doing it once. Both expressions represent one. X multiplies one by two and adds one. Y adds one and two. We keep the extra work to see whether it matters *where* we do it.

```text
X f x →* f (f (f x))       5 + 11 + 10 = 26
Y f x →* f (f (f x))      15 +  5 + 11 = 31
```

Each number in a sum counts the steps until one more `f` appears. X wins by five steps. For two cubed, X takes 116 steps and Y takes 118. For three cubed, X still saves one step. In fact, **X wins for every positive integer base**. The three costs occur 1, b and b² times. Y takes `10 − 6b + b² = (b − 3)² + 1` extra steps. Squaring a number and adding one always gives a positive result.

What if we write one more `2`? `X 2` gives eight, so `(X 2) 2` multiplies eight copies of two to get 256. Keep the eight we just made. Where do the original three costs appear among its eight actions?

| Position in the eight | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| First cost | ✓ | | | | | | | |
| Second cost | ✓ | | | | ✓ | | | |
| Third cost | ✓ | | ✓ | | ✓ | | ✓ | |
| Copies in the outer power | 1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 |

Each doubling makes two copies of the remaining work. We pay the first cost once, at the start. We pay the second at the start of each group of four, for 1 + 16 = 17 copies. We pay the third at the start of each pair, for 1 + 4 + 16 + 64 = 85 copies. The doublings themselves add the same 2,808 steps on both sides.

```text
X 2 2 f x →* f²⁵⁶ x     5 × 1 + 11 × 17 + 10 × 85 + 2,808 = 3,850
Y 2 2 f x →* f²⁵⁶ x    15 × 1 +  5 × 17 + 11 × 85 + 2,808 = 3,843
```

**This time Y saves seven steps.** It saves six steps on the second action, seventeen times. That pays for ten extra steps on the first action and eighty-five extra steps on the third, with seven to spare. Knowing only that the inner calculation gave eight would hide this difference.

[Try the four calculations](https://tertiozhang.github.io/algebra-in-sk/#numbers/nested) · [Why exactly two twos?](../../研究日志.md#L2906)

## How many checks are enough?

```text
I := S K K      B := S (K S) K      N := S B
A := B S (B B)  2 := N I            3 := N 2

P := N (A (I I) I)
Q := B I (B 3 I)
```

Here is a fresh pair. `I I` reduces to `I`, so P adds one and one and then adds one more. Q multiplies one by three and then by one. Each expression expands to 27 copies of S and K in total.

```text
P f x →* f (f (f x))       5 + 17 + 2 = 24
Q f x →* f (f (f x))      17 +  7 + 4 = 28
```

P saves 12 steps on the first action, spends 10 extra on the second and saves 2 on the third. Could P lose if we repeated the second cost often enough?

Try cubing two. The three costs occur 1, 2 and 4 times. The doublings themselves cost the same 49 steps either way.

```text
P 2 f x →* f⁸ x       5 × 1 + 17 × 2 + 2 × 4 + 49 = 96
Q 2 f x →* f⁸ x      17 × 1 +  7 × 2 + 4 × 4 + 49 = 96
```

Try two more bases. The last column subtracts the cost of P from the cost of Q.

| Calculation | P | Q | Steps saved by P |
|---|---:|---:|---:|
| Read three | 24 | 28 | 4 |
| Cube two | 96 | 96 | 0 |
| Cube three | 230 | 230 | 0 |
| Cube four | 462 | 466 | 4 |

**For P and Q these four checks suffice.** Look at the last two costs. Each time we pay the second, P spends 10 extra steps. If we pay the third at least five times as often, P saves at least 2 × 5 = 10 steps in return. We still have the 12 steps saved on the first action.

For a base of five or more, the third cost occurs at least five times as often as the second. What about two layers of powers? Try two twos. [The table above](#what-if-the-exponent-is-another-power) gives 1, 17 and 85 copies. Exactly five times as many! P saves `12 − 10 × 17 + 2 × 85 = 12` steps. The full calculations take 3,272 and 3,284 steps.

This works for larger bases and taller stacks of powers too. With two or more layers, each with base at least two, the last cost occurs at least five times as often as the second. A base of one reduces the comparison to a shorter stack. Even if we mix in successors, sums and products, we can split the copy counts into rows for powers and add those rows column by column. P never loses on any row, so it cannot lose on the total.

**The two rows of costs tell us which questions to ask.** Another pair may need different checks. This conclusion covers the positive arithmetic operations used here when we read the entire answer. If we stop at the first action, we need a separate comparison.

[Read the proof and meet a pair that needs more tests](../../research/number_towers.md) · [Check the calculations](../../research/number_towers.py)

## What if we stop after five actions?

```text
I := S K K      B := S (K S) K      N := S B
A := B S (B B)  2 := N I            3 := N 2
P := N (A (I I) I)                  Q := B I (B 3 I)
```

Keep P and Q from the previous example. Imagine eight lamps in a row. Each time another `f` appears, turn on one more lamp. Which expression lights the first five sooner? The dots stand for unfinished work. The two tails can be different.

```text
P 2 f x →* f (f (f (f (f …))))      83
Q 2 f x →* f (f (f (f (f …))))      81

P 2 f x →* f⁸ x                      96
Q 2 f x →* f⁸ x                      96
```

Write down the **total steps so far** as each lamp lights up. Cover the columns after the fifth and compare the two rows.

| Lamps lit | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| P | 39 | 41 | 50 | 52 | **83** | 85 | 94 | 96 |
| Q | 43 | 45 | 56 | 58 | **81** | 83 | 94 | 96 |

After four lamps, P leads by six steps. The fifth costs P another 31 steps and Q only 23. That eight-step difference puts Q ahead by two. By the seventh lamp they are tied again.

Why the fifth lamp? Split the eight lamps into two groups of four. Lamp five starts the second group. Mark the places where we pay each of the three original costs.

- We pay the first cost only at lamp 1.
- We pay the second at lamps 1 and 5.
- We pay the third at lamps 1, 3, 5 and 7. Stop at lamp five and the last payment is still ahead.

So far we have paid the three costs 1, 2 and 3 times. The doublings themselves have cost 38 steps on either side.

```text
P    5 × 1 + 17 × 2 + 2 × 3 + 38 = 83
Q   17 × 1 +  7 × 2 + 4 × 3 + 38 = 81
```

The previous guarantee that P never takes longer depends on **reading the entire answer**. If we only want to know whether there is a fifth lamp, we can stop here.

[Choose a stopping point and inspect the SK step](https://tertiozhang.github.io/algebra-in-sk/#numbers/prefixes) · [How to find the worst stopping point](../../research/number_prefixes.md)

## What can one extra step change?

```text
I := S K K      B := S (K S) K      N := S B
A := B S (B B)  2 := N I            3 := N 2

J₃ := I (I I)    J₄ := I J₃    J₆ := I (I J₄)
T  := A (B I J₃) (I (I (2 I)))
X  := A (B I J₆) (A (3 I) (B I (B I I)))
Y  := A (I (2 (I (2 I)))) T
Z  := A (3 J₄) T
```

Start with the short names inside these expressions. The subscripts on `J₃`, `J₄` and `J₆` count copies of `I`. Returning an input unchanged several times has the same effect as doing it once. The same goes for `3 I`. Circle each part that represents one. You will find that T represents two, and X, Y and Z each add one and two.

```text
X f x →* f (f (f x))      31 + 31 + 14
Y f x →* f (f (f x))      48 + 25 + 15
Z f x →* f (f (f x))      49 + 25 + 15
```

Look closely at Y and Z. Only the first cost differs, by one step. Now try the same calculation twice. The second time, use `N` to add one to three before starting.

```text
X 2 2 f x       →* f²⁵⁶ x          2³ = 8       2⁸ = 256
(N X) 2 2 f x   →* f⁶⁵⁵³⁶ x        2⁴ = 16      2¹⁶ = 65,536
```

Replacing X with Y or Z leaves the final action count unchanged. Here are the total steps up to two points in the first calculation.

| Stop | X | Y | Z |
|---|---:|---:|---:|
| Action 241 | 4,392 | 4,389 | 4,390 |
| All 256 actions | 4,556 | 4,556 | 4,557 |

At action 241, X first falls three steps behind Y, its largest deficit. They finish tied.

Arrange the 65,536 actions in the second calculation in 256 rows of 256. Find the 241st place in row 241. There are 240 complete rows before it, so its position is

```text
240 × 256 + 241 = 61,681
```

| Stop after adding one | N X | N Y | N Z |
|---|---:|---:|---:|
| Row 1, place 241 | 4,642 | 4,648 | 4,650 |
| Row 241, place 241 | 1,102,716 | 1,102,710 | 1,102,952 |
| All 65,536 actions | 1,171,414 | 1,171,414 | 1,171,671 |

**Why did three steps become six?** For this calculation, the row and the place within it each contribute the original difference at that position. Each complete row before it also contributes the original finish difference. X and Y finished tied, so this last contribution is zero. Row 241 accounts for three steps and place 241 accounts for three more.

With Z, the finish difference matters. Z took one extra step at the finish, so crossing 240 rows adds 240 steps. Saving two steps on the row and another two on the place still leaves Z 236 steps behind X. Check the difference in the table.

Add one again. How far behind Y can X fall? The inner action count doubles again. Arrange the outer actions in a new square. The row and the place each contribute the previous deficit, and the finish difference stays at zero. This time the largest deficit is 6 + 6 = 12 steps. We can answer the question without even working out how large the next table would be.

[Why the row calculation works and how to skip repeated blocks](../../research/number_prefix_blocks.md) · [Replay the three expressions](../../research/number_prefix_blocks.py)

## Which solution comes first?

Split 50 into two squares. Squaring a number means multiplying it by itself. Allow zero and count a pair only once if we swap its entries. Earlier we supplied the numbers and asked SK for a sum. Now we supply the sum and ask SK to find the numbers. A polynomial equation for which we seek integer solutions is called a **Diophantine equation**. A number and its negative have the same square, so we can start at zero.

[Try 50, then 65](https://tertiozhang.github.io/algebra-in-sk/#numbers/squares). How can the same program find different answers first?

```text
F  := [xy]  A (B x x) (B y y)
XY := [uvh] h u v
Gap := [uvh] h v (A u v)
```

`[uvh]` takes three inputs in order, as in [Lesson 5](05-making.md). F adds the squares of two numbers. XY passes both numbers straight to h. Gap reads the first as the distance between the numbers and the second as the smaller number. Put F in the place of h and try the same inputs, 0 and 5. The sign `⇓` shows the result we read out.

```text
XY  0 5 F →* F 0 5         ⇓ 25
Gap 0 5 F →* F 5 (A 0 5)   ⇓ 50

Search XY  50 ⇓ (1, 7)     1 × 1 + 7 × 7 = 50
Search Gap 50 ⇓ (5, 5)     5 × 5 + 5 × 5 = 50
```

The program first raises the second input from zero. In direct coordinates, seven squared gives 49 and eight squared gives 64. We passed 50. Go back to seven and raise the first input from zero to one. That supplies the missing one. In gap coordinates, a gap of zero means the two numbers are equal. We already have a solution when we reach five.

Why can either reading reach every pair? Call the smaller number x and the larger y. We can hand over x and y directly. We can also hand over the gap y−x and the smaller number x. Adding them recovers y. Each search finds a solution with the smallest possible first input. **One finds the smallest x. The other finds the closest pair.**

Compare Gap A and Gap B on the page. Only the SK expression that adds the gap changes. Both find (5,5), taking 5,477 and 6,670 steps including readout. The choice of coordinates can change which pair appears first. The choice of addition can change how much work it takes to see that pair.

Try 7. The only squares small enough are 0, 1 and 4. No two of them add up to 7, even if we use one twice. This explains why the program reports no solution.

[How a single comparison rules out a whole row or column](../../research/diophantine_squares.md) · [Run the experiment](../../research/diophantine_squares.py)

## Can a smaller equation take more work?

We want two squares adding to 50, with the first number as small as possible. Can we use the answers for 25?

Recall that P takes one step back and A adds. The expression `x P y` takes x steps back from y. Here x never exceeds y, so the result is their difference. Hit packages two numbers and Miss signals that there is no solution.

```text
Lift := [xy] Hit (x P y) (A x y)
Lift 3 4 ⇓ (1, 7)
Lift 0 5 ⇓ (5, 5)
```

Why take the difference and the sum? Expand (4−3)² and (4+3)². The first contains two copies of −4×3 and the second two copies of +4×3. They cancel, leaving two copies each of 4² and 3². This doubles the sum of squares for any pair.

There is a catch. Among the answers for 25, (0,5) has the smallest first entry and (3,4) has the smallest gap. On the way back to 50, **the old gap becomes the new first entry**. To get the smallest first entry at 50, ask for the closest pair at 25.

How can SK halve 50? Imagine grouping 50 beans into pairs. Use e when no bean is left over and o when one is left over. The number that follows counts completed pairs.

```text
Seed := [eo] e 0
Step := [teo] t o (B e N)
0 Step Seed e o ⇓ e 0
1 Step Seed e o ⇓ o 0
2 Step Seed e o ⇓ e 1
3 Step Seed e o ⇓ o 1
4 Step Seed e o ⇓ e 2
```

Let e and o themselves be instructions for what to do next. With no leftover bean, e passes the count to the next search, swaps the goals and uses Lift to restore the answer. With one left over, o ignores the count and passes on the original problem. Below, j is the program that takes the problem and a and b are the two ways to read the coordinates.

```text
Base := ([jab] j a) Search
H    := [jabn] n Step Seed ([q] j b a q Lift Miss) (K (j a b n))

1 H Base XY Gap 50 ⇓ (1, 7)
1 H Base Gap XY 50 ⇓ (5, 5)
```

H takes a solver and returns another solver. The number at the front tells us how often to apply H. **Here a number counts transformations of a program.**

[Try 50, then 64 with Closest pair](https://tertiozhang.github.io/algebra-in-sk/#numbers/descent). Finding (1,7) for 50 originally takes 14,706 steps. Checking parity and counting again to get half takes 15,559. Passing on the count already in hand takes only 8,947. For 64, compare three layers with six. Which finishes first?

[How to derive the transformation and prove coverage](../../research/square_descent.md) · [Check with two reducers](../../research/square_descent.py)

## Two halvings in one step

Compare these two routes. B multiplies, so `B 2 x` doubles x.

```text
Twice := [xy] Hit (B 2 x) (B 2 y)
Lift 3 4 ⇓ (1, 7)
Lift 1 7 ⇓ (6, 8)
Twice 3 4 ⇓ (6, 8)
```

Take the difference and sum, then take the difference and sum again. Why do we always get twice the original numbers? Replace (3,4) by (x,y). The second difference is (y+x)−(y−x) = 2x and the second sum is (y−x)+(y+x) = 2y.

Start with 100. Dividing by four gives 25. Doubling both entries of its solution (3,4) gives (6,8). Could we miss any other solutions by working this way?

Cover a square grid with blocks two cells wide and two cells high. An even side length lets us cover the whole grid. An odd side length leaves a row and a column. Set aside their shared corner. The two remaining strips have the same even length, so together they contain a multiple of four cells. A square therefore leaves either zero or one on division by four. For two squares to add to a multiple of four, both remainders must be zero. **Both original numbers must be even, so every solution can make the return trip.**

Let SK decide when to divide by four. Count beans in groups of four. The letters `a b c d` are instructions for zero, one, two or three beans left over. The number after the chosen letter counts complete groups.

```text
Start := [abcd] a 0
Turn  := [tabcd] t b c d (B a N)
4 Turn Start a b c d ⇓ a 1
7 Turn Start a b c d ⇓ d 1
8 Turn Start a b c d ⇓ a 2
```

With no leftovers, pass the group count to the next round and double the two entries of the returning answer. With leftovers, let the original solver take over. Watch out for zero. Dividing zero by four gives zero again, so we return (0,0) immediately. Again and Rest below are abbreviations inside Body. Substitute their definitions before eliminating the letters.

```text
Again := [q] r r j q Twice Miss
Rest  := K (j n)
Body  := [rjn] n (K (n Turn Start Again Rest Rest Rest)) (Hit 0 0)
Quarter := Body Body

Quarter (Search XY) 100 ⇓ (0, 10)
Quarter (Search Gap) 100 ⇓ (6, 8)
Quarter (Search XY)  64 ⇓ (0, 8)
```

[Try 64](https://tertiozhang.github.io/algebra-in-sk/#numbers/quarters). The program goes from 64 to 16, 4 and 1. On the way back it takes (0,1) to (0,2), (0,4) and (0,8). Nobody had to tell it how many times to divide.

For targets like 4, 16, 64 and 256, formed by repeatedly multiplying by four, we can even predict exactly how many steps this program will take. Choose 4,096 and compare the predictions with the counts from the two SK rules.

Going from 64 to 4,096, the difference between the two counts grows from 1,618 to 6,994 steps. Yet dividing the difference by the smaller count gives about 41% at first and only about 4% at the end. The number of extra steps and the fraction of extra work tell different stories.

[How to predict the number of steps](../../research/square_quarter.md) · [Check each calculation](../../research/square_quarter.py)

## Which part of a number can we skip?

Can 12,800 be written as a sum of two squares? If so, which two numbers work? Keep both questions in mind as we change how we write the target.

```text
Pair  := [uvh] h u v
Value := [uv] v (B 4) u

Pair 50 0 Value ⇓ 50
Pair 50 1 Value ⇓ 200
Pair 50 4 Value ⇓ 12800
Pair 200 3 Value ⇓ 12800
```

Pair holds two numbers. The first is our starting value. The second tells us how often to multiply by four. The expression `B 4` performs that multiplication. The last two lines read as the same number.

The previous section showed that multiplying by four preserves the answer to the first question in both directions. To decide existence we can ignore the number of multiplications. To write down the two numbers, we need to double them the right number of times.

```text
Up       := [z] z Twice Miss
Full     := [jp] p ([uv] v Up (j u))
BaseOnly := [jp] p ([uv] j u)
j := Search Gap

BaseOnly j (Pair 50 4) (K (K yes)) no ⇓ yes
Full     j (Pair 50 4) Read m          ⇓ (80, 80)
```

Here j looks for the closest pair. BaseOnly solves the starting problem. When it finds (5,5), `K (K yes)` drops both numbers and leaves yes. Full applies Twice four times, producing (10,10), (20,20), (40,40) and (80,80). Check the answer yourself. The sum 80² + 80² is exactly 12,800.

[Change the exponent from 4 to 6](https://tertiozhang.github.io/algebra-in-sk/#numbers/factors) with Closest pair selected. The decision still costs 5,365 steps. Reading the pair goes from 7,964 steps to 15,344. Now try 3 as the starting value. Does a negative answer carry over too?

**What if we only have a long string of successors?** Imagine reading `N (N (N □))` with the end hidden. Fill the hole with one and we get four, which has a solution. Fill it with four and we get seven, which has none. However many successors we uncover, we can still complete the string to a perfect square or to a number leaving remainder three on division by four.

```text
N u f z → B f (u f) z
        → K S f (K f) (u f) z
        → S (K f) (u f) z
        → K f z (u f z)
        → f (u f z)
```

Each layer takes these five steps before the hidden u can affect the answer. Writing 12,800 this way takes 12,799 successors on one, and the final one needs two more steps. Just deciding existence then takes at least 63,997 steps. The earlier program can do it in 5,365 because the original input retains the multiplication history. Recovering that history from the long string would cost extra.

[Which questions require reaching the end?](../../research/square_guard.md) · [Check the reductions](../../research/square_guard.py)

## What changes if we switch off eight?

Let us build a sequence of answers that can stop early. Use the two selectors we already know for Yes and No. Every name below expands into S and K.

```text
Yes := K                 No := K I
Send t := S I (K t)      Node := [anh] h a n
Cell a b := Node a (Send b)
Seed := [b] b K          Move := [gb] b ([an] n g)
```

A `Node` holds an answer a and an instruction n for what comes next. `Seed` reads the answer. `Move` takes one step and leaves the remaining work to g. A `Cell` continues with another cell. If the next instruction is `K b`, it returns b and drops the remaining work.

```text
Seed (Node a n)       →* a
Move g (Cell a b)     →* g b
Move g (Node a (K b)) →* K b g → b
```

Return to sums of squares. Among the solutions for 50, choose the pair with the smallest first entry, (1,7). Multiply 50 by four and both entries double. Do that again. Each time, divide the larger entry by 12 and record the remainder.

| Multiplications by four, k | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Larger entry | 7 | 14 | 28 | 56 | 112 | 224 |
| Remainder | 7 | 2 | 4 | 8 | 4 | 8 |
| Accept 0, 4, 8 | No | No | Yes | Yes | Yes | Yes |
| Accept only 0, 4 | No | No | Yes | No | Yes | No |

In this example, let A and B′ stand for the last two rows. Unfolding `L L` once gives a Yes, a No, and then `L L` again.

```text
A := Cell No (Node No (K Yes))
L := [t] Cell Yes (Cell No (t t))
B′ := Cell No (Cell No (L L))

2 Move Seed A  →* Move (Move Seed) A
               →* Move Seed (Node No (K Yes)) →* Yes
5 Move Seed A  →* Yes
5 Move Seed B′ →* No
```

After two moves A can discard the remaining count. B′ needs to know whether the last move lands on Yes or No. Changing the answer for just one remainder, 8, makes those remaining moves matter.

[Switch off 8](https://tertiozhang.github.io/algebra-in-sk/#numbers/questions), then change the base from 50 to 9. The larger entry starts at 3. Its remainders go through 3, 6, 0 and stay at 0. Does switching off 8 still make a difference?

[How to classify all 4,096 questions](../../research/square_questions.md) · [Check the reductions](../../research/square_questions.py)

## When do both searches give the same answer?

Draw a grid with rows and columns numbered 0 through 11. Use the remainder of x to pick a row and the remainder of y to pick a column. Color the cells you accept purple. These expressions read the grid.

```text
W₀(t) := t                   Wᵣ₊₁(t) := K (Wᵣ(t))
Send t := S I (K t)          slot := W₁₁(I)
Index := [z] z (Send slot) slot
List(t₀,…,t₁₁) := [h] h W₁₁(t₁₁) … W₀(t₀)
Probe := [txy] t (Index x) (Index y)
```

The subscript on `W` counts layers of K. `Index` follows the remainder cycle. `List` puts twelve choices in reverse order. For example, 18 leaves remainder 6 when divided by 12. `W₅(I)` skips five options and reaches `W₆(t₆)`. That option discards the last six, leaving `t₆`.

Use `List` to hold the twelve answers in each row, with `Yes = K` for purple and `No = K I` elsewhere. Use one more `List` to hold the twelve rows. Color only row 9, column 2 and call this table T.

```text
Index 18 →* W₅(I)      Index 47 →* I
Index 33 →* W₂(I)      Index 38 →* W₉(I)

Probe T 18 47 →* T (Index 18) (Index 47) →* No
Probe T 33 38 →* T (Index 33) (Index 38) →* Yes
```

Both pairs solve the same equation. The sums 18² + 47² and 33² + 38² both equal 2,533. The search for the smallest x lands on (6,11) and answers No. The closest pair lands on (9,2) and answers Yes. This table gives matching answers on every earlier target. Here the answers differ for the first time.

[Try Complete groups](https://tertiozhang.github.io/algebra-in-sk/#numbers/orders). It colors 15 more cells. Why would adding just (6,11) fall short? Look at (6,23) and (9,22), the two solutions for 565. Now (6,11) and (9,10) need the same color too. For the two searches to agree forever, every cell reachable along those links must have the same color.

The 144 cells form 18 groups. Color whole groups and even the other solutions that neither search returns will give the same answer. [Why 126 comparisons suffice](../../research/square_orders.md) · [Check every link](../../research/square_orders.py)

## Can the same remainders come back?

Put two solutions into one expression and change all four numbers in a single step. Here `Twice` doubles **one number**. Substitute the definitions of `s` and `w` into `Advance` before expanding the brackets.

```text
Add   := B S (B B)
Twice := B 2
Four  := [xypqh] h x y p q

s := Add p q
w := Add s (Twice y)
Advance := [xypq] Four x (Add y (Twice (Add s y))) (Add p w) (Add q w)
Lift := [t] t Advance
```

`Four` hands four numbers to the next action. Deliberately put the two solutions for 25 in reverse order. The first pair misses the smallest x and the second misses the smallest gap.

```text
t := Four 3 4 0 5
Lift t   →* Advance 3 4 0 5
         ⇓ (3, 22, 13, 18)
2 Lift t ⇓ (3, 128, 88, 93)
```

Work through the first step. We have `s` = 0 + 5 = 5 and `w` = 5 + 8 = 13. Keep 3 and replace 4 with 4 + 2 × (5 + 4) = 22. Add 13 to both remaining numbers to get 13 and 18. Check that 3² + 22² and 13² + 18² both equal 493.

| Step | First pair | Second pair | Remainders on division by four |
|---:|---:|---:|---|
| 0 | (3,4) | (0,5) | 3, 0, 0, 1 |
| 1 | (3,22) | (13,18) | 3, 2, 1, 2 |
| 2 | (3,128) | (88,93) | 3, 0, 0, 1 |

At the second step all four remainders return. Now the first pair really has the smallest x and the second pair really has the smallest gap.

Look at the first pair. We have 3² + 128² = 16,393. Reducing 3 would mean increasing 128 to at least 129, but 129² already exceeds 16,393.

For the second pair, the sum is 181 and the gap is 5. Squaring the sum and the gap and adding gives twice the original sum of squares. A smaller gap would require a sum of at least 182, but 182² already exceeds 2 × 16,393.

[Try another starting point](https://tertiozhang.github.io/algebra-in-sk/#numbers/pell). The step preserves the first x and the second gap. As the other numbers grow, these fixed quantities eventually win. [Why the remainders return for every positive divisor](../../research/square_moduli.md) · [Replay the reductions](../../research/square_moduli.py)

## Can two cells meet in one equation?

Choose the remainders first. Then build the equation. Use `Four` and `Lift` from the last section. Read the four numbers in pairs, taking the remainder of each number on division by 4.

```text
seed := Four 11 49 29 41
Lift seed   →* Advance 11 49 29 41
            ⇓ (11, 287, 197, 209)
2 Lift seed ⇓ (11, 1673, 1177, 1189)
```

On the first step, 29 + 41 gives 70. Add two copies of 49 to get 168. Add 168 to each of the last two numbers. The second number gains two copies of (70 + 49). Try the next step yourself.

```text
11² + 1673² = 1177² + 1189² = 2,799,050
(11, 1673)   → (3, 1)   mod 4
(1177, 1189) → (1, 1)   mod 4
```

Now we have our equation. Choosing the smallest first number lands in cell (3,1). Choosing the closest pair lands in (1,1). Check both claims as in the last section. We have 11² below 2 × 1673 + 1, and the squared gap 12² below 2 × (1177 + 1189) + 1. The program chose the starting numbers and step count by integer arithmetic. Evaluating `2 Lift seed` in SK and reading all four numbers took 26,607 steps.

**Can we choose any two cells?** Try (0,0) and (5,0) with divisor 25. In the first cell both numbers are multiples of 25, so the sum of squares is divisible by 625. In the second cell the numbers are 5 + 25a and 25b. Their sum of squares always leaves 25 on division by 125. The two cells can never occur in a single equation.

Yet each can meet **(1,7)**. Write Yes or No in every cell. Suppose the two searches must read the same word on every equation. These two equations alone force the same word in all three cells. For any divisor, whenever a chain of equations can connect two cells, at most two equations suffice.

[Expand both equations](https://tertiozhang.github.io/algebra-in-sk/#numbers/stars) · [General test and proof](../../research/square_stars.md) · [Replay](../../research/square_stars.py)

## Can the same step run backward?

Suppose we want the two searches to land in (0,1) and (3,0) with divisor 4. What step could have brought us here?

Change how we read just the second number. Count around the circle 0, 1, 2, 3 in reverse. Zero stays zero, 1 becomes 3, 2 stays 2 and 3 becomes 1. Multiplying by 3 and taking the remainder does exactly that. In general, for divisor `N d` (one more than d), multiplying by d and taking the remainder counts backward. Here `B d y` multiplies d by y.

```text
Row    := [dxypq] Four x (Rem (B d y) (N d)) (Rem p (N d)) (Rem q (N d))
Mirror := [dt] t (Row d)
Rewind := [djt] Mirror d (j Lift (Mirror d t))
```

`Mirror` keeps the first remainder x, reads y in reverse and takes the remainders of the last two numbers. Write the desired cells in `goal`. Put the same `Lift` between two applications of `Mirror` to run backward.

```text
goal := Four 0 1 3 0
Mirror 3 goal                 ⇓ (0, 3, 3, 0)
Lift (Mirror 3 goal)          ⇓ (0, 15, 12, 9)
Rewind 3 1 goal               ⇓ (0, 1, 0, 1)

Lift (Four 0 1 0 1)          ⇓ (0, 5, 3, 4)
0² + 5² = 3² + 4² = 25
```

Both earlier pairs happen to be (0,1). Their sums of squares agree, so we can start right there. Go forward once. The first pair starts with 0, as small as possible. The second pair has gap 1. A closer pair would require equal numbers, and two equal squares always add to an even number. Divide 0, 5, 3 and 4 by 4. The remainders are exactly the requested 0, 1, 3 and 0.

**We recover the remainders.** They cannot tell us all the original integers. In general a separate program chooses a step count and finds two pairs with equal sums of squares in the earlier cells. In this example the pure SK backward calculation took 9,204 steps and the forward one took 643, both including readout.

[Try other cells](https://tertiozhang.github.io/algebra-in-sk/#numbers/rewind) · [Why compatible cells always work](../../research/square_rewind.md) · [Replay](../../research/square_rewind.py)

## What if the first check tells us too little?

Use the earlier `Search` with two ways of reading a pair. Here `A` adds and `F` squares both numbers and adds the results.

```text
A   := B S (B B)
F   := [xy] A (B x x) (B y y)
XY  := [uvh] h u v
Gap := [uvh] h v (A u v)

Search XY  169 ⇓ (0, 13)
Search Gap 169 ⇓ (5, 12)
```

The first pair starts with 0, as small as possible. The second has a gap of 7. Could another pair be closer?

Call the numbers p and q, their sum s and their gap d. We saw that the square of the sum plus the square of the gap is twice the original sum of squares. To make the gap as small as possible, make the sum as large as possible.

```text
F 0 13 ⇓ 169
F 5 12 ⇓ 169
F 17 7 ⇓ 338

338 − 18² = 14
338 − 17² = 49 = 7²
```

Since 19² exceeds 338, the largest candidate is 18. Taking 18 leaves 14, between 3² and 4². That rules out **only a sum of 18**. Try the next square. A sum of 17 works. Set aside the gap of 7 and split the remaining 10 evenly. Each share is 5. Put the 7 back on one side to get 5 and 12. This also proves that no smaller gap is possible.

The first square alone left the question open. The two pure SK searches found the correct pairs in 27,917 and 224,951 steps, including readout. You can check the short proof separately by hand.

[Change one try to two](https://tertiozhang.github.io/algebra-in-sk/#numbers/windows) · [How often does the first square suffice?](../../research/square_windows.md) · [Replay](../../research/square_windows.py)

## Can we keep impossible pairs out of the search?

Find two natural numbers whose squares add to 50. Reuse addition `A`, successor `N` and the sum of squares `F`. `Twice` doubles one number. Here are two ways to read a position u,v as a pair.

```text
Twice := B 2
D2    := [uvh] h (N (Twice u)) (N (A (Twice u) (Twice v)))
G2    := [uvh] h (N (Twice v)) (N (A (Twice v) (Twice u)))

D2 0 3 F ⇓ 50
G2 0 2 F ⇓ 50
```

Why only odd numbers? Dividing 50 by 4 leaves 2. A square can only leave 0 or 1. To make 2, both squares must leave 1. Both numbers must be odd, and the gap between two odd numbers is even.

In `D2`, u picks an odd number, starting at position 0. The other number is v steps of size two away. Hold u at zero and increase v. The only pairs tried are (1,1), (1,3), (1,5) and (1,7). The fourth already gives the smallest first number. `G2` swaps the jobs of u and v to find the smallest gap first.

The input can choose how to read a position. In this table x is the smaller number and d is the gap. Together they give the pair (x,x+d).

| Remainder on division by 4 | Choices for x | Choices for d |
|---:|---|---|
| 0 | Even | Even |
| 1 | Any natural number | Odd |
| 2 | Odd | Even |
| 3 | No pairs | No pairs |

<details>
<summary>See how 50 selects D2 and 7 skips the whole search</summary>

```text
D0 := [uvh] h (Twice u) (A (Twice u) (Twice v))
D1 := [uvh] h u (N (A u (Twice v)))
Miss := K I
Skip := K (K Miss)
Send a := S I (K a)
R := K (K (K I))
Route := [n] n (Send R) R (K (K (K Skip))) (K (K (Send D2))) (K (Send D1)) (Send D0)
Plan := [jn] Route n j n

Route 50 Search →* Search D2
Plan Search 50  ⇓ (1, 7)
Plan Search 7   →* Miss
```

Each application of `Send R` removes a K from the current state until it reaches I. One more step returns to R. The four positions select one of three ways to read a pair or `Skip`. The term `Skip j n` discards both arguments without inspecting j. To search for the smallest gap, swap the roles of u and v in all three decoders.

You can even replace the search program by the looping expression `(S I I) (S I I)`. On input 7, the same reduction order still reports no solution in 96 steps including readout. The remainder is 3, so the loop is never needed.

</details>

Finding the smallest first number for 50 originally took 11 probes and 14,706 SK steps. It now takes 4 probes and 5,809 steps. Try 13 too. The probe count drops from 8 to 7, yet the SK cost rises from 5,288 to 7,829. Computing the new coordinates takes work.

[Compare the two paths](https://tertiozhang.github.io/algebra-in-sk/#numbers/grids) · [Why one grid per remainder stops at four](../../research/square_grids.md) · [Replay](../../research/square_grids.py)

## When is it safe to stop?

Write 65 as a sum of two squares. Make the smaller number as small as possible. Keep addition `A`, the sum of squares `F` and `Twice` from above. `Quad` multiplies by four. Write `N³` and `N⁴` for three and four successive applications of the successor. Give the same `Search` three ways to read its inputs.

```text
Quad := B 4
U := [uvh] h (Quad u)      (N  (A (Quad u) (Twice v)))
V := [uvh] h (N (Quad u))  (N⁴ (A (Quad u) (Quad v)))
W := [uvh] h (N³ (Quad u)) (N⁴ (A (Quad u) (Quad v)))

U 1 1 F ⇓ 65        4 × 4 + 7 × 7 = 65
V 0 1 F ⇓ 65        1 × 1 + 8 × 8 = 65

Search U 65 ⇓ (4, 7)
Search V 65 ⇓ (1, 8)
```

Why three groups? Dividing 65 by eight leaves one. A square can leave only zero, one or four. To get one, we need a multiple of four and an odd number. Look at the smaller number x and the gap d.

| Decoder | First numbers x | Gaps d |
|---|---|---|
| U | 0, 4, 8, … | 1, 3, 5, … |
| V | 1, 5, 9, … | 3, 7, 11, … |
| W | 3, 7, 11, … | 1, 5, 9, … |

For example, V starts x at one and adds four each time. To make the larger number a multiple of four, the gap must start at three and go up by four. With u=0 and v=1 we get x=1 and gap 7, giving (1,8).

**U starts lowest, yet its answer starts too high.** It finds (4,7). We must still try V because it can start at one. V does find (1,8). Now we can skip all of W because it starts at three.

Try asking for the smallest gap. Swap u and v on the right of each definition to give the gap priority. U gives a gap of three. Which group can we skip? V cannot improve on three. W can have a gap of one, so we must check it. W has no solution, leaving (4,7).

Here Python chooses which groups to try. Each group runs the same SK search. [Why exactly three groups?](../../research/square_covers.md) · [Replay](../../research/square_covers.py)

## Can parentheses skip a search?

Order the three searches from the previous example by their smallest possible gaps. U, W and V have lower bounds 1, 1 and 3. We still want the closest pair whose squares add up to 65. This time an SK term decides whether to keep looking.

```text
Hit  := [xyab] a x y
Miss := K I
Best := [xyuv] C x u (Hit u v) (Hit x y) (Hit x y)
Keep := [bqxy] C y (A x b) (Hit x y) (Hit x y)
                            (q (Best x y) (Hit x y))
Cut  := [bpq] p (Keep b q) q
```

`Hit x y` means a pair was found. `Miss` means this group has no solution. Given two choices `a` and `b`, the first expression computes `a x y` and the second returns `b`. Use the earlier three-way comparison `C` and addition `A`.

`Cut b p q` asks p first. Suppose p finds (x,y) and every gap in q is at least b. If y≤x+b, we can stop. Otherwise we need q too. For a fixed sum of squares, a larger first number x forces a smaller second number y. This brings them closer together. So `Best` compares just the first numbers and keeps the larger one.

Call the three searches for the smallest gap u, w and v, using the swapped inputs from the previous example. Group them in two ways.

```text
L := Cut 3 (Cut 1 u w) v
R := Cut 1 u (Cut 3 w v)

u ⇓ (4, 7)      w ⇓ Miss      v ⇓ (1, 8)
L ⇓ (4, 7)      R ⇓ (4, 7)
```

**Cover up the last search v and try again.**

- On the left, combining u and w gives (4,7). Its gap is three. Even the best possible gap in v is no smaller, so the cover can stay on.
- On the right, u gives a gap of three and the remaining group might still give one. Inside that group, w comes up empty. This inner decision cannot see (4,7), so it asks for v.

Replace v by the endless computation `(S I I) (S I I)`. Under leftmost outermost reduction the left expression still gives (4,7). The right expression keeps running. When all three searches finish, both groupings agree on the answer. We have learned to ask one more question. Which inputs does that answer need?

[Leave the last search blank](https://tertiozhang.github.io/algebra-in-sk/#numbers/brackets) · [Compare any number of searches](../../research/square_brackets.md) · [Replay](../../research/square_brackets.py)

## Can two ways to write one change the winner?

How many times does a number apply an action f to a starting point z? Once means one. Here are two ways to do that. First look at `I` and `J`. Each returns its input unchanged.

```text
I := S K K
D := S I I
J := D (D (D (I I)))

E := [fz] J (f (I z))
L := [fz] I (f (J z))

E f z →* J (f (I z)) →* f (I z) →* f z
L f z →* I (f (J z)) →* f (J z) →* f z
```

Why does `J` return its input? `D t` computes `t t`. If t returns any input unchanged, `t t` returns t itself, ready to do that again. Start with `I I` and repeat three times to get `J`. Returning an input takes 2 steps with `I` and 67 with `J`.

`E` and `L` put the same work in different places. Each expands into 40 S and K symbols. Each takes 79 steps to reach `f z`. Now ask only to see the outer f. With `E`, we must first finish the work of `J`. With `L`, we can leave that work inside the argument of f.

Try 325. It has three decompositions into squares, 1²+18², 6²+17² and 10²+15². Pick the pair with the smallest first number. Keep `Hit` from above. Write `CutX` for the version of `Cut` that compares first numbers. If the left answer already starts with zero, we can skip the right side.

```text
BestX := [xyuv] C x u (Hit x y) (Hit x y) (Hit u v)
KeepX := [bqxy] C x b (Hit x y) (Hit x y) (q (BestX x y) (Hit x y))
CutX  := [bpq] p (KeepX b q) q

a := Hit E 18
b := Hit 6 17
c := Hit 10 15

p ⋄ q := CutX 0 p q
(a ⋄ b) ⋄ c ⇓ (1, 18)
a ⋄ (b ⋄ c) ⇓ (1, 18)
```

Change only `E` in a to `L`. Start with the three answers and count SK steps for merging and reading the result.

| Term for 1 | Read 1 alone | (a ⋄ b) ⋄ c | a ⋄ (b ⋄ c) |
|---|---:|---:|---:|
| E | 79 | 1,094 | **1,062** |
| L | 79 | **964** | 997 |

**The cheaper grouping switches sides.** Both ask all three groups and make four comparisons. On the left, 1 first competes with 6. The winning 1 then competes with 10. On the right, 6 competes with 10 before 1 enters the contest. Different parts of a number get read a different number of times.

In both columns `L` still beats `E`. Can we throw `E` away? Try two uses. `F₀` ignores its input and gives `I`. The term `Fₖ₊₁ u` becomes `u (Fₖ u)`, so we can apply an identity u repeatedly.

```text
F₀ := K I
Fₖ₊₁ := S I Fₖ
Aₖ(X) := Fₖ (X F₀ I) z
Bₖ(X) := X Fₖ I z
```

The first test repeats a whole call that ignores its argument. The second makes one call and uses its argument many times. Either way, substituting `E` or `L` for X gives z. At eight repetitions `L` saves 520 steps in the first test and `E` saves 455 in the second. **Each way to write one has a use where it wins.**

[Switch terms for 1](https://tertiozhang.github.io/algebra-in-sk/#numbers/ties) · [Search for the pairs from scratch](../../research/square_ties.md) · [Replay](../../research/square_ties.py)

## What must we multiply by?

Neither 15 nor twice 15 is a sum of two squares. Three times 15 works because `45 = 3² + 6²`. Can we read that 3 directly from 15?

Write `15 = 3 × 5`. Each factor is greater than one and divisible only by one and itself. We call such numbers **primes**. Group equal primes together. In `45 = 3² × 5`, the small 2 is the **exponent**. It counts how often 3 occurs. Give each prime and its count to an action h.

```text
F₁₅ := [h] B (h 3 1) (h 5 1)
F₄₅ := [h] B (h 3 2) (h 5 1)
Value := [pe] e p
```

`[h]` leaves a place for h. Here `B` multiplies, and `e p` reads as p raised to e. Giving `Value` to the first record reads out `3¹ × 5¹ = 15`. Now change just the action.

```text
First := [abcd] a
Turn  := [habcd] h b c d a
Need  := [pe] (p Turn First 0 0 0 (e Z 0)) p
```

`First` picks the first of four places. Each `Turn` moves one place forward, wrapping around after the fourth. Only primes leaving remainder 3 on division by 4 reach the fourth place. There `e Z 0` starts at zero and applies the zero test `Z` e times. An odd number of flips gives 1 and an even number gives 0. Apply the selected numeral to p. We read `1 p` as p and `0 p` as 1.

| Block | Place | Selected numeral | Contribution |
|---|---|---:|---:|
| 3¹ | fourth | 1 | 3 |
| 5¹ | second | 0 | 1 |
| 3² | fourth | 0 | 1 |

So `F₁₅ Need` reads as `3 × 1 = 3`. For `F₄₅ Need` we get 1, so 45 already works. We allow a zero square and require a positive multiplier. We supply the grouped primes in advance.

**Why must copies of 3 come in pairs?** A square leaves either 0 or 1 on division by 3. If two squares add to a multiple of 3, both remainders must be 0. Both original numbers are then divisible by 3. Divide them by 3 and their sum of squares loses a factor of `3 × 3`. Ask the same question again. In 15 a single 3 needs a partner.

Every prime leaving remainder 3 on division by 4 needs its own partner. The 3 and 7 in 21 cannot pair with each other, so the least multiplier is 21. **Changing the action lets the same SK record answer two questions. What is its value? What factor is missing?**

[Switch readings](https://tertiozhang.github.io/algebra-in-sk/#numbers/primes) · [Why the rule suffices](../../research/prime_readings.md) · [Replay](../../research/prime_readings.py)

## Which totals can we reach?

Start at 0. Take steps of 8 or 5 in either direction. Can you stop at 1? Two steps of 8 forwards and three of 5 backwards work. If the steps have sizes 12 and 8, can you stop at 6?

Combine symbols we already know. `A` adds, `B` multiplies and [DivMod](#how-many-full-bags) hands the quotient and remainder to the next action. `[ab]` leaves places for two inputs. Everything below expands into S and K.

```text
Lift   := [qhduv] h d v (A u (B q v))
Pass   := [cjlqr] c r (Lift q l) (Lift q j)
Loop   := [gabjl] b (K (DivMod a b (Pass (g g b) j l))) (j a 1 0)
Euclid := Loop Loop
```

First read the result. `Euclid a b j l` returns three natural numbers d, u and v. The first is the largest unit that divides both step sizes evenly, the **greatest common divisor**. If j is selected, read `a × u − b × v`. If l is selected, reverse the subtraction. The result should be d. Here ⇒ shows the numbers after readout.

```text
Euclid 8 5 j l  ⇒  j 1 2 3     8 × 2 − 5 × 3 = 1
Euclid 5 8 j l  ⇒  l 1 3 2     8 × 2 − 5 × 3 = 1
Euclid 12 8 j l ⇒  j 4 1 1    12 × 1 − 8 × 1 = 4
```

**Why is 6 out of reach?** Both 12 and 8 are multiples of 4. Every position we reach is a multiple of 4. Since `12 − 8 = 4`, repeating that pair of moves in either direction reaches every multiple of 4. This also proves that 4 is greatest. Any divisor of both 12 and 8 divides their difference, 4.

### How do 8 and 5 lead to 1?

Divide 8 by 5, leaving 3. Then divide 5 by 3. Keep using the smaller remainder.

```text
8 = 1 × 5 + 3
5 = 1 × 3 + 2
3 = 1 × 2 + 1
2 = 2 × 1 + 0
```

Why can we replace 8 and 5 by 5 and 3? With the original steps we can make 3 using `8 − 5`. With the new steps we can make 8 using `5 + 3`. **Exactly the same positions remain reachable.** Eventually the steps are 1 and 0, so every integer is reachable. Replace each remainder by the difference that produced it to recover the original moves.

```text
1 = 3 − 2
  = 3 − (5 − 3)
  = 2 × 3 − 5
  = 2 × (8 − 5) − 5
  = 2 × 8 − 3 × 5
```

### Where is the backwards direction stored?

Write a division as `a = q × b + r`. If the smaller problem gives `b × u − r × v`, replace r by `a − q × b`. The result is `b × (u + q × v) − a × v`.

Look back at `Lift`. It changes the counts u, v to v, u + q × v. Then `Pass` swaps j and l to record the reversal. Both counts stay natural. In `Loop`, zero b returns `j a 1 0`. Otherwise we divide and give the next problem to `g g`. In `b (K divide) stop`, zero repetitions select stop and any positive number selects divide. Leftmost outermost reduction skips the discarded branch.

Let x and y count steps, with negative numbers for backwards moves. We get the **integer equation** `8x + 5y = 1`. The equality `8 × 2 + 5 × (−3) = 1` is an example of **Bézout’s identity**. Multiply both counts by 31 to reach 31 with `(62, −93)`. Taking five fewer steps of 8 and eight more of 5 keeps the same total. Do that twelve times to get `(2, 3)`. Try target 31 with t set to −12.

Two zero steps can only reach 0. There is no greatest positive common divisor in that case. We set the result to 0 by convention.

[Try the steps](https://tertiozhang.github.io/algebra-in-sk/#numbers/euclid) · [The solver and all integer solutions](../../research/euclid.md) · [Replay](../../research/euclid.py)

## What if we can only move forwards?

We reached 1 using `2 × 8 − 3 × 5`. Now take only forward steps of 5 or 8. Which positions can we still reach? One 5 and one 8 count as a single solution in either order. Write down one number for each position, the number of solutions.

Call the whole sequence `Ways`. Every symbol below expands into S, K and application. Read the last line from the inside out, starting with `Unit`.

```text
Right  := S K
Tail   := [t] t Right
Pad    := [th] h 0 t
Zeros  := [gh] h 0 (g g)
Unit   := [h] h 1 (Zeros Zeros)
Zip    := [gabh] h (A (a K) (b K)) (g g (a Right) (b Right))
Extend := [gdt] Zip Zip t (d Pad (g g d t))
Allow  := Extend Extend
At     := [nt] n Tail t K
Ways   := Allow 8 (Allow 5 Unit)
```

`Unit` is `1, 0, 0, …`. Before we allow any steps, staying put counts once and nothing else is reachable. `Allow 5` introduces steps of 5. `Allow 8` adds steps of 8. Starting at position 0, `At` skips the specified number of entries and reads the next one.

```text
At 13 Ways f x →* f x
At 14 Ways f x →* x
At 40 Ways f x →* f (f x)
```

The answers are 1, 0 and 2. There is only `5 + 8` for 13, nothing for 14, and either eight 5s or five 8s for 40.

### How can we write down a list that never ends?

A stream gives its first entry and the rest to h. `K` takes the first entry and `Right` takes the rest. `Zeros Zeros` gives a zero and itself. `Pad` puts a zero in front of a stream. `Zip Zip` adds corresponding entries.

When we introduce steps of 8, the solutions for 40 fall into two groups. For those using no 8, read position 40 of the old stream. For those using at least one 8, remove one 8 and read position 32 of the new stream. Removing and restoring that step undo each other. The groups are disjoint and cover every solution.

`Extend` says that **the new stream is the old stream plus the new stream shifted eight places to the right**, with eight leading zeros. Each time the new stream refers back to itself, the requested position is smaller. A finite term defines infinitely many entries, and we can read any specified entry in finitely many reductions.

### Why is 27 the last gap?

Start a row for each number of 8s. Add 5 at each move to the right.

```text
 0    5   10   15   20   25   30   …
 8   13   18   23   28   33   38   …
16   21   26   31   36   41   46   …
24   29   34   39   44   49   54   …
32   37   42   47   52   57   62   …
```

Five 8s can be exchanged for eight 5s, so these five rows decide reachability. Their starting positions leave remainders 0, 3, 1, 4 and 2 on division by 5, one for each possibility. Each row covers every later position with its remainder. The last row starts at 32, so the last gap is `32 − 5 = 27`.

Pair the ends of the interval from 0 to 27 and work inwards. **Exactly one position in each pair is reachable.** Try 13 and 14. Change the endpoint to 67 and the counts in each pair add to two. For 27 and 40, one count is zero and the other is two.

[Pick a position and see its partner](https://tertiozhang.github.io/algebra-in-sk/#numbers/forward) · [Why the sum stays constant](../../research/forward_steps.md) · [Replay](../../research/forward_steps.py)

## How can two rules give the same count?

Write 4 as a sum of positive integers. A single number is allowed, and changing the order gives the same answer. Each such sum is an **integer partition**.

```text
4      3 + 1      2 + 2      2 + 1 + 1      1 + 1 + 1 + 1
```

There are five. We now allow every positive step size from the previous section. When making 4, we will never need a step of 5 or more. Let the target n itself decide how many step sizes to add, then use it again to read entry n.

```text
More := [gd] Allow d (g (N d))
Part := [n] At n (n More (K Unit) 1)

Part 4 f x →* f (f (f (f (f x))))
```

`N` adds one. Each `More` introduces the current size d and passes the next size to g. When no sizes remain, `K Unit` supplies the starting stream. `Part 0` reads as 1 because there is one way to make zero, using no parts.

### Look at the five sums again

Requiring odd parts leaves `3 + 1` and `1 + 1 + 1 + 1`. Requiring distinct parts leaves `3 + 1` and `4`. Each rule leaves two answers. What about 9?

**Pack** merges two equal parts until nothing repeats. **OddParts** splits an even part into equal halves until every part is odd. `Nil` is the empty list and `Cons x t` puts x in front of list t. The symbol ⇒ shows the SK result read out in decreasing order.

```text
P := Cons 3 (Cons 3 (Cons 2 (Cons 1 Nil)))

Pack P             ⇒ 6 + 2 + 1
OddParts P         ⇒ 3 + 3 + 1 + 1 + 1
Pack (OddParts P)  ⇒ 6 + 2 + 1
OddParts (Pack P)  ⇒ 3 + 3 + 1 + 1 + 1
```

The first line merges two 3s. The second splits the 2. In the last two lines, doing the other operation first makes no difference to the final partition.

### Why does each partner fit?

Take `3 + 3 + 1 + 1 + 1`. The two 3s combine to make 6. Three 1s give a 2 with a 1 left over. Its partner is `6 + 2 + 1`.

Group 1, 2, 4, 8, … together because splitting them fully gives only 1s. Group 3, 6, 12, … together because they split into 3s. Every positive integer belongs to exactly one such group. Merging equal parts stays inside that group.

Suppose the first group gives an odd number of 1s after splitting. A sum with distinct parts must retain one 1. For an even number, it cannot retain a 1. Divide the remaining parts by two and ask the same, smaller question. Each decision is forced. The same argument works starting from 3 or any other odd number.

Put partitions in the same family if fully splitting them gives the same odd parts with the same multiplicities. Each family therefore has a unique all-odd sum and a unique sum with no repeats. Applying the other operation finds its partner and switching back recovers the original partition. This is called a **bijection**. The 30 partitions of 9 form eight families. We get eight odd partitions and eight distinct partitions.

### Expand the operations

Reuse [the three-way choice C](#a-comparison-can-choose-a-computation) and [division with remainder](#how-many-full-bags). `Fold` works from the end of a list. It starts with l for the empty list, then hands each x and the result so far to f.

```text
Nil    := [ch] h
Cons   := [xtch] c x t
Act    := [gflxt] f x (g g f l t)
Each   := [gflt] t (Act g f l) l
Fold   := Each Each

Place  := [gxyu] C x y (Cons x (Cons y u))
                       (g g (A x x) u)
                       (Cons y (g g x u))
Insert := [gxt] t (Place g x) (Cons x Nil)
Pack   := Fold (Insert Insert) Nil

Halve    := [gxqr] r (K (Cons x)) (B (g g q) (g g q))
Split    := [gx] DivMod x 2 (Halve g x)
OddParts := Fold (Split Split) Nil
```

`Place` compares the incoming x with the current y. On a match it inserts `A x x` into the rest. `Halve` receives the quotient q and remainder r on division by 2. If r is 1, prepend x. For r equal to 0, `B` composes the action of splitting and prepending q with itself. **The result of splitting a single number is an action we can use again.**

[Find partners for the partitions of 9](https://tertiozhang.github.io/algebra-in-sk/#numbers/partitions) · [Why the families have different sizes](../../research/partitions.md) · [Replay](../../research/partitions.py)

## How many pairs change order?

For partitions, `3 + 1` and `1 + 3` count as the same answer. Now give each position a different label and watch the order. Rearranging the labels, using each exactly once, gives a **permutation**.

Let h receive the arguments in their new order. `Swap` exchanges the first two. Remember `B` from multiplication? Put it in front of `Swap` and see which pair moves.

```text
B    := S (K S) K
Swap := [hxy] h y x

Swap h a b c     →* h b a c
B Swap h a b c   →* Swap (h a) b c →* h a c b
B (B Swap) h a b c d →* h a b d c
```

In `B p h x →* p (h x)`, h has already received x. The action p can rearrange only the remaining arguments. Each B moves the action one place to the right. Thus `i B Swap` skips i positions and exchanges the next two.

### Multiply by rearranging

```text
Push   := [p] B Swap (B p)
Slide  := [n] n Push I
Across := [np] B (B p) (Slide n)
Block  := [mn] m (Across n) I

Block 2 3 h a b c d e →* h c d e a b
```

`Slide n` moves the first item past n others. To pass one more, swap the first two and shift the previous action one place to the right. `Block m n` moves the first m items past the next n items, preserving the order within each block.

Give a, b, c, d and e the labels 1, 2, 3, 4 and 5. The new row is `3 4 5 1 2`. A pair with its larger label first is an **inversion**. Each of 3, 4 and 5 now comes before both 1 and 2. That gives six inversions. In general every item in the first block passes every item in the second, giving `m × n` inversions.

### Can we recover the number of swaps?

Each arrow below exchanges two positions. The first route swaps the ends directly. The second swaps only neighbours.

```text
1 2 3  →  3 2 1
1 2 3  →  2 1 3  →  2 3 1  →  3 2 1
```

The same result takes either one swap or three. We can always add two more by swapping a pair and swapping it back. So the result cannot determine the exact number of swaps. Could we use two or four instead?

Swapping neighbours changes the relative order of just that pair. The inversion count increases or decreases by one, switching between even and odd. A swap at distance d moves one item d places, then moves the other back d−1 places. That takes `2d−1` adjacent swaps, always an odd number.

**Starting in increasing order, the swap count and the final inversion count have the same parity.** Both are even or both are odd. So an even number of swaps cannot produce the reversal above. With two identical labels a swap might be invisible. Giving the positions distinct labels prevents that ambiguity.

### Have SK do the counting

Use [the previous list operations](#expand-the-operations), now keeping the order. `Row` gives the permutation p the labels 1 through n and collects the resulting list. `Tick` adds one for each smaller label to the right. `Head` counts the pairs starting at the current item. `Scan` continues through the rest. Each application of `Z` toggles between zero and one. Here ⇒ means the value after readout.

```text
End    := [h] h Nil
Take   := [ghx] g (B h (Cons x))
Feed   := [ghx] g (h x) (N x)
Row    := [np] n Feed K (p (n Take End I)) 1
Tick   := [xyu] C x y u u (N u)
Head   := [gxt] A (Fold (Tick x) 0 t) (g g t)
Scan   := [gt] t (Head g) 0
Inv    := [np] Scan Scan (Row n p)
Parity := [np] Inv n p Z 0

Row 5 (Block 2 3)      ⇒ [3, 4, 5, 1, 2]
Inv 5 (Block 2 3)      ⇒ 6
Parity 5 (Block 2 3)   ⇒ 0
B 2 3                  ⇒ 6
```

We now have two routes to multiplication. `B 2 3` repeats an action of three steps twice. `Inv 5 (Block 2 3)` first rearranges the labels and then counts inversions, without receiving six as input.

[Swap two blocks](https://tertiozhang.github.io/algebra-in-sk/#numbers/permutations) · [What an abelian group can remember](../../research/permutation_sign.md) · [Replay](../../research/permutation_sign.py)

<a id="factoradic"></a>
## How can 17 rearrange four cards?

Start with 1, 2, 3, 4. Skip two cards and take 3. From 1, 2, 4 skip two again and take 4. From 1, 2 skip one and take 2. Only 1 remains. You drew **3, 4, 2, 1**.

Write the three skip counts backwards to get 1, 2, 2. W passes them to an action h of your choice. Reuse `Swap` and `Slide` from the preceding lesson, successor N, addition A and multiplication B.

```text
W       := [h z] h 1 (h 2 (h 2 z))
Layer   := [d t r] A d (B r (t (N r)))
Value   := [w] w Layer (K 0) 2
Draw    := [d] d ([p] B (B p) Swap) I
Select  := [d p] B (Draw d) (B p)
Restore := [d p] B (B p) (Slide d)
Build   := [f w] w ([d t p] t (f d p)) I I
Deal    := Build Select
Undo    := Build Restore
```

```text
Value W                ↝ 17
Deal W h a b c d       →* h c d b a
Undo W h a b c d       →* h d c a b
Deal W (Undo W h) a b c d →* h a b c d
```

**Read a number.** `Value` computes 1 + 2 × (2 + 3 × 2), or 1 × 1 + 2 × 2 + 2 × 6. The weights 1, 2, 6 are factorials. We write 1!, 2!, 3! for 1, 1 × 2, 1 × 2 × 3. This way of writing numbers is called the **factorial number system**.

Why 17? Sort the arrangements by first card, breaking ties by the next card, and so on. Starting with 3 skips two groups of six. Taking 4 next skips two groups of two. Taking 2 skips one last arrangement. There are 12 + 4 + 1 = 17 earlier rows, so the rank is 17 when we start counting at 0.

**Read an action.** `Draw 2` brings the third card to the front. `Slide 2` puts it back. Select makes the last instruction it reads act first. Restore undoes the remaining cards before returning the first card. The arguments a, b, c, d could themselves be operators.

### Where did one card go?

```text
Loop   := [a g u] u a (g g)
Repeat := [a] (Loop a) (Loop a)
Prefix := [m l h z] m ([t q] q ([d r] h d (t r))) (K z) l

Deal (Prefix 3 (Repeat 1)) h a b c d →* h b c d a
```

`Repeat 1` keeps producing ones. `Prefix` takes just as many as requested. Three digits give 2, 3, 4, 1. Four give 2, 3, 4, 5, 1. Each deal can be undone. Card 1 is always last. Yet the first position eventually always shows 2, the second shows 3, and each fixed position shows its number plus one. The infinite sequence read this way has no 1 anywhere.

Now use one fixed stream U. Write 0, then all two-digit words 00, 01, 10, 11, then all three-digit words over 0, 1, 2, and continue. Set `Open := [m] Deal (Prefix m U)`. To start with 3, 1, 2, skip 2, 0, 0. We want the last three digits read to be 002. Stage one contributes 1 digit, stage two contributes 8, then 000, 001, 002 contribute 9 more. Stop at digit 18. In the next stage, stop after 0000, 0001, 0002 at digit 102. The same first three cards return.

[Choose three cards](https://tertiozhang.github.io/algebra-in-sk/#numbers/factoradic) · [The SK definition of U and how to choose any beginning](../../research/factoradic.md#address)

<a id="factorial-fraction"></a>
## What fraction hides in the digits of 17?

The word 1, 2, 2 gave us 17 and dealt four cards in the order 3, 4, 2, 1. Now measure pieces of a sheet of paper. Add one half, two sixths and two twenty-fourths, all measured against the same whole sheet.

```text
1/2 + 2/6 + 2/24 = (12 + 8 + 2)/24 = 11/12
```

The first digit counts pieces of size 1/2!, the second 1/3!, the third 1/4!. What if every digit is 1? One way of writing the constant e starts with two ones followed by just these smaller pieces.

```text
e = 1 + 1 + 1/2! + 1/3! + 1/4! + …
```

In the last lesson `Repeat 1` kept pushing card 1 to the end. Read the same term this way and it gives **e−2**.

### How does SK write the digits?

Reuse addition A, multiplication B and successor N. `Div x q f` divides x by q and calls `f d v` with quotient d and remainder v. `Word q a c m` starts with remainder a and reads m copies of c. Choose 0 for a/q or 1 for (a+e−2)/q. Here q is a positive integer and a ranges from 0 through q−1.

```text
Cut    := [q x r u] Div (A (B r u) x) q
Turn   := [q h x t r u] Cut q x r u ([d v] h d (t (N r) v))
Split  := [q a w h z] w (Turn q h) (K (K z)) 2 a
Stream := [m c] Prefix m (Repeat c)
Word   := [q a c m] Split q a (Stream m c)
```

```text
Word 12 11 0 4  ↝ [1,2,2,0]
Word  4  3 1 4  ↝ [1,2,2,1]
Word  2  0 1 8  ↝ [0,2,0,3,0,4,0,5]
```

In the first line, multiply 11 by 2 and divide by 12 to get 1 with remainder 10. Multiply 10 by 3 and divide to get 2 with remainder 6. Multiply 6 by 4 and divide to get 2 with remainder 0. All later digits vanish. Two digits cannot suffice because they only give whole multiples of one sixth.

The second line represents (e+1)/4. Add 1 after each multiplication before dividing. The first three digits give the same rank 17 and the same deal. The fourth separates the two numbers. The last line represents (e−2)/2. Odd positions give 0 and the even ones count up from 2.

### Can we skip digits?

Try (e−2)/12. The first division leaves 1. At the second position, 3 × 1 + 1 leaves 4. At the third, 4 × 4 + 1 gives quotient 1. Remember the 4 that entered this third division.

| Position | 3 | 15 | 27 | 39 | 51 |
|---|---|---|---|---|---|
| Digit | 1 | 5 | 9 | 13 | 17 |

Each jump of 12 adds 4. The incoming remainder is always 4 at these positions. Increasing the multiplier by 12 adds 48 to the dividend. Digit 51 is therefore 1 + 4 × 4. Starting at position 2 would give the wrong answer because the remainders have yet to settle into their cycle.

[Choose a position](https://tertiozhang.github.io/algebra-in-sk/#numbers/factorial-fraction) · [Why position 3 is the exact starting point](../../research/factorial_fraction.md#jump)

## How many necklaces can four beads make?

Use [Slide](#how-many-pairs-change-order) on an entire row. Since `P n` is one less than n, `Slide (P n)` moves the first entry to the end. The number j repeats this action j times. We need at least one bead.

```text
Turn := [nj] j (Slide (P n))

Turn 4 1 h a b c d →* h b c d a
Turn 4 2 h a b c d →* h c d a b
Turn 4 2 h a b a b →* h a b a b
```

The last row looks unchanged after a shift of two. Let A and B stand for two colors and join the four beads in a ring. **Rows that match after a rotation give the same necklace.** You can change the starting point. Always read in the same direction.

Two choices at each of four positions give 16 rows. Dividing by four would give four necklaces. Here is one row for each necklace, with the number of different rows it can produce underneath.

```text
AAAA    AAAB    AABB    ABAB    ABBB    BBBB
  1       4       4       2       4       1
```

There are **six necklaces**. Read `AAAA` from anywhere and you get the same row. The alternating ring gives only `ABAB` and `BABA`. The ring `AAAB` gives four rows. Dividing by four undercounts the rings with fewer readings.

### Change the question

How many rows stay exactly the same when we shift by 0, 1, 2 or 3 places?

| Shift | Rows left unchanged | Count |
| --- | --- | ---: |
| 0 | All rows | 16 |
| 1 | AAAA, BBBB | 2 |
| 2 | AAAA, ABAB, BABA, BBBB | 4 |
| 3 | AAAA, BBBB | 2 |

The average is `(16 + 2 + 4 + 2) ÷ 4 = 6`. Why can we divide by four now? `AAAA` has one row counted four times. `ABAB` has two rows counted twice each. `AAAB` has four rows counted once each. **Every necklace contributes exactly four to the sum.**

Let SK compute the table for q colors and n beads. `First` keeps only the greatest common divisor from [Euclid](#which-totals-can-we-reach). `Fix` counts the rows unchanged by shift j. `Sum` adds those counts from 0 through n−1. `Neck` uses [division with remainder](#how-many-full-bags).

```text
First := [duv] d
Fix   := [qnj] Euclid n j First First q
AddAt := [fgj] A (f j) (g (N j))
Sum   := [nf] n (AddAt f) (K 0) 0
Neck  := [qn] DivMod (Sum n (Fix q n)) n
```

For a shift of two, positions 1 and 3 must match, as must positions 2 and 4. Each group gets its own choice of color. The number of groups is the greatest common divisor of 4 and 2, namely 2. Recall that applying one numeral to another as `d q` raises q to the power d. The symbol ⇒ shows a reading. The last two lines select the quotient and the remainder.

```text
Fix 2 4 2     ⇒ 2 2 ⇒ 4
Sum 4 (Fix 2 4) ⇒ 16 + 2 + 4 + 2 ⇒ 24
Neck 2 4 K     ⇒ 6
Neck 2 4 (S K) ⇒ 0
```

### With five beads, why set aside only two rows?

Five is prime. Repeat any one shift of 1, 2, 3 or 4 places and you visit every position. Only a single color all the way around can stay unchanged. Set aside those two rows. The remaining 30 of the 32 rows fall into groups of five, giving six necklaces. Add back the two solid colors to get eight.

For any prime p and any positive number q of colors, the same argument gives **p divides qᵖ − q**. This is Fermat’s little theorem. We reached a fact about divisibility by counting rings.

[Turn the rings](https://tertiozhang.github.io/algebra-in-sk/#numbers/necklaces) · [General proof](../../research/necklaces.md) · [Reproduction](../../research/necklaces.py)

## Which two factors are hidden in Pascal’s triangle?

In the previous section we counted all necklaces with two colors. Now require exactly j purple beads. First lay out the beads in a row and number the positions. How many ways can we choose j out of n positions to color purple?

Reuse the [streams for counting walks](#what-if-we-can-only-move-forwards). `Unit` starts with 1 followed by zeros. `Pad` puts a zero at the front. `Zip Zip` adds two streams entry by entry, and `At` reads one entry. Number both rows and columns from zero.

```text
NextRow := S (Zip Zip) Pad
Pascal  := [n] n NextRow Unit
Choose  := [nj] At j (Pascal n)
```

When a new position appears, there are two possibilities. **Leave it out** and keep every old choice of j positions. **Include it** and add it to each old choice of j−1 positions. That is why we add the old row to a copy shifted one place to the right. Here we go from two positions to three.

```text
NextRow t → Zip Zip t (Pad t)

     1  2  1  0  0  …
  +  0  1  2  1  0  …
  -------------------
     1  3  3  1  0  …

Choose 3 2 f x →* f (f (f x))
```

We can choose positions 1 and 2, 1 and 3, or 2 and 3. The SK reading is also 3. We call `Choose n j` a **binomial coefficient**, written $\binom{n}{j}$. Put these rows one below another, leaving off the trailing zeros, to get **Pascal’s triangle**.

### The first nonzero remainder

Divide each entry of row 6 by 6 and write the remainder below it.

```text
j            0   1   2   3   4   5   6
Choose 6 j   1   6  15  20  15   6   1
mod 6        1   0   3   2   3   0   1
```

Skip column 0 and start at column 1. Six divides six evenly. The next entry, 15, leaves a remainder of 3. The column number 2 and the remainder 3 multiply to give 6.

Where does the 3 come from? Join the six positions in a ring and mark two purple. If they are opposite each other, there are exactly three readings. A filled circle marks a chosen position.

```text
● ○ ○ ● ○ ○
○ ● ○ ○ ● ○
○ ○ ● ○ ○ ●
```

One more turn takes us back to the first row. The other patterns each have six readings. There is one group for neighbors and one for pairs with one bead between them. Thus `15 = 6 + 6 + 3`. The remainder counts the readings of the evenly spaced pattern.

### Let the row give us both factors

```text
Pick   := [hjur] r (K (h j r)) u
Try    := [nhgjt] Pick h j (g (N j) (Tail t)) (Rem (t K) n)
Factor := [nh] n (Try n h) 0 1 (Tail (Pascal n))

Factor 6 K     ⇒ 2
Factor 6 (S K) ⇒ 3
Factor 7 K     ⇒ 7
Factor 7 (S K) ⇒ 1
```

`Tail` skips the first entry. `Try` reads the current [remainder](#eight-beans-in-groups-of-three). When it is zero, `Pick` continues to the next column. A positive r sends the column j and remainder r to h. Use K to read the column and S K to read the remainder. For n ≥ 2 the final 1 guarantees that the scan stops by the right edge.

For every n ≥ 2, **starting at column 1, the first nonzero remainder occurs at the least prime factor of n. The remainder is the other factor.** If we get all the way to the right edge before this happens, n is prime. Row 7 is an example.

The word “first” matters. Column 4 of row 6 also leaves 3, but `4 × 3` does not give 6.

[Try another row](https://tertiozhang.github.io/algebra-in-sk/#numbers/pascal) · [Why equal spacing gives the other factor](../../research/pascal.md) · [Reproduction](../../research/pascal.py)

## When do two clocks ring together?

Time starts at 0 and advances one tick at a time. `Clock a m` first rings at tick a, then every m ticks. We require m ≥ 1 and 0 ≤ a < m. Here is a definition that expands into S and K.

```text
Clock := [amhz] h a m
Never := 0
All   := Clock 0 1

Clock 1 4 h z →* h 1 4
Never h z     →* z
All h z       →* h 0 1
```

Give a clock two things. If it ever rings, it passes its first tick and period to h. If it never rings, it returns z. The numeral 0 already does the job of `Never`. **Never ringing** is different from **ringing at tick zero**. `All` rings on every tick.

`Clock 1 4` rings at 1, 5, 9, 13, 17, 21, … and `Clock 3 6` rings at 3, 9, 15, 21, …. They first ring together at 9, then at 21, a gap of 12 ticks. We want the answer to be a clock too, so we can use it in another calculation.

### Combine two clocks

`Meet` keeps only the ticks shared by both clocks. Reuse [Euclid](#which-totals-can-we-reach), [division with remainder](#how-many-full-bags) and the [remainder](#eight-beans-in-groups-of-three). P takes the predecessor, A adds and B multiplies two numbers. Start with the last line. `Meet` opens the first clock, `Open` opens the second, and either can return z if it never rings.

```text
Delta  := [nab] A (B (P n) a) b
Finish := [hzamluqr] r (K z) (h (A a (B m (Rem (B u q) l))) (B m l))
Use    := [hzamncduv] DivMod c d (Finish h z a m (DivMod n d K) u)
Align  := [hzambn] Euclid m n (Use h z a m n (Delta n a b))
                              (Use h z a m n (Delta n b a))
Open   := [yhzam] y (Align h z a m) z
Meet   := [xyhz] x (Open y h z) z
```

Read the results first. The arrow ⇒ records the schedule we observe.

```text
Meet (Clock 1 4) (Clock 3 6) ⇒ Clock 9 12
Meet (Clock 1 4) (Clock 2 6) ⇒ Never
Meet (Clock 0 2) (Clock 0 3) ⇒ Clock 0 6
```

Why is there no shared tick on the second line? Starting at 1 and adding 4 always gives an odd number. Starting at 2 and adding 6 always gives an even number. No amount of waiting can bring them together.

How can we calculate 9 on the first line? Start at 1 and move in steps of 4. On the second clock a full turn takes 6 ticks, so moving forward 4 is the same as moving back 2. To get from 1 to 3 we could move back 4 ticks or 16 ticks. The difference is two full turns.

```text
Euclid 4 6 j l      ⇒ l 2 1 1
Delta 6 3 1         ⇒ 16
DivMod 16 2         ⇒ (8, 0)
DivMod 6 2 K        ⇒ 3
Rem (B 1 8) 3       ⇒ 2
A 1 (B 4 2)         ⇒ 9
B 4 3               ⇒ 12
```

`Euclid` tells us `6 − 4 = 2`. The expression `Delta 6 3 1` gives `5 × 3 + 1 = 16`, which differs from `1 − 3` by three full turns. This lets us describe a backward move with natural numbers. Divide 16 by 2 to get 8 steps. Every 3 steps bring us back to the same reading on the second clock, so 8 steps have the same effect as 2. Removing full turns gives the first meeting at `1 + 4 × 2 = 9` and another meeting every `4 × 3 = 12` ticks.

### Turn a clock into an operation

Fill the first position of `Meet` with X and leave the second open. Now `Meet X` takes a clock and keeps only the ticks when X also rings. Apply B to two such actions and it composes them.

```text
X := Clock 1 2
Y := Clock 2 3
Z := Clock 1 4

Meet X Y              ⇒ Clock 5 6
Meet (Meet X Y) Z     ⇒ Clock 5 12
B (Meet X) (Meet Y) Z ⇒ Clock 5 12
Meet X All            ⇒ X
```

One route combines X and Y into a clock, then combines it with Z. The other filters Z through Y and then through X. Both keep exactly the ticks shared by all three. **We can recover the original clock from its action.** Give `Meet X` the clock `All` that rings at every tick. What remains is precisely the schedule of X.

[Choose two starting ticks](https://tertiozhang.github.io/algebra-in-sk/#numbers/clocks) · [General proof](../../research/clock_meet.md) · [Reproduction](../../research/clock_meet.py)

## Run a fraction as a program

Cut a cake into three equal pieces and take two. That is 2/3. Halve every piece and you now hold four of the six pieces, or 4/6. You still have the same amount of cake. How can both descriptions give the same program?

Write `Pair a b` for a/b, with both numbers positive. Brackets translate to S and K as before. In this section L and R name two new moves. A adds two numbers.

```text
Pair := [abh] h a b
One  := Pair 1 1
L    := [x] x ([ab] Pair a (A a b))
R    := [x] x ([ab] Pair (A a b) b)
```

Start at 1/1. L adds the top number to the bottom one. R adds the bottom number to the top one. Write RL for R followed by L. The arrow ⇒ shows a reading.

```text
Pair 2 3 h     →* h 2 3
R One          →* Pair (A 1 1) 1      ⇒ 2/1
L (R One)      ⇒ 2/3
4/6   ←L—   4/2   ←R—   2/2
2/3   ←L—   2/1   ←R—   1/1
```

Read the last two lines from left to right to **undo** the moves. Since 4 is smaller than 6, the last move must have changed the bottom number. Undo L by taking 4 away from 6. Then undo R by taking 2 away from 4. Stop when the numbers agree. Follow the arrows back and both lines say R then L. Each undo makes the sum smaller, so we always finish.

### Three jobs for the same path

`C a b` picks the first, second or third option when a is smaller than, equal to or greater than b. `a P b` counts back a times from b. `B g h z` passes the result of `h z` to g. `I` leaves its input alone.

```text
Back := [glrab] C a b
            (B l (g g l r a (a P b)))
            I
            (B r (g g l r (b P a) b))
Path := [xlr] x (Back Back l r)
Run  := [x] Path x L R
Join := [xy] B (Run y) (Run x) One
```

`Back` saves the move it just removed for last. The expression `g g` applies the same method to a smaller pair. Equal numbers select I and take no steps. Now try different actions in the two slots.

```text
X := Pair 4 6
Path X l r z   →* l (r z)
Path X L R One ⇒ 2/3
Path X R L One ⇒ 3/2
Path X N N 0   ⇒ 2
```

In `l (r z)`, r acts first. Supply L and R to get the fraction in lowest terms. Swap the actions to turn the fraction upside down. This gives its **reciprocal**. Put the “add one” action N in both slots and start at zero to count the steps.

### Why addition appears twice

`Join x y` starts at 1/1 and follows the path of x, then that of y, without going back to the start. The letters below show the moves and the fractions show where they end.

```text
Join (Pair 1 2) (Pair 2 1)  ⇒ LR  ⇒ 3/2
Join (Pair 2 1) (Pair 1 2)  ⇒ RL  ⇒ 2/3

Up   := [n] Pair (N n) 1
Down := [n] Pair 1 (N n)
Join (Up 2)   (Up 3)        ⇒ RRRRR ⇒ 6/1 ⇒ Up 5
Join (Down 2) (Down 3)      ⇒ LLLLL ⇒ 1/6 ⇒ Down 5
```

The first two lines show why order matters. Now look at the last two. With R alone the top number goes up by one at each step. With L alone the bottom number goes up by one. Both count zero steps at 1/1. Both turn two steps followed by three into five steps.

The same `Join` implements natural number addition in two different representations. Mixing L and R also lets us keep track of which action came first.

[Join two paths](https://tertiozhang.github.io/algebra-in-sk/#numbers/rationals) · [General proof](../../research/rational_paths.md) · [Reproduction](../../research/rational_paths.py)

## Read the square root of two from a finite program

Write √2 for the positive number that gives 2 when multiplied by itself. Start with 1 and 3/2. The square of 1 is too small. The square of 3/2 is 9/4, too large. So √2 lies between them.

In the last section 7/5 had the path `RLLR`. Now use that path as an action on both endpoints. Keep addition A and composition `B g h z →* g (h z)`. The expression `n Jump` repeats the same action n times.

```text
Pair := [abh] h a b
One  := Pair 1 1
L    := [x] x ([ab] Pair a (A a b))
R    := [x] x ([ab] Pair (A a b) b)

Jump := B R (B L (B L R))
High := R (L One)
Root := [n] Pair (n Jump One) (n Jump High)
```

Start at the innermost R on the right. Each move only adds the top and bottom numbers. Supply a reader h to see both results. The arrow ⇒ shows the fractions we read.

```text
a/b  →R  (a+b)/b  →L  (a+b)/(a+2b)
     →L  (a+b)/(2a+3b)  →R  (3a+4b)/(2a+3b)

Root 1 h  →* h (Jump One) (Jump High)
          ⇒  h (7/5) (17/12)
```

Give the same `Root` different round counts. Each time it supplies two fractions.

```text
Root 0  ⇒  (1/1,     3/2)
Root 1  ⇒  (7/5,    17/12)
Root 2  ⇒  (41/29,  99/70)
Root 3  ⇒  (239/169, 577/408)
```

### Check the answer without knowing any decimal digits

Take round two. To decide whether the square of 41/29 exceeds 2, compare the square of 41 with twice the square of 29. Do the same on the right.

```text
41 × 41 = 1681       2 × 29 × 29 = 1682
99 × 99 = 9801       2 × 70 × 70 = 9800

41/29 < √2 < 99/70
99/70 − 41/29 = (99 × 29 − 41 × 70)/(70 × 29) = 1/2030
```

Both comparisons miss by just one, on opposite sides. The endpoints are 1/2030 apart, so either one is within 1/2030 of √2. After one more round the error is less than 1/68952.

### Which fractions fit inside?

Add the top numbers together and the bottom numbers together.

```text
(41 + 99)/(29 + 70) = 140/99
41/29 < 140/99 < 99/70
```

Could a smaller denominator work? Suppose p/q lies strictly inside. Cross multiplication makes both `29p − 41q` and `99q − 70p` positive integers, each at least one. Multiply the first by 70 and the second by 29. Add the results. The terms in p cancel, leaving just q. So q is at least 70 + 29, which is 99.

Why can't we give a single fraction for √2? Suppose a/b in lowest terms has square 2. Then a² = 2b². An odd number has an odd square, so a must be even. Write a = 2k to get b² = 2k². Then b is even too. Both numbers can be halved, contradicting our choice of lowest terms. A real number with no such fraction is called **irrational**.

The finite SK term `Root` represents √2 by giving two guaranteed bounds for any round count you supply. The proof shows that the gap can be made as small as you wish. Each individual reading takes finitely many steps.

### Move the same two steps to the end

Start from 1/1 and put `LR` before all the rounds of `RLLR` to get the upper bound. What happens if we put `LR` last?

```text
First := [n] n Jump High
Last  := [n] R (L (n Jump One))

First 1 ⇒ 17/12      Last 1 ⇒ 19/12
First 2 ⇒ 99/70      Last 2 ⇒ 111/70
First 3 ⇒ 577/408    Last 3 ⇒ 647/408
```

Each row adds up to 3. In the second row, for instance, 99 + 111 = 210, exactly three times 70. The [proof](../../research/root_two.md) works for every row. As the left side approaches √2, the right side approaches 3 − √2. Both use the same actions equally often. The order determines which number they approach.

[Change the round count](https://tertiozhang.github.io/algebra-in-sk/#numbers/root-two) · [Why RLLR works](../../research/root_two.md) · [Reproduction](../../research/root_two.py)

## How the square root of two gives exactly two

The last section trapped √2 between two fractions. However narrow the interval becomes, squaring those endpoints still gives one number below 2 and one above it. Let us use two natural numbers to count how many ones and how many copies of √2 we have.

Read `Pair a b` as a + b√2. For example, `Pair 2 3` means two ones plus three copies of √2. O, E and U stand for zero, one and the square root of two. Define an action D as follows. Here B multiplies two natural numbers.

```text
Pair := [abh] h a b
O    := Pair 0 0
E    := Pair 1 0
U    := Pair 0 1
D    := [p] p ([ab] Pair (B 2 b) a)
```

Why does D mean multiplication by √2? Each 1 becomes one √2. Each √2 becomes two ones. So D doubles the second count and puts it first, then moves the old first count into second place.

```text
D (Pair a b) ⇒ Pair (2 × b) a
D E          ⇒ Pair 0 1
D (D E)      ⇒ Pair 2 0
B D D E K f x →* f (f x)
```

In the last line B composes two actions, so D runs twice. Give the result K to select the first count. Supply f and x and we see f applied twice to x. The second count is zero, so the entire answer is the natural number 2. No decimal digits were needed.

### How can the same calculation both preserve and double a number?

```text
Pair 2 3  →D  Pair 6 2  →D  Pair 4 6

2/3       →    6/2       →    4/6
2 + 3√2   →    6 + 2√2   →    4 + 6√2
```

In the fraction row, 4/6 and 2/3 describe the same amount. In the last row, each count has doubled. **The reductions are identical. What changes is our rule for deciding when two answers are equal.**

### Every number can act as a multiplier

First add pairs one coordinate at a time. Then let `Act p` mean “multiply by p”. A still adds natural numbers.

```text
Add := [pq] p ([ab] q ([cd] Pair (A a c) (A b d)))
Act := [pz] z ([xy] x (Add p) (y (Add (D p)) O))
```

Suppose z contains x ones and y copies of √2. To multiply z by p, take x copies of p and y copies of `D p`. Start at O, add `D p` y times, then add p x times. The natural numbers themselves repeat the actions.

```text
P := Pair 1 1
D P               ⇒ Pair 2 1
Act P P           ⇒ Add P (Add (D P) O)
                  ⇒ Pair 3 2
B (Act P) (Act P) E ⇒ Pair 3 2

(1 + √2) × (1 + √2) = 3 + 2√2
```

We can also use B to compose two copies of `Act P` and give them E. The first sends 1 to P. The next sends P to its square. Conversely, to find the number represented by a multiplication action, just see where it sends 1.

### The four moves return

In the last section `Jump` followed RLLR, sending (a, b) to (3a + 4b, 2a + 3b). With our new reading this is multiplication by 3 + 2√2. The second entry can now be zero because it counts copies.

```text
0 Jump E  ⇒  Pair 1 0        1² − 2 × 0² = 1
1 Jump E  ⇒  Pair 3 2        3² − 2 × 2² = 1
2 Jump E  ⇒  Pair 17 12     17² − 2 × 12² = 1
3 Jump E  ⇒  Pair 99 70     99² − 2 × 70² = 1
```

In every row the square of the first entry exceeds twice the square of the second by exactly one. To find every natural number pair with this property, start at E and repeat `Jump`. Why does this miss none? The [backward argument](../../research/quadratic_actions.md) shows that every answer except the starting pair has a smaller answer just before it.

[Try both readings](https://tertiozhang.github.io/algebra-in-sk/#numbers/quadratic-actions) · [How Jump determines D](../../research/quadratic_actions.md) · [Reproduction](../../research/quadratic_actions.py)

## Is seven still prime?

Allow numbers a + b√2 where a and b are natural numbers, including zero. As before, `Pair a b` records the two counts and `Act` multiplies. A positive integer p divides a pair exactly when it divides both entries, because multiplying by p multiplies both entries by p.

```text
Hit := [pzyn] z ([ab] Test a p (Test b p y n) n)
X   := Pair 3 1
Y   := Pair 1 2
```

`Test a p y n` chooses y when p divides a and n otherwise. `Hit` asks twice. One indivisible entry is enough to choose n. Now multiply two numbers.

```text
Act X Y             ⇒ Pair (3 × 1 + 2 × 1 × 2) (3 × 2 + 1 × 1)
                    ⇒ Pair 7 7
Hit 7 X yes no         →* no
Hit 7 Y yes no         →* no
Hit 7 (Act X Y) yes no →* yes

(3 + √2)(1 + 2√2) = 7 + 7√2 = 7(1 + √2)
```

Seven divides the product, yet it divides neither factor on the left. Each factor has a 1 in one position.

### Two questions come apart

**Can 7 itself be split?** If two numbers multiply to 7, the √2 part must vanish. If both numbers consist entirely of copies of √2, their product is even. If either number has both parts positive, multiplying it by any nonzero number leaves a positive √2 part. Only two natural numbers can work, and one must be 1. This makes 7 **irreducible**.

**Whenever 7 divides a product, must it divide at least one factor?** The example above says no. A number greater than 1 that passes this test for every product is called a **prime element**. For natural numbers greater than 1, the two tests always agree. Here 7 is irreducible but no longer prime.

All four factors in the two factorizations above are irreducible. Reordering the factors cannot turn one factorization into the other.

### How can we tell in advance?

Start with p known to be a natural prime. Let it move p steps around eight positions, starting at position 0 and wrapping around at the end. `Head` selects the first entry and `Turn` sends that entry to the back. Put y in positions 3 and 5.

```text
Head  := [abcdefgh] a
Turn  := [tabcdefgh] t b c d e f g h a
Stays := [pyn] p Turn Head n n n y n y n n

Stays 2 yes no  →* no
Stays 3 yes no  →* yes
Stays 7 yes no  →* no
Stays 11 yes no →* yes
```

Read the remainder when p is divided by 8. Remainders 3 and 5 preserve primality. With remainder 1 or 7 the number stays irreducible but fails the product test. The remaining case is 2, which splits into two copies of √2. This eight-position program assumes that its input is already a natural prime. It cannot test arbitrary natural numbers for primality.

### Let the program find the factors

For an odd prime with remainder 1 or 7, finding two factors reduces to finding one number u. Start at 1 and ask whether p divides `2 × u² − 1`. B multiplies, P subtracts one and N adds one. `DivMod p 2 K` gives the whole-number quotient of p by 2, the maximum number of tries. `Try` returns u on success and continues otherwise. `Seek` returns 0 if it runs out of tries. Only pass a positive result to `Factors`.

```text
Try     := [pgu] Test (P (B 2 (B u u))) p u (g (N u))
Seek    := [p] (DivMod p 2 K) (Try p) (K 0) 1
Factors := [puh] h (Pair ((B 2 u) P p) 1) (Pair 1 u)
```

Try 7. Once we know u, counting back twice u steps from 7 gives the 3 in the other factor.

```text
2 × 1² − 1 = 1
2 × 2² − 1 = 7

Seek 7                   ⇒ 2
Factors 7 2 h            ⇒ h (Pair 3 1) (Pair 1 2)
Factors 7 (Seek 7) Act   ⇒ Pair 7 7
```

### Why exclude negative coefficients?

```text
(2 + 3√2)² = 22 + 12√2 = (1 + √2)(2 + 10√2)
(1 + √2)(4 − √2) = 2 + 3√2
```

The first line shows that 1 + √2 divides the square. To divide the original number, the second line needs a coefficient of −1, which is unavailable here. If we allow negative coefficients, that line works. In fact, multiplying 1 + √2 by √2 − 1 then gives 1.

[Try another prime](https://tertiozhang.github.io/algebra-in-sk/#numbers/quadratic-primes) · [Proof of the complete classification](../../research/quadratic_primes.md) · [Reproduction](../../research/quadratic_primes.py)

## What changes when we allow subtraction?

Keep two natural counts. The first records what you received and the second what you spent. Reuse `A` for natural addition, `B` for multiplication and `P` for stepping back once, with `P 0` still zero.

```text
Pair := [abh] h a b
Neg  := [p] p ([ab] Pair b a)
Trim := [p] p ([ab] Pair (b P a) (a P b))
Add  := [pq] p ([ab] q ([cd] Pair (A a c) (A b d)))
```

`Pair 3 1` stands for 3 − 1, or 2. Exchange the counts to get 1 − 3, written −2. `Trim` steps each count back as many times as the other count says. The letter h lets us see the two positions. The arrow ⇒ shows the counts we read out.

```text
Neg (Pair 3 1) h   →* h 1 3
Trim (Pair 1 3) h  →* h (3 P 1) (1 P 3)
Trim (Pair 1 3)    ⇒ Pair 0 2
Add (Pair 3 1) (Pair 1 3) ⇒ Pair 4 4
Trim (Pair 4 4)    ⇒ Pair 0 0
```

So `Pair 4 4` and `Pair 0 0` both represent zero. Adding the same amount to both counts leaves the difference unchanged. Treat all pairs with the same difference as one number and we have the **integers**.

### Give a multiplication to another multiplication

```text
Mix   := [wampq] p ([xy] q ([uv]
           Pair (a (m x u) (w (m y v))) (a (m x v) (m y u))))
ZMul  := Mix I A B
Twice := [p] Add p p
First := Mix Twice Add ZMul
Other := Mix I Add Act
```

`Mix` asks for three things. The term `a` adds, `m` multiplies and `w` handles the contribution from multiplying the two second entries. First build integer multiplication `ZMul`. Two negatives make a positive, so `I` passes that contribution unchanged to the positive side.

```text
ZMul (Pair 3 1) (Pair 1 3)
  ⇒ Pair (3 × 1 + 1 × 3) (3 × 3 + 1 × 1)
  ⇒ Pair 6 10
Trim (Pair 6 10) ⇒ Pair 0 4
```

This says 2 × (−2) = −4. Now give `ZMul` back to `Mix` to multiply integer coefficients. The second coefficient counts copies of √2. Two factors of √2 give 2, so use `Twice` this time. This builds `First`.

We could also start with `Act` from the previous section to multiply numbers containing √2, then take a difference of two whole numbers of that kind. This builds `Other`. To switch layouts, `Flip` exchanges the middle two counts.

```text
R     := [abcd] Pair (Pair a b) (Pair c d)
Flip  := [p] p ([ab] a ([cd] b ([ef] R c e d f)))
Clean := [p] p ([ab] Pair (Trim a) (Trim b))
X     := R 3 0 1 0
Y     := R 3 0 0 1

First X Y                        ⇒ R 9 2 3 3
Flip (Other (Flip X) (Flip Y))   ⇒ R 9 2 3 3
Clean (First X Y)                ⇒ R 7 0 0 0
```

In the first layout `R a b c d` means (a−b) + (c−d)√2. So X is 3 + √2 and Y is 3 − √2. Both routes give (9−2) + (3−3)√2. **Seven can now split.**

Which counts can cancel? In the second layout 1 + √2 becomes `R 1 1 0 0`. The first two counts refer to different things, ones and copies of √2. Applying `Clean` here would wrongly give zero. Use `Flip` to switch back before applying `Clean`.

### Where did the extra factor go?

```text
U := R 1 0 1 0
V := R 0 1 1 0

First U V                     ⇒ R 2 1 1 1
Clean (First U V)             ⇒ R 1 0 0 0
Clean (First (R 1 0 2 0) V)   ⇒ R 3 0 0 1

(1 + √2)(√2 − 1)  = 1
(1 + 2√2)(√2 − 1) = 3 − √2
(3 + √2)(3 − √2)  = 7
```

Multiplying by U and then by V gets us back to the start. We call V the **multiplicative inverse** of U. Multiply both sides of the earlier equation 7(1 + √2) = (3 + √2)(1 + 2√2) by V. The left side becomes 7 and the right side becomes (3 + √2)(3 − √2). Allowing negative coefficients connects the two earlier factorizations.

[Add a cancelling pair](https://tertiozhang.github.io/algebra-in-sk/#numbers/signed) · [Why the routes always agree](../../research/signed_quadratics.md) · [Replay the calculations](../../research/signed_quadratics.py)

## How many ways can we fill the boxes?

Put three different cards into boxes A, B and C. Each card goes into one box. Ignore the order inside a box. How many assignments put at least one card in every box?

Here are the symbols we need. `Pair a b` represents a−b, `Add` adds the two counts separately, `Neg` swaps them and `N` adds one.

```text
Power := [nx] Pair (n x) 0
Delta := [fx] Add (f (N x)) (Neg (f x))
Diff  := [njr] j Delta (Power n) r
```

The application `n x` repeats x a total of n times. Here it reads as x to the power n. With two boxes each card has two choices, giving 2 × 2 × 2 = 8 assignments for three cards. `Delta` takes a counting method f and returns another. It asks how many extra assignments we get by allowing one more box.

```text
Power 3 2 ⇒ Pair 8 0
Delta (Power 3) 2
  ⇒ Add (Pair 27 0) (Neg (Pair 8 0))
  ⇒ Pair 27 8

 0     1     8    27
    1     7    19
       6    12
          6
```

The top row counts assignments with 0, 1, 2 and 3 boxes. Each entry below it is the number above to its right minus the one above to its left. Look at 19. Of the 27 assignments into three boxes, 8 avoid C. The remaining 19 use C.

Now look at 12. Among those 19 assignments, 7 use only boxes A and C with C required. Removing them guarantees that both B and C are used. Subtract the 6 assignments that avoid A and all three boxes are used. **Each round of adjacent differences makes one more box compulsory.**

In `Diff n j r`, n counts cards, j counts required boxes and r counts optional boxes. Keep the two signed counts until the end.

```text
Diff 3 3 0 ⇒ Pair 30 24      30 − 24 = 6
Diff 3 2 1 ⇒ Pair 28 16      28 − 16 = 12
Trim (Diff 3 2 1) ⇒ Pair 12 0
```

Why 30 minus 24? Start with 27 and subtract three groups of 8, one for each box we can leave empty. An assignment putting every card into a single box is subtracted twice. Restore each of those 3 assignments once. That gives (27 + 3) − 24. This is **inclusion–exclusion**.

### Add one card at a time

`A` and `B` add and multiply natural numbers. `P` steps a positive number back once. `Base` gives the counts for no cards. Doing nothing works in exactly one way if no box is required, and in zero ways otherwise. `Grow` receives the whole old row f and produces the row for one more card.

```text
Base := [j] j (K 0) 1
Grow := [rfj] A (B (A r j) (f j)) (B j (f (P j)))
Fill := [njr] n (Grow r) Base j
```

Keep B and C required and A optional. Look at the last card.

- If the first two cards already used B and C, they did so in 2 orders. The last card has 3 choices.
- Otherwise the last card is the first to use B or C. Choose that box in 2 ways. The first two cards must avoid it and use the other required box at least once. That gives 4 − 1 = 3 assignments.

```text
Fill 3 2 1
  ⇒ 3 × (Fill 2 2 1) + 2 × (Fill 2 1 1)
  ⇒ 3 × 2 + 2 × 3
  ⇒ 12
```

One route requires another box at each step. The other adds another card. Both count the same assignments.

### Keep only the first number of each row

Read 0, 1, 6, 6 down the left edge of the first triangle. Put those numbers in a new top row. This time add adjacent numbers.

```text
Join   := [fx] Add (f x) (f (N x))
Encode := [fj] j Delta f 0
Decode := [fj] j Join f 0

 0     1     6     6
    1     7    12
       8    19
         27
```

Read the new left edge and 0, 1, 8, 27 are back! `Encode` and `Decode` each take a program that returns a number at any position and return another such program. This recovery works even for sequences with negative entries. Keep the signs throughout the calculation.

[Change the requirements](https://tertiozhang.github.io/algebra-in-sk/#numbers/boxes) · [Why recovery always works](../../research/surjections.md) · [Replay the calculations](../../research/surjections.py)

## When is a return really the first?

Move a bead one place at a time around a circle with two positions. After six steps it is back at the start, but it first came back after two. Can we recover first returns from a record of all returns?

Name two operations. `Total` adds up the first-return counts. `Exact` works backwards. Reuse signed pairs, addition `Add`, negation `Neg`, successor `N` and predecessor `P`. The test `Test n j` chooses its first branch if j divides n and the second otherwise.

```text
O     := Pair 0 0
Step  := [nfgj] Test n j (Add (f j)) I (g (N j))
Below := [fn] (P n) (Step n f) (K O) 1
Total := [fn] Add (f n) (Below f n)
Loop  := [hfn] Add (f n) (Neg (Below (h h f) n))
Exact := Loop Loop
```

`Step` examines one number j. If j divides n, it adds `f j` to the remaining sum. Otherwise it passes the sum through unchanged. `Below` examines 1 through n−1. For 6 it uses 1, 2 and 3, skipping 4 and 5.

```text
Exact f 6 →* Add (f 6) (Neg (Below (Exact f) 6))
Below g 6 ⇒ g(1) + g(2) + g(3)
Total g 6 ⇒ g(1) + g(2) + g(3) + g(6)
```

Here f counts states back at their starting points and g counts states back for the first time. Expanding `Loop Loop` brings back `Exact` itself. Why does the calculation stop? Each question it needs to answer refers to a smaller positive number. At 1 there are none left and `Below` gives zero.

### Two colors and six positions

Shift a repeating strip of colors one place to the left. Mark a starting position and compare the whole strip before and after the shift. If it matches after six shifts, the first six positions determine the strip. Two choices at each position give 2⁶ = 64 possibilities. Here `n q` reads as q to the power n.

```text
Words := [qn] Pair (n q) 0
W     := Words 2

n             1   2   3   4   5   6
W             2   4   8  16  32  64
Exact W       2   2   6  12  30  54

Exact W 6         ⇒ Pair 68 14
68 − 14 = 64 − 2 − 2 − 6 = 54
Total (Exact W) 6 ⇒ 2 + 2 + 6 + 54 = 64
```

Remove the 2 strips matching after one shift, then the 2 and 6 strips first matching after two and three shifts. The remaining 54 first match after six shifts. They fall into groups of six rotations, giving nine cycles.

Why does SK give 68 − 14? Shorter periods already carry negative contributions. Subtracting those makes them positive. The two counts change but the difference stays 54.

### A record no system can produce

Arrange six states into three cycles of length two to get A₂. Alternatively arrange six states into two cycles of length three to get A₃. Try two ways to combine them. Max takes the larger count at every step. Both runs the systems side by side and adds their counts.

```text
Cycle  := [amn] Test n a (Pair m 0) O
Either := [abmn] Test n a (Pair m 0) (Cycle b m n)
A₂     := Cycle 2 6
A₃     := Cycle 3 6
Max    := Either 2 3 6
Both   := [n] Add (A₂ n) (A₃ n)
```

```text
n             1   2   3   4   5   6
A₂            0   6   0   6   0   6
A₃            0   0   6   0   0   6
Max           0   6   6   6   0   6
Exact Max     0   6   6   0   0  −6
Both          0   6   6   6   0  12
Exact Both    0   6   6   0   0   0

Exact Max 6 ⇒ Pair 6 12
```

Max needs six states returning for the first time at step 2 and six others at step 3. Those groups cannot overlap. At least twelve states must return at step 6. Max reports just six, leaving −6 first returns. **This single contradiction rules out the entire Max record.** Both gives twelve, exactly enough.

Could exactly five states first return at step n? Only if n divides five. Those states must come in complete cycles of length n.

[Switch between five records](https://tertiozhang.github.io/algebra-in-sk/#numbers/periods) · [Why six is the first obstruction](../../research/period_inversion.md) · [Replay the calculations](../../research/period_inversion.py)

## Can two identical steps make one move?

Start with three moves. The letter h receives four things in order. The numeral `2` still means to do the same thing twice.

```text
I  := S K K
B  := S (K S) K
2  := S B I
2 R x →* R (R x)

T  := [habcd] h b a d c
R₁ := [habcd] h c d b a
R₂ := [habcd] h d c a b
```

T swaps the first two things and also swaps the last two. Now try using just R₁ twice.

```text
R₁ h a b c d     →* h c d b a
2 R₁ h a b c d   →* R₁ (R₁ h) a b c d
                 →* R₁ h c d b a
                 →* h b a d c
2 R₂ h a b c d   →* h b a d c
```

R₁ twice gives T. R₂ twice also gives T. We call each a **square root** of T. Squaring a move means following it with the same move.

Name the four positions A, B, C and D. Draw an arrow from each output position to the position it reads. For example, the first position of R₁ reads the third, so draw A → C. Write a trip around the arrows in parentheses. The last letter leads back to the first.

```text
T  = (A B)(C D)
R₁ = (A C B D)       A → C → B
R₂ = (A D B C)       A → D → B
```

Advance two places at a time around a four-position cycle. A and B form one small cycle, C and D another. To reverse the process, alternate the letters from the two small cycles. After A we can put C or D. This gives exactly two roots.

### What if there are only A and B?

Could we make a single swap by repeating a move on two positions? The only reversible choices are to stay put or to swap. Either one brings us back after two steps. Sending both positions to the same place would lose the distinction between them.

If the first step may visit new positions, adding C and D works. Adding C alone is insufficient. Moving two places at a time around a three-position cycle still visits all three, so it cannot produce the required pair. **A single swap needs at least two new positions.**

In general an odd cycle can stand alone. For example, on a three-position cycle two moves of two places travel four places, landing one place ahead. An even cycle needs a partner of the same length. A cycle of length two cannot partner one of length four.

### What if no name may be favored?

Exchange the names A and B. `Swap` exchanges the first two slots of an input row. `Name` makes that exchange on both sides of the move so that the input and output use the same new names.

```text
Swap := [hxy] h y x
Name := [r] B Swap (B r Swap)

Name T  h a b c d →* h b a d c
Name R₁ h a b c d →* h d c a b
Name R₂ h a b c d →* h c d b a
```

T stays the same while R₁ and R₂ exchange places. From T we can find **all** the answers. But here we cannot choose just one in a way that gives the same outcome whether we rename before choosing or after.

### Give any move a left and a right copy

Make left and right copies of every position. `L` selects the first option, `Rgt` the second. Give the desired move F directly to `Half`.

```text
L    := K
Rgt  := K I
Pair := [abh] h a b
Half := [fp] p ([bx] b (Pair Rgt x) (Pair L (f x)))
```

```text
Half F (Pair L x)     ⇒ Pair Rgt x
Half F (Pair Rgt x)   ⇒ Pair L (F x)
2 (Half F) (Pair L x) h   →* h L (F x)
2 (Half F) (Pair Rgt x) h →* h Rgt (F x)
```

Starting on the left, the first step changes only the mark. The second applies F and restores the mark. Starting on the right, F runs one step earlier. Either way, two steps perform F once and bring the mark back.

For two swaps we originally needed no extra positions. Requiring the choice to respect every renaming forces us to give each of the four positions a partner. Rename each partner along with the original and the construction still works.

[Change the root or add positions](https://tertiozhang.github.io/algebra-in-sk/#numbers/half-steps) · [Why the number of extra positions is minimal](../../research/permutation_roots.md) · [Replay the calculations](../../research/permutation_roots.py)

## When one more input rules out every move

Recall the predecessor P. It takes one step back and leaves zero at zero. Give P to the numeral 3 to get our target move T. Here ≈ means that we read the same number.

```text
x ∸ y  := y P x
T      := 3 P
T 5    →* P (P (P 5)) ≈ 2
T 2    →* P (P (P 2)) ≈ 0
2 R x  →* R (R x)
```

We want a move R that follows the same rule each time and produces T after two steps. Start with 0 through 5. Intermediate results must stay in that range. The move gets no separate reminder of which step it is taking.

### Temporarily give two positions the same number

A is addition. Zero picks its first answer on zero and its second otherwise. Le picks its first answer when the left number is at most the right one. C labels both 2 and 3 as 2 and moves 4 and 5 down to 3 and 4. E shifts any label above 2 up one place.

```text
Zero := [x] x (K (K I)) K
Le   := [xy] Zero (x ∸ y)
C    := [x] Le x 2 x (A 2 (x ∸ 3))
E    := [y] Le y 2 y (A y 1)
R    := [x] E (P (C x))

R 5  ≈ E (P 4) ≈ E 3 ≈ 4
R 4  ≈ E (P 3) ≈ E 2 ≈ 2
```

Every step changes the label, steps back once, then shifts the higher labels back up. Use the same row twice. From 5, for instance, the first step reaches 4 and the second reaches 2.

```text
x       0  1  2  3  4  5
R x     0  0  1  1  2  4
2 R x   0  0  0  0  1  2
T x     0  0  0  0  1  2
```

The last two rows agree in every column. How can two steps back cover three places? Two positions shared a label along the way. Feeding the output of E into C always gives back the number we gave to E. This middle pair of operations cancels when we repeat the move.

### Add the number 6

We can redesign R completely. First give T all the inputs, then give T all the values that can still appear.

```text
{0,1,2,3,4,5,6}  →  {0,1,2,3}  →  {0}
       7         →      4       →   1
```

Three possibilities disappear each time. Here is the key observation. **When we repeat one deterministic move, the number of possibilities newly lost at each step can never increase.** If an output has just disappeared, at least one input that produced it must have disappeared one step earlier. Two different outputs need different inputs.

Suppose two applications of R give T. The first two small steps lose three possibilities together. The second loses at most one, since losing two would mean the first also lost at least two. The next two small steps can then lose at most two together. But T requires another loss of three. Even redesigning the move on all six earlier inputs cannot help.

### Let the numbers decide

Let d be the amount to subtract and m the number of repeats, both positive. The largest allowed input is n. Div divides d by m and hands the quotient q and remainder r to the next operation. B multiplies. The words yes and no stand for any two answers we supply.

```text
Test := [dmn] Div d m ([qr] Zero r K (Le (n ∸ d) (B m q)))

Test 3 2 5 yes no →* yes
Test 3 2 6 yes no →* no
Test 3 3 6 yes no →* yes
```

If the division is exact, subtract q each time. Otherwise the largest possible input is d plus m copies of q. For three back in two steps the quotient is 1, giving a limit of 3 + 2 = 5. For three back in three steps we can subtract 1 each time on every natural number. **On all natural numbers, asking whether m equal moves can take us back d places tests whether m divides d.**

### What if we may combine values?

Here is a different problem. Four slots contain a, b, c, d. We want a, a, b, b. If the move just chooses a fixed source for each slot, no move repeated twice can do this. [Here is a short proof](../../research/subtraction_roots.md#how-far-does-the-loss-test-go).

Let each slot hold yes or no. Xor gives yes when two answers differ. M gives yes when an odd number of its three answers are yes. At the first step, both of the last two slots mix in the same c and d.

```text
False := K I
True  := K
Xor   := [xy] x (y False True) y
M     := [xyz] Xor x (Xor y z)
W     := [habcd] h a a (M a c d) (M b c d)

W h False True True False   →* h False False True False
2 W h False True True False →* h False False True True
```

Only in the slot diagrams below, 0 abbreviates False and 1 abbreviates True. Change the third input and see which step notices.

```text
(0 1 1 0) → (0 0 1 0) → (0 0 1 1)
(0 1 0 0) → (0 0 0 1) → (0 0 1 1)
```

The middle rows differ. At the second step the contributions of c and d each occur twice and cancel out. The target stayed the same. The operations available to reach it changed.

[Change the range or the four slots](https://tertiozhang.github.io/algebra-in-sk/#numbers/subtract-steps) · [General construction and proof](../../research/subtraction_roots.md) · [Replay](../../research/subtraction_roots.py)

<a id="missing-step"></a>

## Where did the first step go?

Write 0 through 4 on five cards. These numbers name cards. Each card takes five things and picks its own.

```text
P₀ = [a b c d e] a
P₁ = [a b c d e] b
P₂ = [a b c d e] c
P₃ = [a b c d e] d
P₄ = [a b c d e] e

F = [x] x P₀ P₀ P₁ P₂ P₃
F P₄ →* P₃
F (F P₄) →* P₂
F (F (F P₄)) →* P₁
```

The brackets still expand to S and K. Write F as `00123`, with the destination of each card in its slot. Cover the first move. Can you fill it back in?

```text
Start   0 1 2 3 4
One     ? ? ? ? ?
Two     0 0 0 1 2
Three   0 0 0 0 1
```

Read down the last column. Two moves land on 2 and three land on 1. So **2 goes straight to 1**. In the same way, 0 and 1 go to 0. Now start at 4. To reach 2 in two steps we need a card that goes to 2. Cards 0, 1 and 2 cannot do it. Starting with 4 → 4 would leave us on 4 forever. Only 3 remains. We get 4 → 3 → 2 and the row is complete.

Change the last 1 to 0. Now 0, 1 and 2 all go to 0. Only 3 and 4 could be stops on a two-step trip to 1 or 2. But if either went to 1 or 2 it would land on 0 after two steps, contrary to its own column. **That one change rules out every move.**

Try `00001` after two steps and `00000` after three. Check that both `00102` and `00013` work. There are four answers in all. No matter how much longer you watch, you only see 0. Finding a move and finding out which one actually ran are different questions.

[Edit a cell](https://tertiozhang.github.io/algebra-in-sk/#numbers/missing-step) · [Construction and proof](../../research/missing_step.md) · [Count all answers](../../research/step_counts.md)

<a id="step-numerals"></a>

## Hide a number in the first step

The four answers suggest a way to write numbers. Make the first move different on purpose. Start with two shared cards Z and T. Give each branch six more cards. Branch numbers j start at 0. As before the brackets in these definitions expand to S and K.

```text
Other d a b := b d
Z := Other ([z t x v w p q] z)
T := Other ([z t x v w p q] t)
X j := Other ([z t x v w p q] x j)
V j := Other ([z t x v w p q] v j)
W j := Other ([z t x v w p q] w j)
P j := Other ([z t x v w p q] p j)
Q j := Other ([z t x v w p q] q j)
Y j a b := a (X j)

Build y r u := u (K Z) ([d] d Z y r Y V W P)
F₀ := Build Z V
F₃ := Build (Y 1) V
F₄ := Build (Y 1) ([j] Choose j 1 (V j) T (V j))
```

`Choose` picks the first, second or third option when j is smaller than, equal to or larger than 1. So only X 1 goes to T under the X rule of F₄. Start at X 1 and trace both routes. Each arrow applies the move at the left once.

```text
F₃    X 1  →  V 1  →  Y 1  →  Z
F₄    X 1  →  T    →  Y 1  →  Z
```

The paths meet on the second step. Every other starting card also gives matching results on steps two and three. How can we read the number back?

Apply f to T. If the result is Z, read zero. If it is Y j, the card itself can hand X j back to f. Read 2j+1 for V j and 2j+2 for T. One line picks the next question.

```text
Second f := f T f (K Z)
Second F₃ →* Y 1 F₃ (K Z) →* F₃ (X 1) →* V 1
Second F₄ →* Y 1 F₄ (K Z) →* F₄ (X 1) →* T
```

Call the reader that keeps the branch number and uses this rule Index. Call the action builder Make. They carry the addition we already know over to these moves. Here ≡ means doing the same thing on every card.

```text
Add f g := Make (Plus (Index f) (Index g))
Add F₃ F₄ ≡ F₇
Index (Add F₃ F₄) tick end →* tick (tick (tick (tick (tick (tick (tick end))))))
```

Try it. Where does Make 7 send T? Seven is twice three plus one. We reach Y 3, then asking about X 3 gives V 3. We supplied the branch numbers. The second and third rows alone allow any two entire branches to trade names.

[Change the numbers and start](https://tertiozhang.github.io/algebra-in-sk/#numbers/step-numerals) · [All definitions and proofs](../../research/step_numerals.md) · [Replay](../../research/step_numerals.py)

<a id="alternating-zeros"></a>

## Two moves that forget

Imagine a box with two slots. We want to tell an empty slot from a slot holding the number zero. Start with one slot.

```text
I    = S K K             B = S (K S) K
E    = S K               J = S S K
D    = S (K (S (S (K K)))) K

J E f     →* E
J (D x) f →* f x
```

Read `J t f` as “use f on whatever t contains”. Why does it work? `J t f` reduces to `t f t`. An empty slot returns itself. A full slot `D x` takes f, makes `K (f x)` and ignores the next argument. You can check this with just S and K.

```text
Pair     = [a b c] c a b
Empty    = Pair E E
L x      = Pair (D x) E
R x      = Pair E (D x)
U f p    = Pair E (J (p K) (B D f))
V f p    = Pair (J (p (K I)) (B D f)) E

U f (L x) = R (f x)       V g (R y) = L (g y)
U f (U f p) = Empty       V g (V g p) = Empty
```

`p K` reads the left slot, `p (K I)` the right. U reads the left, updates the value and puts it on the right. V goes the other way. Try U twice. The second time it reads the slot the first move just emptied.

Now let U double the number and add one, and let V carry it back unchanged. In this picture each arrow stands for one whole move.

```text
L 0  →  R 1  →  L 1  →  R 3  →  L 3  →  R 7  →  L 7
L 0  →  R 1  →  Empty
```

What comes after 7 on the first line? You can keep going for as many rounds as you choose. The same trick even carries the update rule inside the box. The [demo](https://tertiozhang.github.io/algebra-in-sk/#numbers/alternating-zeros) does this using a different solution of the same two slot equations.

[How it works](../../research/alternating_zeros.md) · [Why J, E and D need twelve letters in total](../../research/minimal_option.md)

<a id="mirror-space"></a>

## Why can two swaps take less space than one?

Keep the boxes. This time use a fixed U. Make V by exchanging left and right, doing U, then exchanging left and right again.

```text
Mirror p = Pair (p (K I)) (p K)
h p      = Mirror (U p)
V p      = Mirror (U (Mirror p))
```

On our boxes, mirroring twice restores the box. So two h moves give the same result as U followed by V. We can solve the puzzle by finding a route where **two small steps** give the requested change.

First make A and B trade places. Can h take A to A? That would trap it there. Can h take A to B? Then B must stay at B, so it cannot get back to A in two steps. We need two new stops, X and Y. They must differ because A and B have different destinations. Use `A → X → B → Y → A`.

Now ask A and B to trade places **and** C and D to trade places.

```text
A → C → B → D → A
```

Follow any two arrows. The second pair supplies the two missing stops for the first. Each route has four outputs needing four mirror copies. The first needs X and Y as well. So we spend six extra places on the first task and four on the second. Both share the same empty state, left out of the count.

[Pick a start](https://tertiozhang.github.io/algebra-in-sk/#numbers/mirror-space) · [All the SK definitions and the minimum](../../research/eraser_space.md) · [When can adding a stop save space?](../../research/eraser_saving.md)

<a id="tower-numbers"></a>

## Same zero, same step back. Can both add?

```text
I = S K K
Z = I
P = S I (K I)             P n   →* n I
C = S (K (S I)) K         C x f →* f x

        0       1       2           3
T       I       K I     K (K I)     K (K (K I))
R       I       C I     C (C I)     C (C (C I))
```

Moving one place to the right wraps the first number in K and the second in C. Use one key P to move back.

```text
P Z      →* Z
P (K x)  →* (K x) I → x
P (C x)  →* (C x) I →* I x →* x
```

Both rows let us undo one step and stop at zero. Those facts alone cannot tell the rows apart. [Try other cancellation rules](https://tertiozhang.github.io/algebra-in-sk/#numbers/identity-words).

Give the number a new job. Choose t for zero and f otherwise. On the second row this takes one expression.

```text
Test n t f = n (K I) (K f) t
Test I t f      →* t
Test (C x) t f  →* f
```

With I we get `(K I) (K f) t`, which returns t. With `C x` we get `(K I) x (K f) t`, which returns f without reading x. Now we can step down one number to zero, putting one layer on the other number for each step.

```text
Step u n f a = Test n a (f (u u (P n) f a))
Fold         = Step Step
Add n m      = Fold n C m

Add R₃ R₄ = C (C (C R₄)) = R₇
```

R₃ means the 3 in the second row. Three new layers around four layers give seven. Step receives itself as an argument so it can continue until the zero case discards the recursive call.

**What goes wrong on the first row?** Give three layers two arguments. `K (K (K I)) a b →* K I` drops both arguments. When a program first needs to inspect a number it has prepared only finitely many arguments for that number. Choose a taller tower. Every argument disappears, including any information about the other number. Starting with the other number has the same problem.

A specially built program gets all 256 sums from 0 through 15 right, then sends 16 + 0 to 0. Any finite test rectangle can be fitted this way. We want one program for all sizes, without supplying a separate height.

The first row, including the absence of a zero test, occurs in [Theorem 2 of Nour’s paper](https://arxiv.org/pdf/0905.0755#page=4). Here we also characterize the numerical operations that remain possible.

[Proof and complete classification](../../research/tower_numbers.md) · [Replay](../../research/tower_numbers.py) · [How return equations produce counterexamples](../../research/identity_words.md)

<a id="tower-hints"></a>

## A hint can be imprecise

The K layers in the previous lesson discard arguments. Suppose someone tells us there are at most three layers. Can we put that discarding to work? V counts repetitions of an action, and T still counts K layers.

```text
I = S K K                 Z = K I
N = S (S (K S) K)         T₂ = K (K I)
V₀ = Z                    V₁ = N Z
V₂ = N V₁                 V₃ = N V₂

Read₃ t = t (K (K (K V₀))) (K (K V₁)) (K V₂) V₃
```

Prepare four positions carrying 0, 1, 2 and 3 in order. Earlier positions have more protective wrappers.

```text
Read₃ T₂
  →* I (K V₂) V₃
  →* K V₂ V₃
  →  V₂
```

Two K layers discard the first two positions. I passes on the third. Its wrapper discards the last position. What remains is a 2 we can use for addition. With four layers, all four positions would disappear and leave I. We need a reliable bound.

**Four different heights can share a hint.** Count the numbers from 1 through m that have no common factor with m except 1. Write the count as φ(m). For 8 the numbers are 1, 3, 5 and 7, so φ(8) = 4.

| Height n | 4 | 7 | 9 | 11 |
|---|---:|---:|---:|---:|
| Hint φ(n+1) | 4 | 4 | 4 | 4 |

A theorem guarantees that n never exceeds twice the square of the hint. On seeing 4, prepare positions 0 through 32. All four heights receive the same row. Each discards a different number of positions.

```text
Pair a b c = c a b
Dₙ         = Pair Tₙ V_{φ(n+1)}
Restore p  = Read (Bound (p Z)) (p K)
Add p q    = Encode (Plus (Restore p) (Restore q))

Add D₇ D₁₁ = D₁₈
```

p Z selects the hint, and p K the tower. Bound computes a safe limit. Read uses the trick above. Finally Encode rebuilds the K layers and computes the new hint φ(19) = 18. Both inputs had hint 4, yet the sum comes out as 18.

[Try another pair](https://tertiozhang.github.io/algebra-in-sk/#numbers/tower-hints) · [Definitions and proof](../../research/tower_hints.md) · [Replay](../../research/tower_hints.py)

<a id="prime-colors"></a>

## Can one light per prime recognize a prime?

In the experiment each question returns one of two SK terms. A third term chooses the next question.

```text
I = S K K          On = K          Off = K I
Choose b u v = b u v
On  u v → u
Off u v → I v →* v
```

A prime is a whole number greater than 1 that can only be divided evenly by 1 and itself. Pick a number n. Mix all the prime factors of n and its neighbor n+1. Each prime has its own light. Its rule may depend on how many times that prime occurs. Can the lights tell whether n was prime?

```text
5 ×  6 = 2 × 3     × 5
9 × 10 = 2 × 3 × 3 × 5
```

Only the light for 3 can separate 5 from 9. If it lights up once and goes dark on two copies, these numbers can be told apart. Try that rule for 3, lighting it again at all positive counts except 2 and 5. For 2 leave the light off at counts 3, 4 and 5. For every other prime light it whenever present. Absent primes stay dark.

That works through 1088. Then this happens.

```text
 109 ×  110 = 2      × 5 × 11      × 109
1089 × 1090 = 2 × 3² × 5 × 11 × 11 × 109
```

Both rows light up 2, 5, 11 and 109. Yet 109 is prime and 1089 is 33 × 33. Lighting up 3 at count two fixes this pair but spoils 5 and 9. Even changing all the rules together cannot work through 1089. The SK program asks at most five yes-or-no questions about the rules and selects an example that they miss.

[Change a light](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-colors) · [Why twelve comparisons suffice](../../research/prime_colors.md)

<a id="prime-streams"></a>

## What if every prime gets three states?

Keep the same pooled factors. Give each prime three possible states, written as familiar SK expressions.

```text
I = S K K             B = S (K S) K
Z = K I               T = S B I             H = S I K
Tick a = a H I Z T
Color k = k Tick Z    Merge a b = b Tick a
```

Here Z, I and T also mean zero, one and two repetitions. H exchanges Z and I. Run Tick whenever the prime occurs.

```text
Tick Z →* I            absent → odd
Tick I →* T            odd → positive even
Tick T →* I            positive even → odd
```

The state itself acts on a prime p. Z p gives 1, I p gives p, and T p repeats p twice by composition and gives p². Multiply the contributions to get C.

```text
8 × 9 = 2 × 2 × 2 × 3 × 3
Color 3 →* I          Color 2 →* T
C = (I 2) × (T 3) = 2 × 9 = 18
```

How do we recover the 8? Write two rows. In the first multiply every number by its neighbor. In the second multiply 18 by each positive square.

```text
2, 6, 12, 20, 30, 42, 56, 72, 90, …
      18,                72,       162, …
```

The first meeting is 72, and 72 = 8 × 9. This always works for neighbors. The [proof using Størmer’s theorem](../../research/prime_decode.md) shows why a later meeting introduces a prime absent from the record. Even a gap of two works. At a gap of three the products 2 × 5 and 5 × 8 give the same C, namely 10.

**A shorter question.** Let p be the largest prime in the record and put c = C/p. If p+1 is c times a positive square, the original number is p. In fact p would give a meeting, so the first meeting starts at or before p. The prime p must divide one of those two neighbors. The only other possible start is p−1, which would require two multiples of c by positive squares to differ by 2. Even the two closest positive squares, 1 and 4, are farther apart.

For any odd prime its even neighbor has only smaller prime factors. So this check catches every odd prime. Also accept C = 6 for the prime 2. Try 109 and 1089. Both have largest prime 109, but only one passes the test.

[Run both SK readers](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-streams) · [Expanded programs](../../research/prime_streams.py)

<a id="prime-questions"></a>

## Let an unfinished computation ask a question

Someone chooses a positive integer $n$ and tells us that the prime factors of $n(n+1)$ are exactly 2, 3, 5, 7. The [complete list](../../research/prime_questions.md) of possible choices is short, even though we put no limit on n.

$$
14,\quad20,\quad35,\quad125,\quad224,\quad2400,\quad4374.
$$

Ask how many times a prime occurs, but accept only **odd** or **even**. Let $Q_p$ stand for its answer. Supply $K$ for odd or $K\,I$ for even, where $I=S\,K\,K$. Then $Q_p\,a\,b$ selects a for odd, b for even. The names at the tips below denote the seven output choices.

```text
Q3 (Q5 (Q2 14 20) (Q7 4374 2400))
   (Q2 (Q5 125 224) 35)
```

With no answers yet, the symbol in front is $Q_3$. If the answer is odd, $K$ keeps the first branch and the next question is about 5. If even, the next question is about 2. Try **odd, even, odd**. The result is 4374 and the question about 2 never came up.

Three questions always suffice. Any fixed list needs all four. For example, 14 and 20 differ only in the parity of 2. Similarly 14 and 125 require 3, 14 and 4374 require 5, and 2400 and 4374 require 7.

Change the task to “Is n prime?” Now all seven choices have the same answer. With the primes 2, 3, 5 instead, the candidates are 5, 9, 15, 24, 80. Only 5 is prime. The questions on the path to 5 must already distinguish it from all the others. That path alone gives a fixed list, just as good in the worst case.

[Answer the questions](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-questions) · [Why the prime argument generalizes](../../research/prime_questions.md)

<a id="prime-branches"></a>

## Why one prime can replace thousands of questions

Try two products, $62\cdot63$ and $3968\cdot3969$. The second is the first multiplied by $2^6\cdot3^2\cdot7$. Both use exactly the same primes. A question about whether an exponent is odd can tell them apart only at 7.

These products come from a whole family. Pick $k\ge2$, put $x=2^k-2$ and $y=2^k x$. Compare $x(x+1)$ with $y(y+1)$. Since $y+1=(x+1)^2$, the ratio is $2^k(2^k-1)$. The exponent of 2 goes up by k. That one question catches every odd index.

For every index from 2 through one million, the five primes 2, 3, 7, 127, 337 suffice. If we forbid 2, we need 78,498 primes. Each odd prime index r needs its own divisor of $2^r-1$. The [proof](../../research/prime_branches.md) also shows how to choose a sufficient list. The goal is to tell the two products apart within each pair.

**How does SK choose?** Use these symbols, each defined entirely by S, K and application.

```text
L = K
R = S K
T = S (S S (K (K K))) S
T z  →*  z (S z) K
T L  →*  R
T R  →*  L
```

L selects the left input and R selects the right one. A number e acts by repetition. At the first label, 2, use `e (K R) L`. It returns L when e is zero and R otherwise. At each later label use `e T L`. It returns L for even e and R for odd e. Apply each selector to the current label and the rest of the list.

Here e counts how often the current prime divides **k**. For $k=42=2\cdot3\cdot7$ the first three answers are R. The next exponent is zero, so L selects 127. We never wrote down the two large products.

[Try 42, then 5,334 and the first miss](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-branches)

<a id="prime-memory"></a>

## What must a product remember?

Keep the five questions from the previous lesson. This time we only want to know whether **all five miss**. They miss together precisely when 2 occurs at least once in k and each of 3, 7, 127, 337 occurs an odd number of times.

Imagine five switches. All start off. Multiplying by 2 turns the first one on, even if it was on already. Multiplying by 3 flips the second. The other three odd primes flip their own switches. Multiplying by 5 does nothing to any switch.

We can now read the primes as **instructions**. Use L, R and T from above for off, on and flip. A tuple is a program that gives its entries to a reader f. The brackets mean that the listed inputs will be supplied later. They expand to S and K by [the same abstraction rule](../../research/clock_bit.py).

```text
One = [f] f L L L L L
M₂  = [s f] s ([a b c d e] f R b c d e)
M₃  = [s f] s ([a b c d e] f a (T b) c d e)
M₅  = S K K

M₃ (M₂ One) f       →* f R R L L L
M₃ (M₃ (M₂ One)) f  →* f R L L L L
```

Read the first calculation as $2\cdot3=6$ and the second as $6\cdot3=18$. These expressions retain exactly the information needed for this task under future multiplications. They cannot recover every integer. The 32 possible settings are all necessary. To tell two settings apart, turn one into all-on using only the primes at its off positions. If the two differ at 2, target the one with 2 already on.

**Add one operation.** The numbers 1 and 5 have the same setting, and multiplying both by any integer keeps them together. Add 1,797,557 to both instead. The first becomes $2\cdot3\cdot7\cdot127\cdot337$, with all switches on. The second lacks 3. We suddenly need a distinction that every multiplication allowed us to forget.

There is even a cost to the choice of flip. The seven-leaf T is shortest. On these two states the nine-leaf `S (S S (K (K K))) (K (S K))` gives the same answers. With 20 nested flips and a final choice it takes 121 ordinary leftmost outermost steps instead of 11,254.

[Try the switches](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-memory) · [Why ordinary digits require more states](../../research/prime_memory.md) · [Where the steps go](../../research/prime_flip_cost.md)

<a id="prime-partners"></a>

## A prime with a much larger partner

Instead of writing a number n on a card, list the different prime factors in $n(n+1)$. Can a prime share its card with a composite number?

$$
17\cdot18=2\cdot3^2\cdot17,\qquad
288\cdot289=2^5\cdot3^2\cdot17^2.
$$

Both cards read **2, 3, 17**. Only the count of 17 changes between odd and even. If we want to tell these two apart by the parity of individual primes, we must ask about 17.

This example scales. For an odd prime p, try $n=p^2-1$. The ratio of the two products is $p(p-1)$. If $p-1$ is a power of two, this adds no new prime name. At $p=65{,}537$ the other input is **4,295,098,368**.

We asked the question for every prime up to one million with no size limit on the other input. Sixteen primes have at least one composite partner. Extending the prime range to two million adds just one more, 1,051,649. The same seven questions below still work. The [table and proof of completeness](../../research/prime_partners.md) explain how to finish such a search.

Suppose you already have the prime list on the card. Look up which primes through one million would have this list. For each possibility, compare counts only at 2, 3, 5, 7, 17, 257, 65537. Use the nine-leaf switch from above.

```text
U = S (S S (K (K K))) (K (S K))
Agree a b = a U (b U K)
Agree 1 2 →* S K
Agree 2 2 →* K
```

Two counts agree in parity exactly when the total number of flips is even. All seven comparisons must agree with the **same** target row. The program accepts if some target row matches. This recognizes membership in the bounded list of primes, given the factor information and reference rows. It does not replace ordinary methods of finding primes.

<a id="prime-successor"></a>

## Why can adding one take 36 states?

```text
I  = S K K
H₀ = I
H₁ = K I
H₂ = K (K I)

H₂ I → H₁
H₁ I → H₀
H₀ I →* H₀
```

Start with H₂. For each 2 or 3 in a list of prime factors, put I on the right. Skip every other prime. For 10 = 2 × 5 we get H₁. For 12 = 2 × 2 × 3 we get H₀. To ask whether the list contained **at least two hits**, give the result two more arguments. Read I as no and K I as yes.

```text
H₂ K I →* I
H₁ K I →* I
H₀ K I →* K I
```

The two hits can be 2 and 2, 2 and 3, or 3 and 3. So we have tested whether 4, 6 or 9 divides the number. Multiplication by another prime needs only the three states above.

Now take 2 and 3. Both are at H₁. Adding one gives 3 and 4. One answers no and the other yes. We have lost information we need.

Keep wrapping K around I until H₃₅. This time put **H₃₅** on the right at each step. The same family of terms now goes around a circle.

```text
H₃₅ H₃₅ → H₃₄
…
H₁  H₃₅ → H₀
H₀  H₃₅ →* H₃₅
```

Start at H₃₅ before the first increment. Mark the yes positions on the circle. The answers repeat every 36 steps because 36 is divisible by 4, 6 and 9. Could we use fewer positions? List the yes positions in one turn.

```text
4  6  8  9  12  16  18  20  24  27  28  30  32  36
```

Look for “yes, yes, no, no”. The only consecutive pairs of yes answers start at 8 and 27. The second pair is followed too soon by 30. **Only 8 starts this four-answer pattern.** Count how many steps you must wait to see it and you know exactly where you started. Two positions sharing a state would have identical futures, including the same waiting time. So we need all 36. The [program](../../research/prime_successor.py) also checks all 36 starting positions.

[Try the remainder wheel](https://tertiozhang.github.io/algebra-in-sk/#numbers/remainder) · [How large can the increase be?](../../research/prime_successor.md)

<a id="prime-staircase"></a>

## Can two primes share a counter?

```text
H₀ = S K K
H₁ = K H₀
H₂ = K H₁
…
H₉ = K H₈

H₉ H₀ → H₈
H₉ H₀ H₀ → H₈ H₀ → H₇
H₀ H₀ →* H₀
```

Start at H₉. For a 2 apply the state to H₀ once. For a 3 do it twice. For example 72 = 2 × 2 × 2 × 3 × 3 takes seven steps down the list, leaving H₂. Read yes only at H₀. It takes nine 2s to reach yes using just 2, or five 3s using just 3. We can track both with ten states.

Now keep the five 3s but ask to reach yes with just **six** 2s. A single counter with one step per 2 cannot do it. One step per 3 would take six 3s. Two steps would take only three.

Here is another question with the requested counts. Is the number divisible by 64, 243 or 6? Keep separate records for runs of 2 and runs of 3. Meeting both makes the answer yes at once. We can even share a state between 32 and 81. Both still say no, and either a 2 or a 3 will give yes.

The [general proof](../../research/prime_staircase.md) shows that this still needs ten states, even if we are free to change the answers on all mixed inputs while keeping the two exact cutoffs.

## Can any move be zero?

Start by composing three moves. The small letter m below can receive an operation. Add uses it for addition, Neg finds a partner that adds back to zero, and Move renames a point when we change zero. First try the specific M below.

```text
B    := S (K S) K
M    := B (B B) B
Add  := [moxy] m x o y
Neg  := [mox]  m o x o
Move := [muvx] m x u v

M x y z h       →* x (y (z h))
Add M o x y h   →* x (o (y h))
Neg M o x h     →* o (x (o h))
Move M u v x h  →* x (u (v h))
```

Put four objects in a row and call them a, b, c, d. The letter h receives them in order. Each move rearranges them. For example, U keeps the first and third objects in place and swaps the second and fourth.

```text
U := [habcd] h a d c b
V := [habcd] h b a d c
W := [habcd] h c b a d
X := [habcd] h d c b a
```

### Doing a move twice and adding it to itself

Each move on its own undoes itself when repeated. Choose U as zero. To add V to V, see what happens when we put U in the middle.

```text
V (V h) a b c d       →* V h b a d c →* h a b c d

Add M U V V h a b c d →* V (U (V h)) a b c d
                      →* U (V h) b a d c
                      →* V h b c d a
                      →* h c b a d
W h a b c d           →* h c b a d
```

The last two lines hand h the same list, so we count the results as equal. We have **V plus V equals W**. Starting at U, keep adding V to the last answer. It takes four steps to return.

```text
U → V → W → X → U
```

Imagine a clock with only four marks. We advance one mark at a time and return to the start after four steps. Each “number” here is itself a move that can run.

### Choose another zero

Make V the new zero. To carry an equation over, apply Move to each letter in it. The symbol ≈ still means the same action on the four slots.

```text
Move M U V U ≈ V      Move M U V V ≈ W
Move M U V W ≈ X      Move M U V X ≈ U

Add M U V V  ≈ W
Add M V W W  ≈ X
```

The old equation “V plus V equals W” becomes “W plus W equals X.” The names in the addition table change, and every equation translates along with them. Choosing zero is like deciding which mark on the clock to start counting from.

### Change the collection of moves

Keep M, Add and V. Replace two of the four moves.

```text
U′ := [habcd] h a b c d
V′ := V
W′ := [habcd] h c d a b
X′ := X

Add M U′ V′ V′ ≈ U′
U′ → V′ → U′
```

In the first collection some moves take four additions to return to zero. In the new one every move added to itself gives zero. **Renaming alone cannot turn one addition into the other.** Choose Cycle · 1 and Pairs · 1 in the interactive lesson to compare these examples.

### Why call it addition?

Recall the preceding lesson. Two values a and b undergo the same change. Given the original a and the two new values, how can we recover b? We required

```text
M a (M a c d) (M b c d) = b
```

Now let M stand for any operation taking three inputs from a nonempty set and always returning a member of that set. If this equation holds for all inputs, choose any o as zero and write

```text
x + y := M x o y
−x    := M o x o
M x y z = x − y + z
```

The first two lines are definitions. The third is a consequence. We may swap the two addends, group three addends either way, and find a partner for every element that adds back to zero. Addition with these properties and a zero makes an **abelian group**. Keeping the ternary operation while leaving zero undecided gives an **abelian heap**.

[Change zero and try the sums](https://tertiozhang.github.io/algebra-in-sk/#numbers/one-law) · [Why one equation suffices](../../research/one_law.md) · [Replay the proof and calculations](../../research/one_law.py)

## Can two points have two midpoints?

Keep M from the preceding lesson. This time there are five positions numbered 0 through 4. Each of R₀ through R₄ rearranges them. Its subscript tells us which input supplies the first output.

```text
B  := S (K S) K
M  := B (B B) B
R₀ := [habcde] h a e d c b
R₁ := [habcde] h b a e d c
R₂ := [habcde] h c b a e d
R₃ := [habcde] h d c b a e
R₄ := [habcde] h e d c b a

M x y z h →* x (y (z h))
```

Imagine five marks on a clock. After 4 comes 0 again. Start at x and step to t. Take the same number of steps in the same direction once more. If you land on y, call t a **midpoint** of x and y. Going around the clock is allowed.

### Start at 0 and finish at 1

Try 3. Take three steps to 3. The next three steps pass 4 and 0 and land on 1. To check a candidate with M, put it at both ends and put the starting point in the middle.

```text
M R₃ R₀ R₃ h a b c d e
 →* R₃ (R₀ (R₃ h)) a b c d e
 →* R₀ (R₃ h) d c b a e
 →* R₃ h d e a b c
 →* h b a e d c
R₁ h a b c d e →* h b a e d c
```

The last two lines hand the same list to h. Why does this check a midpoint? M subtracts the second input from the first and adds the third. With t, x, t as inputs, we advance by t − x once more from t. That gives the finish.

Can we compute the midpoint directly? On five marks the following formula works for every pair. Here 2 is the numeral that repeats a move twice. R₂ is a rearrangement.

```text
Iter := [jmxy] j (m x y) x
H₅   := [xy] Iter 2 M x y

H₅ R₀ R₁ →* M R₀ R₁ (M R₀ R₁ R₀)
          ≈ M R₀ R₁ R₄
          ≈ R₃
```

Each use of M R₀ R₁ moves back one mark. From 0 we move back to 4, then back to 3. Here ≈ means the same order of five arguments handed to h.

### Add one more mark

On six marks, starting from 0, two equal moves can finish at 0, 2, 4, 0, 2, 4 as we try the possible steps. We cannot finish at 1. Yet we can finish at 2 in two ways.

```text
0 → 1 → 2
0 → 4 → 2
```

So 0 and 2 have two midpoints, 1 and 4. With an odd number of marks each finish occurs once. With an even number, every reachable finish occurs twice.

### Try the same formula on the rational line

A rational number is an integer divided by a positive integer. We now move along a line without wrapping around. What happens to the two steps back from the five-mark clock?

```text
M(0,1,M(0,1,0)) = 0 − 1 + (0 − 1 + 0) = −2
H(0,1) = 1/2
```

Every rational pair has a unique midpoint. Starting with 0 and 1, however, M alone keeps giving us integers at every depth. In the other direction, taking midpoints stays between 0 and 1 and can never give the −1 required by M(0,1,0).

An SK program can use the numerators and denominators directly. Let Q a b d represent (a−b)/d with d positive. A adds natural numbers and B multiplies them. Ref p t computes p − t, the reflection labeled by p. Avg puts two fractions over a common denominator, adds the numerators and doubles the denominator. Half does this to the outputs of two reflections.

```text
Q    := [abdh] h a b d
Ref  := [pq] p ([abd] q ([ceg] Q (A (B a g) (B e d)) (A (B b g) (B c d)) (B d g)))
Avg  := [pq] p ([abd] q ([ceg] Q (A (B a g) (B c d)) (A (B b g) (B e d)) (B 2 (B d g))))
Half := [uvt] Avg (u t) (v t)

Avg (Q 0 0 1) (Q 1 0 1) ≈ Q 1 0 2
Avg (Q 1 0 2) (Q 1 0 3) ≈ Q 5 0 12
Half (Ref p) (Ref q) t  ≈ Ref (Avg p q) t
```

For example the midpoint of 1/2 and 1/3 is 5/12. Here ≈ means that the fractions have the same value.

### Can averaging in pairs give the average of three numbers?

Suppose each step adds n numbers and divides by n. We may repeat inputs. To give m inputs equal shares after d layers, we need to divide n to the power d slots evenly among them. If a calculation ends early, we can average n copies of its result without changing it.

Use the divisibility test Test and the quotient and remainder operation Div. The expression d n means n to the power d. Div m 2 K gives the whole-number quotient on dividing m by 2. Depth asks whether d layers suffice. Can asks whether any depth will work. Here n and m are at least 2.

```text
Depth := [nmd] Test (d n) m
Can   := [nm] Test ((Div m 2 K) n) m

Depth 2 8 2 yes no →* no
Depth 2 8 3 yes no →* yes
Can 2 3 yes no     →* no
Can 6 3 yes no     →* yes
```

Three layers of pairwise averages can average eight numbers. No power of 2 contains a factor of 3, so no number of layers can give three inputs one third each. A six-input average works immediately. Use two copies of each input.

[Try midpoints and averages](https://tertiozhang.github.io/algebra-in-sk/#numbers/midpoints) · [Why a finite depth check suffices](../../research/midpoints.md#a-prime-factor-test-for-averages-of-other-sizes) · [Replay](../../research/midpoints.py)

## What if we erase the divisors?

First name the operations. Reuse `Unit`, `Allow`, `Right`, `Pad` and `At` from counting walks. `P` takes one step back and leaves zero at zero. `Sub a b` takes b steps back from a.

```text
Sub  := [ab] b P a
Fore := [r] r (Allow 1) Unit
Diff := [gabh] h (Sub (a K) (b K)) (g g (a Right) (b Right))
Cut  := [jt] Diff Diff t (j Pad t)
Gap  := [jtw] Sub (At j t) w
Fix  := [jtc] c (Cut j) t
```

`Fore r` forecasts a sequence of counts. `At j t` reads entry j, starting at 0. `Gap` subtracts the observed count w from the forecast. `Cut` shifts the sequence j places to the right, fills the gap with zeros and subtracts this copy from the original entry by entry. `Fix` makes that correction c times. The arrow ↝ gives the number or list read by our usual tests.

### Put 12 and 18 in two rows

A positive integer that divides 12 evenly is a divisor of 12. Start at 1. At each step multiply by one prime, staying among the divisors of 12. Put numbers reached in the same number of steps in the same column, writing each number only once. Repeat for 18.

```text
12     1     2, 3     4, 6     12
18     1     2, 3     6, 9     18
       1       2        2       1
```

Erase the top two rows. The counts cannot tell us which number we started with. But there are two choices on the first step, so there are two distinct primes. Call them a and b.

### The missing choice

Imagine that a and b are available without limit. Two steps give three products, aa, ab and bb. We count ab and ba together. Only two products appeared. We must have ab because both primes occur. Exactly one of aa and bb is missing. **One prime can be used only once.**

```text
t := Fore 2
At 2 t       ↝ 3
Gap 2 t 2    ↝ 1
u := Fix 2 t 1
At 2 u       ↝ 2
At 3 u       ↝ 2
Gap 3 u 1    ↝ 1
```

Suppose a is the limited prime. Remove every choice containing aa. Taking two copies of a away from each removed choice leaves exactly the choices from two steps earlier. That is why `Cut 2` corrects every later column at once. After the correction we expect abb and bbb at step three. We see only one, so the other prime occurs exactly twice. We call these counts **multiplicities**. The last row cannot say which prime occurs twice.

### Give the result to another operation

Reuse `Nil`, `Cons` and `Fold` to build and read lists. `N` adds one and `B` acts as multiplication. `Push` puts a count at the front of the input. `Step` reads the next level and `Emit` writes the newly found multiplicity e exactly c times.

```text
Push    := [uwhz] h u (w h z)
Emit    := [heutc] c (Cons e) (h u (Fix u t c))
Step    := [whet] Emit h e (N e) t (Gap (N e) t w)
Stop    := [et] Nil
Recover := [rw] w Step Stop 1 (Fore r)
Factor  := [het] B (N (B e h)) t
Power   := [ht] Fold (Factor h) 1 t
```

Give the first count after 1 to `Recover` separately. The next levels have sizes 2 and 1. Append a zero because another step reaches nothing. `W` is a program that supplies those counts in order.

```text
W := Push 2 (Push 1 (Push 0 Nil))
W Step Stop →* Step 2 (Step 1 (Step 0 Stop))

Recover 2 W             ↝ (1, 2)
Power 2 (Recover 2 W)   ↝ (2 × 1 + 1) × (2 × 2 + 1) = 15
```

Why does 15 count the divisors of the square? Squaring doubles both multiplicities. We can use the first prime 0, 1 or 2 times, giving three choices. The other can occur 0 through 4 times, giving five choices. Each pair gives a different divisor. We can answer this question without knowing the original number.

### How long must we wait?

Knowing the total number of steps can let us stop early. Above we have three steps and two primes. Each must occur at least once, leaving just one step to distribute. Even before seeing level 2 we know the multiplicities are 1 and 2. Here is a case that needs the middle level.

```text
144 = 2⁴ × 3²     1  2  3  3  3  2  1
216 = 2³ × 3³     1  2  3  4  3  2  1
```

Both rows start with 1, 2, 3. Level 3 separates them. The first row is missing one way to use the same prime three times. In the second row either prime can occur three times. Given the total number of steps, the counts through the middle always determine all multiplicities.

[Reveal the levels](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-levels) · [What if the counts are shuffled?](../../research/divisor_levels.md) · [Replay](../../research/divisor_levels.py)

## Can we multiply without the numbers?

Give each positive integer a card. First write the SK abbreviations for making and reading one. `Yes` selects the first answer and `No` selects the second. As before, `I` stands for `S K K`.

```text
Yes  := K
No   := K I
Card := [abch] h a b c
U    := [abc] a
V    := [abc] b
W    := [abc] c
Read := [xu] x u Yes No
```

Each card answers three questions in order. Does 2 divide the number? Does 4? Does 3? Give a card `U`, `V` or `W` to read the first, second or third answer.

```text
C₂  := Card Yes No  No
C₆  := Card Yes No  Yes
C₁₂ := Card Yes Yes Yes

C₆ V →* V Yes No Yes →* No
C₆ W →* W Yes No Yes →* Yes
```

Both 2 and 3 divide 6, but 4 does not. We put 4 next to 2 because those two questions count copies of the same prime.

### Multiplying two cards

```text
By2 := [xy] (x U) Yes (Read y U)
By3 := [xy] (x W) Yes (Read y W)
By4 := [xy] (x U) ((x V) Yes (Read y U)) (Read y V)
Mul := [xyh] h (By2 x y) (By4 x y) (By3 x y)
```

For the product to contain a factor of 2, either card can supply it. The same works for 3. For 4 we need two copies of 2.

- If the first card has no 2, ask whether the second has a 4.
- If the first already has a 4, answer yes.
- If the first has exactly one 2, ask the second for another.

Try 6 times 2. The first card tells `By4` which slot of the second card to read.

```text
By4 C₆ C₂
→* Yes (No Yes (Read C₂ U)) (Read C₂ V)
→* No Yes (Read C₂ U)
→* Read C₂ U
→* Yes

Mul C₆ C₂ h →* h Yes Yes Yes
Mul C₆ C₆ h →* h Yes Yes Yes
```

Both cards agree with `C₁₂`. Indeed 12 and 36 give the same three answers. **The card remembers the greatest common divisor of the number and 12.** Give it back to `Mul` and the next product card is still correct. To separate 12 from 36, add a question, for instance whether 9 divides the number.

### Why we can recover multiplication

Now take all positive integers. Keep every divisibility relation and erase the names. Only 1 divides everything. The points one step above it are primes. Pick a prime. The numbers with just that prime factor form a chain. For example, along 2, 4, 8, 16 each step adds one copy of 2.

To multiply, count how many points of each chain divide the number behind the first card. Repeat for the second card. Add the counts on each chain. These new counts determine the product. Renaming the chains changes nothing about this rule. Our three-slot cards see two chains, one up to its second position and the other up to its first. Counts can stop there.

### What about addition?

Exchange the prime factors 2 and 3 everywhere. Then 4 and 9 trade places and 6 stays put. Every divisibility relation survives. Try renaming an addition fact.

```text
1 + 1 = 2
1 + 1 = 3   ?
```

The second line is false. The diagram alone cannot tell us which prime should be called one plus one. Adding multiplication to the diagram still cannot tell us. The Church numerals in the opening lessons support addition because they also tell an action how many times to repeat.

### How much can one question tell us?

Suppose we only want to know whether 144 divides a product. Write `d | x` when d divides x. Set both cards to 12 and let the program ask just one divisibility question about one card at a time. Here is its five-question path.

```text
6 | x     Yes
8 | x     No
4 | x     Yes
9 | x     No
12 | y    Yes
```

The first question gives us at least one 2 and one 3 in x. The next two tell us there are exactly two copies of 2. The fourth says there is just one 3. To reach the four copies of 2 and two copies of 3 needed for 144, y must supply two copies of 2 and one of 3. One last question about 12 checks both requirements at once.

[Try two other cards](https://tertiozhang.github.io/algebra-in-sk/#numbers/order-product) · [Why five questions are optimal](../../research/divisibility_product.md) · [Replay](../../research/divisibility_product.py)

<a id="prime-addition"></a>
## Can 2 and 3 add to 25 with multiplication unchanged?

Keep 0, 1 and ordinary multiplication. Call the new addition ⊕. We can exchange the inputs, move the parentheses, add 0 without changing anything and distribute multiplication over ⊕. Ask for one more property. Every number has a partner that adds to it to give 0.

Let u be the partner of 1. Multiply `1 ⊕ u = 0` by u to get `u ⊕ u² = 0`. Partners are unique. If v and w both cancel u, then `v = v ⊕ (u ⊕ w) = (v ⊕ u) ⊕ w = w`. So u² = 1. Among 0, 1, 2, … this forces u = 1. Multiplying by any x gives **x ⊕ x = 0**.

This rules out 10. If 2 ⊕ 3 = 10, adding 2 to both sides gives 3 = 2 ⊕ 10 = 2 × (1 ⊕ 5). That would make 3 even. What about 25?

### Multiply by moving

Imagine a grid extending to the right and upwards. A question f gives a yes or no answer at each square. X asks one square to the right. Y asks one square up. Xor answers yes when the answers differ. Each name below expands to S, K and application.

```text
B      := S (K S) K
I      := S K K
N      := S B
False  := K I
Xor    := [a b] a (b False K) b
Empty  := K (K (K False))
X      := [f] B f N
Y      := B X
Add    := [p q f i j] Xor (p f i j) (q f i j)
Mul    := B
```

`Add` asks both questions from the same square and compares their answers. Duplicate moves cancel in pairs. `Mul` chains the moves. Two steps up give Y². `Empty` always answers no and represents 0. `I` stays put and represents 1.

Name the prime 2 by X and the prime 5 by Y. The name for 25 is Y². To make 2 ⊕ 3 equal 25 we must name 3 by the sum of X and Y². P3 below is our new representation of 3.

```text
P2  := X
P5  := Y
P25 := Mul P5 P5
P3  := Add P2 P25

Add P2 P3                     ≃ P25
Mul P2 P3                     ≃ Add (Mul X X) (Mul X P25)
Add (Mul P2 P2) (Mul P3 P3)   ≃ Mul P25 P25
Add (Mul P2 P3) (Mul P3 P3)   ≃ Mul P3 P25
```

`≃` means that both sides agree for every question at every square. On the first line the two copies of X cancel, leaving Y². Hence **2 ⊕ 3 = 25**. The second line still gives 2 × 3 = 6. The third gives 4 ⊕ 9 = 625 because the two cross terms in the square cancel. The last gives 6 ⊕ 9 = 75.

These names extend to all natural numbers. Write the moves as polynomials, cancelling repeated terms in pairs. These polynomials also have unique factorization. X + Y² cannot be split into smaller factors. Since X occurs to degree one, one factor would have to be independent of X and divide its coefficient 1. That factor can only be 1. Match the remaining primes with the remaining irreducible factors and all products have names.

By choosing a new set of names we can make 2 ⊕ 3 any positive integer divisible by neither 2 nor 3. Each fixed assignment gives just one answer.

[Choose a target](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-addition) · [Why exactly these numbers work](../../research/prime_addition.md)

<a id="recover-sum"></a>
## Can we find a sum by asking only about adding one?

In the last lesson we chose names for primes. Now someone has chosen the names and hidden them. We can still multiply as usual and ask for `T(n) = n ⊕ 1`. Asking twice returns n because two copies of 1 cancel.

First make a checker. Reuse multiplication B and the comparison `Equal`. Entry records question i and answer j before an older list r. The expression `t x h` looks up x in list t and passes its answer to h. Miss means an entry is missing. Found returns a number, keeping even a result of 0 distinct from a missing answer.

```text
Found := [a h v] h a
Miss  := K (K (K I))
Entry := [i j r x h] Equal x i (h j) (r x h)
Test  := [t x y w z r]
           t (B x z) ([a] t (B y z) ([b]
             t (B (B z z) w) ([c] Equal (B a b) c (Found z) r)))
```

To read Test, first obtain w = T(xy). Guess a **positive** value z for x ⊕ y. Multiply the two answers on the left and compare with the answer on the right.

```text
T(xz) × T(yz)  ?=  T(z² × w)
```

Expand T. Both sides contain 1 and xyz². Cancelling them leaves (x ⊕ y)z and z². Since z is positive we can cancel it too. If the comparison succeeds, Test returns `Found z`. Otherwise it continues with r. Guessing 0 would always give equality. First check whether x and y are equal. Exactly then the answer is 0.

### Try two lists of answers

Both lists contain the following entries.

```text
T(2) = 11      T(3) = 13       T(6) = 17
T(5) = 7       T(7) = 5        T(17) = 6
```

Guessing 2 ⊕ 3 = 1 compares 11 × 13 with 6, so 1 fails. The preceding lesson rules out multiples of 2 and 3. The next candidate is 5. Ask for T(10), T(15) and T(425) because 5 × 5 × 17 = 425.

| Guess | List A | List B |
|---|---|---|
| 5 | 19 × 23 = 437, return 5 | 29 × 31 ≠ 37, continue |
| 7 | already finished | 19 × 23 = 437, return 7 |

With a complete list the search eventually succeeds. Yet the first ten answers are identical in both models. Even if we choose each question after seeing previous answers, no fixed number of questions guarantees finding 2 ⊕ 3 for all such additions.

[Reveal answers in stages](https://tertiozhang.github.io/algebra-in-sk/#numbers/recover-sum) · [Full SK search and proof](../../research/recover_sum.md)

<a id="ordered-sum"></a>
## Can one question tell us how to calculate?

```text
I := S K K        0 := K I       1 := I
B := S (K S) K    2 := S B I
T := S (K (S I)) K
Le := [xy] x T 0 (y T (K 0)) (K K) 0
Add := B S (B B)
Max := [xy] Le x y y x
Decode := [t] t I I K K K I
Rebuild := [t] Decode t Add Max
```

`Le x y` picks the left option when x is at most y and the right one otherwise. So `Max 2 3` keeps 3. `Add 2 3` joins two repetitions to three more, giving 5.

Someone hands us an operation F. Write `F x y` as x ⊕ y. Both inputs and the output are natural numbers starting at 0. We drop the previous requirement of inverses and agree on four rules.

- Putting 0 on either side leaves the other number alone.
- When combining three numbers, moving the parentheses makes no difference.
- Multiplying both inputs by the same natural number multiplies the answer by it too.
- Raising either input can leave the answer unchanged but can never lower it.

Ask **what is 1 ⊕ 1?** If it is 1, use Max. If it is 2, use Add. Let the answer itself choose between p and q.

```text
Decode F p q
→* (F 1 1) K K K I p q

1 K K K I p q →* K K K I p q     → K I p q → I q →* q
2 K K K I p q →* K (K K) K I p q → K K I p q → K p q → p
```

Supply Add and Max for p and q to get `Rebuild F`. For example, if the answer is 2, `Rebuild F 2 3` becomes `Add 2 3`.

Why only two possibilities? If 1 ⊕ 1 = 1, then 3 ⊕ 3 = 3. Raise the left input in 0 ⊕ 3 from 0 to 3. Both ends give 3, so 2 ⊕ 3 in the middle must also give 3. This works for any pair.

The other case depends on gaps between integers. Write f(n) = n ⊕ 1. Scale f(3) by 2 and f(2) by 3 to get **2 × f(3) = 6 ⊕ 2 ≤ 6 ⊕ 3 = 3 × f(2)**. If f(2) = 3, then f(3) cannot exceed 4 because twice 5 already exceeds 9. We can compare any two neighbors this way. The [full proof](../../research/ordered_sum.md) shows why f(2) must be 3 in this case and why every later step adds exactly 1. Requiring every increase in an input to raise the output rules out Max.

**Check the promises first.** Try taking the greater of the larger input and twice the smaller input. It agrees with addition on every equal pair, yet (1 ⊕ 1) ⊕ 2 gives 4 while 1 ⊕ (1 ⊕ 2) gives 2. This breaks the grouping rule. One question identifies a qualifying operation. It cannot certify that the operation qualifies.

**What if the order changes?** Allow moves from a number to any multiple of it. From 2 we can reach 6 but not 3. Every number can reach 0. So 6 ⊕ 10 must reach both 6 ⊕ 0 and 0 ⊕ 10. It must divide both 6 and 10. Likewise 1 ⊕ 1 can only be 1, so 2 ⊕ 2 is 2. Since 2 ⊕ 2 can reach 6 ⊕ 10, the answer has to be 2. This gives the greatest common divisor. It agrees with Max on 1 ⊕ 1. Ask **1 ⊕ 2** instead and addition, maximum and greatest common divisor give **3, 2 and 1** respectively.

[Try both operations and the rejected example](https://tertiozhang.github.io/algebra-in-sk/#numbers/ordered-sum)

<a id="shared-primes"></a>
## Can divisor counts tell us how many primes two numbers share?

```text
I := S K K         0 := K I        N := S (S (K S) K)
Head := [r] r K Nil
End := [g d t] t (g g) d
Last := [r] r (End End) Nil
Run := Fold ([d a] d (K (N a)) 0) 0
Packed := [r] Sub (Run (Head r)) (Run (Last r))
```

Use our list and subtraction terms. `Head` takes the first row and `Last` walks to the final row. `Run` counts entries from the left up to the first zero. `Packed` subtracts the two counts.

Imagine two hidden positive integers x and y. Choose how many copies of each to multiply together and ask for the number of positive divisors of the product. For instance, one copy of 6 has four divisors, 1, 2, 3 and 6. Asking about x, y and their product separately can leave us stuck.

| Hidden pair | Divisors of x | Divisors of y | Divisors of xy | Shared primes |
|---|---:|---:|---:|---|
| 6 and 12 | 4 | 6 | 12 | 2 and 3 |
| 8 and 12 | 4 | 6 | 12 | Only 2 |

All three answers agree. Two questions chosen differently suffice. Ask about xy and call the answer B. If B is 1, both numbers must be 1. Otherwise start at 1 and double until you first pass B. Call the number of doublings L. Now ask about the product of **B copies of x and Bᴸ copies of y**.

Here B is 12. Four doublings give 16, so L is 4. Use 12 copies of x and 12⁴ = 20736 copies of y. Repeatedly divide the answer by 12, writing down each remainder. Start a new row every four digits and pad the last row with zeros.

| Second answer | First row | Middle row | Last row | SK reading |
|---|---|---|---|---|
| 860772265 | 1 2 1 0 | 3 3 0 0 | 2 0 0 0 | 3 − 1 = 2 |
| 860772133 | 1 3 0 0 | 3 3 0 0 | 2 0 0 0 | 2 − 1 = 1 |

```text
R := [[1,2,1,0], [3,3,0,0], [2,0,0,0]]
Packed R →* Sub (Run [1,2,1,0]) (Run [2,0,0,0])
Run [1,2,1,0] ⇒ₙ 3       Run [2,0,0,0] ⇒ₙ 1
Packed R ⇒ₙ 2            Sub 3 1 ⇒ₙ 2
```

Why read the ends? The prime 2 occurs once in 6 and twice in 12. For i copies of 6 and j copies of 12 a divisor may contain anywhere from 0 to i + 2j copies of 2. That gives 1 + i + 2j choices. For 3 there are 1 + i + j choices. Multiply the counts.

```text
(1 + i + 2j)(1 + i + j)
= (1 + 2i + i²) + (3 + 3i)j + 2j²
```

Read the coefficients in each group to see the rows above. In the first row every prime of x can supply an i. To reach the last row we must take every available j. Any prime also present in y can no longer supply an i. The loss in length counts exactly the shared primes.

The second answer can be huge. What we save here is questions. The web example writes the complete answer in rows before SK reads them.

[Switch pairs](https://tertiozhang.github.io/algebra-in-sk/#numbers/shared-primes) · [Why the digits fit and why one question cannot suffice](../../research/shared_primes.md)

<a id="common-primes"></a>
## If every pair agrees, must the triples agree?

```text
I := S K K       0 := K I       N := S (S (K S) K)
Strip := [g p n] DivMod n p ([q r] r (K 0) (N (g g p q)))
Order := Strip Strip
Triple := [d] Order 5 (d 1 1 2)
```

Here `d i j h` answers a question. Multiply i copies of the first number, j copies of the second and h copies of the third. How many positive divisors does the result have? `Order p n` counts how many times we can divide positive n by p exactly, for p at least 2. `DivMod` passes the quotient q and remainder r to the next action. A nonzero remainder stops the count at zero. Otherwise count one step and repeat with the quotient.

Compare two boxes. In each number, each prime occurs at most once. Such numbers are called **squarefree**. For example, 6 = 2 × 3 qualifies, while 4 = 2 × 2 does not.

| Box | x | y | z | Shared by x, y | Shared by x, z | Shared by y, z |
|---|---|---|---|---|---|---|
| A | 2 × 3 | 2 × 5 | 3 × 5 | 2 | 3 | 5 |
| B | 2 × 3 | 2 × 5 | 2 × 7 | 2 | 2 | 2 |

Cover up the prime names. Each pair has one prime on the left alone, one on the right alone, and one in common. Even applying the previous method to every pair cannot tell us whether the shared prime is always the same one.

Take one copy each of x and y and two of z. A prime in all three occurs four times. A divisor may contain 0, 1, 2, 3 or 4 copies, giving **five choices**. Every other prime occurs at most three times and contributes 2, 3 or 4 choices. When we multiply the counts, only a prime shared by all three can contribute a factor of 5.

```text
Dₐ 1 1 2 ⇒ₙ 48        Dᵦ 1 1 2 ⇒ₙ 60
Triple Dₐ ⇒ₙ 0        Order 5 48 ⇒ₙ 0
Triple Dᵦ ⇒ₙ 1        Order 5 60 ⇒ₙ 1
```

The first box gives 48, which leaves a remainder on division by 5. The second gives 60. Divide once by 5 to get 12, then stop. If all three numbers are 6, the product has 25 divisors. Two divisions correspond to the primes 2 and 3.

**Why take an extra copy of z?** Starting with no information, taking one copy of each turns (2,2,2) and (2,3,1) into 8 and 6. Both have four divisors, yet only the first triple shares a prime. If we already know all three pairwise counts of shared primes, the proof gives a different method.

**What about more numbers?** Let `Prime` pick the left choice for a prime and the right choice otherwise. `After r` looks for a prime starting just above r. Now `d h` uses one copy of each earlier number and h copies of the last.

```text
Seek   := [g n] Prime n n (g g (N n))
After  := [r] Seek Seek (N r)
Ask    := [r d p] Order p (d (Sub p r))
Common := [r d] Ask r d (After r)
```

For five numbers the next prime is 7. Take 7 − 5 = 2 copies of the last number, giving six copies in total. Count factors of 7 in the answer to learn how many distinct primes divide all five numbers.

[Change the pair and the powers](https://tertiozhang.github.io/algebra-in-sk/#numbers/common-primes) · [Why the total number of copies is optimal for a single question](../../research/common_primes.md)

<a id="prime-scan"></a>
## Can one divisor count reveal seven prime groups?

```text
Ask  := [d] d 4 6 12
Scan := [n h] h (Order 5 n)  (Order 7 n)  (Order 11 n)
                (Order 13 n) (Order 17 n) (Order 19 n) (Order 23 n)
Show := [u v x a b c d e f g] u (a v x) (b v x) (c v x) (d v x)
                                (e v x) (f v x) (g v x)
```

Recall that `Order p n` counts how many times we can divide n by p exactly. `Ask` gives the counter d one question. Take four copies of x, six of y and twelve of z. How many positive divisors does their product have? `Scan` uses the same answer in seven calls to `Order` and passes the results to h. `Show` lets us read each number with f and x.

As before, each prime occurs at most once in each input. Suppose a prime occurs only in the first and second numbers. The product has 4 + 6 = 10 copies of it. A divisor can use 0, 1, …, 10 copies. That gives **11 choices**. Do the same for the other positions.

| Exact positions | x only | y only | x and y | z only | x and z | y and z | All three |
|---|---:|---:|---:|---:|---:|---:|---:|
| Choices | 5 | 7 | 11 | 13 | 17 | 19 | 23 |

All seven numbers are different primes. They serve as markers in the answer. A marker of 11 tells us the positions. The original prime could easily have been 2.

Let D₁ count divisors for (6, 10, 15) and D₂ for (6, 10, 14).

```text
Ask D₁ f x →* f³⁵⁵³ x
Ask D₂ f x →* f¹⁰⁴⁶⁵ x

Scan (Ask D₁) (Show emit f x) →* emit x x (f x) x (f x) (f x) x
Scan (Ask D₂) (Show emit f x) →* emit (f x) (f x) x (f x) x x (f x)
```

Read across the table from left to right. Each `x` represents zero and each `f x` represents one.

- 3553 = 11 × 17 × 19. Each pair alone shares one prime. No prime occurs in all three inputs.
- 10465 = 5 × 7 × 13 × 23. Each number has a prime of its own. One more prime occurs in all three.
- Try (6, 6, 6). The answer is 529 = 23 × 23. The last entry is two because both 2 and 3 occur in all three positions.

### Why not use 1, 2 and 4?

These powers give different sums for different sets of positions. But a prime in x alone has two choices and a prime in exactly x and y has four. Two factors of 2 also make 4. For example, (6, 1, 1) and (2, 2, 1) give the same answer.

The program searches for the smallest total number of copies that lets us recover the groups for arbitrarily many distinct primes. For three inputs the minimum is 22. Only 4, 6 and 12 work at that total up to order. One question can carry a lot of information. Its answer may be large, and SK reduction may compute it again at each use.

[Switch among five examples](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-scan) · [Optimality and what changes with repeated primes](../../research/prime_scan.md)

<a id="prime-split"></a>
## How can two extra questions save work?

```text
Ask₁ := [d] d 0 1 1
Ask₂ := [d] d 1 0 1
Ask₃ := [d] d 1 2 1

All  := [d] Order 5 (Ask₃ d)
XZ   := [d] Sub (Order 3 (Ask₂ d)) (All d)
```

Use the two counters from the last section. No prime occurs twice in any one input. The first three lines ask for the divisor counts of yz, xz and xy²z. `Order p n` counts how many times we can divide n by p without a remainder. `Sub` subtracts, stopping at zero. `All` counts primes in all three positions. `XZ` counts primes in x and z but absent from y.

```text
                Ask₁  Ask₂  Ask₃   All  XZ
D₁ (6,10,15)      12    12    48     0   1
D₂ (6,10,14)      12    12    60     1   0
```

Look at the middle question. A prime in both x and z occurs twice in xz. A divisor can take zero, one or two copies, giving a factor of 3. A prime in only one of the two positions gives a factor of 2. Both rows answer 12, with just one factor of 3.

Is that shared prime also in y? The third question uses y twice. Only a prime in all three positions can occur four times and give a factor of 5. So we can subtract.

```text
XZ D₁ ⇒ Sub (Order 3 12) (Order 5 48) ⇒ Sub 1 0 ⇒ 1
XZ D₂ ⇒ Sub (Order 3 12) (Order 5 60) ⇒ Sub 1 1 ⇒ 0
```

In the first row the prime 3 occurs only in 6 and 15. In the second row the prime 2 occurs everywhere. Similar additions and subtractions [recover all seven counts](../../research/prime_split.md).

Reading all seven groups in the first row takes 576,992 steps with one question and just 42,225 with three. Yet if we count every copy of each repeated expression, the peak with three questions is about 148 times as large. In the second row the peak gets smaller too. **Step count and intermediate size measure different things.**

[Change inputs and compare four plans](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-split) · [Code and checks](../../research/prime_split.py)

<a id="divisor-moments"></a>
## Can adding the divisors reveal the original number?

```text
Block  := [p e] e ([t] N (B p t)) I
Moment := [r v] r ([p e] Block (v p) e)
Power  := [r v] r ([p e] Block p (B v e))

Use    := [d v] Root v (d v)
Solve  := [c d] Use d (c (d I))
```

Counting divisors cannot distinguish 2 from 3. Each has two divisors. Adding them gives different answers, 1 + 2 = 3 and 1 + 3 = 4. Now try another pair.

```text
6       1 + 2 + 3 + 6 = 12
11      1 + 11        = 12
```

Hide the number on the left. You can only tell a function d which power to use. It raises each divisor to that power and adds the results. `d I` uses the first power. `Solve` passes this answer to c to choose the next question. `Root v q` finds the largest integer a whose v-th power is at most q.

### Let the first answer choose the next question

Both first answers are 12. If we try squares next, 6 gives 1 + 4 + 9 + 36 = 50. There is a trap. For 7 we get 1 + 49 = 50 as well. Rounding the square root of 50 down would mistake 6 for 7.

`Pick 12` chooses cubes. Try both numbers.

```text
1³ + 2³ + 3³ + 6³ = 252       216 ≤ 252 < 343       6³ ≤ 252 < 7³
1³ + 11³         = 1332     1331 ≤ 1332 < 1728   11³ ≤ 1332 < 12³
```

Why does this work? The largest divisor is the original number itself. As long as the other powers together cannot fill the gap to the next integer’s power, `Root` must recover it.

### Choosing the power and taking the root in SK

```text
Seek := [g b v u] LE b (B v u) v (g g b (N v) (B 2 u))
Pick := [b] LE b 11 2 (Seek Seek b 3 12)
Walk := [g v q a] LE (v (N a)) q (g g v q (N a)) a
Root := [v q] Walk Walk v q 1

Solve Pick (Moment r₆)  f x →* f⁶ x
Solve Pick (Moment r₁₁) f x →* f¹¹ x
```

`LE a b` chooses its first alternative when a is at most b, and its second otherwise. `N` adds one. Use squares if the first answer is at most 11. Otherwise `Seek` starts at v = 3 and u = 12. If the answer exceeds v × u, increase v by one and double u. The successive limits are 36, 96, 240 and so on. Each limit guarantees enough room in the gap above. `Walk` starts at 1 and takes another step whenever the next power still fits.

### Two ways to use an exponent

`r₆` is the prime factorization record of 6. `Block p e` computes 1 + p + … + pᵉ. `Moment` changes the base. `Power` changes the exponent. Recall that our numbers repeat actions. `v p` represents p to the power v, and `B v e` represents v times e.

- `Moment r₆ 2` squares each divisor of 6 and adds the results, giving 50.
- `Power r₆ 2` squares 6 first and then adds the divisors of 36, giving 91.

With `Power` we can use `I` to choose the exponent. Whatever the first answer is, use that very number as the next exponent. For 4, the divisors add to 7. The divisors of 4⁷ add to 32767, between 4⁷ and 5⁷.

```text
Solve I (Power r₄) f x →* f⁴ x
```

This also guarantees recovery, although the second answer can be huge. With `Moment` the second answer for 4 is only 21.

### What if the numbers are just a bag?

```text
Bag222 := [v] Add (Add (v 2) (v 2)) (v 2)
Half   := [b] N (Div b 2 K)
Solve Half Bag222 f x →* f (f x)
```

Put three copies of 2 in a bag. The first answer is 6. Our earlier `Pick` chooses squares. Their sum is 12, whose square root rounds down to 3. Yet the largest entry is 2. Change just one operator. `Half` divides the sum by two, takes the quotient and adds one. This chooses 4. The fourth powers add to 48, between 2⁴ and 3⁴, so we get 2.

`Half` guarantees the maximum for any nonempty bag of positive integers. The extra structure in a list of divisors often lets us use smaller powers safely.

[Try another number](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-moments) · [Proofs and the first failures](../../research/divisor_moments.md)

<a id="step-balance"></a>
## Can we compare products without knowing which card is 1?

```text
L     := S (K S)
B     := L K
Φ     := S (K L) B
Add   := L (S (K B))
Merge := L (S (K Add))
```

Read the last two lines first. Substitute `Add` for `B` and keep every other symbol in place. What does the new operation do?

```text
B     f g x      →* f (g x)
Add   a b f x    →* a f (b f x)
Merge a b t f x  →* a t f (b t f x)
```

The first line does g first, then f. In the second, a number tells us how many times to do something. Do f a total of b times, then a more times. This adds the counts. On the third line a and b are cards. Ask both about the same place t and each reports a number. `Merge` adds their answers. The result can still answer questions.

### Join six cards

```text
A — B — C
|   |   |
D — E — F
```

Each step multiplies or divides by one prime. Cover the numbers. How far is E from A? A shortest path takes two steps. From E to C, D and F the distances are two, one and one. These four destinations are the corners.

| Card or expression | To A | To C | To D | To F |
|---|---:|---:|---:|---:|
| E | 2 | 2 | 1 | 1 |
| D | 1 | 3 | 0 | 2 |
| F | 3 | 1 | 2 | 0 |
| `Merge E E` | 4 | 4 | 2 | 2 |
| `Merge D F` | 4 | 4 | 2 | 2 |

**If the deck consists of all divisors of one number, E × E = D × F.** Why? Take A as 1. The distance to A counts all the steps. Moving right adds a step to that distance and takes one away from the distance to C. Moving down adds one to both. Subtract the two readings to isolate horizontal movement. Another pair of corners does the same for vertical movement. Multiplication adds up steps in each direction separately, since those steps count copies of each prime. Each side uses two cards, so changing the starting corner preserves the comparison.

```text
A = 1   B = 2   C = 4
D = 3   E = 6   F = 12

6 × 6 = 3 × 12 = 36
```

There is no card for 36. We can still compare the products. We can even cover F and have SK try each card in `E × E = D × □`.

### What if we promise less?

Now require only that every divisor of every card be present. The very same lines allow B to be 1.

```text
A = 2   B = 1   C = 5
D = 6   E = 3   F = 15
```

From B we multiply by 2 to go left and by 5 to go right. Our old equation now compares 9 with 90. Asking about B reveals the difference. Each E is one step away. D and F each take two steps. To guarantee equality under every such reading of this graph, ask about all six places.

**Try it.** Switch to `C × E = B × F`. Every choice of 1 preserves this equation. Which rows and which columns does each pair occupy?

### Use the same calculation twice

```text
Φ g = S (K L) B g
    → K L g (B g)
    → L (B g)
    → L (K S g (K g))
    → L (S (K g))
```

Put B in place of g to get Add. Now put Add in place of g to get Merge. Each time we can do four steps in advance. With the arbitrary inputs at the top, leftmost outermost reduction takes 9 steps for Add and 14 for Merge. This counts the work up to the displayed symbolic results. Reading an answer after substituting concrete numbers takes additional work.

[Choose the unit yourself](https://tertiozhang.github.io/algebra-in-sk/#numbers/step-balance) · [Recover the unit](../../research/step_origins.md) · [SK and the step bounds](../../research/step_balance.md) · [How few probes suffice?](../../research/corner_probes.md)

<a id="step-relations"></a>
## If every pair agrees, what about triples?

Take two new decks. **We can reuse a card.** Keep Merge and name the comparison.

```text
Two   a b     := Merge a b
Three a b c   := Merge (Two a b) c
Same  v p q   := v (L (S (K Equal)) p q)
```

`Equal` compares two natural numbers. `v` asks about the chosen places and requires equal answers at every one. Each deck gives us the lines. Every divisor of every card must be present. If even one allowed reading breaks an equation, the deck cannot guarantee it.

Here are the readings. We can rename the primes throughout a reading without changing the answers.

| Deck | A | B | C | D | E | F |
|---|---:|---:|---:|---:|---:|---:|
| First, A is 1 | 1 | 2 | 3 | 4 | 6 | 9 |
| First, E is 1 | 6 | 2 | 3 | 4 | 1 | 9 |
| Second, A is 1 | 1 | 2 | 3 | 5 | 6 | 7 |

Choose two cards on each side. Ignore order and skip comparisons of a list with itself. Of the 210 remaining questions the same single equation is guaranteed in both decks.

```text
A × E = B × C
```

Multiply both sides by the same card to get six more equations. The first deck has one extra.

```text
Same v (Three B B F) (Three C C D)
```

Both readings of the first deck give `2 × 2 × 9 = 3 × 3 × 4 = 36`. The second gives `2 × 2 × 7 = 28` and `3 × 3 × 5 = 45`. This is the only disagreement among the 1,540 three-card comparisons.

**What did we record?** Only whether two products must agree. A complete multiplication table with every result in the deck would let us multiply two cards and then use the result with a third. Here even 36 has no card.

### Try a swap inside the first deck

Use A through F as six selectors. D, for instance, chooses the fourth of six inputs. Give each selector a reordered list.

```text
Flip := [p] p A B C F E D
Flip D →* F         Flip F →* D
```

Only D and F trade places. Neither occurs in the sole two-card law AE = BC, so every two-card answer stays the same. Now look at three cards.

```text
Before   BBF = CCD      2 × 2 × 9 = 3 × 3 × 4
After    BBD ≠ CCF      2 × 2 × 4 ≠ 3 × 3 × 9
```

The same swap on the same deck preserves all two-card equations, yet a third card reveals the difference. Six is the smallest deck allowing this under our assumptions. [Why five cannot suffice](../../research/step_relations.md)

### Turn the two decks into one

Take a card from each deck and write them as a pair. We now have 36 cards. Check each position separately and require both positions to agree.

```text
Pair := [abg] g a b
Swap := [pg] p ([ab] g b a)
      = S B (K (S (L (S (K K) S)) (K K)))

Swap (Pair a b) g →* g b a
```

Exchange the letters inside each card. The two original decks agree on every two-card comparison, so this preserves every such answer.

```text
(B,A) × (B,A) × (F,A) = (C,A) × (C,A) × (D,A)
```

The second letters are all A. The first letters ask the first deck about BBF = CCD. Swap the letters and the second deck now gets that question. The equation fails. Swap again and it holds.

[Try the decks together](https://tertiozhang.github.io/algebra-in-sk/#numbers/step-relations) · [How to delay the first difference to any number of factors](../../research/step_relations.md)

<a id="step-threshold"></a>
## When do we need a fourth card?

```text
Four a b c d := Merge (Three a b c) d
Test v p q   := Same v p q
```

Use the distance cards from the previous section. Both decks have the same letters. For each equation ask whether every allowed numbering makes it true. Repeats are fine. If the decks agree on all three-card questions, they agree on pairs too. Just add the same card to both sides.

**With at most 767 cards per deck, agreement on triples determines all longer answers.** At 768 cards it becomes possible to need a fourth.

Where does 768 come from? Arrange eight positions around a circle, one per prime. Start with zero or one copy of each prime. That gives 256 cards. Now let one position hold two copies, provided the preceding position is empty. Each of the other six positions has two choices. This adds 8 × 64 cards, for a total of 768.

Number the positions from 0 to 7 and wrap around to 0. Put a 2 at position i and a 1 one and three places ahead to make Tᵢ. Leave the other positions empty.

```text
Test v (Four T₀ T₂ T₄ T₆) (Four T₁ T₃ T₅ T₇)
```

In the first deck, two copies at any position balance one copy on each of two cards on the opposite side. The other allowed numbering also preserves this equation. In the second deck each position uses separate primes for 1 and 2, and the equation fails.

Why can’t a shorter question expose the difference? At each position count the 2s on the left and subtract the count on the right. The first deck’s two numberings force these differences to alternate in sign with the same magnitude. Any discrepancy therefore requires extra 2s at four positions on the left. Each card can supply only one. The general proof shows why any construction needing four cards per side must contain at least eight such directions.

[The sharp bound](../../research/step_threshold.md) · [Program and SK checks](../../research/step_threshold.py)

<a id="divisor-degrees"></a>
## One divisor is missing. Can we recover the exponents?

```text
First   := [duv] d
Hit     := [xy] Equal (Euclid x y First First) 1
Bump    := [xyc] Hit x y (N c) c
Degree  := [xl] Fold (Bump x) 0 l

Factor  := [wp] B (A w (P w)) p
Total   := Fold Factor 1
Sum     := Fold A 0
Missing := [wl] Div (N (Sum l) P (Total w)) 2 K
```

Write the six divisors of 12 on cards. Take away 3. That leaves 1, 2, 4, 6 and 12. Two cards are **coprime** if their only common divisor is 1. `First` takes the greatest common divisor from the answer returned by Euclid. `Hit` tests whether it equals 1. If it does, `Bump` uses N to count one more partner. `Degree` starts at zero and does this for each other card.

```text
Degree 2 [1,4,6,12]       ⇒ 1
Degree 1 [2,4,6,12]       ⇒ 4
Missing [2,3] [4,1,1,1,1] ⇒ 3
Missing [6]   [4,1,1,1,1] ⇒ 1
```

Only 1 is a partner of 2. All four even cards are partners of 1. Hide the labels and we see **4, 1, 1, 1, 1**. Now take the divisors of 32 and remove 16. We get the very same counts.

Where do the two lists in the last two lines come from? Write 12 as 2 × 2 × 3. In a divisor, 3 can appear zero or one time. The prime 2 can appear zero, one or two times. That gives `[2,3]` choices. For 32, the only prime is 2, which can appear zero through five times. That gives `[6]`.

Take a prime with w choices. In an ordered pair of coprime cards, at least one card must use it zero times. Putting zero first gives w pairs. Putting zero second gives w pairs. We counted two zeros together twice. `Factor` uses addition A, predecessor P and multiplication B to multiply by `w + (w − 1)`. Multiply these factors with `Total` and subtract the single pair of 1 with itself to get the original sum of all counts.

Each lost partnership costs two counts. `Missing` adds one to the observed sum of 8, applies predecessor that many times to the product and takes the quotient with `Div … 2 K`. For 12 we get `(3 × 5 − 9) ÷ 2 = 3`. The missing 3 had partners 1, 2 and 4. For 32 we get `(11 − 9) ÷ 2 = 1`. The missing 16 had only 1.

**With at least three original cards and exactly one removed, two exponent patterns are possible precisely when the original card count is even and the survivors form a star.** In a star one card meets every other card and no other pair meets. Try taking 2 out of the divisors of 12. The counts become 4, 2, 2, 1, 1. Only one exponent pattern works. Taking 4 instead gives the same counts, so the exact missing label can still be a mystery.

[Remove a card](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-degrees) · [Recovering every possible pattern](../../research/divisor_degrees.md) · [SK checks](../../research/divisor_degrees.py)

<a id="prime-edges"></a>
## How can one more edge save three primes?

```text
I := S K K       B := S (K S) K        N := S B
Race  := [gxylr] x ([au] y ([bt] g g u t l r) r) l
Best  := [xy] Race Race x y x y
Solve := [d] d Cons Best Nil
Count := [d] Fold (K N) 0 (Solve d)
Step  := [vcfw] w ([pt] c v (B p) I (f t)) 0
Label := [dwv] Fold (Step v) (K I) (Solve d) w
```

Put a positive integer at each of five points. Two numbers must share a prime if their points are joined, and must be coprime otherwise. Numbers may repeat. We want the fewest **distinct primes** across the entire picture.

Write one column for each group of points sharing a prime. For example, ABC means that A, B and C all use it. Every pair among those three must be joined. `Best` picks the shorter of two lists of columns by dropping one item from each until a list runs out. `Solve` follows a plan d, adding columns and choosing shorter lists. `Count` counts the surviving columns. `Label` assigns primes in order and computes the number at a point.

Join each of A and B to C, D and E. Draw no other edges. Then add just AB.

| Requirement | A | B | C | D | E | Distinct primes |
|---|---:|---:|---:|---:|---:|---:|
| Original six edges | 30 | 1001 | 14 | 33 | 65 | 6 |
| Add AB | 30 | 30 | 2 | 3 | 5 | 3 |

Look at C in the first row. Its number 14 = 2 × 7 uses 2 to meet A and 7 to meet B. The two primes must be different because A and B are coprime. D and E can share no prime with C or with each other. That takes two different primes per outer point, six in all.

After adding AB, C can use 2 alone to meet both A and B. D uses 3 and E uses 5. The three outer points are still pairwise coprime, so three is the minimum.

```text
w := [2,3,5,7,11,13]
Solve d →* [ABC, ABD, ABE]
Count d f x →* f (f (f x))
Label d w A f x →* B 2 (B 3 (B 5 I)) f x →* f³⁰ x
Label d w C f x →* B 2 (I (I I)) f x     →* f (f x)
```

The point names stand for selectors. A column c applied to a point v picks `B p` to multiply by prime p if v belongs to it. Otherwise it picks `I` to keep the number unchanged. Both consume one position in the list so all points see the same prime in the same column.

Only the requirement between A and B changed. Why must C, D and E all change their numbers? Each used two distinct primes and now can have only one. A and B were coprime but now both need all three primes. At most one of the five numbers can stay as it was.

[Toggle the edges and watch the labels](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-edges) · [General proof and SK definitions of plans](../../research/prime_edges.md)

<a id="prime-families"></a>
## Is there just one cheapest representation?

```text
I := S K K        T := K        F := K I
Inside  := [v a b] v ([x] a x (b x) T)
Minimal := [v e a] Fold ([b r] Inside v b a (Inside v a b r F) r) T e
Final   := [v t a] Fold ([b r] Inside v b a F r) T t
Walk    := [g v e h z l] l
           ([a t] Final v t a (Minimal v e a (h a) I) I (g g v e h z t))
           z
Recover := [v e h z] Walk Walk v e h z e
```

We want to find which points carry each prime. Write ABH for “2 occurs at A, B and H.” The prime can be renamed, but the point names stay fixed. For now we care only about presence, regardless of how many times a prime occurs.

A row is also an action. Applying ABH to A gives T. Applying it to C gives F. The operator `v` checks all points. `Inside v a b` asks whether every point in a belongs to b. `Minimal` keeps a row only if the table e contains no strictly smaller row inside it. `Final` skips repeated copies that will appear again later. `Recover` walks through the table using `Walk` and hands the surviving rows to h.

### Seven cheapest representations of a square

Place four points around a square. Join the center H to all four corners. Leave opposite corners unjoined. As before, joined points must share a prime and unjoined points must be coprime.

| Point | A | B | C | D |
|---|---:|---:|---:|---:|
| Number | 6 | 10 | 35 | 21 |
| Factors | 2 × 3 | 2 × 5 | 5 × 7 | 7 × 3 |

The sides need four different primes. Sharing one across two sides would join opposite corners. Give AB, BC, CD and DA the primes 2, 5, 7 and 3 in order. The center H needs to take enough of those primes to reach all four corners.

- Take all four to get 210.
- Leave one out to get 30, 42, 70 or 105.
- Take two opposite sides to get 14 or 15.

That gives seven choices. One side misses two corners. Two neighboring sides still miss one.

### Where do 14 and 15 differ?

14 = 2 × 7 and 15 = 3 × 5. Each shares exactly one prime with every corner. If we examine only two points at a time, even counting the divisors of every powered product cannot tell these arrangements apart.

Now look at A, B and H together. Use our earlier `Triple`. The two counting operations `D₁₄` and `D₁₅` answer divisor questions with the two different centers.

```text
Triple D₁₄ f x →* f x       Order 5 60 f x →* f x
Triple D₁₅ f x →* x         Order 5 48 f x →* x
```

The prime 2 shared by 6 and 10 also divides 14. It does not divide 15. The number 6 × 10 × 14² has 60 divisors. We can divide that count by 5 once. Using 15² instead gives 48 divisors, and 5 does not divide 48.

### Write a row for every edge

Start with the endpoints of each edge. Add a third point when **all three share the same prime**. With 14 in the center, take the edges in order AB, BC, CD, DA, AH, BH, CH, DH.

```text
e := [ABH, BC, CDH, AD, ABH, ABH, CDH, CDH]
Recover v e Show End →* [BC, AD, ABH, CDH]
```

`v` checks every point. `Show` prints the membership tests for one row and `End` ends the list. The letters abbreviate the points present in each row. The order of the list does not affect the groups. Why check containment as well? Try H = 210. The row for AH is ABDH. A and H share 2 and 3, so B joins via 2 and D joins via 3. **No single prime appears at all four points.** The rows for AB and AD are ABH and ADH respectively. Both fit strictly inside ABDH, so discard ABDH.

We need one guarantee. Every prime must be indispensable, meaning that removing it everywhere breaks at least one edge. Its endpoints share only this prime. Their row lists exactly the points carrying it. Other rows may combine several groups. Remove rows containing a strictly smaller row, then remove duplicates. Every cheapest representation satisfies this guarantee.

### Add another center

The two centers must also meet each other. There are 49 ordered pairs of choices, but (14,15) and (15,14) have no shared prime. That leaves 47.

```text
B := S (K S) K       N := S B
Tick   := [a c h x y] h (Add (B a x) (B c y)) (B (N a) y)
Square := [r] r (Tick 5 2) K I I
Square 1 f x →* f⁷ x
Square 2 f x →* f⁴⁷ x
Square 3 f x →* f³⁰⁷ x
```

`Tick` keeps two counts, x for unrestricted choices and y when one of 14 and 15 is already forbidden. Adding a center gives five choices without a new restriction and two that rule out the opposite choice. Thus x becomes 5x + 2y. With one already forbidden, we have six choices and y becomes 6y. Start both counts at 1 and use K to read out x at the end.

### Must we ask about each center?

Suppose we know how many primes each center shares with each corner. If a corner says “two”, both incident sides are selected. Walk around the square. At each new corner we know one side and the sum of the two sides, so we can infer the other side.

Only four answers of “one” leave a choice between 14 and 15. All centers with that choice must agree because 14 and 15 are coprime. **Test any one of those centers together with A and B to settle every center at once.** On a pentagon, alternation cannot close up, so even that last question disappears.

### The same phenomenon on nine points

Put a different prime in each cell of a three-by-three grid. Make three row cards, three column cards and three hub cards. Each row or column card takes all the primes in that row or column. Two hubs take only the main diagonal. The last hub may take either of the following patterns. A filled dot means the prime is included.

```text
     1 2 3          1 2 3
1    ● ● ·     1    ● · ●
2    · ● ●     2    ● ● ·
3    ● · ●     3    · ● ●
```

Both choices take two primes in every row and column and share three with each of the other hubs. Every pair gives the same answers. Now pick the first row, second column and last hub. On the left they share the prime in row 1, column 2. On the right they have no common prime.

### Which cells can we skip?

Keep just one hub card. This time it picks exactly one cell in every row and column. The hub, a row and a column share a prime exactly when their crossing is picked. Suppose the chosen columns are 3, 1 and 2 in that order. Watch `Match` recover them.

```text
1    Ask 1 → No    Ask 2 → No    Pick 3
2    Ask 1 → Yes                 Pick 1
3                                Pick 2
```

Two misses in the first row force column 3. Once the second row takes column 1, only column 2 remains for the last row. Three questions settle nine cells. The last row needs no question at all. [The SK term and its worst-case cost](../../research/prime_recovery.md#one-hub-as-a-hidden-permutation)

[Switch between seven centers](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-families) · [Counting formula](../../research/prime_families.md) · [Uniqueness criterion](../../research/prime_uniqueness.md) · [Recovery and the information bound](../../research/prime_recovery.md)

## Can we add two unnamed primes?

First give “known” and “still unknown” their own terms. `Some u` hands u to the first action. `None` returns the fallback. `Lift` applies an operation only when a value is available.

```text
I       := S K K
B       := S (K S) K
N       := S B
Plus    := B S (B B)
None    := K I
Some    := [uyz] y u
Lift    := [gv] v (B Some g) None

Some 5 y z →* y 5
None   y z →* z
```

### Two possible assignments, one sum

In the last lesson we erased the names and kept only divisibility. Now put identical dots on some numbers. All we know is that every marked number is a **factorial**. For example, `7!` means the product from 1 through 7.

```text
7! = 1 × 2 × 3 × 4 × 5 × 6 × 7
   = 2 × 2 × 2 × 2 × 3 × 3 × 5 × 7

A    B    C    D
1    4    1    2
```

The expansion is for the reader. The program gets just the table. A, B, C and D are distinct primes. The 4 says that four points along the chain of B divide the marked number. In other words, this prime occurs four times. Every prime that occurs is included.

Count from 1 to any stopping point. There are at least as many multiples of 2 as of 3, and at least as many multiples of 4 as of 9. Multiples of 2 supply one copy of 2, multiples of 4 supply another, multiples of 8 yet another. We can count any prime this way. So **a smaller prime occurs at least as often as a larger one in every factorial**.

B must be the first prime, 2. D must be the second, 3. A and C occupy ranks three and four. Either one could be 5 and the other 7, but their sum is already fixed at 12.

### Turning the argument into a program

Reuse [three-way choice C](#a-comparison-can-choose-a-computation), [the divisibility test Test](#does-it-divide-evenly) and `Nil`, `Cons` and `Fold`. The letter C labels a point in the table and denotes a comparison in the formulas. `[4,2]` abbreviates `Cons 4 (Cons 2 Nil)`. The arrow ↝ shows the result read by our usual tests.

Gather the counts of one prime across the marks into a row h. `Total` adds the entries. To find the rank, set aside the chosen total e and put the remaining rows in t. Start at rank one. Move back one place for each larger total. A tie leaves the name unknown. A zero total also leaves it unknown because infinitely many primes are absent.

```text
Total  := Fold Plus 0
Count  := [ehr] C (Total h) e r None (Lift N r)
Rank   := [et] e (K (Fold (Count e) (Some 1) t)) None
Locate := [ht] Rank (Total h) t

Locate [4] [[1],[1],[2]] ↝ Some 1
Locate [2] [[1],[4],[1]] ↝ Some 2
Locate [1] [[4],[1],[2]] ↝ None
```

Now turn a rank into a prime. `Prime n` tries divisors from 2 onward. A proper divisor returns `None` and reaching n itself returns `K`. We only call it for n at least 2. `Advance` moves to the next prime. `AtPrime` starts at 1 and uses the rank to decide how often to advance.

```text
Trial   := [ngd] C d n (Test n d None (g (N d))) K K
Prime   := [n] n (Trial n) (K K) 2
Scan    := [ghn] Prime n (h n) (g g h (N n))
Advance := [hu] Scan Scan h (N u)
AtPrime := [i] i Advance I 1
Name    := [ht] Lift AtPrime (Locate h t)

AtPrime 3 ↝ 5
AtPrime 4 ↝ 7
```

### Changing the order of calculation

`Apart` first names each prime and then adds. `Joint` takes two **distinct points** and the other rows t. For different totals it uses the separate reading. For equal totals, set both points aside and look for anyone else tied with them.

```text
Both    := [gabyz] a ([u] b ([v] y (g u v)) z) z
Add     := Both Plus
Value   := Fold (Both B) (Some 1)
NextTwo := [i] Plus (AtPrime i) (AtPrime (N i))
Apart   := [abt] Add (Name a (Cons b t)) (Name b (Cons a t))
Tied    := [at] Lift NextTwo (Rank (Total a) t)
Joint   := [abt] C (Total a) (Total b) None K None
                 (Tied a t) (Apart a b t)
```

A and C occur once each. Setting them aside leaves B with four copies and D with two. Both rank ahead of our pair, so the two open places begin at rank three.

```text
Apart [1] [1] [[4],[2]] ↝ None
Rank 1 [[4],[2]]         ↝ Some 3
NextTwo 3                ↝ 5 + 7 = 12
Joint [1] [1] [[4],[2]] ↝ Some 12

Value [Some 2, Some 2, Some 3] ↝ Some 12
```

We can even point to 12 in the diagram. It is B times B times D. Finding a value and pointing to it can also come apart. B plus D is 5, yet we still cannot tell whether to point to A or C.

### One more dot

Add the counts from `5!`. That mark alone leaves A and D tied. The mark at `7!` leaves A and C tied. Adding the counts gives four different totals.

```text
        A    B    C    D
5!      1    3    0    1
7!      1    4    1    2
        ────────────────
        2    7    1    3

Name [1,1] [[3,4],[0,1],[1,2]] ↝ Some 5
Name [0,1] [[1,1],[3,4],[1,2]] ↝ Some 7
```

Why can we add the counts? A smaller prime never falls behind at any mark. A lead at even one mark survives in the total. Conversely a tie in the total means a tie at every mark. The program never needs the factorial indices.

[Choose the visible marks](https://tertiozhang.github.io/algebra-in-sk/#numbers/factorial-marks) · [Why any infinite selection suffices](../../research/factorial_marks.md) · [Replay](../../research/factorial_marks.py)

## What should we save besides the sum and product?

Two slips of paper each hide a natural number. Their sum is 5 and their product is 6. Someone cubes each number and adds the cubes. Can you give the answer before opening the slips?

### Give SK the information we have

Recall the predecessor P from the start of this lesson. It takes one step back and stops at zero. The brackets from Lesson 5 let us eliminate each letter until only S, K and application remain. Read `B m n` as multiplication and `Plus m n` as addition.

```text
I := S K K       B := S (K S) K       N := S B
0 := K I         1 := I               2 := N 1
Plus := B S (B B)
Card := [updh] h u p d
Quad := [abceh] h a b c e
Gap  := [up] (B 4 p) P (B u u)
Save := [up] Card u p (Gap u p)
```

`Card` hands three numbers to a reader h. The first two are the sum u and the product p. The third, d, is the square of the difference. We can subtract four copies of the product from the square of the sum because (x+y)² − 4xy = (x−y)². Even equal numbers leave enough to subtract.

```text
Save 5 6
  ↝ Card 5 6 (24 P 25)
  ↝ Card 5 6 1

Card 5 6 1 ([upd] u) ↝ 5
```

The reader on the last line asks for the first field alone. The arrow ↝ means we read the displayed numerical result by its action. To recognize 5, give it a step and a starting point and see the step applied five times.

### Let the exponent run the calculation

`Quad` delivers four numbers together. The first holds the current answer and the third already holds the next one. The other two help build the next row. `Step` reads a row, `Run` gives the step to n to repeat, and `Finish` packs the result into three fields again. Here `n p` means p raised to the power n.

```text
Start  := [u] Quad 2 0 u 1
Step   := [pdt] t ([abce] Quad c e (Plus (B p a) (B d e))
                                   (Plus c (B p b)))
Run    := [nupd] n (Step p d) (Start u)
Finish := [nabce] Card a (n p) (B d (B b b))
Raise  := [nt] t ([upd] Run n u p d (Finish n))
```

Try u = 5, p = 6 and d = 1. We start at power zero. Each slip contributes 1, so the first field starts at 2. We count 0 to the power 0 as 1 too.

```text
n    a    b    c    e
0    2    0    5    1
1    5    1   13    5
2   13    5   35   19
3   35   19   97   65
```

The first step moves 5 and 1 to the left. The two new entries are 6×2 + 1×1 = 13 and 5 + 6×0 = 5. Two more steps give **35**. Now open the slips to check.

```text
Raise 3 (Card 5 6 1)
  ↝ Finish 3 35 19 97 65
  ↝ Card 35 216 361

2³ + 3³ = 8 + 27 = 35
8 × 27 = 216
(8 − 27)² = 361
```

### What do the two helpers count?

Call the hidden numbers x and y. In row 2 the first field is x²+y² and the fourth is x²+xy+y². In row 3 the fourth is x³+x²y+xy²+y³. Each term replaces one more x with y. The second field remembers the previous row’s fourth field.

From row 1 on, the two ends of that sum give the first field. Row 0 has just one 1 in its fourth field. One row later, the new ends are already accounted for by the third field. Every middle term contains xy. Take that out and the second field remains. This explains `c + p×b`. For the other update, multiply x²+xy+y² by x−y. The middle terms cancel, leaving x³−y³. Multiply once more by x−y and add xy(x²+y²) to get x⁴+y⁴. The same cancellation works in every row.

### Use the result again

The three outputs are still a sum, a product and a squared gap. Start with 1 and 2 and square twice to get the fourth powers.

```text
Raise 2 (Card 3 2 1)  ↝ Card 5 4 9
Raise 2 (Card 5 4 9)  ↝ Card 17 16 225
Raise 4 (Card 3 2 1)  ↝ Card 17 16 225
```

Why save that third number? Compare the pairs (0,4) and (2,2). Both have sum 4. The product rises from 0 to 4 but the sum of squares falls from 16 to 8. An expression using only addition, multiplication and natural constants cannot decrease when no input decreases. `Save` performs one subtraction so all subsequent updates can use addition and multiplication alone.

Suppose the one extra number must be a polynomial with integer coefficients, unchanged by swapping the inputs and nonnegative for every natural pair. **Only the squared gap works for all power sums.** Another choice still works for squares and cubes. The fourth power tells them apart. Allow arbitrary functions and the absolute gap works too. Multiply it by itself to recover the squared gap.

[Change the exponent](https://tertiozhang.github.io/algebra-in-sk/#numbers/symmetric-card) · [Why degree four decides it](../../research/symmetric_card.md) · [Replay](../../research/symmetric_card.py)

## How many pairs can hide behind one sum and product?

Put 21 beans into bags of 18. Three beans remain. Start with only three beans and you also have three left. When we keep just the remainder, we forget how many bags were filled. This is what “modulo 18” means here. Each of two slips holds a number from 0 through 17. Repeats are allowed and swapping the slips gives the same pair.

Recall the SK definitions in this lesson. `Rem` returns a remainder, `Plus` adds and `B` multiplies two numerals. Combine them to make two readings.

```text
Sum m x y := Rem (Plus x y) m
Mul m x y := Rem (B x y) m

Sum 18 6 15 ↝ Rem 21 18 ↝ 3
Mul 18 6 15 ↝ Rem 90 18 ↝ 0
```

Suppose the readings are 3 and 0. What could the slips say? All three rows work.

```text
(x,y)       x+y      x×y      Sum 18 x y      Mul 18 x y
(0,3)         3        0           3               0
(6,15)       21       90           3               0
(9,12)       21      108           3               0
```

Would adding the two squares help? From the previous section the sum of squares is the square of the sum minus two copies of the product. Every row gives 9. Even trying every expression made from integer constants, addition, subtraction and multiplication whose reading stays the same when the slips are exchanged leaves all three rows tied. The [full proof](../../research/residue_pairs.md) shows why.

### Let one comparison choose the next comparison

We still have the slips, so we can try another reading. `DivMod a p` passes the quotient and remainder to the next action. `C` compares two numbers and chooses one of three answers for less, equal or greater. `Left` takes the first argument and `Right` takes the second. Eliminating the bracketed variables leaves only S, K and application.

```text
Left  := K
Right := K I
Tie   := [ab] Left
Look  := [pgab] DivMod a p ([qr] DivMod b p ([tv]
                 C r v Left (g q t) Right))
Pick  := [pexy] e (Look p) Tie x y x y
```

`Look` first compares the remainders r and v. If they tie, it gives the quotients q and t to the next comparison g. In `Pick`, e sets the number of rounds available. We supply x and y twice. One copy goes through division while the other waits intact to be chosen. `Tie` takes the left if every round ties. The inputs here are below p to the power e, so a final tie means they are equal.

Try 2 and 4. Dividing by 2 gives remainder 0 on both sides. Now compare the quotients 1 and 2. Their remainders are 1 and 0, so the right side wins. Divide by 8 instead and the left side wins in one round.

```text
Pick 2 3 2 4
  ↝ Look 2 (Look 2 (Look 2 Tie)) 2 4 2 4
  ↝ Look 2 (Look 2 Tie) 1 2 2 4
  ↝ Right 2 4 ↝ 4

Pick 8 1 2 4
  ↝ Look 8 Tie 2 4 2 4
  ↝ Left 2 4 ↝ 2
```

Both rules take the first number in an order. The first order keeps the four even numbers 0, 2, 4 and 6 together. The second interleaves even and odd numbers. Why does that matter? Suppose you know only that one slip is even and the other odd. The first rule always picks the even number. The second picks 0 from 0 and 1, but picks 1 from 2 and 1. Knowing just the parity no longer suffices.

### Back to the three pairs

We can split 18 into 2 and 9, which have no common factor greater than 1. Take remainders separately, then apply `Pick` to each resulting pair. For the column modulo 9 compare remainders modulo 3 first, going further only on a tie. The last column uses the original slips.

```text
(x,y)     mod 2   mod 9   Pick 2 1   Pick 3 2   Pick 18 1
(0,3)     (0,1)   (0,3)       0          0           0
(6,15)    (0,1)   (6,6)       0          6           6
(9,12)    (1,0)   (0,3)       0          0           9
```

```text
Pick 3 2 0 3 ↝ 0
Pick 3 2 6 6 ↝ 6
Pick 3 2 0 3 ↝ 0

Pick 18 1 0 3  ↝ 0
Pick 18 1 6 15 ↝ 6
Pick 18 1 9 12 ↝ 9
```

The column modulo 9 identifies the middle row. The first and last rows agree modulo 9. Modulo 2 the entries merely exchange places. Suppose the input remainders modulo 2 must determine the output remainder modulo 2, and we require this for every divisor of 18. Then any rule unchanged by swapping the slips must leave those rows tied. Its two outputs differ by a multiple of both 2 and 9, hence by a multiple of 18.

The last column uses the very same SK term with parameters 18 and 1. It gives the ordinary minimum. Together with the sum this recovers the other number. In the last row, 3 is too small to subtract 9, so put back a bag first. We get 18 + 3 − 9 = 12.

If we had discarded the slips and kept only the two original readings, no program could recover which row we had. Each new reading needs the original pair.

[Try another modulus](https://tertiozhang.github.io/algebra-in-sk/#numbers/residue-pairs) · [Which orders preserve remainders?](../../research/residue_pairs.md) · [Replay](../../research/residue_pairs.py)

## Can the longest sum reveal a hidden number?

A box hides a positive integer. You may ask the box to multiply it by any positive integer. It answers just one question. What is the greatest number of consecutive positive integers that add up to the result? A single term counts. For example, 9 can be written as 9, 4 + 5 or 2 + 3 + 4, so the reading is 3.

### From an odd divisor to a whole run

First try the calculation inside the box. Split n objects into an odd number d of equal groups with q objects each and nothing left over. We call d an odd divisor of n. Write `Pair a l` for a run starting at a with l terms. Recall successor N, predecessor P, three-way choice C, multiplication B, addition Plus and the quotient and remainder operation DivMod. The term `u P q` takes u steps back from q. Use Lesson 5 to eliminate the bracketed letters.

```text
Pair := [abh] h a b
Half := [x] DivMod x 2 K
Odd  := [dqu] Pair (u P q) d
Even := [qu] Pair (N (q P u)) (B 2 q)
From := [dq] ([u] C u q (Odd d q u) (Even q u) (Even q u)) (Half d)
At   := [nd] From d (DivMod n d K)
```

`Half d` gives the quotient u on dividing d by 2. Put q in the middle and write u numbers on each side. Two entries equally far from the middle add up to two copies of q. If the left end stays positive, we have d terms. If it reaches zero or below, take 2q terms starting at u−q+1 instead. The ends add to 2u+1, which is d, and there are q such pairs.

```text
At 15 1  ↝ From 1 15 ↝ Pair 15 1     15
At 15 3  ↝ From 3 5  ↝ Pair 4 3      4 + 5 + 6
At 15 5  ↝ From 5 3  ↝ Pair 1 5      1 + 2 + 3 + 4 + 5
At 15 15 ↝ From 15 1 ↝ Pair 7 2      7 + 8
```

Look at the last row. Going seven steps left from 1 would include negative numbers and zero. Cancel opposite numbers in pairs and remove zero. Only 7 and 8 remain. `Even` gives the new start and length directly.

### Can we go back?

`Back` first divides the length by 2, obtaining quotient v and remainder r. For an odd length, the divisor is the length and the group size is the middle number. For an even length, the divisor is the sum of the ends and the group size is half the length. `Roof` reads the length for each odd divisor and keeps the largest. Brackets with commas denote lists as before. For example, `[1,3]` means `Cons 1 (Cons 3 Nil)`.

```text
Back := [al] DivMod l 2 ([vr]
          r (K (Pair l (Plus a v))) (Pair (Plus l (P (B 2 a))) v))
Max  := [lv] C l v v l l
Roof := [nt] Fold ([dv] Max (At n d (K I)) v) 0 t

Back 7 2 ↝ Pair 15 1
Back 4 3 ↝ Pair 3 5
Roof 15 [1,3,5,15] ↝ 5
```

A run recovers the grouping, and the grouping recovers the original run. So there is one way to write the total for each odd divisor. Starting at 1 and doubling gives 1, 2, 4, 8, 16 and so on. Each has just one odd divisor, 1, and only the one-term sum.

### Hide the total

Ask about the original number, twice that number, four times that number, then eight times. The first column below gives away the answers for checking. The decoder receives only the readings in one row.

```text
               n    2n    4n    8n
15             5     5     8    15
20             5     5     5     5
30             5     8    15    15
40             5     5     5     5
80             5     5     5     5
threshold      2     4     8    16
```

For 15 we read 5 twice, yet the next reading is 8. Stopping on a repeat can give a wrong answer. Stop **the first time the reading is smaller than the bottom entry** in its column. That reading is the largest odd divisor of the original number. Doubling never changes the odd divisors. As long as the largest one is still hidden, its run is at least as long as the bottom entry.

Count how many times the final reading repeats after it first appears. If the row ever changed, double the final reading once per repeat. The row for 30 ends with 15, 15, giving 15 × 2. If the entire row stayed constant, a whole family remains. `Tail 20` means 20, 40, 80, 160 and so on by doubling. `Unknown` means we still need another reading.

```text
Decode [5,5]       ↝ Unknown
Decode [5,5,8,15]  ↝ Exact 15
Decode [5,8,15,15] ↝ Exact 30
Decode [5,5,5]     ↝ Tail 20
```

### Change the question

Restart from the original number. Ask about three times that number, then nine times, then twenty-seven times. Keep going as long as the reading triples. The first time it falls short, halve the new reading and multiply by the original constant reading. For 40 the readings go from 5 to 15, then reach only 16 instead of 45. We get 5 × 8 = 40.

```text
Solve [5,5,5] [8]      ↝ Exact 20
Solve [5,5,5] [15]     ↝ Unknown
Solve [5,5,5] [15,16]  ↝ Exact 40
Solve [5,5,5] [15,32]  ↝ Exact 80
```

Why 3? Write the original number as an odd part m times a factor obtained by doubling 1 repeatedly. Double that factor once more and call it b. A constant row means m is smaller than b. Tripling the number triples its odd part while b stays fixed. When the odd part first passes b it is still below 3b. Every smaller divisor of that odd part is at most a third of it, hence below b. Only the odd part itself can give the longest run. Its length is exactly b.

### Expand the two list readers

Save these definitions for when you want to replay the calculation. `Walk` keeps the bottom entry b, the latest reading z, a candidate w and a result tag h. Here b is just the stopping threshold from the table. `Fresh` starts a new candidate on a change. `Repeat` doubles the candidate on a repeat.

```text
Exact   := [wabc] a w
Tail    := [wabc] b w
Unknown := [abc] c
Twice   := B 2
Fresh   := [gbxt] g g (Twice b) x x Exact t
Repeat  := [gbwhxt] g g (Twice b) x (Twice w) h t
Follow  := [gbzwhxt] C x z (Fresh g b x t)
                    (Repeat g b w h x t) (Fresh g b x t)
Again   := [gbzwht] t (Follow g b z w h) Unknown
Walk    := [gbzwht] C z b (h w) (Again g b z w h t) (Again g b z w h t)
Start   := [zt] Walk Walk 2 z z Tail t
Decode  := [t] t Start Unknown
```

`Solve` first reads the doubling record x. Only a `Tail` result sends `Triple` to the second list y. The lists contain lengths alone.

```text
Triple := [gmzt] t ([yr] C y (B 3 z)
                 (Exact (B m (Half y))) (g g m y r) Unknown) Unknown
Solve  := [xy] Decode x Exact ([w] x ([mu] Triple Triple m m y) Unknown) Unknown
```

[Guess the hidden number](https://tertiozhang.github.io/algebra-in-sk/#numbers/consecutive-runs) · [Why we can stop and why there is no fixed budget](../../research/consecutive_runs.md) · [Replay](../../research/consecutive_runs.py)

## How can one table solve two addition puzzles?

You have plenty of blocks of sizes 3, 8 and 10. Each slot holds one block or stays empty. Can you make 12 with at most two slots?

### Record two numbers for each slot

Each slot has room for 10. Give `Pair` both the amount used and the space left over. `Left` takes the first number and `Right` the second. `Some` carries an answer and `None` means the total cannot be made. The bracketed variables can be eliminated as in Lesson 5.

```text
Left  := K
Right := K I
Pair  := [xyh] h x y
None  := K I
Some  := [uyz] y u

Pair 3 7 Left  ↝ 3
Pair 3 7 Right ↝ 7
```

A block of size 3 leaves 7, a block of size 8 leaves 2, and a block of size 10 leaves 0. An empty slot leaves 10. Looking from the other side gives sizes 2, 7 and 10 with the option of an empty slot again. The first line below lists the four possible pairs. Each following line uses four slots.

```text
0    10        3     7        8     2       10     0
3 + 3 + 3 + 3 = 12          7 + 7 + 7 + 7 = 28
3 + 3 + 8 + 8 = 22          7 + 7 + 2 + 2 = 18
8 + 8 + 8 + 8 = 32          2 + 2 + 2 + 2 =  8
```

Back to the two slots. Their capacity is 20, so using 12 must leave 8. Four threes give 12 and four twos give 8. Both of those arrangements would take four slots.

### Keep only the records we need

Starting with (12,28), a full block gives (22,28) and an empty slot gives (12,38). Either can be reconstructed whenever needed. By contrast (22,18) uses more but leaves less. We cannot obtain it from (12,28) by adding whole slots.

Divide the used amount by 10 and take just the row with remainder 2. It needs the following three pairs. Brackets with commas denote a list made with `Cons` and `Nil`. The inputs to `Ask` are the direction, slot capacity, target and table. The demo passes the whole table. Here we keep just the row needed for the examples. When we swap directions this row serves remainder 8.

```text
Row := [Pair 12 28, Pair 22 18, Pair 32 8]

Ask Left  10 12 Row ↝ Some 4
Ask Right 10  8 Row ↝ Some 4
Ask Left  10  2 Row ↝ None
```

Why can’t we simply put 12 and 8 together? They came from different records. To fit two slots we need **one record** whose left entry is at most 12 and whose right entry is at most 8. None qualifies. With four slots the unused space becomes 28 and the first record works.

### Find the fewest slots

Try making 22. We can add a full block to the first record, leaving 28 unused. The amount used plus the space left over gives the total capacity, so that takes five slots. The second record takes just four. The third already uses too much.

```text
(12,28)     (22 + 28) ÷ 10 = 5
(22,18)     (22 + 18) ÷ 10 = 4
(32, 8)      32 > 22

Ask Left  10 22 Row ↝ Some 4
Ask Right 10 18 Row ↝ Some 4
```

Saving only the first reachable amount, 12, would make us think 22 needs five slots. Even keeping both ends of the row would miss the shorter solution in the middle.

### Expand Ask

Recall the three-way choice `C`, addition `Plus`, quotient and remainder `DivMod` and the list reader `Fold`. The term `Best` keeps the smaller answer. `Use` skips records that already use too much. `Test` adds the target to the unused amount. If the sum is not divisible by the capacity, it keeps the previous answer t. In `Step` a single selector h chooses the direction.

```text
Best  := [ut] t ([v] Some (C u v u u v)) (Some u)
Test  := [bnyt] DivMod (Plus n y) b ([qr] r (K t) (Best q t))
Use   := [bnxyt] C x n (Test b n y t) (Test b n y t) t
Step  := [hbnpt] p ([xy] h (Use b n x y t) (Use b n y x t))
Ask   := [hbnt] Fold (Step h b n) None t
```

These are the main results read as numbers and lists. `Fold` combines entries starting from the right end.

```text
Ask Left 10 22 Row
  ↝ Use 10 22 12 28 (Use 10 22 22 18 (Use 10 22 32 8 None))
  ↝ Best 5 (Best 4 None)
  ↝ Some 4
```

Once we reach the final starting point 32 in this row, adding 10 costs exactly one more slot. No new record with less unused space can appear.

```text
Ask Left 10 32 Row ↝ Some 4
Ask Left 10 42 Row ↝ Some 5
Ask Left 10 52 Row ↝ Some 6
```

There is also a difference between `None` and `Some 0`. For a target of 0, use no pieces. For a target of 2, no number of slots will help.

[Swap used and unused space](https://tertiozhang.github.io/algebra-in-sk/#numbers/coin-frontier) · [Why the table is finite](../../research/coin_frontier.md) · [Replay](../../research/coin_frontier.py)

## How many shortest sums are there?

Write down 1 and 2. Add the last two numbers to get the next one. This gives 3, 5, 8, 13, … . This is the **Fibonacci sequence**. Here we start with just one copy of 1.

### A number as a list of places

Number the places starting at zero. The first row gives the place and the second gives its value. `Nil` is an empty list. `Cons` puts a place at the front. We write `[0,3]` for `Cons 0 (Cons 3 Nil)`.

```text
i       0   1   2   3   4   5   6   7   8   9
w       1   2   3   5   8  13  21  34  55  89

Nil   := [ch] h
Cons  := [xtch] c x t
Six   := Cons 0 (Cons 3 Nil)
Eight := Cons 4 Nil

[0,3]    1 + 5 = 6
[4]      8
[0,3,4]  1 + 5 + 8 = 14
```

In a standard sum, list the places in increasing order. Use each at most once and never choose two consecutive places. In `[0,3,4]` the places 3 and 4 are neighbors. Their values 5 and 8 add up to 13, the very next value. So 14 becomes `[0,5]`.

### Add before finding the total

`Put` inserts a place into a standard list. `AddFib` takes places from the right end of the first list and puts them into the second. Each `↝` shows a result read from an SK calculation. The definitions appear at the end of this section.

```text
AddFib Six Eight
  ↝ Put 0 (Put 3 [4])
  ↝ Put 0 [5]
  ↝ [0,5]                  1 + 13 = 14

AddFib [1] [1]     ↝ [0,2]       2 + 2 = 1 + 3
AddFib [0] [0]     ↝ [1]         1 + 1 = 2
AddFib [2] [2]     ↝ [0,3]       3 + 3 = 1 + 5
```

What if a place appears twice? Move one copy one step to the right. How much is missing now? In 3 + 3, moving one 3 to 5 leaves 1 to make up. That 1 sits two places to the left of the original 3. This works from place 2 onward. Places 1 and 0 have no such place on the left. The examples 2 + 2 and 1 + 1 cover these two cases.

Now add 12 to itself. The list `[0,2,4]` stands for 1 + 3 + 8. One insertion can start a whole chain of changes.

```text
AddFib [0,2,4] [0,2,4]
  ↝ Put 0 (Put 2 (Put 4 [0,2,4]))
  ↝ Put 0 (Put 2 [1,3,5])
  ↝ Put 0 [1,6]
  ↝ [2,6]                       3 + 21 = 24
```

Why must this stop? Multiply each summand by itself and add the results. Changing 3 + 3 to 1 + 5 raises this score from 18 to 26. Merging two terms or spreading two equal terms apart always increases the score. It cannot exceed the total multiplied by itself.

Why is there just one standard answer? Try 1, 2, 3, 5. Without 5 the allowed choices make 0 through 4 exactly once each. With 5 we must skip 3. We can choose 1, 2 or neither, making 5 through 7. The intervals meet without overlap. Each new place gives another split of this kind.

### Is the standard sum the only shortest one?

No change ever adds terms. Every sum ends in the same standard form, so that form is shortest. Allowing repeats can give several equally short answers.

```text
19 = 1 + 5 + 13     [0,3,5]
   = 3 + 3 + 13     [2,2,5]
   = 3 + 8 + 8      [2,4,4]
```

Read down the three lines. Places 0 and 3 are three steps apart. Replace them by two copies of place 2. Now the second 2 and the 5 are three steps apart, opening another choice. Counting only the opportunities visible in the first line would miss the last sum.

To find every tie, imagine taking any shortest sum back to the standard one. No step can reduce the length. Run these steps backward. The only choices are to replace two places three apart by two equal places or to change the bottom pair 0 and 2 into two copies of 1. Without either opportunity, the shortest sum is unique.

### Two counters remember every choice

Read neighboring entries of the original list from left to right. Keep two counts `(a,b)`. The first counts ways that skipped the previous pair. The second counts ways that changed it. Start at `(1,0)` because there is one way to do nothing.

- Skip this pair. Every path can continue, so the new a is the old a + b.
- To change a pair three places apart or the bottom pair 0 and 2, the previous pair must have been skipped. The new b is the old a.
- For any other gap of two, the previous change is needed to move the left endpoint down one place and open a gap of three. The new b is the old b.
- A gap of four or more leaves no choice to change. The new b is zero.

Compute both new counts from the old ones. Add the final counts.

```text
CountFib [0,3,5]   ↝ 3
(1,0)  →  (1,1)  →  (2,1)      2 + 1 = 3

CountFib [0,3,6,9] ↝ 5
(1,0)  →  (1,1)  →  (2,1)  →  (3,2)      3 + 2 = 5
```

In the second example all four places are spaced three apart. Try to find all five shortest sums.

```text
116 = 1 +  5 + 21 + 89
    = 1 +  5 + 55 + 55
    = 1 + 13 + 13 + 89
    = 3 +  3 + 21 + 89
    = 3 +  3 + 55 + 55
```

The second count never exceeds the first. Each step can reach at most `(a+b,a)`. Gaps of three attain that bound at every step. For shortest lengths 1, 2, 3, 4, 5, … the maximum counts are **1, 2, 3, 5, 8, …** . The sequence we used for the summands has turned up again in the number of ways to choose them.

### Expand both operators

Recall the successor `N`, the predecessor `P` that stops at zero, addition `Plus`, three-way comparison `C` and the right-to-left list reader `Fold`. Brackets around letters such as `[gijt]` remove variables by bracket abstraction. Brackets around numbers such as `[0,3]` denote a list of places.

```text
Front  := [ijt] Cons i (Cons j t)
Before := [gijt] C (N i) j (Front i j t) (g g (N j) t) (Front i j t)
Twin   := [git] i (K (Cons (P (P i)) (g g (N i) t))) (g g (N i) t)
Place  := [gijt] C i j (Before g i j t) (Twin g i t) (g g j (g g i t))
Loop   := [gil] l (Place g i) (Cons i Nil)
Put    := Loop Loop
AddFib := [ab] Fold Put b a
```

`Place` compares the incoming i with the first entry j. When i is smaller, `Before` tests for neighbors. When they agree, `Twin` handles the repeated place. When i is larger, insert it into the tail and then reinsert j because the tail may have changed. Applying `g g` continues the same operation.

```text
Hit      := [ijab] C (N (N (N i))) j 0 a (i (K b) a)
Step     := [giabjt] g g j t (Plus a b) (Hit i j a b)
Walk     := [gitab] t (Step g i a b) (Plus a b)
Begin    := [it] Walk Walk i t 1 0
CountFib := [l] l Begin 1

CountFib (AddFib Six Eight)   ↝ 1
CountFib (AddFib [1] [1])     ↝ 2
CountFib (AddFib [0,3] [5])   ↝ 3
CountFib (AddFib [0,3,6] [9]) ↝ 5
CountFib Nil                  ↝ 1
```

`Hit` compares i + 3 with j to select the new b. `Step` passes both new counts on. The empty list `Nil` represents zero, which has one shortest sum, the empty sum.

[Try a pair of numbers](https://tertiozhang.github.io/algebra-in-sk/#numbers/fibonacci) · [Why a left-to-right pass counts each sum once](../../research/zeckendorf.md) · [Replay](../../research/zeckendorf.py)

## When does a third slot save an addition?

Draw two boxes and put 1 in each. At each step read two numbers, add them, and replace one entry with the result. May we read the same box twice? May we keep every old number on the page? Changing these rules one at a time gives two very different answers.

### Add by composing actions

Let each box hold an action. A 1 means doing f once. A 3 means doing it three times. Do b and then a to add their repetition counts. Remember `B`?

```text
B := S (K S) K
B a b x →* a (b x)

Mix   := [gab] g (B a b) b
Twice := [gab] g (B a a) b
End   := [ab] a
```

`[gab]` removes the three variables by bracket abstraction. Here a and b are the actions in the boxes and g is the rest of the program. `Mix` combines the two entries into the first slot. `Twice` uses the first entry twice. `End` reads the first slot. Combine and then double. The arrows follow the substitutions in the definitions. Other reduction orders can skip some displayed terms.

```text
Mix (Twice End) f f x
  →* Twice End (B f f) f x
  →* End (B (B f f) (B f f)) f x
  →* B (B f f) (B f f) x
  →* f (f (f (f x)))
```

If both slots must be read, the first step leaves 2 and 1. The next sum can only be 3. Reaching 4 takes an extra step.

```text
Mix (Mix (Mix End)) f f x  →*  f (f (f (f x)))

(1,1) → (2,1) → (3,1) → (4,1)
(1,1) → (2,1) → (4,1)
```

Both programs use two slots. Permission to double saved the addition. Now keep doubling available and change only how many values can be kept. Even a lost 1 cannot be written back for free.

### What must we keep after four steps to reach 395?

Starting at 1, record each new sum in order. The first line below is an **addition chain** with 12 entries. The initial 1 is free, so the chain costs 11 additions. The three-slot trace below it starts just after step four.

```text
1, 2, 4, 8, 16, 32, 64, 128, 129, 258, 387, 395

(8,16,1)  →  (8,32,1)  →  (8,64,1)  →  (8,128,1)
           →  (8,129,1) →  (8,129,258)
           →  (8,387,258) → (395,387,258)
```

Each of the three entries still has a job.

| Keep | Next use | Purpose |
|---|---|---|
| 16 | Step 5 | Double it to get 32 |
| 1 | Step 8 | Add one to 128 to make 129 |
| 8 | Step 11 | Add eight to 387 to reach 395 |

Could another route free up a slot? The program found all 20 shortest chains for 395, checked the possible operands of every sum and considered all allowed orders up to the fourth step. **Every schedule needs three distinct values after four additions.** Two slots require at least 12 additions, and 12 suffice. For every target from 1 to 394, two slots match the best length with all old values available. These are finite results obtained by ruling out shorter programs under the rules above.

Suppose a permanent 1 is printed in the margin. Make 2 and 3, keep the 3, and put 6, 12, 24 and 48 successively in the other slot. Use the printed 1 to make 49, double three times to reach 392, then add back the 3. This gives 395 in 11 additions. The extra copy of 1 mattered.

### The complete three-slot program

Call the slots A, B and C. In each three-letter name the first letter is the destination and the other two are the sources. For example `BAA` doubles the first slot into the second. The letter `B` on its own still denotes composition. Name the final four steps `Last`.

```text
AAA := [gabc] g (B a a) b c
BAA := [gabc] g a (B a a) c
BBB := [gabc] g a (B b b) c
BCB := [gabc] g a (B c b) c
CBB := [gabc] g a b (B b b)
BBC := [gabc] g a (B b c) c
AAB := [gabc] g (B a b) b c
Out := [abc] a

Last  := BCB (CBB (BBC (AAB Out)))
Build := AAA (AAA (AAA (BAA (BBB (BBB (BBB Last))))))
Build f f f x →* f³⁹⁵ x
```

`f³⁹⁵ x` means doing f to x a total of 395 times. The 11 counts additions. Once the short names are expanded, S and K perform small individual rewrites. Their step count is a different measurement.

### Two slots in the previous counting problem

Call the previous section's two counts a and b. A gap of three changes them to (a+b,a). An ordinary gap of two gives (a+b,b). Both use the two slots and keep one of the old entries. The special pair 0 and 2 follows the rule for a gap of three.

Suppose we want a positive number with exactly six shortest sums. If all gaps are two or three, the two counts starting at (1,1) must end at 5 and 1 in some order. Their greatest common divisor stays one, ruling out 4 and 2 or 3 and 3. With the final addition this takes five additions and requires six terms. The first two terms get us from (1,0) to (1,1).

A gap of at least four lets the two blocks make their choices independently. Two choices in one block and three in the other give six choices using just five terms.

```text
CountFib [0,3]         ↝ 2
CountFib [7,10,13]     ↝ 3
CountFib [0,3,7,10,13] ↝ 6

794 = 1 + 5 + 34 + 144 + 610
```

Four terms give at most five shortest sums. So five terms really are necessary here.

[Step through the live slots](https://tertiozhang.github.io/algebra-in-sk/#numbers/addition-chains) · [Proof and block formula](../../research/addition_chains.md) · [Search and replay](../../research/addition_chains.py)

<!-- step-intervals-start -->
<a id="step-intervals"></a>
## Can the same 8 take exactly five steps?

We just counted additions. Now count individual uses of the S and K rules. Give 1 a new spelling `L`, and use `D` for doubling. `J(u,v)` is shorthand for joining two trees.

```text
I := S K K                   B := S (K S) K
N := S B                     T := S (K (S I)) K
L := S (K T) N               D := S S K
J(u,v) := S u (K v)

D u → S u (K u) = J(u,u)
```

The last line uses the S rule just once. Look on the right. There are two copies of u. **If u still has work to do, that work has also been copied.**

Write a finished tree as a number and `J` as a plus sign. For instance, `J(1,1)` is already the expanded tree for 2. Displaying it as 2 costs no extra step. Each arrow expands just one D.

```text
D(D(D(1))) → D(D(2)) → D(4) → 8

D(D(D(1))) → D(D(1)) + D(D(1))
            → D(2)    + D(D(1))
            → 4       + D(D(1))
            → 4       + D(2)
            → 8
```

The first route works from the inside and takes three steps. The second makes two copies first, then spends two steps on each, for a total of five. If both copies also duplicate first, it takes seven steps. The final SK trees are identical.

[Try four and six steps](https://tertiozhang.github.io/algebra-in-sk/#numbers/step-intervals). If three and seven steps can both reach normal form, every integer length in between works too. This holds for any finite SK expression. The key is that moving an inner step past an outer one leaves zero, one or two copies of the inner work. Each such exchange changes the length by at most one.

### Why call this tree 8?

`N` adds one. `T` applies its second input to its first. Give a tree a starting value a and an action b to receive the result.

```text
L a b      →* T (N a) b →* b (N a)
J(u,v) a b →* u a v b
J(L,L) a b →* L a L b   →* L (N a) b →* b (N (N a))
```

`L` adds one to the starting value. `J` lets the left tree pass its result to the right tree. Start at our usual zero `K I`, get the answer back with `I`, then supply f and x. We see eight nested applications of f. This is a separate reading. The three to seven steps above only expand the closed tree.

[General proof and program size](../../research/step_intervals.md) · [Replay](../../research/step_intervals.py)
<!-- step-intervals-end -->

## Can one more split give a smaller denominator?

Cut a sheet of paper into 12 equal pieces and take one. Can you cut that piece in two so that each part is itself one of some number of equal pieces of the original sheet? A fraction like `1/12`, with 1 on top, is a **unit fraction**. The two parts may be equal. Swapping them counts as the same split.

### Find the two denominators

Use the brackets from Lesson 5 to remove the letters, leaving only S, K and application. On numbers B multiplies, N adds one and Plus adds two numbers. Give `Side` three inputs. Swap the last two inputs to get the other denominator.

```text
B     := S (K S) K
N     := S B
Plus  := B S (B B)
Side  := [cab] B (B c a) (Plus a b)
```

Try writing 12 as 2 × 2 × 3. The expression `f²⁰(x)` means starting at x and doing f twenty times.

```text
Side 2 2 3 f x  →*  B (B 2 2) (Plus 2 3) f x  →*  f²⁰(x)
Side 2 3 2 f x  →*  B (B 2 3) (Plus 3 2) f x  →*  f³⁰(x)

1/20 + 1/30 = 3/60 + 2/60 = 5/60 = 1/12
```

Where did 20 come from? Multiplying 2 by 2 gives 4. Adding 2 and 3 gives 5. That makes four rounds of five actions. After the swap each round still has five actions, but now there are six rounds.

### Get every split exactly once

Call the inputs c, a and b. In the next display adjacent letters mean ordinary multiplication. The denominators are in the ratio a to b.

```text
n = c a b           x = c a (a+b)           y = c b (a+b)
1/x + 1/y = (b+a) / (c a b (a+b)) = 1/n
```

Keep a ≤ b and reduce the ratio to lowest terms. This means a and b have no common factor greater than 1. For example, 20 to 30 reduces to 2 to 3. With n = 12 that leaves only one choice for c, namely 12 ÷ (2 × 3) = 2. **The numbers c and a can share a factor.** Requiring all three numbers to be pairwise coprime would lose this split.

Conversely, write the denominators of any split as `x = g a` and `y = g b`, where g is their greatest common divisor. Clearing fractions gives `g a b = n(a+b)`. Both a and b are coprime to a+b, so a b divides n. That gives a whole number c and recovers the split.

### Count without listing the splits

There are two copies of 2 and one copy of 3 in 12. Keep track of left and right for now. Leave both copies of 2 in c, give one or both to a, or give one or both to b. Those are five choices. If both a and b received a 2, the ratio would still reduce. The factor 3 gives three choices, making 15 in all. Only a = b = 1 stays put under a swap. The other 14 choices form seven pairs, giving 7 + 1 = 8 splits.

Give the operator just `[2,1]`, the number of copies of each distinct prime. `Fold` reads from the right. Let t count unequal splits. Restoring order and including the equal split gives 2t + 1 choices. A new prime with e copies multiplies that by 2e + 1. Pairing up again gives `t + e(2t + 1)` unequal splits. The final N includes the equal split.

```text
Step  := [et] Plus t (B e (N (Plus t t)))
Count := [l] N (Fold Step 0 l)

Count []    = 1
Count [2,1] = N (Step 2 (Step 1 0))
            = N (Step 2 1) = N (1 + 2 × 3) = 8
```

### Ask the question backwards

What is the least denominator n with exactly h splits? Count the equal split once and restore both orders for the others. The result, 2h − 1, must be a product of factors of the form 2e + 1.

```text
12 = 2² × 3¹         2 × 8 − 1 = (2 × 2 + 1)(2 × 1 + 1) = 15

h = 4       2h − 1 = 7          Count [3]   = 4       n = 2³ = 8
h = 5       2h − 1 = 3 × 3      Count [1,1] = 5       n = 2 × 3 = 6
```

The prime 7 leaves only one choice. We could keep 9 whole, which would require 2⁴ = 16. Splitting 9 into 3 × 3 needs only 6. Asking for one more split has reduced the minimum from 8 to 6.

Should we always split every factor into primes? Try these three inputs to the same `Count`.

```text
h = 121     241                 Count [120]       = 121     n = 2¹²⁰
h = 122     3 × 3 × 3 × 3 × 3   Count [1,1,1,1,1] = 122     n = 2310
h = 122     9 × 3 × 3 × 3       Count [4,1,1,1]   = 122     n = 1680
```

The prime 241 forces all 120 copies onto one prime, so we choose 2. With 243 we have a choice. Combining two threes raises the exponent of 2 from 1 to 4. That costs a factor of 8 and saves a factor of 11. This time it pays to combine. The full proof shows that 1680 is minimal and that 122 is the first pair count where combining beats splitting completely.

The word **exactly** matters. If we wanted **at least** 121 splits, 1680 would already qualify.

[Choose a split](https://tertiozhang.github.io/algebra-in-sk/#numbers/unit-fractions) · [Proof and search bounds](../../research/unit_fractions.md) · [Construction and checks](../../research/unit_fractions.py)

## What two triangles can one route draw?

Write “take the first turn three times” as one SK expression. It can give the number 3 or draw different triangles.

### Let a route run itself

Here I is the numeral 1, B multiplies, N adds one and Plus adds two numbers. Pair holds two numbers until an action h asks for them. Use Lesson 5 to eliminate the letters in brackets.

```text
I     := S K K
B     := S (K S) K
N     := S B
Plus  := B S (B B)
Pair  := [uvh] h u v
Seed  := Pair I I
L     := [p] p ([uv] Pair u (Plus u v))
D     := [p] p ([uv] Pair u (Plus v v))
Route := [ijoz] i (i (i z))
```

Seed holds (1,1). Give Route three actions i, j, o and a starting point z. It uses i three times and ignores the other two actions. Write these choices as `111`. Read each 1 separately as “take the first turn.”

```text
Route L M R Seed  →*  L (L (L Seed))
(1,1) → (1,2) → (1,3) → (1,4)

Route D A Q Seed  →*  D (D (D Seed))
(1,1) → (1,2) → (1,4) → (1,8)

Route N N N 0 f x  →*  f (f (f x))
```

In the first run L keeps the number on the left and adds it to the one on the right. In the second run D doubles the number on the right. In the third, supply the successor in all three positions and start at zero. This reads the length of the route. **The route itself is an SK expression that takes operations as inputs.**

### Draw a triangle from a pair

A right angle looks like the corner of a sheet of paper. The sides that meet there are the legs. The longest side, opposite the right angle, is the hypotenuse. If all three lengths are positive integers, they form a Pythagorean triple. Shape uses the two numbers in a pair to compute three lengths and hands them to h.

```text
Shape := [p] p ([uvh] h
    (B u (Plus u (Plus v v)))
    (B (Plus v v) (Plus u v))
    (Plus (B (Plus u v) (Plus u v)) (B v v)))

a = u(u + 2v)      b = 2v(u + v)      c = (u + v)² + v²
```

In the formulas below Shape, adjacent quantities multiply. Squaring a number means multiplying it by itself. For (1,4) the first leg is 1 × (1 + 8) = 9, the second is 8 × 5 = 40 and the hypotenuse is 5² + 4² = 41. The arrows below show the three numbers we read out.

```text
Shape (Route L M R Seed)   →   (9,40,41)
Shape (Route D A Q Seed)   →   (17,144,145)

 9² +  40² =    81 +  1600 =  1681 =  41²
17² + 144² =   289 + 20736 = 21025 = 145²
```

Imagine drawing a square on each side of a triangle. The areas of the two squares on the legs add up to the area of the square on the hypotenuse. Double every side of the second triangle. The equation still holds, but now all three lengths are divisible by 2. We begin with **primitive triples**, where no integer greater than 1 divides all three lengths. Write the odd leg first.

### Three sets of rules reach every target

Here are the other five moves. Each updates a pair using only addition. Choose L, M, R together, or D, A, Q, or L, T, Q. Always start at Seed.

```text
M := [p] p ([uv] Pair (Plus u (Plus v v)) (Plus u v))
R := [p] p ([uv] Pair (Plus u (Plus v v)) v)
A := [p] p ([uv] Pair u (Plus u (Plus v v)))
Q := [p] p ([uv] Pair (Plus u (Plus v v)) u)
T := [p] p ([uv] Pair (Plus u (Plus v v)) (Plus v v))
```

Each set of rules reaches every primitive triple exactly once. Changing the rules can change the length of a route. Read `31` as the third move followed by the first.

```text
                 (17,144,145)       (21,20,29)
L M R               1111111              2
D A Q               111                 31
L T Q               1111111              2
```

Try running D, A, Q backwards. An even number on the right means the previous move was D. Halve that number. If the right entry is odd, compare the two entries. A larger right entry means A, a larger left one means Q. The smaller number was the first entry and half the difference was the second. Equal entries occur only at the start. From (3,2) go back to (3,1), then to (1,1). Read the moves in forward order to get `31`.

Why do D, A, Q keep routes short? Every move at least doubles the product of the entries. After ten moves the product is at least 1024. This limits how many moves could have led to a given pair. Other rules can still win on individual targets, as the second triangle in the table shows. We count turns here. Each turn can take many SK reductions.

The distinction matters. Reading all three sides of (17,144,145) with this evaluator took 7,387 reductions for seven L moves and 7,697 for three D moves. D uses the same input twice, and the evaluator reduces the two copies separately. A short route alone cannot predict the cost of running it.

[Switch trees](https://tertiozhang.github.io/algebra-in-sk/#numbers/pythagorean) · [How four targets force three trees](../../research/pythagorean.md) · [Search and replay](../../research/pythagorean.py)

## Can a divisor sum recover the number?

A positive integer that divides 12 exactly is a divisor of 12. Add those divisors once each, including 1 and 12 itself. We write the result as σ(12), using the Greek letter sigma. If we keep only that sum, can we recover 12?

### Two ways to read one record

Factor 12 as 2² × 3¹. Card stores the two primes with their exponents and waits for a reader h. Use Lesson 5 to eliminate the letters in brackets. Here I represents 1, B multiplies two numbers and N adds one.

```text
I     := S K K
B     := S (K S) K
N     := S B
Value := [pe] e p
Block := [pe] e ([t] N (B p t)) I
Card  := [h] B (h 2 2) (h 3 1)
```

With Value, `e p` gives p to the power e. With Block, start at 1 and repeat “multiply by p and add one” exactly e times. The notation `f¹²(x)` means doing f twelve times starting at x.

```text
Card Value f x  →*  f¹²(x)
Card Block f x  →*  f²⁸(x)

Block 2 2       1 → 3 → 7
Block 3 1       1 → 4
σ(12) = 7 × 4 = 28 = 1 + 2 + 3 + 4 + 6 + 12
```

Why multiply 7 by 4? Each divisor of 12 comes from choosing one number from 1, 2, 4 and one from 1, 3 and multiplying them. Each occurs exactly once. Expand (1+2+4)(1+3) to see all six.

### A sum can have two originals or none

```text
σ(16) = 1 + 2 + 4 + 8 + 16 = 31
σ(25) = 1 + 5 + 25          = 31

σ(2) × σ(4) = 3 × 7 = 21
σ(2 × 4) = σ(8) = 1 + 2 + 4 + 8 = 15
```

Both 16 and 25 work for 31. For 21 it is tempting to multiply 2 by 4. Both use the prime 2, so the expansion counts 2 twice. Check the divisors 3, 7 and 21 of the target. The only prime powers giving any of these sums are 2 and 4. They cannot be combined, so 21 has no solution.

This suggests how to run the problem backwards. For each divisor d greater than 1 of the target, find the prime powers with divisor sum d. Choose at most one power of each prime and require the chosen sums to multiply to the target. For our opening puzzle the only available sums dividing 28 are 4, 7 and 14, from 3, 4 and 13. No prime power gives 2, so 14 has no partner. Only 4 × 7 works, giving back the number 3 × 4 = 12.

### When can you tell at a glance?

Now restrict the target to **odd numbers** such that subtracting 1 from each prime factor gives a power of two. Such odd primes are called Fermat primes. The first five are 3, 5, 17, 257 and 65537. Let a, b, c, d and e count their occurrences. Let r count all occurrences of any other Fermat primes combined. We need no assumption that another one exists.

In this domain a solution exists exactly when we start at the beginning of the list, take consecutive entries once each and stop. Taking none is allowed. The proof below explains why skipping an entry cannot work. Here is the test as an SK term.

```text
First := [abc] a
Shift := [gabc] g b c c
Case  := [e] e Shift First
None  := [ab] b
Some  := [uab] a u
Empty := Some 0

Step := [et] t ([u] Case e (u (K None) Empty) (Some (N (B 2 u))) None) None
Back := [abcder] Step a (Step b (Step c (Step d (Step e (r (K None) Empty)))))
```

`Case e` picks the first alternative at zero, the second at one and the third at two or more. `Some u` stands for the solution 2ᵘ and `None` means no solution. `Empty` starts with the empty product 1. First reject a nonzero r, then read the five counts from right to left.

- A zero keeps the empty product if we have picked nothing to its right. Otherwise it leaves a gap.
- A one changes the exponent u to 2u+1.
- Two or more copies mean a repeat. Both a gap and a repeat give None, which persists through the remaining steps.

The equal signs below compare the results we read out.

```text
Back 1 1 1 0 0 0
   = Step 1 (Step 1 (Step 1 Empty))
   = Step 1 (Step 1 (Some 1))
   = Step 1 (Some 3)
   = Some 7

3 × 5 × 17 = 255
2⁷ = 128          σ(128) = 1 + 2 + 4 + ⋯ + 128 = 255
```

Each new entry takes the exponent one step along 0, 1, 3, 7, 15, 31. After k entries it is 2ᵏ−1.

```text
Back 0 0 0 0 0 0  = Some 0       n = 2⁰ = 1
Back 1 0 1 0 0 0  = None
Back 2 0 0 0 0 0  = None
Back 1 1 1 1 1 0  = Some 31      n = 2³¹ = 2147483648
```

In the last example, reading just the exponent 31 lets us write down a number above two billion. The counts matter. The targets 3 and 9 have the same prime factor, but only 3 has a solution.

### A link to drawing polygons

A regular polygon has equal sides and equal angles. Which odd side counts can we draw using only an unmarked straightedge and a compass? By the [Gauss–Wantzel theorem](https://www.math.stonybrook.edu/`aknapp/books/basic-alg/b-alg-Ch9-sample.pdf#page=24), an odd number of at least 3 works exactly when it is a product of distinct Fermat primes. Gaps are allowed.

The two questions differ by a single rule. We can construct a regular 17-gon, yet no divisor sum is 17. Supply the missing factors 3 and 5 to get 255. Now we can construct the polygon and 128 has that divisor sum. Exactly five odd numbers pass both tests, namely 3, 15, 255, 65535 and 4294967295. One side cannot enclose a polygon.

[Try a missing or repeated prime](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-sums) · [Why only six sums work](../../research/inverse_sigma.md) · [Search and SK calculations](../../research/inverse_sigma.py)

## Can the same total hide a gap?

Write each positive divisor of a number on a separate card. Pick any cards you like, using each at most once. Taking no cards gives zero. Starting at zero, how far can you go without missing a sum?

Use the prime record from the previous section. This `Card` describes 70, or 2 × 5 × 7. `Limit` tells us where the unbroken run ends. `Pick` tries to hand us a stack of cards. We will open `Run` and `Take` below.

```text
I     := S K K
B     := S (K S) K
N     := S B
Block := [pe] e ([t] N (B p t)) I
Card  := [h] B (h 2 1) (B (h 5 1) (h 7 1))
Limit := [cr] Run c r I K
Pick  := [crx] Run c r Take ([uwab] C x u I I (K b) (a (w (K Nil) (x Tick Nil))))
```

Lay out two decks. The number on the far right is the total for that deck.

```text
66     1  2  3  6  11  22  33  66     144
70     1  2  5  7  10  14  35  70     144
```

Try making 4. The first deck has 3 and 1. In the second deck, taking both 1 and 2 gives just 3, and the next card is already 5. **Four falls in the gap.**

```text
Limit Card 1 f x    →* f (f (f x))
Pick Card 1 3 a b   ↝  a [2, 1]
Pick Card 1 4 a b   →* b
Pick Card 1 5 a b   →* b
```

The 1 after `Card` means one copy of each card. The letter `a` receives the chosen cards, and `↝` shows the list after we read it out. The answer `b` means the request lies outside the guaranteed range. Both 4 and 5 give `b`, yet 5 is right there on the table! Of those two requests we have ruled out only 4.

### Skip the list of all possible choices

Start with the single card 1. Suppose a deck can make every sum from 0 to `u`. Make a second deck by multiplying each card by `p`. The new deck can give us 0, `p`, `2p` and so on. At each of these starting points the old deck lets us move up to `u` more places. Neighboring stretches meet or touch exactly when `p ≤ u + 1`.

For 66 we first get 1 and 2, which take us through 3. Add 3 and 6. That gives three more stretches starting at 3, 6 and 9. Together they reach 12, so 11 can join in too. In the last row below we give each card of 70 a second copy.

```text
66    1 → 3 → 12 → 144
70    1 → 3    (5 > 3 + 1)
70    2 → 6 → 36 → 288
```

The first row goes well beyond 66. We call a number **practical** if we can make every integer from 1 through the number itself using each positive divisor at most once. In the last row we can fill the old gap with 2 + 2.

### Open the names

Use the earlier comparison `C`. Its three branches mean less, equal and greater, in that order. Bracket abstraction `[ ]` removes variables. `Cons` puts a number at the front of a list and `Nil` is the empty list.

```text
Nil   := [ch] h
Cons  := [xtch] c x t
Tick  := [tab] a t
Take  := [dft] d ([gl] l g (f t)) ([l] Cons d (f l)) t
Layer := [peg] e ([av] B (a (B p v)) (g v)) g
Done  := [ugz] z u (g I)
Pass  := [pefug] C p (N u) I I (K (Done u g)) (f (B u (Block p e)) (Layer p e g))
Run   := [crh] c Pass Done r ([d] r (h d))
```

`Run` hands the primes to `Pass` in order. A prime occurring `e` times gives layers scaled by the powers from 1 through `pᵉ`. `Block` adds the scales. `Layer` uses the same layers to organize the cards. When a prime is too large, `Pass` chooses `Done`. It never needs to read the rest of the record.

`Take` counts what we still need with a stack of paper slips. For a card worth `d`, try removing `d` slips. If that works, keep the card. Otherwise pass on the original stack. To make 3, remove two slips and then one, leaving none. [Why does this always work in the guaranteed range?](../../research/practical_numbers.md)

### What about sums after a gap?

Try to make 18 from the divisors of 70. Taking the largest card that fits, 14, leaves the impossible 4. Instead, arrange the cards in pairs. Each pair is a scaled copy of 1 and 2. We need only choose 0, 1, 2 or 3 before scaling each pair.

```text
1 × {1, 2}      5 × {1, 2}      7 × {1, 2}      35 × {1, 2}
18 = 7 × 1 + 5 × 2 + 1 × 1 = 7 + 10 + 1
```

An outer search chooses the four contributions. The same SK term `Pick` supplies the cards within each group. Try making 19 yourself, then check the demo. A target can have more than one solution.

Here is a shortcut. Leave 7, 10 and 1 on the table and take the other five cards. They give 144 − 18 = 126. This works in reverse too. If we could make 140, the cards left behind would give 4. So 140 is missing as well. In fact, 4 and 140 are the only gaps from 0 through 144.

[Change the deck](https://tertiozhang.github.io/algebra-in-sk/#numbers/practical) · [Full argument](../../research/practical_numbers.md) · [Calculations and search](../../research/practical_numbers.py)

## Which columns can we leave out?

Return to [Pascal’s triangle](#which-two-factors-are-hidden-in-pascals-triangle). Cover the two outer ones. **What is the largest positive integer that divides every entry left in the row?** We call it their greatest common divisor, or GCD. Let us try reading it from the prime record of the row number.

```text
I      := S K K
B      := S (K S) K
Eight  := [h] h 2 3
Twelve := [h] B (h 2 2) (h 3 1)
Mark   := [pea] a (K I) p
Whole  := [c] c Mark 0
```

`Eight` records 8 = 2³. `Twelve` records 12 = 2² × 3. Each different prime gets one block. `Mark` takes a prime `p`, an exponent `e` and the answer `a` so far. If `a` is zero, doing something zero times leaves `p` untouched. If `a` is positive, `K I` runs at least once and leaves `I`, our name for 1.

```text
Whole Eight   →* Mark 2 3 0              →* 2
Whole Twelve  →* Mark 2 2 (Mark 3 1 0)
              →* Mark 2 2 3              →* I
```

Notice that `Mark` never uses `e`. If the row number is a positive power of 2, the answer is 2. If it contains both 2 and 3 as prime factors, the answer is 1. Neither calculation needs the exponents.

### Open a row and check

Read the column numbers, then row 8 of Pascal’s triangle. The last line gives the GCD from column 1 up to the current column.

```text
    0    1    2    3    4    5    6    7    8
    1    8   28   56   70   56   28    8    1
         8    4    4    2    2    2    2
```

Both 8 and 28 are divisible by 4. So is the next number, 56. At 70 we lose 4, but 2 still works. The answer never falls again. We get 2, just as `Whole Eight` predicted.

### When does the answer drop?

Break 12 into three cards marked 2, 2 and 3. Remove the first 2 at column 2. The second 2 waits until column 4 because its turn comes at 2 × 2. Remove the 3 at column 3. **Multiply the cards still on the table** to get the GCD so far. When none remain, the product is 1.

Use the earlier comparison `C`. In `C t j I I p`, compare the card’s turn `t` with the column `j` we have reached. Keep `p` if its turn is still ahead. Otherwise use 1. The expression `B p t` gives the next turn for that prime.

```text
Part   := [jpe] e ([ft] B (C t j I I p) (f (B p t))) (K I) p
Prefix := [cj] c (Part j)
```

```text
                    1    2    3    4    5
Choose 12 j        12   66  220  495  792
Prefix Twelve j    12    6    2    1    1

Prefix Twelve 3 f x  →* f (f x)
```

At column 3 only the second 2 is left, waiting for column 4. That is why the last calculation applies `f` twice. [The proof](../../research/pascal_gcd.md) explains why only columns numbered by prime powers can remove a card during this scan.

### Can we read even fewer columns for the final answer?

In row 60 the GCD reaches 1 at column 5. Start over and pick a few columns, keeping column 1. Try these two selections. The right side shows the GCD after each pick.

```text
 1, 3, 4, 5       60 → 20 → 5 → 1
 1, 4, 30         60 → 15 → 1
```

Column 30 changed nothing in the original scan. But if we have picked just columns 1 and 4, we still have 15. The entry in column 30 is divisible by neither 3 nor 5. One pick removes both factors.

Counting mirror positions separately and allowing any three columns, there are 28 ways to get 1. Every one of them uses column 30. Can you find another?

[Pick your columns](https://tertiozhang.github.io/algebra-in-sk/#numbers/pascal-gcd) · [Why three is the minimum](../../research/pascal_gcd.md) · [SK terms and search](../../research/pascal_gcd.py)

<a id="pascal-cover"></a>
## Can skipping the smallest entry save a choice?

Last time we kept column 1. Let it go. The smallest entry inside row 66,
excluding the two outer ones, is 66. Pick as few entries as possible so
that no whole number greater than 1 divides them all.

**Make a column answer a question.** Our earlier comparison `C` takes
the answers for less, equal and greater in that order. `Y` picks the
first branch and `O` the second. `Both` requires two yes answers and
`Either` needs just one.

```text
Y := K                   I := S K K          O := K I
Digit := [a b] C a b Y Y O
Both  := [a b] a b O
Either := [a b] a Y b
Keep  := [b j t] b (j t) t
```

Can column 27 clear the prime 3? It must give us an entry that 3 does
**not** divide. Write the row and column in base three. Each column
digit must be at most the corresponding row digit. The individual digits
still use our SK numbers for repetition.

```text
66 = 2×27 + 1×9 + 1×3 + 0       2110
27 = 1×27 + 0×9 + 0×3 + 0       1000
Digit 1 2 →* Y       Digit 0 1 →* Y       Digit 0 0 →* Y
Both Y (Both Y (Both Y (Both Y Y))) →* Y
```

So column 27 clears 3. Change the prime and we change the base.
[Why the digits suffice](../../research/pascal_cover.md#why-66-is-first)

**Circle at least one column on each line.** The right half mirrors
the left. Here are the left-hand columns that clear each prime.

```text
 2     2
 3     3, 9, 12, 27, 30
11     11, 22, 33
 5     1, 5, 6, 10, 11, 15, 16, 25, 26, 30, 31
13     1, 13, 14, 26, 27
```

The first three lines share no column with one another. We need at
least three entries. Column 1 misses all three lines, so including it
takes at least four. Columns 1, 2, 3, 11 work.

To get down to three, start with column 2, the only way to clear 2.
Its entry is 2145 = 3 × 5 × 11 × 13. Only the other four primes
in the table can remain. We have five choices on the second line and
three on the third. To cover 13 as well we must choose 27 on the
second line. To cover 5 that leaves only 11 on the third.

`Keep Y j t →* j t` and `Keep O j t →* t`. Let `j` put a candidate
in front of the remaining list `t`. Use `Either` across the three
columns for each prime, then `Both` across primes. Applying `Keep`
to all 15 candidates leaves just **2, 11, 27**. Simply crossing out 1
from the old solution would leave 2, 3, 11 with a common factor of 13.

[Filter the 15 choices in SK](https://tertiozhang.github.io/algebra-in-sk/#numbers/pascal-cover) · [Code](../../research/pascal_cover.py)

## Can four terms certify a whole sequence?

Suppose we want the greatest common divisor of two huge numbers. If we know where they sit in a sequence, can we work with those two positions and skip the huge numbers?

First write the rule that builds the sequence. `A` adds, `B` multiplies and `P` takes one step back. Start with `c` and `d`. Given neighbors `x` and `y`, keep `y` and write `a × y + b × x` next to it. Throughout this section `a, b, c, d` are positive integers. Positions start at 1.

```text
I     := S K K
B     := S (K S) K
A     := B S (B B)
Step  := [abhxy] h y (A (B a y) (B b x))
At    := [abcdn] (P n) (Step a b) K c d
Fib   := At 1 1 1 1
Pell  := At 2 1 1 2
```

`At` uses `P n` to count the steps and `K` to take the first number of the final pair. Starting at (1,1), three steps give (1,2), (2,3), (3,5). So the fourth number is 3. Compare the Fibonacci numbers with the Pell numbers below.

```text
n        1    2    3    4    5    6    7    8
Fib      1    1    2    3    5    8   13   21
Pell     1    2    5   12   29   70  169  408

Fib 4 f x   →* f (f (f x))
```

### Work with the positions first

Keep the first number returned by [Euclid](#which-totals-can-we-reach) and call the operation `G`. The term `Lift` accepts a whole sequence as input. The symbol `↝` shows the numbers after readout.

```text
First := [duv] d
G     := [mn] Euclid m n First First
Lift  := [umn] u (G m n)

G (Fib 4) (Fib 8)    ↝ G 3 21  ↝ 3
Lift Fib 4 8         ↝ Fib 4   ↝ 3
Lift Fib 72 78       ↝ Fib 6   ↝ 8
```

The first calculation looks up two values before taking their GCD. The second takes the GCD of the positions first. Do they agree by chance? Look at the last line. The GCD of 72 and 78 is 6. We only need the sixth Fibonacci number. We can skip generating terms 72 and 78 altogether.

A sequence has **strong divisibility** when this shortcut works at every pair of positive positions. How can we tell when to trust it?

### Which four terms?

For the rule we started with, take terms 2, 4, 6 and 8. If both equalities below hold, the shortcut works everywhere. The last two lines check the Pell numbers.

```text
G (X 4) (X 6)  =  X 2
G (X 4) (X 8)  =  X 4

G 12 70   =  2
G 12 408  = 12
```

What happens if we change just the second term? Keep the Pell rule of doubling the latest number and adding its predecessor, but start with 1 and 1.

```text
X := At 2 1 1 1

n        1    2    3    4    5    6    7    8
X        1    1    3    7   17   41   99  239

G 1 3    = 1        G 1 7    = 1
G 7 41   = 1        G 7 239  = 1 ≠ 7
```

The first four terms pass both checks. Take every second term instead. The second check needs 7 but gets 1. That one counterexample rules out the general law for this sequence. More generally, take terms `k, 2k, 3k, 4k`. Any single stride `k` of at least 2 suffices. [How can four terms settle infinitely many questions?](../../research/strong_divisibility.md)

### Let SK decide when to take the shortcut

If we know the rule, we can check two things directly. The second term must equal `a` times the first, and the GCD of `a` and `b` must be 1. Using our earlier three-way comparison `C`, `Eq` gives `K` for equality and `0` otherwise. These select the first and second alternatives respectively.

```text
Eq    := [xy] C x y 0 K 0
Check := [abcd] Eq d (B a c) (Eq (G a b) 1) 0
Guard := [abcdmn] Check a b c d (Lift (At a b c d) m n)

Guard 1 1 1 1 72 78 z  ↝ 8
Guard 2 1 1 2 72 78 z  ↝ 70
Guard 2 1 1 1 m n z    →* z
```

The last input to `Guard` is a fallback `z`. When the rule fails the check, it gives back `z` without needing to know `m` or `n`. The shortcut might still work by chance for a particular pair of positions.

[Change the seeds and stride](https://tertiozhang.github.io/algebra-in-sk/#numbers/strong) · [Proof and counterexamples](../../research/strong_divisibility.md) · [Replay the SK calculations](../../research/strong_divisibility.py)

## Will every entry be an integer?

An ordinary factorial multiplies 1, 2, 3, … in order. What if we replace these numbers by Fibonacci numbers, then use the same division to calculate a binomial coefficient?

Give the [previous recurrence](#can-four-terms-certify-a-whole-sequence) the starting pair 0, 1. We now count from index 0. Each new term of `U a b` is `a` times the latest term plus `b` times its predecessor.

```text
I     := S K K
B     := S (K S) K
A     := B S (B B)
Step  := [abhxy] h y (A (B a y) (B b x))
U     := [abn] n (Step a b) K 0 1
Fib   := U 1 1
```

Let `F(i)` be the product of terms 1 through i. An empty product is 1. Locate a cell by two numbers `m,n`. Their sum is the row and `m` is the column. Here is column 2 in row 5.

```text
i           0    1    2    3    4    5
Fib i       0    1    1    2    3    5
F(i)        1    1    1    2    6   30

T(2,3) = F(5) / (F(2) × F(3)) = 30 / (1 × 2) = 15
```

### Replace division by two contributions from the previous row

Use `N` to add one, `P` to take one away, `A` to add and `B` to multiply. The expression `Loop Loop` lets the rule call itself again. Take the two neighboring entries in the previous row, multiply each by a weight and add. On an edge either `m` or `n` is zero and the answer is 1.

```text
Loop := [gabmn] m (K (n (K (A
          (B (U a b (N n)) (g g a b (P m) n))
          (B (B b (U a b (P m))) (g g a b m (P n))))) I)) I
Grid := Loop Loop
Tile := Grid 1 1
```

Cover the long expression for a moment and use the short names. The symbol `↝` shows the numbers after readout.

```text
Tile 2 3  ↝  (Fib 4) × (Tile 1 3) + (Fib 1) × (Tile 2 2)
          ↝  3 × 3 + 1 × 6  = 15

Tile 3 2  ↝  2 × 6 + 1 × 3  = 15
```

Why do both calculations work? Reflecting the cell swaps the two factors in the denominator. Yet the weights in the calculation can change. Both routes use only addition and multiplication of natural numbers. Each step goes back one row, so starting from ones on the edges guarantees integer entries everywhere.

### Change the starting pair

Now let `c,d` be positive terms 1 and 2 and keep the positive integer coefficients `a,b`. There are exactly two ways for all entries to be integers.

- **First**, `d = a × c`. The sequence is `U a b` multiplied throughout by `c`. The numerator and denominator contain the same number of copies of `c`, so they cancel.
- **Second**, every step multiplies by the same integer `r`. For instance, 1, 2, 4, 8, … also follows the rule “add the latest term to twice its predecessor.” Cell `m,n` then equals `r` raised to `m × n`.

To recognize the second case, compare the square of term 2 with the product of terms 1 and 3. Equality means that the first two ratios agree. The recurrence keeps that ratio forever. `Eq` is the earlier equality test and `DivMod d c K` takes the [quotient](#how-many-full-bags).

```text
Test := [abcdlrz] Eq d (B a c) l (Eq (B d d) (B c (A (B a d) (B b c))) r z)
Pow  := [rmn] B m n (B r) I
Cell := [abcdmn] Test a b c d (Grid a b m n) (Pow (DivMod d c K) m n)
```

```text
Cell 1 1 1 1 2 3 z    ↝ 15
Cell 2 2 1 2 2 2 z    ↝ 48
Cell 1 2 1 2 2 3 z    ↝ 64
Cell 1 6 1 6 m n z    →* z
```

In the last line `z` says that some entry in the triangle is fractional. **It tells us nothing about the particular cell requested.** This sequence starts 1, 6, 12, 48, 120, 408. Every row through 11 consists entirely of integers.

At the center of row 12 we need `F(12) / (F(6) × F(6))`. Among the first twelve terms only 408 is divisible by 17. Two copies of 408 occur below the fraction bar and only one above. A factor of 17 remains in the denominator.

[Compare rows 11 and 12](https://tertiozhang.github.io/algebra-in-sk/#numbers/lucas-triangle) · [Why these two families and how a fraction can hide arbitrarily long](../../research/lucas_triangle.md) · [SK terms](../../research/lucas_triangle.py)

## Can one light reveal a whole cycle?

Imagine a light that turns on whenever the number you read equals a chosen number. Write ● for on and · for off. Fixing one input of our equality test `Eq` makes just such a light.

```text
I     := S K K
B     := S (K S) K
N     := S B
Mark  := [cx] Eq c x

Mark 0 9 yes no   →* no
Mark 1 1 yes no   →* yes
```

Start with 0, 1. Multiply the latest number by 3, add the previous number, divide by 5 and keep only the remainder. The third number is 3. Then 3 × 3 + 1 gives 10, leaving 0 again. We number the positions from 0.

```text
i          0  1  2   3  4  5   6  7  8   9 10 11  12 13
X          0  1  3   0  3  4   0  4  2   0  2  1   0  1
Mark 0     ●  ·  ·   ●  ·  ·   ●  ·  ·   ●  ·  ·   ●  ·
Mark 1     ·  ●  ·   ·  ·  ·   ·  ·  ·   ·  ·  ●   ·  ●
```

**Does a zero mean we have started over?** At position 3 the zero is followed by 3. Only at position 12 do we see the starting pair 0, 1 again. Each new number depends only on the last two, so everything repeats from there. The shortest length of a repeating block is its **period**.

Watch for 0 and the light repeats every three steps. Watch for 1 and it lights up at positions 1 and 11. The gaps between flashes alternate between 10 steps and 2 steps. The whole pattern takes 12 steps to repeat.

Why does watching for 1 work? Starting at position 1, the light must flash again after each whole period of the light. If that period leaves remainder 2 on division by 3, the first jump lands on a zero. If it leaves remainder 1, the second jump lands on a zero. So the period must be a multiple of 3. One period after position 1 we have a 1 with a 0 right before it. The starting pair has returned.

### Predict the period

Choose a divisor `m ≥ 2` and a positive number `u` below `m` with no common factor greater than 1. Use the remainders of `−u` and `−u²` as the weights of the latest and previous numbers. For a negative number, keep adding `m` until you reach the range from 0 to `m−1`. Above, `m=5` and `u=2` give weights 3 and 1.

After 0, 1 the next three entries are the remainders of −u, 0 and u³. **Every three steps multiply the whole pair by u³ and take remainders.** To get back to the start, we need a whole number of three-step blocks. We also need the same number of individual multiplications by `u` to take 1 back to 1.

First find how many multiplications it takes to return to 1. [DivMod](#how-many-full-bags) passes a quotient `q` and remainder `r` to `Again`. Only the remainder matters. If it equals 1, count this last step. Otherwise add one to the remaining distance.

```text
Again  := [gmuqr] Eq r 1 1 (N (g g m u r))
Walk   := [gmux] DivMod (B x u) m (Again g m u)
Order  := [mu] Walk Walk m u 1

Order 5 2  ↝  4
1 → 2 → 4 → 3 → 1
```

Now find the smallest positive number divisible by both 3 and that distance. This is their **least common multiple**. If 3 divides `d`, use `d`. Otherwise use `3d`. The [greatest common divisor](#can-four-terms-certify-a-whole-sequence) `G` lets `Period` check the inputs before starting the walk.

```text
Pick   := [dqr] r (K (B 3 d)) d
Join   := [d] DivMod d 3 (Pick d)
Period := [mu] Eq (G m u) 1 (Join (Order m u))
```

```text
Period 5 2 z    ↝  Join 4   ↝ 12
Period 7 2 z    ↝  Join 3   ↝  3
Period 11 2 z   ↝  Join 10  ↝ 30
Period 6 2 z    →* z
```

The last line returns the fallback `z`. Multiplying by 2 modulo 6 takes us from 1 to 2, 4, 2, 4, … and never back to 1. There is a later cycle, but the initial pair never returns.

### How many periods can the same zeros hide?

Keep the divisor 11 and try four multipliers. Watch for 0 and all four lights agree forever. Watch for 1 and each shows its own period.

```text
m = 11
u             1   10    3    2
Order m u     1    2    5   10
Period m u z  3    6   15   30
```

We used the fact that zeros occur exactly every three steps. A gap of four can behave differently. Repeat 0, 1, 2, 1. The numbers have period 4 but the light for 1 repeats every two steps.

[Switch between 0 and 1](https://tertiozhang.github.io/algebra-in-sk/#numbers/zero-returns) · [Proof and counterexamples](../../research/zero_returns.md) · [SK calculations](../../research/zero_returns.py)

## How many steps does it take to transpose a diagram?

Draw a [partition](#how-can-two-rules-give-the-same-count) on squared paper. Give each part a row, longest first, lined up on the left. Reflecting across the diagonal from top left to bottom right turns rows into columns. We call this **transposition**.

We want to number a family of diagrams so that a subtraction gives the number of the reflected diagram. Here is the SK definition. `P` takes one away from a positive number, `B` multiplies and `N` adds one. A family of size `w` has numbers `n` from 0 to `w−1`. The list `H` records the two numbers 7 and 3 for our first family.

```text
I     := S K K
N     := S B
Flip  := [wn] n P (P w)
H     := Cons 7 (Cons 3 Nil)

Flip 9 2  ↝  P (P (P 9))  ↝  6
Flip 9 6  ↝  2
Flip 9 4  ↝  4
```

There are nine diagrams in this family. Here are three. Each letter occupies a cell. Equal letters belong to the same layer.

```text
#2         #6         #4
A A A A    A A A A    A A A A
A B        A B B B    A B B
A B        A          A B
A B        A          A
```

Diagram 2 has row lengths 4, 2, 2, 2. Count down its columns and you get 4, 4, 1, 1, the rows of diagram 6. Diagram 4 reads 4, 3, 2, 1 both ways. It stays put.

### Why group these diagrams together?

Take the top row and the left column together, counting the corner only once. This bent strip is a **hook**. The outer hook A has 7 cells. Remove it and the remaining hook B has 3 cells. All three diagrams have the same hook lengths `[7,3]`.

As before, `Cons` puts a number at the front of a list, `Nil` is the empty list and `Fold` works from the end. We separate list entries by commas, with `[]` for `Nil`. `Len` counts the rows. `Trim` takes one cell off each row and drops empty rows. A top row of length `x` and `Len t` rows below give the size of the hook.

```text
Inc   := [xt] N t
Len   := Fold Inc 0
Down  := [xt] P x (K (Cons (P x) t)) t
Trim  := Fold Down Nil
Shell := [gxt] Cons (A x (Len t)) (g g (Trim t))
Peel  := [gl] l (Shell g) Nil
Hooks := Peel Peel

Hooks [4,2,2,2]  ↝  Cons 7 (Hooks [1,1,1])  ↝  [7,3]
```

### Where does nine come from?

Draw the inner three cells first. One is the corner. Put 0, 1 or 2 more to the right and the rest below it. That gives three choices.

Now wrap seven cells around this shape. Cover its full width and height and add a new corner. The inner width and height add up to 4, so we need at least 5 cells. There are three ways to distribute the two extra cells. The two choices are independent, giving 3 × 3 diagrams.

In general let the outer hook have `x` cells and the next hook `y`. The width and height inside add up to `y+1`. That leaves `x−y−2` extra cells outside. The number sent to the right ranges from 0 through `x−y−2`, giving `x−y−1` choices. An innermost hook of size `x` has `x` choices on its own.

```text
Gap   := [xyt] N y P x
Base  := [xt] t (Gap x) x
Mul   := [gxt] B (Base x t) (g g t)
Total := [gl] l (Mul g) 1
Ways  := Total Total

Ways [7,3]  ↝  (7 − 3 − 1) × 3  =  9
Ways [8,3]  ↝  (8 − 3 − 1) × 3  = 12
```

### Draw a diagram directly from its number

Let the outer choice change fastest. Divide the diagram number by the number of outer choices. The remainder `r` counts extra cells sent to the right. The quotient `q` selects the inner diagram. Dividing 2 by 3 gives quotient 0 and remainder 2. Dividing 6 by 3 gives quotient 2 and remainder 0. **Exchanging right and down reverses each layer's choices.** This reverses the whole numbered list.

`Frame` takes the inner width, adds a corner and `r` more cells, and gets the new width `w`. `Edge` has `x−w` cells left to place below. Each step of `Pad` adds one to an existing row or supplies a row of length 1 if the rows have run out. `Draw` first uses a [three-way comparison](#a-comparison-can-choose-a-computation) to return the fallback `z` for an out-of-range number.

```text
Grow  := [gxt] Cons (N x) (g t)
Pad   := [gl] l (Grow g) (Cons 1 (g Nil))
Edge  := [xwl] Cons w (w P x Pad (K Nil) l)
Frame := [xrl] Edge x (N (A r (l K 0))) l
Put   := [gxtqr] Frame x r (g g t q)
Cut   := [gnxt] DivMod n (Base x t) (Put g x t)
Make  := [gln] l (Cut g n) Nil
Build := Make Make
Draw  := [hnz] C n (Ways h) (Build h n) z z

Draw H 2 z  ↝  Frame 7 2 (Frame 3 0 [])  ↝  [4,2,2,2]
Draw H 6 z  ↝  Frame 7 0 (Frame 3 2 [])  ↝  [4,4,1,1]
Draw H 9 z  →* z
```

### Can we read the number back?

Remove the outer hook. Measure the `r` extra cells to the right along the top and the `v` extra cells down the left. This layer had `1+r+v` choices. Multiply the inner number by that count and add `r` to get the original number.

```text
Offset  := [xt] t K 1 P x
Height  := [tl] Len l P (Len t)
Ranked  := [grvl] A r (B (N (A r v)) (g g l))
Measure := [gxt] Ranked g (Offset x t) (Height t (Trim t)) (Trim t)
Read    := [gl] l (Measure g) 0
Index   := Read Read
Half    := [hqr] r (K (Build h q))
Middle  := [h] DivMod (Ways h) 2 (Half h)

Index (Draw H 2 z)  ↝  2 + 3 × 0  = 2
Index (Draw H 6 z)  ↝  0 + 3 × 2  = 6
Middle H z          ↝  [4,3,2,1]
Middle [8,3] z      →* z
```

For an odd total, `Middle` draws just the diagram in the middle. For an even total, every diagram has a different partner. The fallback `z` means there is no symmetric diagram.

Look back at the product in `Ways`. An odd product needs every factor to be odd. The innermost hook must have odd length. Working outwards, each hook must also have odd length and be at least two cells longer. So **writing a number as a sum of distinct odd parts, largest first, specifies exactly one symmetric diagram**. In the opposite direction `Hooks` reads those parts back. For example, 10 = 7 + 3 gives diagram 4 above.

Once we have the family size and diagram number, one subtraction gives the transposed number. Reading the diagram, drawing it again and executing subtraction in SK each have their own costs.

[Transpose a diagram](https://tertiozhang.github.io/algebra-in-sk/#numbers/diagonal-hooks) · [Proof and a larger example](../../research/diagonal_hooks.md) · [SK programs](../../research/diagonal_hooks.py)

## Why do some staircases have no partner?

Write 18 as 6 + 5 + 4 + 3. Use the [cell diagrams](#how-many-steps-does-it-take-to-transpose-a-diagram) again, this time making each row strictly shorter than the one above it. Can we match each diagram with an even number of rows to one with an odd number, keeping the same number of cells?

First take some measurements in SK. `Last` reads the bottom row length. `Stair` counts the top row and continues while each next row is shorter by exactly one cell. `Rim` counts the top row and first column together, counting the corner once. We reuse lists, the row count `Len`, successor `N`, predecessor `P`, addition `A` and equality `Eq`.

```text
End    := [gxt] t (g g) x
Last   := [l] l (End End) 0
Look   := [gxyu] Eq x (N y) (N (g g y u)) 1
Run    := [gxt] t (Look g x) 1
Stair  := [l] l (Run Run) 0
Top    := [xt] A x (Len t)
Rim    := [l] l Top 0

L      := Cons 6 (Cons 5 (Cons 4 (Cons 3 Nil)))
Last L  ↝ 3      Stair L  ↝ 4      Rim L  ↝ 9
```

### Turn an edge into a row

`Edit` takes two actions. `f` changes the first row and `g` handles the remaining rows. Applying `Edit N` three times adds one to each of the first three rows. `Init` drops the last row. `Append` adds a row at the end.

```text
Keep   := [gxyu] Cons x (g g y u)
Drop   := [gxt] t (Keep g x) Nil
Init   := [l] l (Drop Drop) Nil
Append := [x] Fold Cons (Cons x Nil)
Head   := [fgxt] Cons (f x) (g t)
Edit   := [fgl] l (Head f g) Nil
Up     := [bl] b (Edit N) Init l
Down   := [dl] d (Edit P) (Append d) l
```

Lift the three dots off the bottom and put one at the end of each of the top three rows. Only three rows remain. Take the last cell from each of these rows and the original bottom row reappears.

```text
■ ■ ■ ■ ■ ■       ■ ■ ■ ■ ■ ■ ●
■ ■ ■ ■ ■     →   ■ ■ ■ ■ ■ ●
■ ■ ■ ■           ■ ■ ■ ■ ●
● ● ●

Up 3 L            ↝ [7,6,5]
Down 3 [7,6,5]    ↝ [6,5,4,3]
Rim [7,6,5]       ↝ 9
```

The first row grew from 6 to 7 and the number of rows fell from 4 to 3. Those changes cancel. Both the area 18 and the first hook length 9 stay the same.

### When should we stop?

Let `b` be the bottom row length, `d` the number of rows in the top staircase and `m` the number of rows in all. Normally we move the bottom row up when `b ≤ d`. Otherwise we move the last cells of the first `d` rows down. Two examples show where this goes wrong.

- In `[5,4,3]` the bottom row has three cells. Removing it leaves just two rows to receive them.
- In `[6,5,4]` removing a cell from each row and adding a new row of length 3 gives `[5,4,3,3]`. The last two rows have equal lengths, which we ruled out.

Leave the diagram unchanged in these cases. `C` chooses an action according to whether the first number is smaller than, equal to or larger than the second.

```text
Decide := [lbdm] C b d (Up b l)
                  (Eq b m l (Up b l))
                  (Eq d m (Eq b (N d) l (Down d l)) (Down d l))
Pair   := [l] Decide l (Last l) (Stair l) (Len l)

Pair L             ↝ [7,6,5]
Pair (Pair L)      ↝ [6,5,4,3]
Pair [5,4,3]       ↝ [5,4,3]
Pair [6,5,4]       ↝ [6,5,4]
```

A move that restores the input when applied twice is called an **involution**. A diagram left unchanged is a **fixed point**. This move is Franklin’s involution.

### Cancel the pairs

Give a diagram with an even number of rows a score of +1 and one with an odd number a score of −1. Each pair adds to zero. Exactly two nonempty shapes survive for each row count `k`. Their rows decrease by one all the way down, ending at `k` or `k+1`. Lines a and b show the shapes and the last line gives their areas.

```text
k      1         2         3           4
a      1         3+2       5+4+3       7+6+5+4
b      2         4+3       6+5+4       8+7+6+5
       1, 2      5, 7      12, 15      22, 26
```

Add the first and last row lengths, multiply by the row count and divide by two. This gives `k(3k−1)/2` and `k(3k+1)/2`, the positive **generalized pentagonal numbers**. At 12 only one three-row diagram survives. So among partitions of 12 into distinct parts there is exactly one more with an odd number of parts than with an even number.

### How does this count sums with repetitions?

Write `p(n)` for the number of ways to express n as a sum of positive numbers, allowing repetitions and ignoring order. Imagine that for each sum we can mark any subset of its different part sizes. Each mark reverses the sign.

In any nonempty sum we can toggle the mark on the smallest size. Toggling twice restores the original marking and opposite signs cancel. Now group the same marked sums differently. Take out one copy of each marked size. The removed parts are distinct and the rest can repeat. Apply Franklin’s move to the removed list, leaving the rest alone. Only the empty list and the two kinds of staircase survive.

For positive n the `p(n)` choices with no marks must cancel the staircase contributions. Moving those terms to the other side gives a rule. Add the counts at distances 1 and 2 below n, subtract those at distances 5 and 7, add those at 12 and 15, and keep alternating. Omit negative arguments.

```text
p(0)  = 1
p(10) = p(9) + p(8) − p(5) − p(3)
      = 30   + 22   − 7    − 3    = 42
```

The few unmatched diagrams with distinct rows have given us a rule for counting all partitions.

[Move a row](https://tertiozhang.github.io/algebra-in-sk/#numbers/franklin) · [Proof and minimal tests](../../research/franklin.md) · [Replay the programs](../../research/franklin.py)

## Why are there six extra paths of even area?

Walk on a grid from the bottom left to the top right. You may only step right or up. For every step to the right, shade the squares directly below it. The number of shaded squares is the **area** of the path.

Use the lists and fold from earlier. Write `E` for right and `U` for up. The web demo uses the compass letter N for north. Here `N` still adds one, `A` adds two numbers, and `Eq` selects its first alternative for equal numbers and its second otherwise.

```text
E     := 1
U     := 2
Add   := [xgn] Eq x E (A n (g n)) (g (N n))
Area  := [l] Fold Add (K 0) l 0
L     := Cons E (Cons E (Cons U (Cons U Nil)))
```

The number `n` remembers how many steps went up. The function `g` handles the rest of the walk. Go up and pass it a height one greater. Go right and add the current height to the area it returns. At the end `K 0` returns zero at every height. Square brackets abbreviate a list, so `L` is `[E,E,U,U]`.

```text
Area [E,E,U,U]  ↝ 0 + 0 = 0
Area [U,E,U,E]  ↝ 1 + 2 = 3
Area [E,U,U,E]  ↝ 0 + 2 = 2
```

### Can an odd area cancel an even one?

Compare steps 1 and 2, then 3 and 4, and so on. Skip equal pairs. Swap the first unequal pair and stop. `Walk` reads the first step, `One` reads the second, and `Test` decides whether to swap or continue. A list with zero or one step stays as it is.

```text
Test  := [gxyt] Eq x y (Cons x (Cons y (g g t))) (Cons y (Cons x t))
One   := [gxt] t (Test g x) (Cons x Nil)
Walk  := [gl] l (One g) Nil
Match := Walk Walk
```

Here `++` joins two stretches of a walk.

```text
Match [E,E,U,U]  ↝ [E,E] ++ Match [U,U]  ↝ [E,E,U,U]
Match [E,U,U,E]  ↝ [U,E,U,E]
Match [U,E,U,E]  ↝ [E,U,U,E]
```

At a corner, going right first or up first makes a difference of exactly one square. On the second pass every earlier pair is still equal. The same two steps swap back. Every path that moves now has a partner of the opposite parity.

### Shrink the paths that remain

For each equal pair `Half l h z` saves one step using `Push`. An unequal pair returns the fallback `z`. On success `h` receives the short walk and a separate list containing the last unpaired step, if any. `Expand` writes every step twice and appends that final list.

```text
Push   := [hxl] h (Cons x l)
Take   := [ghzxyt] Eq x y (g g t (Push h x) z) z
Odd    := [ghzxt] t (Take g h z x) (h Nil (Cons x Nil))
Cut    := [glhz] l (Odd g h z) (h Nil Nil)
Half   := Cut Cut
Dup    := [xt] Cons x (Cons x t)
Expand := [lr] Fold Dup r l
```

Try `Half [U,U,E,E,E] h z ↝ h [U,E] [E]`. Use `Expand` for `h` to recover the original walk. In `Half [E,U,U,E] h z →* z` the first pair already differs, so we can skip the rest.

In a 4 × 4 square each remaining path shrinks to two right steps and two up steps. Choose the two positions that go right. The six choices are 12, 13, 14, 23, 24 and 34, where 14 means positions 1 and 4. On expansion each shaded square becomes four. All six original areas are even. Set these six paths aside. The other 64 of the 70 paths form 32 pairs, giving 38 even areas and 32 odd ones.

### Can different paths stay put?

Take four steps. `Perm` swaps positions 2 and 4, so using it twice restores the path. Give `Match` to `Carry` and rearrange the steps once before and once after the match. Now we compare steps 1 and 4 first, then 3 and 2.

```text
Four  := [abcdt] Cons a (Cons d (Cons c (Cons b t)))
Three := [abct] t (Four a b c) Nil
Two   := [abt] t (Three a b) Nil
First := [at] t (Two a) Nil
Perm  := [t] t First Nil
Carry := [pfx] p (f (p x))
Nest  := Carry Perm Match

Nest L  ↝ Perm (Match [E,U,U,E])
        ↝ Perm [U,E,U,E]
        ↝ [U,E,U,E]
```

Originally `Match L` stayed put. Now `Nest L` changes the area from 0 to 3, then back to 0 on the next pass. Meanwhile `[E,U,U,E]` stays put under the new rule. **Rearranging the input and output of the same operation can change which paths survive while preserving the excess of even areas.**

[Switch the rules](https://tertiozhang.github.io/algebra-in-sk/#numbers/path-parity) · [Which rules always work?](../../research/path_parity.md) · [Replay the programs](../../research/path_parity.py)

## How can two counts remember a block of addition?

There are nine ways to choose one object from nine. We can divide 9 by 3 twice. Can we see that “twice” in a single addition?

### Give each column a job

In base three, each group of three sends one unit to the left. The places from right to left are worth 1, 3, 9, 27 and so on. In base `p`, each group of `p` sends one unit. First add the two digits `x` and `y` in a column, leaving aside the carry from the right.

Use addition `A`, successor `N`, predecessor `P` and the three-way comparison `C`. It picks one of three actions according as its first number is less than, equal to or greater than its second. The incoming carry `c` is 0 or 1. The program `g` for the higher columns takes a carry and tells us how many more carries will occur.

```text
Clear := [gc] g 0
Pass  := [gc] A c (g c)
Make  := [gc] N (g 1)
Digit := [pxy] C (A x y) (P p) Clear Pass Make
Stop  := K 0
```

| Sum of the digits | Job of this column | Carry to the left |
|---|---|---|
| Below `p−1` | `Clear` cannot reach the base even with a 1 | 0 |
| Exactly `p−1` | `Pass` relays the incoming carry | `c` |
| Above `p−1` | `Make` reaches the base on its own | 1 |

Each outgoing 1 scores a point. For example, `Make` sends 1 to `g` and uses `N` to add its own point. `Stop` means there are no more columns. Join two actions by composition `B`. The expression `B lower higher g` gives `lower (higher g)`.

### How do carries count prime factors?

Try 8 + 1. In base three, 8 is 022 because it is two threes and two ones. Write 1 as 001. In the units place 2 + 1 sends a carry. In the next place 2 + 0 receives that 1 and sends another carry. The top column receives 1 and stops. Write the program from low places to high.

```text
F := B (Digit 3 2 1) (B (Digit 3 2 0) (Digit 3 0 0))

F Stop 0  ↝ Make (Pass (Clear Stop)) 0
          ↝ N (Pass (Clear Stop) 1)
          ↝ N (A 1 (Clear Stop 1))
          ↝ N (A 1 (Stop 0))
          ↝ 2
```

Read `C(9,1)` as “nine choose one”. Parentheses distinguish this binomial coefficient from the comparison above. We have 9 = 3 × 3, exactly two factors of 3. In general, **when p is prime, the number of carries in x + y in base p counts the factors of p in C(x+y,y).** This is Kummer’s theorem.

Pack three objects in a box and three boxes in a larger box. If two batches were packed separately, every new box completed by merging them is a carry at its level. The binomial coefficient divides the product from 1 through `x+y` by the two separate products. Each third number supplies a factor of 3, every ninth one supplies another, and so on. Division cancels the boxes already packed. Only the new boxes remain. Primality matters. In base four, 2 + 2 has one carry, yet four choose two is 6, which is not divisible by 4.

### Can equal counts be used interchangeably?

Write 2 + 1 and 18 + 9 in three places each. They become 002 + 001 and 200 + 100. The first has a carry at the units place and the second at the top. Give both two more `Pass` columns on the left. They score twice if they receive 1 and zero times if they receive 0. Multiplication by two, `B 2`, does exactly that.

```text
X := B Make (B Clear Clear)
Y := B Clear (B Clear Make)

X Stop 0   ↝ 1         Y Stop 0   ↝ 1
X (B 2) 0  ↝ 1         Y (B 2) 0  ↝ 3
```

A single total has lost information that can matter later. Keep just two numbers instead. For a known width `r`, start with 0 and attach `r−1` extra `Pass` columns above the block. Then start with 1 and attach nothing. The incoming 1 itself earns no point.

```text
Left  := [rf] f (B (P r)) 0
Right := [f] f Stop 1

Left 3 X  ↝ 1          Right X  ↝ 1
Left 3 Y  ↝ 3          Right Y  ↝ 1
```

Why does this work? Look at the first reading `u`. If the original block sends no carry out, its last column scores zero, so the total is at most `r−1`. If it sends a carry, the extra columns bring the total to at least `r`.

- If `u` reaches `r`, the original count was `u−(r−1)`. Starting with 1 must also send a carry out.
- If `u` is below `r`, the original count was `u`. Now starting with 1 can change the outgoing carry only if every column is a `Pass`. This happens exactly when the second reading `v` reaches `r`.

### Turn the readings back into an operation

`Pack x y a b` stores the two counts `x, y` and the two outgoing carries `a, b`. The selector `c (K y) x` returns `x` for 0 and `y` for 1. The expression `(P r) P u` takes one away from `u` exactly `r−1` times.

```text
Pack    := [xyabgc] A (c (K y) x) (g (c (K b) a))
Low     := [ruv] Pack u v 0 (C v r 0 1 1)
High    := [ruv] Pack ((P r) P u) v 1 1
Restore := [ruv] C u r (Low r u v) (High r u v) (High r u v)
Clone   := [rf] Restore r (Left r f) (Right f)
```

Try a continuation that neither measurement used. Give the block three passing columns above it.

```text
Clone 3 Y (B 3) 0
  ↝ Restore 3 3 1 (B 3) 0
  ↝ Pack 1 1 1 1 (B 3) 0
  ↝ A 1 (B 3 1)
  ↝ 4
```

The width and two readings give us a program that can take over the original job of counting carries in any larger addition. Many different digit strings can do the same job.

[Attach higher columns](https://tertiozhang.github.io/algebra-in-sk/#numbers/kummer) · [Why two readings suffice and one cannot](../../research/kummer_blocks.md) · [Replay the programs](../../research/kummer_blocks.py)

## How do we make a decimal repeat every twelve places?

Cut a pie into seven equal pieces. One piece is `1/7`, or `0.142857142857…`. The digits start over every six places. They also repeat every twelve places, but we want a decimal where **the first return takes twelve places**. The shortest repeating group of digits is the repetend. Its length is the period.

### When do we stop writing digits?

Recall that `DivMod` hands both quotient and remainder to the next action. `B 10 r` multiplies the remainder by ten. `Eq` selects its first alternative on equality. `Cons` puts a number at the front of a list and `Nil` is the empty list. Both exits of `Euclid` give the greatest common divisor first.

```text
First  := [duv] d
Gcd    := [mn] Euclid m n First First
Emit   := [gmqr] Cons q (Eq r 1 Nil (g g m r))
Walk   := [gmr] DivMod (B 10 r) m (Emit g m)
Cycle  := [m] Walk Walk m 1
Safe   := [mz] Eq m 1 z (Eq (Gcd m 10) 1 (Cycle m) z)
```

Start with remainder 1. `Walk` performs one division and `Emit` receives a quotient `q` and a new remainder `r`. The quotient is the next digit. If the remainder is back at 1, put the empty list after this digit. Otherwise give the new remainder to the same action. Expand the first two steps.

```text
Cycle 7
  ↝ DivMod 10 7 (Emit Walk 7)
  ↝ Emit Walk 7 1 3
  ↝ Cons 1 (Walk Walk 7 3)
  ↝ Cons 1 (DivMod 30 7 (Emit Walk 7))
  ↝ Cons 1 (Cons 4 (Walk Walk 7 2))
```

Here is each division in full. Read the first number after each equals sign to get the digits. The last number tells you how to begin the next step.

```text
 10 = 1 × 7 + 3
 30 = 4 × 7 + 2
 20 = 2 × 7 + 6
 60 = 8 × 7 + 4
 40 = 5 × 7 + 5
 50 = 7 × 7 + 1
```

Only step six returns to 1. From then on we get the same remainders and the same digits. Conversely, a remainder `r` stands for the fraction `r/7` still to be expanded. Different remainders give different fractions, so the entire decimal cannot start over before the remainder returns.

We are looking at unit fractions that repeat from the first decimal place. `Safe` requires a denominator greater than 1 with no common factor above 1 with ten. Otherwise it gives back the fallback `z`. For example, in `1/6 = 0.1666…` we must skip an initial digit. Keep the leading zeros in each list.

```text
Safe 7   z  ↝ [1,4,2,8,5,7]
Safe 27  z  ↝ [0,3,7]
Safe 101 z  ↝ [0,0,9,9]
Safe 6   z  ↝ z
```

### Make two remainders return together

Take two denominators sharing no factor above 1. With their product as denominator, the remainder returns to 1 exactly when it does so for both original denominators. After `t` steps the remainder is what is left on dividing 10 to the power `t` by the denominator. For this remainder to be 1, the denominator must divide `10ᵗ−1`. If two coprime numbers divide it, so does their product.

The first shared return time is the **least common multiple** of the two lengths. Multiply them and divide by their greatest common divisor. Here `K` takes the quotient from the two outputs.

```text
Join := [ab] DivMod (B a b) (Gcd a b) K

Join 3 4  ↝ 12
Join 6 4  ↝ 12
```

Try periods 3 and 4 first. The denominators are 27 and 101, giving 2727. But we only need the two returns to **coincide** for the first time at step twelve. Try periods 6 and 4. Only one returns at step six. The other returns at steps four and eight. Their first meeting is still at twelve. The longer period 6 needs only the denominator 7, so the product drops to 707.

```text
1/2727 = 0.000366703337 000366703337 …
1/707  = 0.001414427157 001414427157 …
```

### Why is 707 the smallest?

Every denominator that repeats from the start after twelve places must divide the number formed by twelve nines. It factors as `3³ × 7 × 11 × 13 × 37 × 101 × 9901`. All the bases here are prime.

A denominator below 707 cannot use 9901. The periods of `3, 9, 27, 7, 11, 13, 37` are `1, 1, 3, 6, 2, 6, 3`. Every one divides 6, so without 101 the remainders all return by step six. With 101 the remaining factor must be below 7. Only 1 and 3 are available, and neither can turn period 4 into period 12.

That proves minimality. Adding factors of 2 or 5 can introduce initial digits before the cycle, but it can only increase the denominator.

[Switch constructions](https://tertiozhang.github.io/algebra-in-sk/#numbers/repetends) · [How to search for large periods](../../research/repetends.md) · [Replay the programs](../../research/repetends.py)

## Can we find pair 1000 without listing the first 999?

Take the smallest positive number, 1, and the number one step ahead, 2. The smallest unused number is now 3. Pair it with the number two steps ahead, 5. Next come 4 and 7. What will be left for row eight? Try writing down just the row number minus one.

Use the [Fibonacci sums](#how-many-shortest-sums-are-there) again. Positions 0, 1, 2, 3, 4 and 5 stand for 1, 2, 3, 5, 8 and 13. Each new weight is the sum of the previous two. List the chosen positions in increasing order, with no repeats or neighbors. So `[1,3]` stands for `Cons 1 (Cons 3 Nil)` and means 2 + 5 = 7. The empty list `Nil` means zero.

```text
Raise := [it] Cons (N i) t
Lower := [it] Cons (P i) t
Up    := Fold Raise Nil
Down  := Fold Lower Nil
Left  := [l] Put 0 (Up l)
Right := B Up Left
```

`N` raises a position by one and `P` lowers a positive position by one. `Fold` does the same job at every position. `Put 0` adds the weight at position 0 and tidies up the list. `B` lets us do `Left` and then `Up`. Feed in 7 for row eight.

```text
Left [1,3]
↝ Put 0 (Up [1,3])
↝ Put 0 [2,4]
↝ [0,2,4]

Right [1,3]
↝ Up (Left [1,3])
↝ Up [0,2,4]
↝ [1,3,5]
```

On the left we read 1 + 3 + 8 = 12. On the right we read 2 + 5 + 13 = 20. The gap is eight. Try row five to see a carry, then jump to row 1000.

```text
Left [0,2] ↝ Put 0 [1,3] ↝ [4]
Left [0,2,4,14] ↝ [6,15]
Right [0,2,4,14] ↝ [7,16]
```

Row five starts from 4. The new 1 joins 2 to make 3, then 3 joins 5 to make 8. Only position 4 remains. Row 1000 starts from 999 and gives 21 + 1597 = 1618 on the left and 34 + 2584 = 2618 on the right.

**Why does each positive number appear once?** Raising all positions by one gives exactly the lists that skip position 0. All remaining lists start with 0 and their other positions are at least 2. Add one to both piles and they cover the positive numbers exactly once. The first pile now gives the left column. The second gives the right column. The extra 1 on the left becomes a 2 when shifted, since each carry that combines neighboring weights still works one position higher. Both columns increase and the right entry is larger, so the left entry is always the smallest number left.

**How can we find a number’s partner?** A list starting with position 0 must be on the left. Every shift switches columns. Indeed, the right column consists of exactly the shifts of the left column, so whenever we can lower a list, it is on the right precisely when the lowered list is on the left.

```text
Flip := [bxy] b y x
Even := [it] i Flip K
Side := [l] l Even 0
Mate := [l] Side l Up Down l

Mate [0,2,4] ↝ [1,3,5]
Mate [1,3,5] ↝ [0,2,4]
```

`K` picks the first choice and `0` picks the second. `Even` starts with `K` and swaps the choices as many times as the smallest position says. An even count picks the upward shift and an odd count picks the downward one. This takes 12 to 20 and 20 back to 12.

### Can two shifts tell us what one shift does?

Write `U` for the effect of `Up` on values. A weight two places higher is the sum of the original weight and the next one. So `U(U(x)) = x + U(x)`. Could we replace `Up` by any strictly increasing operator that satisfies this equation?

Here are two SK candidates. `Test` turns a label into an input to check. `Edit h` lowers the shifted value by one when `h` accepts that label. `Single` compares lists one position at a time, using `Eq` to compare positions. `Alt` accepts just label 1 and `Bad` accepts every positive label.

```text
Test    := [l] Cons 0 (Up (Up l))
Check   := [htju] h (Down (Down t)) 0 1
Head    := [hit] Cons (i (K (N i)) (t (Check h t) 1)) (Up t)
Edit    := [hl] l (Head h) Nil
All     := K K
Bad     := Edit All
Empty   := [l] l (K (K 0)) K
Compare := [igjt] Eq i j (g t) 0
More    := [igl] l (Compare i g) 0
Single  := Fold More Empty
Alt     := Edit (Single (Cons 0 Nil))
```

Look inside `Head`. A test input starts at position 0 and has a nonempty tail. Lower that tail twice to recover the label. To take one away, replace the first weight of the shifted output, 2, by 1. Shift the tail as usual.

```text
Test [0] ↝ [0,2]
Up   [0,2] ↝ [1,3]
Alt  [0,2] ↝ [0,3]
Alt  [0,3] ↝ [1,4]
Bad  [0,2] ↝ [0,3]
Bad  [0,3] ↝ [0,4]
```

Label 1 names input 4. The usual shift gives 7 and `Alt` gives 6. Applying `Alt` again gives 10, exactly 4 + 6. All other inputs keep their values and the usual shift never lands on 4 because 4 uses position 0. So this change preserves the equation everywhere. `Bad` also lowers the output at 6. Its second answer is 9, so we reject it.

Suppose the candidate is already known to increase strictly and satisfy the equation on all natural numbers. To check the shift from 0 through 34 we need exactly **4, 6, 9, 12, 14, 17, 19, 22, 25, 27, 30 and 33**. Each one can change on its own just as 4 did, so we cannot skip any of them. The [proof](../../research/wythoff.md) shows how to infer the rest.

[Change one output](https://tertiozhang.github.io/algebra-in-sk/#numbers/wythoff) · [Replay the calculations](../../research/wythoff.py)

## How can a row of additions make a light blink?

Four people shake hands once with each other. Each person counts three handshakes, so the total of 12 counts every handshake twice. That gives 6. For n people the formula is `n(n−1)/2`. Can we do the whole calculation without division?

Here are the SK abbreviations. `A` adds, `Cons` puts an entry at the front of a list and `Nil` is empty. `First z` takes the first entry, using z when the list is empty.

```text
First := [zl] l K z
Cell  := [ozgxt] Cons (o x (First z t)) (g t)
Walk  := [gozl] l (Cell o z (g g o z)) Nil
Sweep := Walk Walk
Tick  := Sweep A 0
At    := [ln] First 0 (n Tick l)
```

`Sweep o z` applies o to each entry and its right neighbor. The last entry borrows z as its neighbor. Everyone reads the **old row**. `Cell` handles one entry and `Walk Walk` passes the job down the list. `Tick` chooses addition with zero at the far end. `At` uses the natural number n to repeat that action, then reads the first entry.

```text
Tick [0,0,1] ↝ [0,1,1]
Tick [0,1,1] ↝ [1,2,1]
Tick [1,2,1] ↝ [3,3,1]
Tick [3,3,1] ↝ [6,4,1]
At [0,0,1] 4 ↝ 6
```

The first entries are 0, 0, 1, 3 and 6. The second entry tells us how many handshakes the next person will add. That count goes up by one each time, so the third entry holds a steady 1. These additions give exactly the answer we got by dividing by two.

### Recovering the starting row

Write down the handshake counts. Subtract each from the next to get 0, 1, 2, 3. Repeat to get 1, 1, 1. The first entries of the three rows give the starting list `[0,0,1]`. Subtracting neighbors like this is called **taking differences**. The handshake formula has degree two. After three rounds of differences, only zeros remain.

Why can we check just the first few values? A polynomial of degree at most d reaches zero after d + 1 rounds of differences. The first d + 1 values give the first entry at every level. If those values are integers, addition keeps all future values integral. For negative differences, use [two counts for a signed number](#how-many-ways-can-we-fill-the-boxes). Without a degree bound the first few values cannot determine the future.

### Designing a light in reverse

Ask for two steps off and two steps on, repeating forever. Write 0 for off and 1 for on. `Rem x m` gives the remainder on dividing x by m, `P m` is the predecessor of positive m and `B` acts here as multiplication.

```text
Sum   := [mxy] Rem (A x y) m
Sub   := [mxy] Rem (A y (B (P m) x)) m
Clock := [m] Sweep (Sum m) 0
Ring  := [ml] Sweep (Sub m) (First 0 l) l
Emit  := [mgw] Cons (First 0 w) (g (Ring m w))
Take  := [mrw] r (Emit m) (K Nil) w
```

`Sub m x y` adds m−1 copies of x to y and takes the remainder. This has the same effect as subtracting x from y modulo m. `Ring` makes the last entry a neighbor of the first because the pattern repeats. `Take` collects the first entries of a specified number of rows.

```text
Ring 2 [0,0,1,1] ↝ [0,1,0,1]
Ring 2 [0,1,0,1] ↝ [1,1,1,1]
Ring 2 [1,1,1,1] ↝ [0,0,0,0]
Take 2 3 [0,0,1,1] ↝ [0,0,1]
```

Numbering from zero, row 2 is the last nonzero row. So we need at least degree two. Read the first entries of the first three rows. They give the starting list for handshakes again! Let `Clock` add like `Tick`, keeping only remainders modulo 2 at each step.

```text
Clock 2 [0,0,1] ↝ [0,1,1]
Clock 2 [0,1,1] ↝ [1,0,1]
Clock 2 [1,0,1] ↝ [1,1,1]
Clock 2 [1,1,1] ↝ [0,0,1]
```

The first entry goes through 0, 0, 1, 1 and the entire row returns to its starting point. **The parity of the handshake count gives two steps off and two on.** The three entries store the current value, its next increase and the change in that increase.

Now alternate off and on. Modulo 4, the list `[0,1,2]` gives the remainders of the squares, which alternate as required. What happens modulo 6?

```text
Take 4 3 [0,1] ↝ [0,1,2]
Ring 6 [0,1] ↝ [1,5]
Ring 6 [1,5] ↝ [4,2]
Ring 6 [4,2] ↝ [4,2]
```

The row `[4,2]` can never reach zero. Every polynomial of finite degree must eventually have zero differences. This rules out all polynomials taking integer values on the natural numbers for this particular task. An ordinary SK toggle can still blink the light.

**Try it.** In the [interactive example](https://tertiozhang.github.io/algebra-in-sk/#numbers/differences), choose modulus 2. Both `00001111` and `00010111` light up four times in eight steps. Their least degrees are 4 and 6. Place the first four positions above the last four. The first pattern has one light in every column. The second has 0, 1, 1 and 2. The total alone misses this distinction.

[Why the arrangement determines the degree](../../research/difference_clocks.md) · [Replay the calculations](../../research/difference_clocks.py)

## Can three positions reveal all the brackets?

Keep three numbers in order. We can combine the first two or the last two first. Multiplication gives the same answer either way. Let us write **which two go first** as a program and choose the operation later.

```text
Leaf := 0
Fork := [xybz] b (x b z) (y b z)
L    := Fork (Fork Leaf Leaf) Leaf
R    := Fork Leaf (Fork Leaf Leaf)

L b z ↝ b (b z z) z
R b z ↝ b z (b z z)
```

Here `0 = K I`, so `Leaf b z` hands back z. Think of a `Fork` as a meeting. The two sides work separately and pass their results to b. The programs `L` and `R` describe two meeting orders. With multiplication and three copies of 2 both give 8. A different b can reveal the order.

### Let the program write its own shape

Use 1 for an opening bracket and 0 for a closing bracket. At a meeting, write an opening bracket, write the left side, close the bracket, then write the right side. A single position writes nothing.

```text
Wrap := [xyt] Cons 1 (x (Cons 0 (y t)))
Word := [t] t Wrap I Nil

Word L ↝ [1,1,0,0]
Word R ↝ [1,0,1,0]
```

So `L` writes `(())` and `R` writes `()()`. These brackets record shape. They follow a different reading rule from the expressions `(ab)c` and `a(bc)` with letters. The inputs x and y of `Wrap` are both programs waiting for what comes next. Giving the right continuation to the left program joins everything into one line.

How do we read it back? Start with a card marked `Leaf`. Read from right to left. At a closing bracket, put another `Leaf` on top. At an opening bracket, take the top two cards, put the first one on the left, join them with `Fork` and put the result back.

```text
Push  := Pair Leaf
Glue  := [xyu] Pair (Fork x y) u
Pop   := [xt] t (Glue x)
Step  := [iv] i (K (v Pop)) (Push v)
Parse := [w] Fold Step (Push Nil) w K

Word (Parse [1,1,0,0]) ↝ [1,1,0,0]
Word (Parse [1,0,1,0]) ↝ [1,0,1,0]
```

`Pair` holds the top card and the stack below it. `Fold` works from right to left and `K` picks the top card at the end. Use this reader on balanced words only. For `(())` we first get a stack of three cards, then make two joins. At the second join the left input is already a pair.

### Draw the brackets as triangles

Label the corners of a quadrilateral 0, 1, 2, 3 in order. Take sides 0–1, 1–2 and 2–3 as inputs. Reserve 0–3 for the answer. When two neighboring sides meet, connect their outer endpoints. Combining the first two gives diagonal 0–2. Combining the last two gives 1–3.

Can we record the drawing as one row of numbers? Credit each triangle to its smallest numbered corner. The last two corners always get zero, so we omit them. For each closing bracket `Fans` counts the run of opening brackets immediately before it. `Unfans` turns those counts back into brackets.

```text
Bump   := [xt] Cons (N x) t
Mark   := [il] i (K (l Bump Nil)) (Cons 0 l)
Fans   := Fold Mark Nil
Expand := [xt] x (Cons 1) (Cons 0 t)
Unfans := Fold Expand Nil

Fans (Word L) ↝ [2,0]
Fans (Word R) ↝ [1,1]
Word (Parse (Unfans [2,0])) ↝ [1,1,0,0]
```

With diagonal 0–2 the triangles are 012 and 023, both credited to 0. With diagonal 1–3 they are 013 and 123, credited to 0 and 1. Regrouping once flips one diagonal.

One more input gives one more corner. Four inputs have five groupings. The outer split can put one, two or three inputs on the left, giving 2, 1 and 2 possibilities. Open the [pentagon](https://tertiozhang.github.io/algebra-in-sk/#numbers/catalan) and try all five.

### Hide the brackets and show only the result

Put 0, 0 and 1 at three positions in that order and blanks everywhere else. When `Join` sees a blank it keeps the other side. Two active values use **NAND**, which gives 0 only when both inputs are 1. A card `Lit 0` carrying zero is distinguishable from `Blank`.

```text
Blank := 0
Lit   := [xhe] h x
Nand  := [xy] x (y 0)
Join  := [xy] x ([a] y ([b] Lit (Nand a b)) x) y
Read  := [vh] v h Nil
Both  := [fgvh] f v ([xt] g t ([yu] h (Join x y) u))
Ask   := [tw] t Both Read w K
Test  := Cons (Lit 0) (Cons (Lit 0) (Cons (Lit 1) Nil))
```

`Read` takes a card from the front of the list. `Both` lets the left side consume its cards, then hands the rest to the right side. `Ask` takes the final result.

```text
Ask L Test ↝ Lit (Nand (Nand 0 0) 1) ↝ Lit 0
Ask R Test ↝ Lit (Nand 0 (Nand 0 1)) ↝ Lit 1
```

A 0 tells us that the first two meet first. A 1 tells us that the last two meet first. This describes the three positions after blanks have been removed.

Compare `(((ab)c)d)` and `((a(bc))d)`. Test a, b and d and both show `(ab)d`. Try a, b and c instead and you can see the difference. The information gained from a test depends on where you place its inputs.

**A rule to try.** For four positions, ask abc and bcd, then either abd or acd. This identifies all five groupings. Why the choice? The last test just needs a and d as its outer letters. For longer rows, choose one middle position for every pair of endpoints with room between them. Choosing the next test after seeing earlier answers can save more work.

[Proof and search for three-position tests](../../research/catalan.md) · [Replay the calculations](../../research/catalan.py)

## How can three questions separate eight prime factors?

Start at 1. Multiply by 2 and keep only the remainder after division by 7. We see 1, 2, 4, 1. The first return takes three steps, and we return every three steps after that. Use `Back 3` as a number that answers questions. Give it a step count x and two choices. It picks the first on a return and the second otherwise.

Reuse the [even division test](#does-it-divide-evenly). `Cons` adds an entry at the front of a list, `Nil` is the empty list and `Fold` processes the entries with one operation. These names are local to this section.

```text
Back := [tx] Test x t
Both := [cdxyz] c x (d x y z) z
Mark := [cxt] Cons (c x 1 0) t
Mask := [cl] Fold (Mark c) Nil l
```

`Back 3 6 1 0` expands to `Test 6 3 1 0`. Six steps complete two laps, so we get 1. `Both` takes two operations and returns an operation that requires both returns at once. `Mask` lists the answers.

```text
Back 3 6 1 0 ↝ 1
Back 3 8 1 0 ↝ 0
Mask (Both (Back 3) (Back 4)) [1,2,4,6,12,30] ↝ [0,0,0,0,1,0]
Mask (Back 12) [1,2,4,6,12,30] ↝ [0,0,0,0,1,0]
```

There is a general reason for the identical lists. The numbers divisible by both 3 and 4 are exactly the multiples of 12, their **least common multiple**. For any two positive periods, `Both` lets us ask the combined question directly.

### Remember the first return

8911 is 7 × 19 × 67. When we double and take remainders separately for these three primes, the first returns take 3, 18 and 66 steps respectively. Ask only about step 8910 and all three say yes. The same happens for every base coprime to 8911. A composite number with this property is called a **Carmichael number**.

Try five step counts instead. Each divides the next. Such a list is a **divisibility chain**.

```text
Mask (Back 3)  [1,2,6,18,198] ↝ [0,0,1,1,1]
Mask (Back 18) [1,2,6,18,198] ↝ [0,0,0,1,1]
Mask (Back 66) [1,2,6,18,198] ↝ [0,0,0,0,1]
```

Once a row reaches 1, it stays there. We only need the position of its first 1. Give `When` the successive multipliers. `B` multiplies and `N` adds one. On a hit, return 0. Otherwise pass the product to the remaining operation r and add one to its answer.

```text
Stop := [cx] c x 0 1
Step := [cbrx] c x 0 (N (r (B x b)))
When := [cl] Fold (Step c) (Stop c) l 1
```

Start at position 0 with exponent 1. Multiplying by 2, 3, 3 and 11 takes us through the five exponents above. The last example visits only 1, 2, 4 and 8. With no hit, it returns one past the last position.

```text
When (Back 3)  [2,3,3,11] ↝ 2
When (Back 18) [2,3,3,11] ↝ 3
When (Back 66) [2,3,3,11] ↝ 4
When (Back 5)  [2,2,2]    ↝ 4
```

### Try three exponents that do not divide one another

The eight prime factors of 52,249,191,673,861 are 7, 13, 19, 31, 61, 109, 271 and 541. Keep doubling. Here are their answers in that order.

```text
Mask (Back 3)   [36,60,270] ↝ [1,1,1]
Mask (Back 12)  [36,60,270] ↝ [1,1,0]
Mask (Back 18)  [36,60,270] ↝ [1,0,1]
Mask (Back 5)   [36,60,270] ↝ [0,1,1]
Mask (Back 60)  [36,60,270] ↝ [0,1,0]
Mask (Back 36)  [36,60,270] ↝ [1,0,0]
Mask (Back 135) [36,60,270] ↝ [0,0,1]
Mask (Back 540) [36,60,270] ↝ [0,0,0]
```

Now a 0 can follow a 1. Three questions allow at most eight answer patterns, and we use every one. Only 271 says yes to the third question alone. Three negative answers also identify a prime, 541.

How can we ask before splitting the number? Its greatest common divisor with `2^36 − 1` is 188461, the product of the four primes that say yes to the first question. Use the next two divisors to split each existing group. We go from one group to two, four and eight. Finding the three questions also took work.

The host program computes powers, greatest common divisors and first return times. Given those times, SK runs the divisibility tests, combines them and reads the lists. For this number, no single divisibility chain separates all eight primes at any one fixed coprime base. [Proof and search](../../research/carmichael.md) · [Switch plans](https://tertiozhang.github.io/algebra-in-sk/#numbers/carmichael) · [Replay](../../research/carmichael.py)

## Can one new rule tell two matching systems apart?

Write down 1 through 6. Two numbers are partners if their product leaves remainder 1 when divided by 7. For instance, 2 × 4 = 8, so 2 is paired with 4. A number may be its own partner.

### Find a partner

Reuse [the remainder operation Rem](#eight-beans-in-groups-of-three) and [the three-way choice C](#a-comparison-can-choose-a-computation). `Eq x y` abbreviates `C x y 0 K 0`. It takes the first choice on equality and the second otherwise. `B` multiplies and `N` adds one. Write `Mate n a x` to find a partner y for x such that xy leaves remainder a on division by n.

```text
Hit   := [naxy] Eq (Rem (B x y) n) a
Try   := [hry] h y y (r (N y))
First := [nh] n (Try h) (K 0) 1
Mate  := [nax] First n (Hit n a x)
```

`Hit` tests the product. `Try` returns the current y on success and otherwise asks the remaining computation r to try the next number. `First` tries n times starting at 1. The final `K 0` reports that no partner was found. Our targets run from 1 to n−1, so the last candidate n can never win.

```text
Hit 7 1 2 4 1 0 ↝ 1
Mate 7 1 2 ↝ 4
Mate 7 1 4 ↝ 2
Mate 7 1 6 ↝ 6
Mate 6 1 2 ↝ 0
```

The last line explains why we restrict the inputs. No multiple of 2 leaves remainder 1 on division by 6. From now on, use only residues with no common factor greater than 1 with n. Call them **units**. Choose a unit as the target too. Each unit now has exactly one partner. Asking twice brings us back. At target 1 the partner is called the **multiplicative inverse**.

Modulo 7, the pairs are 2 with 4 and 3 with 5. The numbers 1 and 6 are their own partners. Multiply all six numbers. Each pair contributes a 1, leaving just 1 × 6. The remainder is 6, one short of 7.

### Who is their own partner?

Let `Keep` save every success. `Nil` is the empty list and `Cons` places an entry at the front. `Moves n a b` finds all u for which a × u × u leaves remainder b on division by n. Set a = 1 to find square roots.

```text
Keep  := [hry] h y (Cons y (r (N y))) (r (N y))
All   := [nh] n (Keep h) (K Nil) 1
Move  := [nabu] Hit n b a (B u u)
Moves := [nab] All n (Move n a b)
Roots := [nb] Moves n 1 b
```

```text
Roots 7 1 ↝ [1,6]
Roots 7 2 ↝ [3,4]
Roots 7 3 ↝ Nil
Roots 15 1 ↝ [1,4,11,14]
```

Change the target to 2 modulo 7. Now 3 and 4 are their own partners, since 9 and 16 both leave remainder 2. At target 3 there are no fixed points. The six numbers form three pairs, so their product has the same remainder as 3 × 3 × 3, again 6. One pairing game explains both [Wilson’s theorem and Euler’s criterion](../../research/wilson.md). Modulo 15 the target 1 has four square roots. It matters that 7 was prime.

### Multiply two pairing operations

Fix n. Write Jₐ for `Mate n a` and R for J₁. Giving Jₐ the input 1 recovers a. Now pass two such operations to a third operation.

```text
Join := [jfgx] f (j (g x))

Join (Mate 5 1) (Mate 5 2) (Mate 5 3) 2 ↝ 3
Mate 5 1 2 ↝ 3
```

First find the partner of 2 at target 3, which is 4. The inverse of 4 is still 4. Its partner at target 2 is 3. Multiply the targets themselves and 2 × 3 leaves remainder 1 modulo 5. Using target 1 directly also gives 3.

This works for every unit. Jᵦ sends x to b times the inverse of x. R gives x times the inverse of b. Finally Jₐ gives ab times the inverse of x. So **`Join R Jₐ Jᵦ` and Jₐᵦ agree on every input**. We can use the pairing operations themselves as numbers and multiply them.

### Add the same new operation

Switch to modulus 15. On both sides move horizontally with target 2. Move vertically with target 8 on the left and target 7 on the right. Rename the numbers by matching entries in the same column.

| System | | | | | | | | |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Left | 1 | 2 | 4 | 7 | 8 | 11 | 13 | 14 |
| Right | 1 | 2 | 11 | 4 | 7 | 8 | 14 | 13 |

From 1 on the left we move horizontally to 2 and vertically to 8. On the right we move from 1 to 2 and 7 respectively. All other points match too. Such a one-to-one correspondence preserving both moves is an **isomorphism**.

Now add the very same inversion R on both sides. Starting at 2, invert, move horizontally and invert. The first three lines trace this walk. The next two give the vertical moves.

```text
Mate 15 1 2 ↝ 8
Mate 15 2 8 ↝ 4
Mate 15 1 4 ↝ 4
Mate 15 8 2 ↝ 4
Mate 15 7 2 ↝ 11
Moves 15 2 8 ↝ [2,7,8,13]
Moves 15 2 7 ↝ Nil
```

On the left these three steps always agree with one vertical move. A horizontal pair has product 2 modulo 15. Invert both ends and the product becomes the inverse of 2, which is 8. On the right the vertical target is 7, so the two routes disagree at every point. No choice of names can change this law. The program also checked shorter walks. Counting moves on both sides of the equation, four is the minimum.

The last two lines ask a more restricted question within each system. Can we turn the **horizontal** edges into the **vertical** ones by multiplying every label by one unit u? Each product picks up two factors of u. The left side allows four choices, the right side none. This is distinct from preserving both moves across the systems in the table above.

[Try the diagram](https://tertiozhang.github.io/algebra-in-sk/#numbers/wilson) · [Proof and search](../../research/wilson.md) · [Replay the SK terms](../../research/wilson.py)

## How do we multiply sums of four squares?

Draw four squares with side lengths 1, 2, 0 and 0. The last two are invisible. The total area is 1² + 2² = 5. Write the four numbers as a row `(1,2,0,0)`. Another row `(2,0,3,0)` represents 13. Can we multiply the two rows directly to get a row representing 65?

### A row can receive an operation

Reuse [integers represented by two counts](#what-changes-when-we-allow-subtraction). Here 2 abbreviates `Pair 2 0` and −2 abbreviates `Pair 0 2`. `Neg` exchanges the counts, `Add` adds integers and `ZMul` multiplies them. A negative coordinate records a direction. Use its absolute value for the side length.

```text
Quad := [abcdh] h a b c d
Dot  := [pq] p ([abcd] q ([efgh]
          Add (Add (ZMul a e) (ZMul b f))
              (Add (ZMul c g) (ZMul d h))))
```

Write `(a,b,c,d)` for `Quad a b c d`. It hands all four entries to the visiting operation h. `Dot` multiplies matching entries of two rows and adds the four products. This is their **dot product**. A row dotted with itself gives the total area. In this section N denotes that sum of squares.

We want `Mul` to satisfy N(Mul p q) = N(p) × N(q). Use integer combinations of products taking one entry from each row. Require `(1,0,0,0)` to leave any row unchanged on either side. From these conditions the program found four rearrangements of the second row. `Conj` stands for conjugation. The other three names label positions.

```text
Conj  := [q] q ([abcd] Quad a (Neg b) (Neg c) (Neg d))
East  := [q] q ([abcd] Quad b a d (Neg c))
North := [q] q ([abcd] Quad c (Neg d) a b)
Up    := [q] q ([abcd] Quad d c (Neg b) a)
```

Give `Make` a calculation m and four rearrangements a, b, c and d. Each adjusted row takes a turn in the dot product with the first row. `Rev` exchanges the inputs before multiplying.

```text
Make := [mabcdpq] Quad (m p (a q)) (m p (b q))
                       (m p (c q)) (m p (d q))
Mul  := Make Dot Conj East North Up
Swap := [mpq] m q p
Rev  := Swap Mul
```

### Multiply by hand

The arrow ↝ means we reduce in SK and then read each integer as the difference of its two counts.

```text
Conj  (2,0,3,0) ↝ (2,0,-3,0)
East  (2,0,3,0) ↝ (0,2,0,-3)
North (2,0,3,0) ↝ (3,0,2,0)
Up    (2,0,3,0) ↝ (0,3,0,2)
Mul (1,2,0,0) (2,0,3,0) ↝ (2,4,3,6)
Rev (1,2,0,0) (2,0,3,0) ↝ (2,4,3,-6)
```

The first row is `(1,2,0,0)`, so take the first entry of each adjusted row plus twice its second entry. We get 2, 4, 3 and 6. Check the area, 2² + 4² + 3² + 6² = 65. Reversing the order here changes only the last sign.

Why does the area always come out right? Write the second row as (e,f,g,h) and stack the four rearrangements. Each column has sum of squares e² + f² + g² + h². Any two different columns have dot product zero. For the first two columns we get −ef + fe − gh + hg = 0. Expand the four output squares and all the mixed terms cancel. Each squared entry of the first row is left with one copy of the total area of the second row.

### Is it enough to remember four areas?

```text
Mul (1,0,1,1) (1,1,0,1) ↝ (0,2,2,1)
Rev (1,0,1,1) (1,1,0,1) ↝ (0,0,0,3)
Mul (1,1,1,0) (0,2,1,1) ↝ (-3,3,0,0)
Rev (1,1,1,0) (0,2,1,1) ↝ (-3,1,2,2)
```

The first two lines both compute 3 × 3. Even the sorted input rows look identical, one zero and three ones each. Yet one result splits 9 into 4 + 4 + 1 and the other puts all 9 in one square. For 3 × 6 we get either 9 + 9 or 9 + 1 + 4 + 4.

For total area alone, the original numbers suffice. To predict which four areas come out of another multiplication, sorted side lengths lose information. Keeping the four signed coordinates in order, together with this multiplication, gives the **integer quaternions** with ordinary integral coordinates.

### From fourteen down to seven

The only four square areas adding up to 7 are 4, 1, 1 and 1. Try recovering them from twice the target. The row `(2,3,1,0)` has total area 14. Subtract the nearest multiple of 2 from each entry, getting `(0,1,1,0)`. At a tie give the remainder the sign of the original entry. Use `Conj` to change the last three signs, then multiply.

```text
Conj (0,1,1,0) ↝ (0,-1,-1,0)
Mul (2,3,1,0) (0,-1,-1,0) ↝ (4,-2,-2,-2)
Mul (4,33,1,0) (4,-5,-1,0) ↝ (182,112,0,-28)
Mul (13,8,0,-2) (1,1,0,-1) ↝ (3,21,6,-15)
```

Every entry in the second result is divisible by 2. Divide to get `(2,-1,-1,-1)`. Its area is 7.

The last two lines work toward 79. Start with a row of area 14 × 79. Divide the first product by 14 to get `(13,8,0,-2)`, of area 3 × 79. Divide the next product by 3 to get `(1,7,2,-5)`, of area exactly 79. SK performs the quaternion products. The host program finds the starting row, selects remainders and divides exactly.

For each prime we can descend from a multiple to the prime itself. Then `Mul` combines the representations of prime factors to cover every positive integer. Four zeros cover zero. This is **Lagrange’s four-square theorem**. The [general proof](../../research/four_squares.md) explains why division is exact, why the multiplier decreases and how the program found the multiplication.

[Swap the rows or try a descent](https://tertiozhang.github.io/algebra-in-sk/#numbers/four-squares) · [Replay the reductions](../../research/four_squares.py)

## Can we count twos before adding fractions?

How many times can you halve a number without leaving a remainder? Starting at 12, you reach 6, then 3. Write this count as `V 12`. For a fraction, cancel common factors first. In 12/5 the two factors of 2 are on top. In 5/12 they are on the bottom.

### An operator that counts twos

Here `A` adds, `B` multiplies, `N` adds one and `P` steps back. [DivMod](#how-many-full-bags) passes the quotient `q` and remainder `r` to the next step. `0 = K I` picks the second input and `K` picks the first. Letters in brackets mark inputs. Each name expands into S, K and application by the earlier rules.

```text
Half  := [x] DivMod x 2 K
Rem   := [x] DivMod x 2 0
Count := [gqr] r (K 0) (N (g g q))
Step  := [gx] DivMod x 2 (Count g)
V     := Step Step
```

```text
V 7  ↝ 0
V 12 ↝ 2
V 16 ↝ 4
```

`V 12` passes 6 and 0 to `Count Step`. Remainder 0 leaves `N (V 6)`. Repeat to get `N (N (V 3))`. Now the remainder is 1, so `1 (K 0) (...)` returns 0. The two outer steps give 2. Give `V` only positive integers. We could keep halving zero forever.

### One denominator goes further

Consider `1/1 + 1/2 + 1/3 + 1/4`. Only 4 can be halved twice. Multiply the sum by 4 to get `4 + 2 + 4/3 + 1`. Over a common odd denominator the first three numerators are even and the last is odd. Neither factor of 2 can cancel when we divide back by 4. Check the original sum. It is 25/12.

`Peak a h n` takes `n` numbers starting at `a` with step `2h−1`. Keep the even ones, halve them and count one round. With one number left, `V` finishes the job.

```text
Keep := [ghnqr] N (g g (A q (B r h)) h (Half (r (K n) (N n))))
Loop := [gahn] (P n) (K (DivMod a 2 (Keep g h n))) (V a)
Peak := Loop Loop
```

```text
Peak 1 1 4 ↝ 2
Peak 3 2 4 ↝ 2
Peak 5 1 4 ↝ 3
```

The second line starts with 3, 6, 9, 12. Keep 6 and 12, then halve them to get 3 and 6. Keep 6 and halve it to get 3. We used two rounds and `V 3` adds zero. An odd step makes the numbers alternate between odd and even. After halving the even entries the step is the same again. Each round drops at least one entry, leaving a unique winner. **The reciprocals of two or more consecutive positive integers never add up to an integer.** At least one denominator is even. The winner leaves a factor of 2 in the denominator.

### When all the numbers are odd, look at the midpoint

Take the reciprocals of 1, 3, 5 and 7. No denominator can be halved. Pair the ends and work inward.

`(1/1 + 1/7) + (1/3 + 1/5) = 8/7 + 8/15 = 8 × 22/105`.

Both eights are twice the midpoint, 4. Adding the fractions brings one more factor of 2, making four in all. Now `Row a h n e` uses `n` numbers starting at an odd `a` with step **2h**. Raise each to a positive integer power `e` and take its reciprocal.

```text
Center := [ahn] A a (B (P n) h)
Row    := [ahne] A (V n) (B (Rem e) (V (Center a h n)))
```

```text
Center 1 1 4 ↝ 4
Row 1 1 4 1  ↝ 4
Row 1 1 4 2  ↝ 2
Row 1 1 4 3  ↝ 4
Row 5 1 4 1  ↝ 5
Row 13 1 4 1 ↝ 6
```

`Row 1 1 4 3` expands to `A (V 4) (B (Rem 3) (V 4))`, giving `2 + 1 × 2`. Switch to squares and `Rem 2` returns 0. The midpoint drops out.

| Four numbers | Midpoint | Sum of reciprocals | Twos in the reduced numerator |
| --- | --- | --- | --- |
| 1, 3, 5, 7 | 4 | 176/105 | 4 |
| 5, 7, 9, 11 | 8 | 1888/3465 | 5 |
| 13, 15, 17, 19 | 16 | 16064/62985 | 6 |

**For even powers, count the twos in the length. For odd powers, add the twos in the midpoint.** The same rule works for ordinary powers of these odd numbers. Try adding the first row directly. You get 16. Add the reciprocals and you get 176/105. The answers are far apart, yet both numerators have exactly four factors of 2.

Why can't pairing introduce an unexpected extra factor? The [proof](../../research/harmonic.md) compares the two halves of a sum. SK predicts the count. The page checks it independently by reducing the fraction. Even when the numerator is even, other primes may remain in the denominator.

[Try a different row](https://tertiozhang.github.io/algebra-in-sk/#numbers/harmonic) · [Replay the reductions](../../research/harmonic.py)

## Can we choose before the last number arrives?

Six cards on a table read **0, 0, 0, 1, 1, 1**. Someone else will write a number on a seventh card. Pick exactly four cards whose total you can divide evenly among four people. Each position can be used only once. Can we prepare a program that accepts any seventh number?

### Give every card a position

Number the places from 1 to 7. Equal numbers can occupy different places. `Put i u` puts position i before the positions kept by u. Represent a row of positions by a function waiting for its tail. `I` leaves the tail alone, `Cons i` adds one position in front and `B u w` joins two rows because `B u w t →* u (w t)`. Finally `Out` supplies the empty list `Nil` and puts the mean in front.

```text
Put   := [iu] B (Cons i) u
Out   := [aw] Cons a (w Nil)
Tail  := [t] t 0
Table := [ab] Pair a (Pair b I)
```

`Pair a b` returns the first entry when given `K` and the second when given `0 = K I`. `Table` prepares two choices and `Tail` moves one slot ahead. Below, `A` adds and [DivMod](#how-many-full-bags) passes quotient q and remainder r to the next action. Bracket abstraction expands these names into S and K.

```text
Take  := [cuqwz] z (A c q) (B u w)
Fixed := [cuzxw] z c u
Pick  := [tzwqr] r Tail t K q w z
Gate  := [ptzxw] DivMod x p (Pick t z w)
```

`Gate` waits for a next action z, a number x and its positions w. Move r slots along the table and give the cell `K` to read its action. `Take c u` adds the stored c to the quotient and puts the earlier positions u in front of w. `Fixed` handles a complete group found in advance.

### Average two cards, then average two pairs

Set aside positions 1 and 2 as a pair of mean 0 and positions 4 and 5 as a pair of mean 1. That leaves a 0 at position 3, a 1 at position 6 and the late seventh card. `Early` chooses a card of the same parity as the seventh, so their total splits evenly. `Late` chooses a waiting pair whose mean has the same parity as the new mean. Since the pairs have the same size, averaging their two means gives the mean of all four cards.

```text
Early := Gate 2 (Table (Take 0 (Put 3 I)) (Take 1 (Put 6 I)))
Late  := Gate 2 (Table (Take 0 (Put 1 (Put 2 I))) (Take 1 (Put 4 (Put 5 I))))
Both  := B Early Late
Solve := [x] Both Out x (Put 7 I)
```

```text
Early Out 3 (Put 7 I)       ↝ [2,6,7]
Late Out 2 (Put 6 (Put 7 I)) ↝ [1,1,2,6,7]
Solve 0 ↝ [0,1,2,3,7]
Solve 1 ↝ [1,4,5,6,7]
Solve 2 ↝ [1,4,5,3,7]
Solve 3 ↝ [1,1,2,6,7]
Solve 7 ↝ [2,1,2,6,7]
```

If the seventh card is 3, `Early` picks the 1 at position 6 and passes along mean 2 and positions 6, 7. `Late` picks the pair of zeros at positions 1 and 2, giving `(0+2)/2 = 1`. Check the original cards. `(0+0+1+3)/4 = 1`. In each bracketed answer, the first entry is the mean and the rest are positions.

Why does `Both = B Early Late` run Early first? `Both Out →* Early (Late Out)`. When Early finishes filling in a number and its positions, Late receives them. Change 3 to 7 to keep the positions and raise the mean to 2. Change 3 to 2 and the positions change.

### When can the program ignore the last card?

Suppose we need three cards and the first four read 1, 1, 4, 7. Positions 1, 2 and 3 already add up to 6. The following action saves those positions and their mean of 2, whatever is written on card five.

```text
Solid := Fixed 2 (Put 1 (Put 2 (Put 3 I)))
```

```text
Solid Out 0 (Put 5 I) ↝ [2,1,2,3]
Solid Out 9 (Put 5 I) ↝ [2,1,2,3]
```

**General result.** With `2n−1` cards you can always pick n with an integer mean. One fewer card can fail. Lay down `n−1` zeros and `n−1` ones. Any n cards you can pick have a sum between 1 and `n−1`. Our six cards were exactly this example for n=4.

The general construction first handles prime group sizes, then treats equal-sized groups as new cards. Each new card remembers its old positions. Its mean can enter another calculation while carrying the evidence needed to check the result. The [proof](../../research/integer_mean.md) shows how prime sizes cut down the search and why the order of the factors affects the amount stored.

[Fill in the last card](https://tertiozhang.github.io/algebra-in-sk/#numbers/integer-mean) · [Replay the SK program](../../research/integer_mean.py)

## Can one program pick for two rows?

Two people lay out six cards each. You write the same last number x on both rows. A program sees only x and gives you four positions. Take those cards in **both** rows. Can you always divide each total evenly by four?

```text
        1 2 3 4 5 6 7
A       0 0 0 1 1 1 x
B       2 3 3 2 2 3 x
```

Try x = 2. Take positions **1, 4, 5, 7**. In A the values 0, 1, 1, 2 add up to 4, so the average is 1. In B all four cards show 2, so the average is 2. We can share the choice even when the averages differ. How can this work for every x?

### Pick one card and a pair

Always take position 7. Among the earlier cards choose one of positions 1 and 6. Then choose either the pair 2, 3 or the pair 4, 5. Why these groups? Switching the single card adds 1 in both rows. Switching the pair adds 2 in A and subtracts 2 in B. Those changes differ by exactly 4, so they have the same effect on divisibility by four.

Start at positions 1, 2, 3. Their totals are 0 and 8, both already divisible by four. How many extra ones do we need to balance the last card?

### Write the choice in SK

Use the position builders from the preceding section. With `0 = K I`, `At t 0` takes the first entry and `At t 1` the second. D holds the two single cards and W the two pairs. Brackets such as `[tj]` stand for abstraction over successive inputs t and j. Recall that [DivMod](#how-many-full-bags) passes the quotient and remainder to the next action. Passing `S K` takes just the remainder.

```text
I       := S K K
B       := S (K S) K
Plus    := B S (B B)
Times   := B
Pair    := [abf] f a b
Table   := [ab] Pair a (Pair b I)
Tail    := [t] t 0
At      := [tj] j Tail t K
Nil     := [cz] z
Cons    := [itcz] c i t
Put     := [iu] B (Cons i) u

W       := Table (Put 2 (Put 3 I)) (Put 4 (Put 5 I))
D       := Table (Put 1 I) (Put 6 I)
End     := Put 7 I Nil
Join    := [wdeqr] At d r (At w q e)
Index   := [nuvx] DivMod (Plus u (Times v x)) n (S K)
Twin    := [nhuvwdex] DivMod (Index n u v x) h (Join w d e)
Pick4   := Twin 4 2 0 3 W D End
```

Why use three times x? Three copies of x plus the last card give four copies. The remainder of three times x upon division by four tells us how many extra ones we need. Divide that number by two. The quotient tells us whether to switch the pair, the remainder whether to switch the single card.

```text
Index 4 0 3 2     ⇓  2
Pick4 2           ⇓  Join W D End 1 0
                  ⇓  At D 0 (At W 1 End)
                  ⇓  [1,4,5,7]
```

For instance, 3 × 2 = 6 leaves 2 on division by 4. Dividing 2 by 2 gives quotient 1 and remainder 0. Keep position 1, switch to positions 4 and 5, and append position 7.

| Remainder of x upon division by 4 | Extra ones needed | Positions returned |
|---:|---:|---|
| 0 | 0 | 1, 2, 3, 7 |
| 1 | 3 | 6, 4, 5, 7 |
| 2 | 2 | 1, 4, 5, 7 |
| 3 | 1 | 6, 2, 3, 7 |

**Try it.** Change 2 to 6. Do the positions change? Both totals go up by 4. The same positions work and each average rises by 1.

What if we pick three cards instead? Replace the numbers by their remainders upon division by three. Consider only rows that cannot succeed without the last card. Any two different earlier rows of this kind must use different selectors. The reason has to do with a half turn on a dial. [Proof](../../research/shared_picks.md) · [Change the last card](https://tertiozhang.github.io/algebra-in-sk/#numbers/shared-picks) · [Program](../../research/shared_picks.py)

## How can two short cycles visit every nonzero residue?

Start at 1, keep multiplying by 2 and keep only the remainder on division by 7. The path is **1 → 2 → 4 → 1**. Multiplying by 6 gives **1 → 6 → 1**. The number of steps until the first return to 1 is the **order** of the multiplier. Where can these two actions take us together?

Write each residue as an SK term that selects a position. `Pair a b K` selects a on the left. `Pair a b 0` selects b on the right. Three choices reach eight positions. Put the six nonzero residues in the first six places and repeat the first entry in the remaining places.

```text
Eight := [abcdefgh] Pair (Pair (Pair a b) (Pair c d)) (Pair (Pair e f) (Pair g h))
One   := [t] t K K K
Two   := [t] t K K 0
Three := [t] t K 0 K
Four  := [t] t K 0 0
Five  := [t] t 0 K K
Six   := [t] t 0 K 0
```

One path can read several tables. `Four Read` gives the number 4. `Four Home` gives false because the current position is away from 1. `T t x →* x t` lets x select its own entry in t.

```text
Read  := Eight 1 2 3 4 5 6 1 1
Home  := Eight K 0 0 0 0 0 K K
Twice := T (Eight Two Four Six One Three Five One One)
Minus := T (Eight Six Five Four Three Two One One One)
Twice Four Read ↝ 1
Minus Two Read  ↝ 5
```

Follow the three choices of `Four` through the table for `Twice`. The fourth entry is `One`, which reads back as 1. Ordinary arithmetic gives the same answer. `4 × 2 = 8` leaves remainder 1 on division by 7.

### Give two actions to a third action

`B a b x →* a (b x)` composes two multiplications. `k b` repeats b exactly k times. `Merge` builds the new multiplier `a bᵏ`. It obtains k from the prime factorizations of the two orders.

`Factor q i j` records a prime q that appears i times in one order and j times in the other. When the counts agree and are positive, multiply the running value r by q. `Eq` tests equality and `Fold` applies the actions in the list. Its starting value `I` here represents the number 1. The same `B` can multiply Church numerals and compose actions.

```text
Factor := [qijr] i (K (Eq i j (B q r) r)) r
Weight := Fold I I
Merge  := [dab] B a ((Weight d) b)
Small  := Cons (Factor 2 0 1) (Cons (Factor 3 1 0) Nil)
Both   := Merge Small Twice Minus
At     := [e] e Both One Read
```

```text
Weight Small ↝ 1
At 1 ↝ 5
At 2 ↝ 4
At 3 ↝ 6
At 6 ↝ 1
```

Orders 3 and 2 each have a prime of their own, so `Weight Small` gives 1. Now `Both x →* Twice (Minus x)`. From 1, multiply by 6 and then by 2. This gives 12, which leaves remainder 5. Repeat the action to obtain **1 → 5 → 4 → 6 → 2 → 3 → 1**. A multiplier reaching every nonzero residue modulo a prime is a **primitive root**.

### How can two questions certify a six-step cycle?

We already know step six returns to 1. The possible periods are 1, 2, 3 and 6. Step two reaches 4, ruling out periods 1 and 2. Step three reaches 6, ruling out periods 1 and 3. The first return must occur at step six.

```text
Back  := [uhge] e g u h
Miss  := [fex] f e 0 x
Check := [ufgnl] Back u f g n (Fold (Miss (Back u f g)) K l) 0
Tests := Cons 3 (Cons 2 Nil)
Large := Cons (Factor 2 1 1) (Cons (Factor 3 1 0) (Cons (Factor 5 0 1) Nil))
```

```text
Check One Home Both 6 Tests 1 0  ↝ 1
Check One Home Twice 6 Tests 1 0 ↝ 0
Weight Large ↝ 2
```

`Back` walks e steps and consults `Home`. `Check` verifies the full return and then checks each shorter exponent. `Twice` already returns on step three, giving a verdict of 0.

Now work modulo 31. Multiplication by 6 has order `6 = 2 × 3`, and multiplication by 15 has order `10 = 2 × 5`. The prime 2 occurs once on each side, so `Weight Large` gives 2. The plain product `6 × 15` leaves residue 28 and has period 15. The program uses `6 × 15²`, giving 17 with period 30. Steps 15, 10 and 6 reach 30, 25 and 8 respectively. All three lie away from 1, ruling out every proper divisor of 30.

Given only the two orders, multiply together the primes with **matching positive multiplicities**, including each such prime once. The resulting k makes the order of `a bᵏ` the least common multiple of the two orders. This is the smallest positive exponent that works for every pair of those orders. A specific pair can succeed at a smaller exponent. [General proof](../../research/primitive_roots.md)

[Combine two multipliers](https://tertiozhang.github.io/algebra-in-sk/#numbers/primitive-roots) · [Replay the reductions](../../research/primitive_roots.py)

## How can the same remainder table continue?

Put 2 into `x²+1` to get 5. Division by 5 leaves zero, so 2 is a **root modulo 5**. Now divide by 25. The residues 2, 7, 12, 17 and 22 all reduce to 2 modulo 5. Which ones are still roots? Try just the first two.

### Give the polynomial to the program

Pass from modulus `m=pᵏ` to `pm`, where p is prime and k is at least one. Let a be the starting root. Every candidate has the form `a+tm` with `0≤t<p`. `Lift` takes the polynomial as a function and returns an operator. Give the operator three actions for **all digits, one digit, or no digits**. Below, `Read` reports these outcomes as p+1, 1+t and 0 respectively.

```text
Every := [ayz] a
Empty := [ayz] z
Only  := [tayz] y t
Read  := [pr] r (N p) N 0
Mult  := [pxy] Rem (B x y) p
Sub   := [pxy] Rem (A y (B (P p) x)) p
Pick  := [piud] d (K (Only (Mult p (i d) (Sub p u 0)))) (u (K Empty) Every)
Line  := [piuv] Pick p i u (Sub p u v)
```

`Mult p x y` gives the remainder of the product. `Sub p x y` gives the remainder of `y−x`. The input `i` looks up a multiplicative inverse modulo p. For instance, the inverse of 2 modulo 5 is 3 because `2×3` leaves remainder 1. `Line` takes the first two readings u and v. `Pick` uses their difference d to select an action. `N` adds one, `P` steps back, `A` adds and `B` multiplies Church numerals.

```text
Sample := [pmfx] Rem (DivMod (f x) m K) p
Lift   := [pmifa] Line p i (Sample p m f a) (Sample p m f (A a m))
Square := [x] B x x
Plus   := B N Square
Tail   := [t] t 0
Look   := [lx] x Tail l K
Inv    := Look (Pair 0 (Pair 1 (Pair 3 (Pair 2 (Pair 4 I)))))
```

`DivMod n m K` takes the quotient. Since a is a root, both `f(a)` and `f(a+m)` divide exactly by m. `Sample` divides by m and takes the quotient modulo p. `Square` squares its input and `Plus` adds one to its square. `Inv` stores the inverses of 1, 2, 3 and 4 modulo 5, in order 1, 3, 2 and 4.

```text
Sample 5 5 Plus 2 ↝ 1
Sample 5 5 Plus 7 ↝ 0
Read 5 (Lift 5 5 Inv Plus 2)   ↝ 2
Read 5 (Lift 5 5 Inv Plus 3)   ↝ 4
Read 2 (Lift 2 2 I Square 0)   ↝ 3
Read 2 (Lift 2 4 I Square 2)   ↝ 0
Read 2 (Lift 2 4 I Square 0)   ↝ 3
```

For `Plus`, the readings at 2 and 7 are 1 and 0 because `5÷5=1` and `50÷5=10`. Going from 1 to 0 modulo 5 amounts to adding 4. All five candidates follow this same step, giving **1, 0, 4, 3, 2**. Only the second entry is zero. Its digit is 1 and the lifted root is `2+1×5=7`. The operator returns `Only 1`, which `Read` displays as 2.

Why does the step stay the same? Expand each power of `a+tm` in the polynomial. Every term with two factors of m is divisible by pm. What survives is a constant plus a multiple of t. Each step therefore adds the same number modulo p.

Try squaring. From 0 modulo 2, both 0 and 2 are roots modulo 4. From 2 modulo 4, the squares of 2 and 6 both leave remainder 4 modulo 8, so this branch stops. From 0 modulo 4, both 0 and 4 still work.

### Can eight positions stop independently?

Now suppose all we know is a table. An integer-coefficient polynomial H gives remainder zero modulo 8 at every integer input. Modulo 16 its output can be 0 or 8. Record these as 0 and 1, with 1 meaning that the root stops.

```text
Xor      := [ab] a (b 0 K) b
Complete := [abcdefh] h a b c d e f (Xor a (Xor c e)) (Xor b (Xor d f))
AtSix    := [abcdefgh] g
AtSeven  := [abcdefgh] h
```

`K` represents true and `0=K I` represents false. `Xor` gives true when its two inputs differ. `Complete` takes six Boolean choices for positions 0 through 5 and returns a table with eight entries. To fill in positions 6 and 7, group positions 0, 2, 4, 6 together. An even number of them must be true. The same holds for 1, 3, 5, 7. Three entries in each group are already known, which determines the fourth.

```text
Table := Complete 0 0 0 0 0 K
```

```text
Table AtSix 1 0   ↝ 0
Table AtSeven 1 0 ↝ 1
```

Among the first six positions only 5 stops, so 7 must stop too. One polynomial realizing this table is `H(x)=x(x−1)(x−2)(x−3)(x−4)`. At each of 0 through 4 the product has a zero factor. At 5, 6 and 7 it gives 120, 720 and 2520, with remainders **8, 0, 8** modulo 16. The table repeats when the input increases by eight. Both candidates above each old root therefore lift together or stop together.

As H ranges over integer-coefficient polynomials, the first six entries can be chosen freely. Each choice has a polynomial witness, giving `2⁶=64` continuations. Fixing the polynomial selects one particular continuation. [General proof](../../research/root_lifts.md)

[Toggle six positions and see the corresponding polynomial](https://tertiozhang.github.io/algebra-in-sk/#numbers/root-lifts) · [Replay the reductions](../../research/root_lifts.py)

## Which heap plays like this game?

Two players take turns. Choose one heap and remove at least one counter. Whoever has no move loses. Start with two heaps of two. Whatever the first player takes, the second can take the same amount from the other heap and eventually take the last counter. Something stronger is true. Even with another game on the table, removing the matching pair preserves who can win.

Give each position an SK name. Its contents are the list of positions reachable in one move. `End` is the empty list and `Pre x t` adds a choice x to the front of a list t. Applying a list to c and z combines its entries using c, with z at the end. As before, `[x]` eliminates a variable in favor of S and K, `I = S K K`, and the successor is `N = S B` with `B = S (K S) K`.

```text
End := K I
Pre := [xtcz] c x (t c z)
Grow := [g] Pre g g
Heap := [n] n Grow End
Path := Pre (Pre End End) End
```

`Heap 0` expands to `End`. `Heap 1` expands to `Pre End End`, with just one move to the empty heap. To build `Heap 2`, `Grow` adds the entire one-counter game to its existing list of moves. You can now leave 1 or 0. `Path` gives a forced path of two moves, with exactly one choice at each step.

`Join g h` puts two games side by side. Each turn changes just one of them. `Lose g` asks whether the player to move must lose against perfect play. It returns true at the end. A single move that leaves the opponent a losing game makes it return false. `Probe g n` places a heap of n beside g and asks whether the combined position is losing. `Rank` tries these questions from zero upwards and returns the first n that answers true.

```text
Joint := [rghcz] g ([ut] c (r r u h) t) (h ([vt] c (r r g v) t) z)
Join := Joint Joint
Outcome := [rg] g ([ut] r r u End t) K
Lose := Outcome Outcome
Probe := [gn] Lose (Join g (Heap n))
Seek := [rgn] Probe g n n (r r g (N n))
Rank := [g] Seek Seek g 0
Moves := [g] g (K N) 0
```

`Joint` lists the moves on the left while keeping the right, followed by the moves on the right while keeping the left. The expression `r r` applies the same rule again after a move. `Moves` simply counts the immediate choices.

```text
Moves End ↝ 0
Moves Path ↝ 1
Rank End ↝ 0
Rank Path ↝ 0
Rank (Join (Heap 2) (Heap 2)) ↝ 0
Rank (Join (Heap 1) (Heap 2)) ↝ 3
Rank (Join (Heap 1) (Heap 3)) ↝ 2
```

The empty game and the two-move path offer different numbers of moves. Both can replace an empty heap beside any other game without changing who can win. Now put heaps of 1 and 2 together. A move can leave a position equivalent to heap 2, heap 1 or the empty heap. Count upwards from zero. **The first missing size is 3.** This rule also works for other finite games in which the two players have the same moves, play must end, and a player with no move loses.

Try a different question. On the first move, select one offered heap to put beside the starting game, then hand the turn to the other player. You can pass them a losing position exactly when the matching heap is on offer.

```text
Menu := [lgcz] l ([nt] c (Join g (Heap n)) t) z
Hit := [lg] Lose (Menu l g) End K
High := Pre 2 (Pre 3 End)
Odd := Pre 1 (Pre 3 End)
```

Suppose the possibilities are 0, 1, 2 and 3. First offer heaps 2 and 3. Then, in a separate game, offer heaps 1 and 3. Read true as 1 and false as 0.

```text
Hit High (Heap 2) 1 0 ↝ 1
Hit Odd (Heap 2) 1 0 ↝ 0
Hit High (Join (Heap 1) (Heap 2)) 1 0 ↝ 1
Hit Odd (Join (Heap 1) (Heap 2)) 1 0 ↝ 1
```

“Yes, no” identifies 2. “Yes, yes” identifies 3. Adding one fixed game can single out just one value per question and needs three questions in the worst case. An opening choice needs only two. This counts win-or-lose observations. Each observation has its own SK computation cost.

[Choose a game and its opening offers](https://tertiozhang.github.io/algebra-in-sk/#numbers/heap-probes) · [General proof and query bounds](../../research/heap_probes.md) · [Replay the reductions](../../research/heap_probes.py)

## Can the distances identify the ruler?

Draw six marks on a strip of paper. Write down the distance between each pair, including repeated values. Then erase the marks. You can slide the strip or turn it around without changing your list. Could two genuinely different strips also have the same list?

Here are two sets of mark positions. Both start at 0 and end at 11.

| Ruler A | Ruler B |
| --- | --- |
| 0, 1, 2, 6, 8, 11 | 0, 1, 6, 7, 9, 11 |

To give a ruler to an SK operation, let it answer two requests. `K` selects whether the current position is marked. `Right` selects the rest of the ruler. Each cell holds its current answer and its tail in a `Pair`. The blank end keeps returning false however far you look. Here `0 = K I` doubles as false, `I = S K K`, and `[x]` binds an input using the bracket rules from earlier. A number iterates a function, so `3 Gap` adds three empty positions.

```text
Pair := [abh] h a b
Right := S K
Tail := [t] t Right
At := [nt] n Tail t K
BlankStep := [gh] h 0 (g g)
Blank := BlankStep BlankStep
Ink := Pair K
Gap := Pair 0
RulerA := Ink (Ink (Ink (3 Gap (Ink (Gap (Ink (2 Gap (Ink Blank))))))))
RulerB := Ink (Ink (4 Gap (Ink (Ink (Gap (Ink (Gap (Ink Blank))))))))
```

To measure a distance d, line up the ruler with a copy shifted by d. Keep each position marked on both. `Overlap` returns those starts as a new ruler. `Count n` scans the first n positions, using the successor `N` once for each mark.

```text
Zip := [gruh] h (r K (u K) 0) (g g (Tail r) (Tail u))
Meet := Zip Zip
Overlap := [dr] Meet r (d Tail r)
Step := [fr] r K N I (f (Tail r))
Count := [n] n Step (K 0)
```

On A the pairs one unit apart start at 0 and 1. On B they start at 0 and 6. Counting hides that difference. Apply `Overlap 1` a second time before counting. Two adjacent starts mean that three consecutive positions were marked on the original ruler.

```text
Count 12 RulerA ↝ 6
Count 12 (Overlap 1 RulerA) ↝ 2
Count 12 (Overlap 1 RulerB) ↝ 2
Count 12 (Overlap 1 (Overlap 1 RulerA)) ↝ 1
Count 12 (Overlap 1 (Overlap 1 RulerB)) ↝ 0
```

All fifteen distances, sorted, read `1, 1, 2, 2, 3, 4, 5, 5, 6, 6, 7, 8, 9, 10, 11` on either ruler. The extra observation finds three consecutive marks on A and none on B. Turning a ruler around preserves the existence of three consecutive marks, so the two shapes genuinely differ.

There is another observation that works with the distance list for **every finite integer ruler**. At each offset from one end, inspect the two mirror positions together. At offset 3 on a ruler of width 11 these are positions 3 and 8. `Bit` reads a mark as the number zero or one. `A` in the definition of `Ends` is ordinary addition.

```text
Bit := [nr] At n r I 0
Ends := [ijr] A (Bit i r) (Bit j r)
Ends 3 8 RulerA ↝ 1
Ends 3 8 RulerB ↝ 0
```

Only ruler A has a mark at one of these two positions. For an even width, the middle position is read twice. The complete collection of such sums, together with the distance list, determines every mark up to reversal. The proof shows how to reconstruct them. A particular pair may need only one of the extra observations.

[Compare the marks, pairs and end readings](https://tertiozhang.github.io/algebra-in-sk/#numbers/rulers) · [Proof and reconstruction](../../research/ruler_distances.md) · [Replay the SK operators](../../research/ruler_distances.py)

## Which additions fit in one row of carries?

You may take steps of 4, 9, 10 or 15, as often as you like, starting at zero. To decide whether you can reach 6, you could try smaller sums. To answer the question for arbitrarily large numbers, four starting values suffice.

| Remainder after division by 4 | First reachable number | Later numbers in the row |
| --- | ---: | --- |
| 0 | 0 | 4, 8, 12, … |
| 1 | 9 | 13, 17, 21, … |
| 2 | 10 | 14, 18, 22, … |
| 3 | 15 | 19, 23, 27, … |

For example, 6 has remainder 2 and falls below that row’s start, 10. It is a gap. The number 19 belongs to row 3, one step of 4 beyond its start, 15. Write it as the pair `(3,1)`. The first number chooses a row and the second counts steps of 4 beyond its start.

Cover up the four starts and look at **the rule for adding**. Add the start of row 1, namely 9, to each row’s start. The result lands in the next row. Record how many whole steps of 4 it goes beyond the new start. These carries, starting at row 0, are `0, 2, 1, 6`. For example, `9+9=10+2×4`, and the last addition is `9+15=0+6×4`.

Turn the carry row into an SK term that you can read cyclically. We use `I=S K K`, `B=S (K S) K`, `0=K I`, and the earlier addition `A`, predecessor `P` and remainder `Rem`. `Pair` passes one value and its tail to a reader. Brackets bind inputs using the earlier SK abstraction rules.

```text
Pair := [abh] h a b
Tail := [t] t (S K)
Loop := [xg] g (x x g)
Cycle := Loop Loop
Ring := Cycle ([t] Pair 0 (Pair 2 (Pair 1 (Pair 6 t))))
Step := [gr] A (r K) (g (Tail r))
Prefix := [nr] n Step (K 0) r
Window := [ijr] Prefix i (j Tail r)
Sub := [ab] b P a
Carry := [ijr] Sub (Window i j r) (Prefix i r)
```

`Prefix` sums entries from the current position. `Window i j` walks past j entries and sums the next i. The ring can supply entries indefinitely. Each question here reads only finitely many.

```text
Prefix 4 Ring ↝ 9
Window 2 2 Ring ↝ 7
Carry 2 2 Ring ↝ 5
Carry 1 2 Ring ↝ 1
```

Why does the difference between two sums give a carry? Add 9 twice. From row 0 the two carries total `0+2`. From row 2 they total `1+6`. Both journeys add the same 18. The five extra whole turns on the second journey give the carry when adding the two row-2 starts. Indeed `10+10=0+5×4`. The same comparison works for any two rows.

One trip around the ring produces nine whole turns, so the row-1 start is 9. During the first i steps you add i copies of 9. Subtract the whole turns already counted to recover the start of row i. `Base` does this calculation. `Join` adds two positions and returns another position that can itself be added. `Value` reads the final position as an ordinary number.

```text
Base := [mir] Sub (B i (Prefix m r)) (B m (Prefix i r))
Join := [mrxyh] x ([iq] y ([jt] h (Rem (A i j) m) (A q (A t (Carry i j r)))))
Value := [mrx] x ([iq] A (Base m i r) (B m q))
Base 4 2 Ring ↝ 10
Join 4 Ring (Pair 1 0) (Pair 2 0) K ↝ 3
Join 4 Ring (Pair 1 0) (Pair 2 0) 0 ↝ 1
Value 4 Ring (Join 4 Ring (Pair 1 0) (Pair 2 0)) ↝ 19
```

Here `Join` returns 3 and 1, meaning `15+1×4=19`. The step sizes 4, 6 and 9 also give four rows, with carries `0, 3, 0, 6`. Give this new ring to the same operators.

```text
Other := Cycle ([t] Pair 0 (Pair 3 (Pair 0 (Pair 6 t))))
Base 4 2 Other ↝ 6
Carry 1 2 Other ↝ 0
Value 4 Other (Join 4 Other (Pair 1 0) (Pair 2 0)) ↝ 15
```

Both step sets have last gap 11. Pair the numbers from 0 through 11 from the ends inward: (0,11), (1,10), (2,9), (3,8), (4,7), (5,6). At most one number in each pair is reachable, since their sum would otherwise reach 11. For the first step set, both 5 and 6 are gaps, so five of the twelve numbers are reachable. For the second, 6 is reachable, giving one reachable number per pair and six overall.

**You can test the half-count by reading the carry ring backwards.** For the second set, reversing [0,3,0,6] gives [6,0,3,0]. Starting one place later gives back [0,3,0,6]. No starting place brings the reversed [0,2,1,6] back to its original order. This works for every step set with finitely many gaps and at least one gap. `Eq` is the earlier equality test on two numbers. `Back` reverses one period, `Match` compares m entries, and `Scan` tries each starting place.

```text
BackStep := [gua] g (Tail u) (Pair (u K) a)
Back := [mu] m BackStep 0 u I
SameStep := [gxy] Eq (x K) (y K) (g (Tail x) (Tail y)) 0
Match := [m] m SameStep (K (K K))
ScanStep := [fgu] f u K (g (Tail u))
Scan := [mfu] m (ScanStep f) (K 0) u
Sym := [mr] Scan m (Match m (Back m r)) r
Sym 4 Ring 1 0 ↝ 0
Sym 4 Other 1 0 ↝ 1
```

[Why reflection of the carry ring detects every missing mirror partner](../../research/semigroup_carries.md)

[Change the steps and try the carry rule](https://tertiozhang.github.io/algebra-in-sk/#numbers/semigroup-carries) · [Replay the SK operators](../../research/semigroup_carries.py)

## If two hook lengths are missing, which others must be missing?

Draw three cells in the top row, with one cell in each of the next two rows, aligned at the left. A cell’s **hook** consists of that cell, the cells to its right in the same row and the cells below it in the same column. Write the hook length inside each cell.

```text
5  2  1
2
1
```

The upper-left hook has five cells. The diagram avoids 3 and 4, so it answers a question about all diagrams: forbidding 3 and 4 still allows a hook of length 5. Could we do the same with 7? We will get an answer for every target.

Start with the stream of counts from [forward steps](#what-if-we-can-only-move-forwards). At position n it counts the ways to make n from the chosen lengths. `Unit` starts at one way to make zero. `Allow d` permits another step size d any number of times. As in the [ruler lesson](#can-the-distances-identify-the-ruler), a row of marks is an SK term that hands its first mark and the remaining stream to a reader. `At` reads a position starting at 0. `K` marks an occupied position and `0 = K I` marks an empty one. `Positive` turns any nonzero count into an occupied mark.

```text
Ways := Allow 4 (Allow 3 Unit)
Positive := [n] n (K K) 0
Positive (At 5 Ways) 1 0 ↝ 0
Positive (At 7 Ways) 1 0 ↝ 1
```

The lengths down the first column determine the whole diagram. In our example they are 5, 2, 1. The first of these counts the two cells below, so its row has 5−2 = 3 cells. The next counts one below, giving 2−1 = 1. The last gives 1. We can store just the three marks at positions 1, 2 and 5.

Here is how to build those marks for a target of 5. The reachable sums *below* 5 are 0, 3 and 4. Subtract them from 5 to get 5, 2 and 1. For any target h that cannot itself be made, reversing the first h flags of the stream in this way gives a diagram with the desired hook. `Push` places the current flag at the front of a growing stream. `Witness` leaves position zero empty. `Blank` is the all-empty ruler.

```text
Push := [grv] g (Tail r) (Pair (Positive (r K)) v)
Witness := [hr] Pair 0 (h Push (K I) r Blank)
Diagram := Witness 5 Ways
At 0 Diagram 1 0 ↝ 0
At 1 Diagram 1 0 ↝ 1
At 2 Diagram 1 0 ↝ 1
At 3 Diagram 1 0 ↝ 0
At 4 Diagram 1 0 ↝ 0
At 5 Diagram 1 0 ↝ 1
```

To see a hook of length d, find a mark at x and an empty position at x−d ≥ 0. Take d = 2: marks at 2 and 5 have empty positions at 0 and 3. These are the two cells labelled 2. Take d = 3: the only mark far enough along is 5, and 5−3 = 2 is occupied. Thus there are no cells labelled 3. `Hits` counts marks on the shifted ruler and subtracts those that overlap marks on the original. Give it a scan width n covering the diagram’s marks. The result of `Witness` goes straight into this second SK operator.

```text
Hits := [ndr] Sub (Count n (d Tail r)) (Count n (Overlap d r))
Hits 6 2 Diagram ↝ 2
Hits 6 3 Diagram ↝ 0
Hits 6 4 Diagram ↝ 0
Hits 6 5 Diagram ↝ 1
```

**Every sum of forbidden lengths must also be missing.** If a diagram avoids 3 and 4, you can move a mark back by either length whenever the result is nonnegative and still land on a mark. Moving back by 7 is just moving by 3, then by 4. This is why a 7-hook is impossible. For every positive target outside those sums, `Witness` gives a counterexample. In particular, adding 7 to the list of forbidden lengths changes nothing. Adding 5 removes the diagram we just built.

There are exactly five diagrams avoiding 3 and 4, including the empty one. The only possible first-column marks are 1, 2 and 5. Choosing 5 forces both 2 and 1. Without 5 you can choose each of 1 and 2 independently, giving four more diagrams. Forbidding 4 and 6 behaves differently: every odd target is outside their sums, so diagrams with arbitrarily large odd hooks exist. In general the family is finite exactly when the forbidden lengths have greatest common divisor 1.

[Choose forbidden lengths and inspect a witness](https://tertiozhang.github.io/algebra-in-sk/#numbers/core-hooks) · [Proof of the hook rule and the finite/infinite distinction](../../research/core_hooks.md)

## Can three numbers hide behind the same sum and product?

Suppose three positive whole numbers add up to 13 and multiply to 36. **1, 6, 6** fits. So does **2, 2, 9**. Rearranging a triple counts as the same answer. Can we make the two answers ourselves?

`Trip` hands three numbers to any reader. `A` adds Church numerals, `N` adds one, and `B` multiplies two Church numerals. Brackets bind the inputs of an SK expression. `Forge u t` starts with a positive number u and a positive distance t. It makes three evenly spaced numbers u, z = u+t, v = z+t. The operator `Turn` uses each number once on either side and hands both resulting triples to a reader.

```text
Trip := [abch] h a b c
Double := [a] A a a
Treble := [a] A a (Double a)
Turn := [uvzh] h (Trip u (Double v) (Treble z)) (Trip (Double u) (Treble v) z)
Place := [utz] Turn u (A z t) z
Forge := [ut] Place u t (A u t)
Left := Forge 1 1 K
Right := Forge 1 1 0
```

`K` selects the first triple. The selector `0 = K I` picks the second. For u = t = 1, the three starting numbers are 1, 2 and 3. Inside the first triple, the three multipliers are 1, 3 and 2 in that order. Inside the second they are 2, 1 and 3. Each product uses precisely the same six factors.

```text
Left ([abc] a) ↝ 1
Left ([abc] b) ↝ 6
Left ([abc] c) ↝ 6
Right ([abc] a) ↝ 2
Right ([abc] b) ↝ 9
Right ([abc] c) ↝ 2
```

The first triple sums to u+2v+3z. The second sums to 2u+3v+z. The totals agree because u+v = 2z. In the first triple, u is the smallest entry. All three entries in the second exceed u. This proves the two triples really are different for all positive u and t.

**One extra measurement separates the two.** Picture each triple as the three side lengths of a box. `Volume` multiplies its sides. `Grow` adds one to every side and returns another box. Feed that box into `Volume` just as before.

```text
Volume := [x] x ([abc] B a (B b c))
Grow := [x] x ([abc] Trip (N a) (N b) (N c))
Volume Left ↝ 36
Volume Right ↝ 36
Volume (Grow Left) ↝ 98
Volume (Grow Right) ↝ 90
```

For the first box the new volume is 2 × 7 × 7. For the second it is 3 × 10 × 3. This extra reading always distinguishes different triples that shared a sum and product. When (a+1)(b+1)(c+1) is expanded, the new information is ab+bc+ca. Together with the sum and product, that determines all three sides, up to order.

**Which sums can have twins?** In this construction the sum is 6u+7t. To make 43, take u = 6 and t = 1. The triples are (6,16,21) and (12,24,7). We can do this for *every sum from 43 onward*. Divide one less than the sum by 6 to get a quotient q and remainder r. Take t = r+1 and u = q−t. Now t is between 1 and 6 and q is at least 7, so both inputs are positive. `DivMod` hands its quotient and remainder to `Split`, `P` takes one step back, and `Sub` subtracts down to zero.

```text
Pick := [qt] Forge (Sub q t) t
Split := [qr] Pick q (N r)
Auto := [n] DivMod (P n) 6 Split
Auto 43 K ([abc] a) ↝ 6
Auto 43 K ([abc] b) ↝ 16
Auto 43 K ([abc] c) ↝ 21
```

Below 43 we can list all triples without counting any reordering. The exact answer is **13, 14, 16, 17 and every sum from 19 onward**. At each such sum at least one product has two answers. For example, the construction 6u+7t misses 14, yet (1,5,8) and (2,2,10) both give 40. The complete SK program keeps a checked answer for these small exceptions and uses the formula for larger sums.

[Try a sum, then grow both boxes](https://tertiozhang.github.io/algebra-in-sk/#numbers/triple-products) · [Proof, finite certificates and reconstruction](../../research/triple_products.md)

## Can these paths share a tree?

Imagine a fork at every step. A path is a string of left and right moves starting at the root. We want lengths **3, 1, 3**. Once a path has been chosen, no other chosen path may begin with it. This lets a reader recognize an endpoint without looking at the next move.

A path can itself be an SK program. Give it two actions and an initial value x. `Root` returns x. `Left p` runs p and then does the left action once more. `Right` appends the right action. Here `N` adds one and `Double` doubles a number. Brackets bind the inputs.

```text
Root := [lrx] x
Left := [plrx] l (p l r x)
Right := [plrx] r (p l r x)
Route := Right (Left (Left Root))
Route N Double 1 ↝ 6
Route Double N 1 ↝ 5
```

The first reading does 1 → 2 → 3 → 6. Exchange just the two actions and the same path does 1 → 2 → 4 → 5.

Give the three requests the paths **LLL, R, LLR**. They fit, even if requests arrive one at a time. After LLL, the unused branches are LLR, LR and R. For the request of length 1 the first two are too deep. Set them aside and assign R. The saved LLR fits the third request.

Now require the paths to appear **from left to right in the same order as the requests**. The path of length 1 must be L or R. If it is L there is no room before it. If it is R there is no room after it. Trying different paths of length 3 cannot fix this. Swap the order of the requests to 1, 3, 3 and L, RLL, RLR work.

`Pack` takes a rule, the requested lengths, a reader for the successful list of paths, and a value to return on failure. `Keep` adds a skipped branch back to the list using `Cons`. `Drop` skips it permanently: `0 a b` returns b. `Nil` is the empty list. In the last line the reader runs the third returned path directly.

```text
Keep := Cons
Drop := 0
Need := Cons 3 (Cons 1 (Cons 3 Nil))
Yes := K 1
Head := [u] u K 0
TailList := [u] u (S K) Nil
Third := [u] Head (TailList (TailList u))
Pack Keep Need Yes 0 ↝ 1
Pack Drop Need Yes 0 ↝ 0
Pack Keep Need ([u] Third u N Double 1) 0 ↝ 6
```

**How much space does a path use?** L or R occupies half the tree. A path of length 2 occupies one quarter. At length d the share is 1/2ᵈ. When left-to-right order is optional, the shares can always be allocated if their sum is at most one. With order fixed, even 1/8 + 1/2 + 1/8 = 3/4 can fail. If the sum is at most one half, every order works. Requests of lengths D, 1, D show how sharp this is: as D grows their total approaches one half, but the middle path still leaves no room on both sides.

<details>
<summary>The SK definition of Pack</summary>

A free branch is a pair containing its depth b and its path p. `Desc` splits it into left and right children and saves the right child. `Take` takes a request of depth d from the first suitably shallow branch. The rule m is called precisely when a branch was skipped. `Fold` walks the finite request list, and `Sub` is subtraction stopped at zero.

```text
Start := Cons (Pair 0 Root) Nil
Stop := [bpfy] y p f
Desc := [gbpfy] g (N b) (Left p) (Cons (Pair (N b) (Right p)) f) y
Walk := [gmdfyn] f ([at] a ([bp] Sub b d (K (g g m d t ([wv] y w (m a v)) n))
    (Sub d b Desc Stop b p t y))) n
Take := Walk Walk
Done := [fyn] y Nil
More := [mdgfyn] Take m d f ([wv] g v ([q] y (Cons w q)) n) n
Pack := [mq] Fold (More m) Done q Start
```

</details>

[Change the order and run the paths](https://tertiozhang.github.io/algebra-in-sk/#numbers/prefix-paths) · [Proof of both tests and the sharp finite-depth bound](../../research/prefix_paths.md)

## Can a fair coin choose among three?

Four equally likely records are possible after two independent fair tosses. Give HH to 0, HT to 1, and TH to 2. When TT comes up, try again. For example, TT followed by HT gives 1.

Write `H u` or `T u` for a toss followed by the rest of the record u. `Nil` marks the end of the available input. `Branch p q w` passes the rest to p for heads and to q for tails. On empty input it gives w. `Draw` uses this operation twice. Its three handlers a, b, c correspond to the three successful pairs. The fourth branch returns to the same rule. `One` gives its reader h both the chosen digit and the unused tosses. Here the reader `K` keeps the digit, and we choose the number 3 as the marker for needing more input.

```text
H := Cons K
T := Cons (K I)
Branch := [pqwu] u ([it] i p q t) w
Round := [gabcw] Branch (Branch a b w) (Branch c (g g a b c w) w) w
Draw := Round Round
One := [hw] Draw (h 0) (h 1) (h 2) w
One K 3 (T (T (H (T Nil)))) ↝ 1
One K 3 (T (T Nil)) ↝ 3
```

Why are the three digits equally likely? On each attempt each digit gets the same chance. For any particular digit the chance of getting it on the first attempt is 1/4, on the second it is 1/16, on the third it is 1/64, and so on. These shares add to exactly one third. The chance of still waiting after r attempts is 1/4ʳ, which shrinks to zero. The endless record TTTT… keeps asking for tosses forever.

**A fixed deadline changes the answer.** With at most four tosses there are 16 equally likely complete records. Count even the unused tosses after an early decision. You cannot divide 16 records into three equal groups. The same obstruction holds for any deadline k because no power of two is divisible by three.

**Tosses left over can run another computation.** On HHTT the first draw reads HH. `Peek` looks at the next toss and returns 1 for tails. `Twice` instead sends the untouched suffix into a second draw. On HTTH it returns the pair (1,2). On HHTT the second draw still needs input.

```text
Tape := H (H (T (T Nil)))
Peek := [nt] Branch (K 0) (K 1) 2 t
One Peek 3 Tape ↝ 1
Twice := [hw] One ([x] One ([y] h (Pair x y)) w) w
FirstDigit := [pt] p K
SecondDigit := [pt] p (K I)
Twice FirstDigit 3 (H (T (T (H Nil)))) ↝ 1
Twice SecondDigit 3 (H (T (T (H Nil)))) ↝ 2
Twice FirstDigit 3 Tape ↝ 3
```

Suppose we want two independent digits. We can also choose one entry directly from a three-by-three table. At four tosses, 16 equally likely records are available. In H-before-T order, give the first nine one pair each. Extend the remaining seven in both directions. That gives 14 records at five tosses. Assign nine again. Extend the remaining five to get ten at six tosses. Assign nine and restart on the last one. The same rule now repeats. Every pair has an equal share at each assignment, and the chance of restarting an entire block is just 1/64.

A single digit takes **8/3 tosses on average**. Two separate draws take **16/3**, while the joint draw takes **14/3**. Both give each pair probability 1/9. The reason the saving is possible is visible on HHTT. Its last two tosses force the separate method to retry. The joint method can already use the whole four-toss record for the pair (1,0). These averages count tosses read from the supplied input. The two SK reduction rules themselves make deterministic choices at every step.

[Try both methods on the same tosses](https://tertiozhang.github.io/algebra-in-sk/#numbers/fair-draws) · [Why both expected costs are optimal for their respective single draws](../../research/fair_draws.md)

## Can the lamps tell you which buttons were pressed?

Line up six dark lamps. Button 2 flips lamps 2, 4 and 6. Button 3 flips lamps 3 and 6. Press both and only 2, 3 and 4 stay lit. If someone hands you that final row, can you work out which buttons were pressed an odd number of times?

`On` and `Off` are selectors. A row is a list of them. `Cell f v` applies f to its first lamp and gives the tail to v. `Copy` leaves that lamp alone and `Flip` reverses it. `Pulse w` copies w lamps, flips one, then repeats. So `Pulse 1` on the suffix just after lamp 2 copies lamp 3, flips lamp 4, copies lamp 5 and flips lamp 6.

```text
On := K
Off := K I
Not := [b] b Off On
Cell := [fvu] u ([bt] Cons (f b) (v t)) Nil
Copy := Cell I
Flip := Cell Not
Cycle := [gw] w Copy (Flip (g g w))
Pulse := Cycle Cycle
```

**Reversing a pass changes the order of two actions.** Start at the left. A later button can never affect an earlier lamp, so the first lamp tells you whether button 1 was pressed. If it was, undo its effect on the remaining lamps. Now the second lamp tells you whether button 2 was pressed. Continue this way and every press is determined.

In the term below, f works on the rest of the board and p pulses the later multiples of the current position. For a forward pass, compute f first and add the current pulse afterward. To undo a pass, remove that pulse first and then undo the rest. The expression `B p f` means “do f, then p”. Swapping p and f is the entire change of policy. The current position is w+1.

```text
Out := [fp] B p f
Sweep := [gowu] u ([bt] Cons b (o (g g o (N w)) (b (Pulse w) I) t)) Nil
Board := [o] Sweep Sweep o 0
Light := Board Out
Undo := Board B
```

`Seed` records our two presses. `Pad 3` is a list of three dark lamps. `At n` asks about position n, starting at 1. Give the returned lamp the numbers 1 and 0 to see whether it is on or off. Feeding the computed row straight into `Undo` recovers the original buttons.

```text
Pad := [n] n (Cons Off) Nil
Seed := Cons Off (Cons On (Cons On (Pad 3)))
HeadLamp := [u] u K Off
TailLamp := [u] u (K I) Nil
At := [nu] HeadLamp (P n TailLamp u)
At 4 (Light Seed) 1 0 ↝ 1
At 6 (Light Seed) 1 0 ↝ 0
At 2 (Undo (Light Seed)) 1 0 ↝ 1
At 4 (Undo (Light Seed)) 1 0 ↝ 0
```

**What happens if we use today's lit lamps as tomorrow's buttons?** Every new pass starts with a fresh dark row. Start with only button 1. One pass lights everything. The next pass flips lamp n once for every divisor of n. Divisors usually come in pairs: 12 has (1,12), (2,6), (3,4). Both flips in each pair cancel. At 9 the middle divisor 3 is its own partner, leaving one flip. Exactly the squares stay lit. After four passes only fourth powers are lit.

```text
Start := Cons On (Pad 15)
At 9 (2 Light Start) 1 0 ↝ 1
At 6 (2 Light Start) 1 0 ↝ 0
At 4 (4 Light Start) 1 0 ↝ 0
At 16 (4 Light Start) 1 0 ↝ 1
```

If the row has 16 lamps and starts with just lamp 1 on, four passes still light 16 as well as 1. Eight passes restore the starting row. If the board ends at 15 instead, it already returns after four. More generally, on a finite board the **first lit position alone** determines when the whole board returns. Every finite prefix of an endless row returns too. If any lamp is lit, the first return times grow without bound as the observed prefix gets longer.

We can give the same SK operator an endless row. `DarkTail DarkTail` keeps producing dark lamps; `Endless` puts one lit lamp first. `Clip n` reuses `Copy` exactly n times, then closes the observed list without inspecting the rest. These two readings take finite work even though their input never runs out.

```text
DarkTail := [g] Cons Off (g g)
Endless := Cons On (DarkTail DarkTail)
Clip := [n] n Copy (K Nil)
At 16 (Clip 16 (4 Light Endless)) 1 0 ↝ 1
At 8 (Clip 8 (8 Light Endless)) 1 0 ↝ 0
```

[Toggle a board and run it in either direction](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-lamps) · [The exact return time and the squarefree inverse](../../research/divisor_lamps.md)

## Can two factorizations have different lengths?

Keep the numbers 1, 5, 9, 13, …, each of which leaves remainder 1 when divided by 4. Multiplying two allowed numbers always gives another allowed number. Call an allowed number greater than 1 an **atom** if it cannot be split into two smaller allowed factors. For example 9 is an atom here. Its only ordinary split into smaller factors greater than 1 is 3 × 3, and 3 is outside the list.

Now try **441 = 9 × 49 = 21 × 21**. All three numbers 9, 49 and 21 are atoms here. To see why the lengths agree, look inside 441 at its ordinary primes: 3, 3, 7, 7. Each leaves remainder 3. Two together leave remainder 1. You can pair them as (3,3) and (7,7), or as (3,7) and (3,7). Both ways use two pairs. This argument works for every allowed number. Each ordinary prime of remainder 1 must stand alone, and all remaining primes pair up. Every factorization uses the same number of atoms.

Change the divisor from 4 to 5. Now **1296 = 16 × 81 = 6 × 6 × 6 × 6**. The ordinary primes inside are four 2's and four 3's. A 2 paired with a 3 already gives remainder 1. On their own, 2 and 3 each need four copies to return to remainder 1. This gives factorizations into two and four atoms.

**Write a factorization as something we can run.** Take two distinct ordinary primes p and q whose product leaves remainder 1. Let h be the first positive exponent at which p returns to remainder 1, with h at least 2. The three possible atoms made from these primes are pʰ, qʰ and pq. `Pack x y z` records how many copies of each occur. Give it three actions and an initial value u. It runs the third action z times, the second y times, and the first x times. `N` adds one and `I` leaves its input alone.

```text
Pack := [xyzabcu] x a (y b (z c u))
Size := [v] v N N N 0
LeftExp := [hv] v (h N) I N 0
RightExp := [hv] v I (h N) N 0
Pure := Pack 1 1 0
Mixed := [h] Pack 0 0 h
Size Pure ↝ 2
Size (Mixed 2) ↝ 2
Size (Mixed 4) ↝ 4
LeftExp 4 Pure ↝ 4
LeftExp 4 (Mixed 4) ↝ 4
RightExp 4 Pure ↝ 4
RightExp 4 (Mixed 4) ↝ 4
```

`Size` counts every atom once. `LeftExp` asks how many copies of p occur in the product: count h for the first kind, zero for the second, and one for the third. `RightExp` counts q. The last four readings verify that both factorizations at h = 4 have product 2⁴·3⁴ even though their lengths differ.

**How do we get every answer?** Suppose the input is pᵃqᵇ. Divide a and b by h. If the remainders differ, the number is outside this system. Otherwise pair those leftover primes first. For example, with h = 4 and a = b = 8, start with two pure powers of each kind. Exchange one of each for four mixed pairs. Do that once more. All possible lengths are **4, 6 and 8**. Every mixed-pair count must leave both exponents divisible by four, so the list is complete.

In the expression below `DivMod` passes its quotient and remainder to the next action, `Eq` selects equal or unequal, and `P` takes one step back. An empty list of solutions and a list containing the empty product give different counts. The two last readings show this distinction.

```text
Walk := [ghxyz] Cons (Pack x y z)
    (x (K (y (K (g g h (P x) (P y) (h N z))) Nil)) Nil)
Rows := Walk Walk
Ways := [hab] DivMod a h ([xr] DivMod b h ([yv] Eq r v (Rows h x y r) Nil))
Solve := [mp] Ways (Order m p)
Count := [l] Fold ([vt] N t) 0 l
Count (Solve 4 3 2 2) ↝ 2
Count (Solve 5 2 8 8) ↝ 3
Count (Ways 4 2 1) ↝ 0
Count (Ways 4 0 0) ↝ 1
```

[Change the system and the exponents](https://tertiozhang.github.io/algebra-in-sk/#numbers/hilbert-factors) · [Why 441 and 1296 are the first examples of their kinds](../../research/hilbert_factors.md)

## Can three labels describe a whole tree?

Draw five dots labelled 1 to 5. Connect them so each dot can reach every other and there is no loop. This is a **tree**. A dot with just one connection is a **leaf**. Record the neighbor of the smallest numbered leaf, then erase the leaf and its edge. Stop when only one edge remains. The whole five-dot tree fits into three label slots.

To try this backwards, write **1, 1, 2**. The smallest label missing from that word is 3, so join 3 to the first entry, 1. Cross out vertex 3 and the first entry. The remaining word is 1, 2. The smallest available label missing from it is 4, so join 4 to 1. With just 2 written, the smallest available label missing is now 1. Join 1 to 2. Finally join the remaining labels 2 and 5. Erase the smallest leaf at each step to read back 1, 1, 2.

**Read how many edges meet each dot.** Every occurrence of label v records a neighbor erased before v. One further edge remains when v itself is erased or the last edge is reached. So its number of connections, called its **degree**, is one plus the number of times v appears. Below, `Cons` adds an item to a list and `Nil` is empty. `Fold` processes the list, `Eq` selects the equal or unequal case, `N` adds one and `A` adds two numbers.

```text
Vertices := Cons 1 (Cons 2 (Cons 3 (Cons 4 (Cons 5 Nil))))
Word := Cons 1 (Cons 1 (Cons 2 Nil))
Count := [v] Fold ([at] Eq v a (N t) t) 0
Degree := [vw] N (Count v w)
EdgeWeight := [ijw] A (Count i w) (Count j w)
Degree 1 Word ↝ 3
Degree 3 Word ↝ 1
EdgeWeight 1 3 Word ↝ 2
```

The three words **112, 121, 211** all give the same degrees: 3, 2, 1, 1, 1. They give three different trees. Edge 1–3 appears in the first two. There is a shortcut for this whole family. In three slots, its two endpoints appear twice altogether. Thus the edge occurs in two thirds of the trees. For any word of positive length, the same rule gives the exact fraction among its distinct rearrangements. It can answer the counting question without drawing a single tree.

**Count the rearrangements in SK.** Put one more copy of a label into a word. There are as many insertion positions as the new length. Erasing any copy of that label can undo the insertion, so divide by its new multiplicity. For 112 the shorter word 12 has two arrangements. Inserting another 1 gives 2 × 3 ÷ 2 = 3. Here `B` multiplies Church numerals and `DivMod` passes the quotient and remainder to `K`, which keeps the quotient. The edge count uses the fraction just derived. The empty word represents the single edge on two labels.

```text
Length := Fold (K N) 0
Quot := [xy] DivMod x y K
Grow := [gw] w ([vt] Quot (B (N (Length t)) (g g t)) (N (Count v t))) 1
Arrange := Grow Grow
WithEdge := [ijw] w (K (K (Quot (B (Arrange w) (EdgeWeight i j w)) (Length w)))) 1
Arrange Word ↝ 3
WithEdge 1 3 Word ↝ 2
WithEdge 3 4 Word ↝ 0
WithEdge 1 2 Nil ↝ 1
```

**Run the tree as an operation.** `Take` finds the first surviving label missing from the remaining word and passes that label and the others to the next operation. `Tree` supplies one pair of endpoints at a time to any operation e you choose. Here `Edges` adds one per pair and starts at zero. The four applications count the four connections just drawn.

```text
Has := [v] Fold ([at] Eq v a K t) 0
Seek := [gwlc] l ([at] Has a w
    (g g w t ([vr] c v (Cons a r))) (c a t)) Nil
Take := Seek Seek
Last := [lez] l ([at] t ([bj] e a b z) z) z
Peel := [glwez] w ([ut] Take w l ([vr] e v u (g g r t e z))) (Last l e z)
Tree := Peel Peel
Edges := [abx] N x
Tree Vertices Word Edges 0 ↝ 4
```

With n labels there are n choices in each of n−2 slots. Every word gives a tree, and writing its edges back gives exactly that word. On five labels this counts 5 × 5 × 5 = **125** trees. If label 1 must have degree three and label 2 degree two, with the others leaves, only the three arrangements above qualify.

[Change the word or the marked edge](https://tertiozhang.github.io/algebra-in-sk/#numbers/prufer-trees) · [The SK encoder and the proof of the edge fraction](../../research/prufer_trees.md)

## Which label goes out on a given turn?

Draw seven dots around a circle and number them 1 through 7. Skip 1, cross out 2, skip 3, cross out 4, and keep counting only dots still present. Count the last dot as the final turn. The order is **2, 4, 6, 1, 5, 3, 7**. Notice what happens after crossing out 6. You skip 7 and cross out 1. Restarting the count at 1 would change the answer.

**Give the program a turn.** Write down how many dots go out later. On turn five of seven, two go out later. Double that count and add one to get the odd number 5. Starting at 5, double until the result first exceeds seven: 5 → 10. Subtract 10 from 2 × 7 + 1 = 15 to recover the label **5**. The expression below uses `B 2` to double a Church numeral, predecessor `P` for subtraction, and the earlier pairing test `a T 0 (b T D)` to decide whether a is at most b.

```text
Double := B 2
Odd := [a] N (Double a)
Sub := [ab] b P a
Mirror := [na] Sub (Odd n) a
Le := [ab] (a T 0 (b T D)) (K K) 0
Grow := [gnd] Le d n (g g n (Double d)) d
Rise := Grow Grow
Pick := [nj] Mirror n (Rise n (Odd (Sub n j)))
Mirror 7 5 ↝ 10
Rise 7 5 ↝ 10
Pick 7 5 ↝ 5
Pick 7 7 ↝ 7
Pick 8 8 ↝ 1
```

For the last turn there are zero later marks, so the starting odd number is 1. If the largest power of two at most n is p, the first doubling above n is 2p. The last label is therefore **2(n−p)+1**. Seven is 4+3 and leaves label 7. Eight is 8+0 and leaves label 1.

**Now give it a label.** Start with the same reflection, 15 − 5 = 10. Halve while even until you reach the odd number 5. Since 5 = 2 × 2 + 1, two dots go out later. That puts label 5 on turn 7 − 2 = **5**. Another example is label 1. Its reflection 14 halves to 7, which means three later marks. Label 1 goes out on turn four.

```text
Strip := [gy] DivMod y 2 ([qr] r (K q) (g g q))
Back := Strip Strip
When := [nx] Sub n (Back (Mirror n x))
Back 10 ↝ 2
When 7 5 ↝ 5
When 7 1 ↝ 4
When 7 (Pick 7 4) ↝ 4
```

Why does the same odd number work in both directions? In the first sweep the labels 2, 4, 6 have reflected values 13, 11, 9. They already give six, five and four later marks. Crossing out 1 gives 14, twice 7. What remains is a smaller circle. Each reflected value there is half its old value, so removing factors of two always leads to the same odd number. This argument repeats down to a single dot.

**What if we only know the label and how many followed it?** Suppose two dots went out after label 5. The odd number for two later marks is 5. Divide the observed label 5 by two: the quotient is 2 with one left over. The possible sizes are exactly 2 + 5, 2 + 10, 2 + 20, 2 + 40, … . For label 4 there is only one possible size, 4. For label 6 there is none. In an even label's first sweep, label 4 always goes out second and label 6 third. A total of four or five dots would respectively be required, and five dots cannot include a label 6.

In `Sizes r x`, r is the number of later marks and x the observed label. `DivMod` gives quotient b and remainder t to the next operation. The odd branch starts at the first doubling of 2r+1 strictly above b, counting the starting value too. The even branch checks whether r is at least b. The odd branch returns a list that keeps growing. `Clip` takes only the requested entries and `Length` counts what it received.

```text
More := [gbd] Cons (A b d) (g g b (Double d))
Stream := More More
Sizes := [rx] DivMod x 2 ([bt] t
    (K (Stream b (Rise b (Odd r))))
    (Le b r (Cons (A r b) Nil) Nil))
Copy := [fl] l ([yt] Cons y (f t)) Nil
Clip := [n] n Copy (K Nil)
Length := Fold (K N) 0
Length (Clip 4 (Sizes 2 4)) ↝ 1
Length (Clip 4 (Sizes 2 6)) ↝ 0
Length (Clip 4 (Sizes 2 5)) ↝ 4
First := [l] l K 0
First (Sizes 2 5) ↝ 7
First (Sizes 2 11) ↝ 15
Fold A 0 (Clip 3 (Sizes 2 5)) ↝ 41
```

[Change the circle or ask for compatible sizes](https://tertiozhang.github.io/algebra-in-sk/#numbers/circle-order) · [The correspondence and its proof for every circle size](../../research/circle_order.md)

## What can a balance weigh after losing a weight?

Place an object of weight 5 on the left. Add weights 3 and 1 beside it and put 9 on the right. The pans balance because 5 + 3 + 1 = 9. Write the three choices for a weight as `Left`, `Off` and `Right`. A placement is itself a program. Tell it how to handle each choice and what to return at the end.

```text
Left := [abc] a
Off := [abc] b
Right := [abc] c
Empty := [abcz] z
Put := [dwtabcz] d a b c w (t a b c z)
LeftMass := [p] p A 0 0 0
RightMass := [p] p 0 0 A 0
Five := Put Right 9 (Put Left 3 (Put Left 1 Empty))
LeftMass Five ↝ 4
RightMass Five ↝ 9
```

Here `A` adds a weight to a running total. The Church numeral `0` can also take two arguments and keep the second, so it skips a weight when used as a handler. The last zero starts the total. We just read the *same* placement twice. The object fills the difference between the two readings.

If the pieces already weigh every difference from −2 to 2, adding a weight of 5 gives three intervals. Put the 5 on the left for −7 to −3, leave it off for −2 to 2, or put it on the right for 3 to 7. Every integer is covered. A weight of 6 would leave holes at −3 and 3. In general, if the earlier pieces sum to `s` and cover their full range, the next weight can be at most `2s + 1` to keep full coverage. Taking the largest allowed piece at every step gives 1, 3, 9, 27, … and exactly one placement for every difference.

Now let one piece go missing. For each weight still present, its worst case is losing the largest earlier weight. For `r` missing pieces, drop the largest `r` earlier pieces (or all of them if there are fewer). The same bound applies to what is left. In the code, `Le` compares two numbers, `N` adds one, and `Double` doubles a number. Write the kit largest first. The right fold processes the small pieces first. Its pair holds the verdict so far and the earlier totals, newest first. Moving back `r` totals gives exactly the sum we need.

```text
Head := [l] l K 0
Tail := [l] l 0 Nil
Past := [rh] Head (r Tail h)
Check := [rwp] p ([vh] Pair (v (Le w (N (Double (Past r h)))) 0)
    (Cons (A w (Head h)) h))
Full := [rl] Fold (Check r) (Pair K Nil) l K
Kit := Cons 3 (Cons 2 (Cons 1 Nil))
Spare := Cons 3 (Cons 1 (Cons 1 Nil))
Full 0 Kit 1 0 ↝ 1
Full 1 Kit 1 0 ↝ 0
Full 1 Spare 1 0 ↝ 1
```

With 1, 1, 3, each surviving pair covers its whole range. Lose the 3 and that range ends at 2. With 1, 2, 3, every surviving pair reaches 1, 2 and 3. Lose the 1 and you can still weigh 1 by placing 2 beside the object and 3 opposite it. You can also weigh 5, yet 4 is impossible. If you want the longest interval starting at zero that survives *any* one loss, 1, 2, 3 is the unique best three-piece kit. The proof lists the pairs that can make all three small targets.

Try the search itself on the two pieces 2 and 3. `Ask` passes the first successful placement to the handler you give it. Its last argument is the value for an impossible target. With `K 1` as the handler, any successful placement gives 1.

```text
TwoWeights := Cons 3 (Cons 2 Nil)
Ask TwoWeights 1 LeftMass 0 ↝ 2
Ask TwoWeights 1 RightMass 0 ↝ 3
Ask TwoWeights 4 (K 1) 0 ↝ 0
Ask TwoWeights 5 (K 1) 0 ↝ 1
```

[Try removing a piece and ask for a placement](https://tertiozhang.github.io/algebra-in-sk/#numbers/balance-weights) · [General proof and SK search](../../research/balance_weights.md)

## What does a domino strip remember at its ends?

A domino covers two squares sharing an edge. Take a strip two squares high, with any holes already marked. Work from left to right. A horizontal domino may stick across the cut after the column you just filled. There are four possibilities at the cut: nothing sticks out, only the top does, only the bottom does, or both do. Write down the count for each possibility, in that order.

`Quad` gives the four counts to a reader. On an intact column, an empty incoming cut gives two choices. Stand a domino vertically and the next cut is empty, or lay two horizontally and both stick out. If one row is already covered, only the other row can stick out. If both are covered, the new cut is empty. This gives the four outputs of `Clean` below. `A` adds two counts. `TopHole` removes the top square, `BottomHole` the bottom, and `Gone` both. `Open` starts with an empty cut and reads the number of ways to finish with an empty cut.

```text
Quad := [abcdh] h a b c d
Clean := [v] v ([abcd] Quad (A a d) c b a)
TopHole := [v] v ([abcd] Quad c 0 a 0)
BottomHole := [v] v ([abcd] Quad b a 0 0)
Gone := [v] v ([abcd] Quad a 0 0 0)
First := [abcd] a
EmptyEnd := Quad 1 0 0 0
Open := [t] t EmptyEnd First
After := [lr] B r l
Open Clean ↝ 1
Open Gone ↝ 1
Open (After Clean Clean) ↝ 2
Open (After Gone Clean) ↝ 1
Open (4 Clean) ↝ 5
```

`After l r` joins a strip on the left to one on the right. A full column and a column with both squares removed each give 1 on their own. Append the same full column to both, and their counts split into 2 and 1. A strip kept as an SK operation remembers how it can meet a neighbor. The numeral 4 is also an operation: `4 Clean` applies the column four times.

Now join the ends of the strip (use three or more columns). On a cylinder, every row sticking out at the right must meet the same row at the left. With a half-twist it must meet the opposite row. The empty cut and the cut with both rows occupied fit either way. `Close` sums the four compatible counts.

```text
Upper := [abcd] b
Lower := [abcd] c
Both := [abcd] d
UpperEnd := Quad 0 1 0 0
LowerEnd := Quad 0 0 1 0
BothEnd := Quad 0 0 0 1
Close := [ijt] A (A (t EmptyEnd First) (t UpperEnd i))
    (A (t LowerEnd j) (t BothEnd Both))
Ring := Close Upper Lower
Twist := Close Lower Upper
Ring (4 Clean) ↝ 9
Twist (4 Clean) ↝ 7
Ring (5 Clean) ↝ 11
Twist (5 Clean) ↝ 13
```

A half-twist can even make a board tileable. In six columns, remove the top square in column 3 and the bottom square in column 4. On ordinary checkerboard coloring the two holes have the same color. An open strip or straight cylinder cannot cover the remaining colors in pairs. With the twist, one domino can join two squares of the same color. Here it **must** join the top of 6 to the bottom of 1. The four remaining dominoes run horizontally, and all are forced.

Read matching letters as the two ends of one domino. The × marks a hole, and S crosses the seam.

| Column | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| Top | A | A | × | C | C | S |
| Bottom | S | B | B | × | D | D |

```text
Holes := After (2 Clean) (After TopHole (After BottomHole (2 Clean)))
Open Holes ↝ 0
Ring Holes ↝ 0
Twist Holes ↝ 1
```

[Remove squares and compare the three counts](https://tertiozhang.github.io/algebra-in-sk/#numbers/domino-strips) · [Two-hole formula and a way to recover all boundary counts from sixteen measurements](../../research/domino_strips.md)

## Can sums reveal the numbers around a circle?

Imagine six numbered cups containing beans. Starting at every cup, count the beans in that cup and the next one. Each count is 3. If the first cup has `a` beans, the next has `3 − a`, then `a` again. There are four possible circles because `a` can be 0, 1, 2 or 3. Now count three cups starting at the first one. This gives `3 + a`. A reading of 4 tells you at once that the circle is **1, 2, 1, 2, 1, 2**.

How do we handle readings that change around the circle? For four cups suppose the two-cup sums are 1, 2, 3, 2. Sliding from the first sum to the second drops cup 1 and gains cup 3. The increase by 1 says that cup 3 has one more bean than cup 1. The next increase says cup 4 also has one more bean than cup 2. So every answer has shape `(a, b, a+1, b+1)` with `a+b=1`.

Here is how SK reads that shape from the sums themselves. `A` adds and `Sub` subtracts with a floor of zero. `Hop u v h` updates a height when a window changes from reading `u` to `v`. Start at zero. After each hop the height measures how far the current cup stands above the smallest cup seen on that walk. If a new low is reached, the height becomes zero automatically. `Field` indexes the report from zero. `Edge` takes two such readers and the previous height calculation. `Walk` strings two hops together.

```text
Head := [l] l K 0
Tail := [l] l 0 Nil
Field := [ir] Head (i Tail r)
Hop := [uvh] Sub (A h v) u
Edge := [ijfr] Hop (i r) (j r) (f r)
Start := K 0
Walk := [abcd] Edge (Field c) (Field d) (Edge (Field a) (Field b) Start)
Report := Cons 1 (Cons 2 (Cons 3 (Cons 2 Nil)))
Walk 0 1 2 3 Report ↝ 0
Walk 1 2 3 0 Report ↝ 0
Walk 2 3 0 1 Report ↝ 1
Walk 3 0 1 2 Report ↝ 1
```

The four heights give the base `(0,0,1,1)`. The hidden circle can put one extra bean in each odd-numbered cup or one in each even-numbered cup. That gives the two answers `(1,0,2,1)` and `(0,1,1,2)`. The base by itself would give 0 for the first two-cup sum.

On a longer circle, draw a connection from each cup to the cup one window width ahead. Do this for every measured width. Cups you can reach from one another form a group. The readings fix all the differences within each group. To get every answer, start with the heights above the group minima and add one offset throughout each group. The readings tell us how many units there are to distribute among these offsets. For example, two groups and three units give the four splits (0,3), (1,2), (2,1), (3,0).

`Free q y b` proposes the number of units by subtracting a base window sum `b` from its reading `y` and dividing by the number `q` of occurrences of each group in that window. The solver checks every original reading afterwards. Three cups with all two-cup sums equal to 1 would require half a bean in each cup. `Ways m h` reads Pascal's triangle to count the ways to share `m` units among `h+1` groups.

```text
Free := [qyb] DivMod (Sub y b) q K
Ways := [mh] At h (Pascal (A m h))
Free 1 1 0 ↝ 1
Ways 1 1 ↝ 2
Ways 3 1 ↝ 4
Ways 3 2 ↝ 10
Ways 1 0 ↝ 1
```

For the six-cup circle above, the readings of width 2 alone give four possibilities. The readings of width 3 alone (4, 5, 4, 5, 4, 5) give three groups sharing three units, hence ten possibilities. Both widths together connect all six cups. The fixed common offset is 1 and only the original circle fits.

[Edit the readings or try one more observation](https://tertiozhang.github.io/algebra-in-sk/#numbers/window-fibers) · [The proof and the count for each possible next reading](../../research/window_fibers.md)

## Which power first tells two lists apart?

Write 0 on a left slip of paper and leave a right slip empty. Choose a positive number, say 1. Keep both slips, copy each number to the **other** slip, and add 1 to the copy. For the next round, do the same with a shift of 2, using the entries present at the start of that round. What changes if you take another round with 3?

| Shifts used | Left, sorted | Right, sorted |
| --- | --- | --- |
| None | 0 | empty |
| 1 | 0 | 1 |
| 1, 2 | 0, 3 | 1, 2 |
| 1, 2, 3 | 0, 3, 4, 5 | 1, 2, 3, 6 |

In SK a list here takes a handler `f` and an ending `z`. `Point x` hands one entry to that handler. `Cat` puts two lists together. `Shift h` changes the handler so that it sees each entry increased by `h`. `Mix h` takes a pair of lists and returns a new pair. `K` reads the left list and `Right` reads the right one.

```text
Empty := 0
Point := [xfz] f x z
Cat := [abfz] a f (b f z)
Shift := [hlfz] l ([xt] f (A h x) t) z
Seed := Pair (Point 0) Empty
Mix := [hp] p ([ab] Pair (Cat a (Shift h b)) (Cat b (Shift h a)))
Right := S K
First := [l] l K 0
First (Mix 2 (Mix 1 Seed) Right) ↝ 1
First (Mix 1 (Mix 2 Seed) Right) ↝ 2
```

Doing the first two rounds in opposite orders gives the same numbers on each side. The SK operation `First` can still tell in which order the right list delivers them. When counting entries or adding their powers, the order drops out and repeated entries still count.

Cancel one 3 from both final slips. The remaining lists are **0, 4, 5** and **1, 2, 6**. Each has three entries, their sums are both 9, and their squares add up to 41 on each side. Cubing gives the first difference. Here `M` multiplies, and `Power 0` returns 1 even on input zero, so it counts entries.

```text
Weigh := [pl] l ([xt] A (p x) t) 0
Power := [ex] e (M x) 1
Example := Mix 3 (Mix 2 (Mix 1 Seed))
Weigh (Power 2) (Example K) ↝ 50
Weigh (Power 2) (Example Right) ↝ 50
LeftList := Cat (Point 0) (Cat (Point 4) (Point 5))
RightList := Cat (Point 1) (Cat (Point 2) (Point 6))
Weigh (Power 0) LeftList ↝ 3
Weigh (Power 1) LeftList ↝ 9
Weigh (Power 1) RightList ↝ 9
Weigh (Power 2) LeftList ↝ 41
Weigh (Power 2) RightList ↝ 41
Weigh (Power 3) LeftList ↝ 189
Weigh (Power 3) RightList ↝ 225
```

You can predict the first difference using just two numbers. Begin with degree 0 and gap 1. For each new shift `h`, increase the degree by one and multiply the gap by both the new degree and `h`. The shifts 1, 2, 3 give the pairs (1,1), (2,4), (3,36). Each shift replaces a reading at `x` by its difference from the reading at `x+h`. Taking the difference of a power lowers its degree by one. After three such differences, every power below the cube has vanished.

```text
GapStep := [hp] p ([rg] Pair (N r) (M (M (N r) h) g))
Gap := Fold GapStep (Pair 0 1)
Shifts := Cons 1 (Cons 2 (Cons 3 Nil))
Gap Shifts K ↝ 3
Gap Shifts Right ↝ 36
```

There is no shorter pair of unequal lists with equal counts, sums and square sums. For two entries, their sum and square sum also fix their product, which pins down the pair. The three-entry example even lets us read back its shifts. Reflect the left entries about the middle of 0 and 6: subtracting each one from 6 gives precisely the right entries. The two smaller right entries 1 and 2 and their sum 3 are the three shifts. For disjoint triples with these equal readings and joint minimum zero, this mirror test is enough. The search also found (0,6,11) and (2,3,12). Both sum to 17 and have square sum 157. Subtracting each left entry from the maximum 12 gives (1,6,12), which differs from the right triple. This pair satisfies the same equations and requires another construction.

[Change the shifts, cancel matching entries or try the triples found by search](https://tertiozhang.github.io/algebra-in-sk/#numbers/power-twins) · [General proof and recognition rule](../../research/power_twins.md)

## When can a whole chip board become one number?

Draw four cells in a row. Whenever a cell holds two or more chips, it may give one to the left and one to the right. A chip crossing either end leaves the board. Stop when no cell can give. Starting from `[1,1,2,1]`, you may fire cells 3, 2, 1, 4, 3, 2. Or you may prefer the rightmost available cell and fire 3, 4, 2, 3, 1, 2. Both end at `[1,0,1,1]`. For any finite row, all legal orders give the same ending and fire each cell the same number of times.

To do this in SK, write down just the positions of the empty cells of a stable board, in increasing order. A full board is the empty list `Nil`. In the answers below, `[2]` means that cell 2 is the only hole. Take the missing cells just outside the row to be 0 and 5. The operator `Drop 5 i` adds a chip at cell `i`. Recall that `C x i` selects the first, second or third expression according as `x` is smaller, equal or larger. `Sub` subtracts down to zero.

```text
Keep := [xz] x (K (Cons x z)) z
Mirror := [lri] A l (Sub r i)
Walk := [gmilv] v
  ([xu] C x i (Keep l (g g m i x u)) (Keep l u) (Cons (Mirror l x i) u))
  (Cons (Mirror l m i) Nil)
Drop := [miv] Walk Walk m i 0 v
Bare := Cons 1 (Cons 2 (Cons 3 (Cons 4 Nil)))
Drop 5 3 Nil ↝ [2]
Drop 5 2 (Cons 1 (Cons 3 Nil)) ↝ [2]
Drop 5 4 (Drop 5 2 (Cons 1 (Cons 3 Nil))) ↝ [3]
```

Here is what the walk does. A chip landing in a hole fills it. If it lands between holes at `l` and `r`, fill those two holes and leave a single hole at `l + r − i`. Chips arriving at the boundaries 0 and 5 leave. For a full board and a drop at 3, the new hole is 0 + 5 − 3 = 2. This one subtraction predicts the same ending as the six separate firings above. `Walk` holds the last hole until it sees the next one. Giving `Walk` itself as its first input lets it continue down the list.

Now give chips only to cell 1. Each arrival moves the leftmost hole one place to the left. When it reaches cell 1, the next arrival fills it. If the board is full, the next arrival creates a hole in cell 4. From then on the hole goes 4, 3, 2, 1, full, and around again. We can skip several arrivals together. A hole at `x` costs exactly `x` arrivals to remove. `Skip m t` pays these costs out of `t`, where `m` is one more than the number of cells. On reaching a full board it reads the remainder on division by `m`.

```text
FromFull := [mr] r (K (Cons (Sub m r) Nil)) Nil
Run := [gmtv] v
  ([xu] C t x (Cons (Sub x t) u) u (g g m (Sub t x) u))
  (FromFull m (Rem t m))
Skip := Run Run
Skip 5 5 Bare ↝ [1,4]
Skip 5 5 Nil ↝ []
Skip 5 6 Bare ↝ [4]
Skip 5 6 Nil ↝ [4]
```

**Why six?** The empty board has holes at 1, 2, 3 and 4. Removing the first three costs 1 + 2 + 3 = 6. The only hole left is at 4. From a board whose holes are at 2 and 4 it takes just two arrivals to reach that same cycle. For any stable board, add the positions of all holes except the last to get the exact waiting time. In `WaitStep`, the right-to-left fold carries a flag saying whether there is a larger hole and a running total.

```text
WaitStep := [xp] p ([bt] Pair 1 (b (A x) t))
Wait := [v] Fold WaitStep (Pair 0 0) v Right
Canon := [dmt] C t d t t (A d (Rem (Sub t d) m))
Wait Bare ↝ 6
Wait (Cons 2 (Cons 4 Nil)) ↝ 2
Canon 6 5 5 ↝ 5
Canon 6 5 11 ↝ 6
```

For four cells, after six endpoint arrivals **every** board is on the five-state cycle. So adding eleven chips at the left has exactly the same effect as adding six, whatever the starting board. Replacing five by zero already works on a full board, but the two calculations on `Bare` give different results. `Canon 6 5` returns the shortest number of endpoint arrivals that works on every four-cell board.

**How can we decide whether two programs do the same thing?** Allow drops at any cells. Run each program on the empty board and compare the two endings. Why does one test suffice? We can build any stable starting board by dropping one chip in each of its occupied cells. Putting those particular chips in before or after the program gives the same ending. So equality on the empty board remains equality when we add the chips of any chosen starting board.

```text
Act := [mvz] Fold (Drop m) z v
Down := [p] p ([xt] Pair (P x) (Cons (P x) t))
Vacant := [n] n Down (Pair (N n) Nil) Right
ReadAction := [nf] f (Vacant n)
TwiceLeft := Act 5 (Cons 1 (Cons 1 Nil))
OnceSecond := Act 5 (Cons 2 Nil)
ReadAction 4 TwiceLeft ↝ [1,3,4]
ReadAction 4 OnceSecond ↝ [1,3,4]
```

`Act` turns a list of sites into a function on boards. `Down` builds the list of all holes from right to left. `ReadAction` takes the function itself as input and reads its holes on the empty board. Both programs above leave just one chip at cell 2. So two arrivals at cell 1 have the same effect as one arrival at cell 2 on every stable input. Each operation generated by drops can be represented by the board that it builds from empty.

[Choose the starting chips and replay both firing orders](https://tertiozhang.github.io/algebra-in-sk/#numbers/chip-path) · [Proof for any number of cells](../../research/chip_path.md)

## How many pairs must the triples use?

Write a triple such as {0,1,2} on a card. Cover one of the three labels and read the pair left over. With several cards, count a pair just once even if you see it again. The three cards 012, 013 and 014 all share the pair 01, but together use **seven** pairs. Can we do better?

| Cards | Different pairs | How many? |
| --- | --- | ---: |
| 012, 013, 023 | 01, 02, 03, 12, 13, 23 | 6 |
| Add 123 | The same six | 6 |
| Then add 014 | Also 04 and 14 | 8 |

These entries give the **minimum** for three, four and five cards. For any chosen number of cards, one minimizing arrangement is the beginning of this order: compare the largest labels first, then the next largest if tied, and continue. It is called *colexicographic order*. The proof explains why this order works for all sizes.

Give the first triple number 0. The numbers of all triples using labels below 4 run from 0 to 3. The next triple {0,1,4} therefore has number 4. To calculate a number in SK we put the greatest label first in the list. At label `x` with `j` places left, `Bin x j` counts the ways to choose those places entirely below `x`. Recall that `Pascal` constructs a row of counting numbers and `At` reads its column, starting at zero. `Measure` adds one contribution for each label and lowers the place number at each step.

```text
Bin := [xj] At j (Pascal x)
Digit := [fxtj] A (f x j) (t (P j))
Measure := [fjv] Fold (Digit f) (K 0) v j
Rank := Measure Bin
NextTriple := Cons 4 (Cons 1 (Cons 0 Nil))
Rank 3 NextTriple ↝ 4
```

We can also go backwards. In `Decode n j r`, the available labels are 0 through `n−1`, and `r` must be a valid number for a set of size `j`. At the greatest available label `x`, there are `b = Bin x j` ways to omit it. If `b ≤ r`, skip that entire block, keep `x` and continue at `r−b`. Otherwise leave `x` out. `Le` chooses its first answer when the comparison succeeds. `Deck` builds the labels in decreasing order.

```text
Push := [p] p ([xt] Pair (N x) (Cons x t))
Deck := [n] n Push (Pair 0 Nil) Right
Branch := [xfbjr] Le b r (Cons x (f (P j) (Sub r b))) (f j r)
Cut := [xfjr] Branch x f (Bin x j) j r
Decode := [n] Fold Cut (K (K Nil)) (Deck n)
Decode 5 3 3 ↝ [3,2,1]
Decode 5 3 4 ↝ [4,1,0]
Decode 5 2 7 ↝ [4,1]
```

The number of cards is also the number on the **first card left out**. Read that card with a different rule. To count pairs in triples, lower each binomial column by one. Skip a place if its contribution to the original number was already zero. With four cards, the first one left out is {0,1,4}. Only the 4 contributes: choosing two labels below 4 gives six pairs. To go the other way, read the first forbidden pair and **raise** the column by one. With seven pairs allowed, that forbidden pair has number 7 and is {1,4}. The two contributions are the ways to choose three below 4 (four ways) and two below 1 (zero ways). The largest possible family has four triples.

```text
Down := [dxj] Le j x (Le d j (Bin x (Sub j d)) 0) 0
Up := [dxj] Bin x (A j d)
Low := [njdr] Measure (Down d) j (Decode n j r)
High := [njdu] Measure (Up d) j (Decode n j u)
Low 5 3 1 3 ↝ 6
Low 5 3 1 4 ↝ 6
Low 5 3 1 5 ↝ 8
High 5 2 1 6 ↝ 4
High 5 2 1 7 ↝ 4
High 5 2 1 8 ↝ 5
```

Here `d` is how many labels are removed, or restored for the inverse. The first argument of `High` gives room to decode the forbidden face. The size argument `j` is the size of that face. The same list reader now solves both questions.

**Can three ever be the largest possible number of triples under a pair budget?** With at most five pairs we cannot fit three. With six pairs we can already fit four. So the maximum jumps over three. You can predict the jump from the next card. Find the first label missing from it, counting from zero. In 123 that label is 0, so the card adds no new pairs. In 014 it is 2. Deleting either 0 or 1 gives a new pair; deleting 4 gives the previously seen 01. To count new smaller sets after deleting `d` labels, choose all `d` from the consecutive run before the first gap.

```text
FirstGap := Fold ([xt] C x t t (N t) t) 0
Gain := [dv] Bin (FirstGap v) d
Gain 1 (Decode 5 3 3) ↝ 0
Gain 1 NextTriple ↝ 2
Gain 2 NextTriple ↝ 1
```

[Choose the cards or change the pair budget](https://tertiozhang.github.io/algebra-in-sk/#numbers/colex-faces) · [Proof of the minimum, inverse and jump rule](../../research/colex_faces.md)

## How many cars can park?

Three cars arrive at a street with spaces 1, 2 and 3. Each starts at its chosen space and moves right until it finds a vacancy. If all three ask for space 2, the first parks at 2, the second at 3, and the third leaves. Even if we switch their order, the last two spaces cannot hold three cars.

Give each space the same small job. Add the number `h` of cars that asked for it to the number `q` arriving from the left. Keep one car if possible and pass the rest to the next space. Here `A` adds, `P` subtracts one down to zero, and `I = S K K` passes its input through. `Cons` puts an entry at the front of a list, `Nil` ends it and `Fold` uses one handler for each entry. The street below has **two** spaces with zero and two local requests respectively. The three readings vary the number of additional cars entering from the left.

```text
Gate := [hq] P (A h q)
Pass := [hfq] f (Gate h q)
Flow := Fold Pass I
Street := Cons 0 (Cons 2 Nil)
Flow Street 0 ↝ 1
Flow Street 1 ↝ 1
Flow Street 2 ↝ 2
```

A whole street now acts like a single operator. Passing one extra car through this street makes no difference at its exit. That car takes the empty first space. With as many requests as spaces, everyone parks precisely when the sorted requests satisfy “first at most 1, second at most 2, third at most 3,” and so on. A request above its bound points to too many cars competing for the remaining spaces.

We can hand the operator for the whole street to a second operator. Given the street length and the action, `Record` reads how many spaces stay empty and how many local cars leave. `K` picks the first number of the pair and `Right` picks the second. For our two-space street both readings are one. Here `Sub` means subtraction stopping at zero.

```text
Pair := [abh] h a b
Right := S K
Record := [nf] Pair (Sub (A n (f 0)) (f n)) (f 0)
Record 2 (Flow Street) K ↝ 1
Record 2 (Flow Street) Right ↝ 1
```

**Can we write down only the lists that work?** Add a temporary space 0 and bend the street into a circle. To choose a successful list for three cars, pick any two digits from 0 to 3. Each digit tells how far clockwise a later car's request lies from the first request. Start the first request at 0. With digits 3 and 3 the requests are 0, 3, 3. Cars park at 0, 3, 1, leaving 2 empty. Turn the labels so the empty space reads 0. The requests now read **2, 1, 1**. Open the circle at 0 and all three cars still park.

Reading the clockwise differences from 2 gives back 3 and 3. Every successful list has exactly one such code: turning all the labels leaves the differences unchanged, and exactly one turn puts the lone vacancy at 0. So there are $4\times4=16$ successful lists. For $n$ cars there are $n-1$ independent digits with $n+1$ choices each.

**Replay the rotation in SK.** `N` adds one, `Sub` subtracts down to zero, `Le` chooses a branch by testing “at most,” `Count j p` counts entries equal to `j`, and `Vacant n` produces the list 1 through `n`. `Hist` counts the requests at each space. `Hole` scans them, remembering the most recent vacancy. When cars spill off the end and wrap around, they fill every earlier vacancy before the last one. `Diff` subtracts modulo the circle size, and `Shift` applies that subtraction to each request. Each definition below abbreviates an SK expression.

```text
Avail := [fjtu] f (N j) (u (K t) j) (P u)
Track := [hfjtq] Avail f j t (A q h)
Finish := [jtq] t
Hole := [v] Fold Track Finish v 0 0 0
Map := [fv] Fold ([xt] Cons (f x) t) Nil v
Hist := [pv] Map ([j] Count j p) v
Diff := [mxy] Le y x (Sub x y) (A x (Sub m y))
Shift := [my] Map ([x] Diff m x y)
Code := [mp] p ([xt] Shift m x t) Nil
Sites := [n] Cons 0 (Vacant n)
Restore := [nvp] Shift (N n) (Hole (Hist p v)) p
Decode := [nu] Restore n (Sites n) (Cons 0 u)
Digits := Cons 3 (Cons 3 Nil)
Base := Cons 0 Digits
Hist Base (Sites 3) ↝ [1,0,0,2]
Hole (Hist Base (Sites 3)) ↝ 2
Decode 3 Digits ↝ [2,1,1]
Code 4 (Decode 3 Digits) ↝ [3,3]
```

A [tree reader from an earlier section](#can-three-labels-describe-a-whole-tree) counts the appearances of a label in a code, then adds one. Apply it to label 0 of the parking code. Every zero stands for a later car choosing the same space as the first, and adding one counts that first car. In our list only the first car chose space 2.

```text
Degree := [vw] N (Count v w)
Degree 0 (Code 4 (Decode 3 Digits)) ↝ 1
```

[Change the preferences or enter a code](https://tertiozhang.github.io/algebra-in-sk/#numbers/parking-flow) · [Proofs and the connection to labelled trees](../../research/parking_flow.md)

## Which cards can you keep in increasing order?

Read these five cards from left to right: **5, 1, 4, 2, 3**. You may skip cards. Each card you keep must be larger than the last one you kept. Keeping 1, 2, 3 works. How could you convince someone that four cards cannot work, without trying every selection?

Deal each card onto the **first pile whose top is at least as large**. Start a new pile on the right if all the tops are smaller. The piles, written in the order the cards arrived, are **[5, 1]**, **[4, 2]** and **[3]**. Within any pile, later cards are smaller or equal. You can therefore keep at most one from each pile. Three piles give an upper bound of three, and the selection 1, 2, 3 reaches it.

`Trace` records the pile number of each card. `Le x y` chooses its first branch when $x\le y$. `Place` gives its result to an operator `c` that accepts a pile number and the new tops. Moving past one top adds one to the pile number. As before, `N` adds one, `Cons` adds an item to the front of a list, and `Nil` is the empty list.

```text
Lift := [ycrv] c (N r) (Cons y v)
PlaceStep := [gxlc] l ([yt] Le x y (c 1 (Cons x t)) (g g x t (Lift y c))) (c 1 (Cons x Nil))
Place := PlaceStep PlaceStep
Deal := [xfl] Place x l ([ru] Cons r (f u))
Trace := [w] Fold Deal (K Nil) w Nil
Deck := Cons 5 (Cons 1 (Cons 4 (Cons 2 (Cons 3 Nil))))
Ranks := Cons 1 (Cons 1 (Cons 2 (Cons 2 (Cons 3 Nil))))
Trace Deck ↝ [1,1,2,2,3]
Trace Ranks ↝ [1,1,2,2,3]
```

**Recover a longest selection from pile numbers alone.** Start at position 5, in pile 3. Find the closest earlier 2, at position 4. Then find the closest earlier 1, at position 2. At each step that earlier card was the top of the preceding pile when the later card landed, so its value was strictly smaller. Reading the positions forwards gives 2, 4, 5. With just the final top cards this could fail: after dealing 2, 3, 1 the tops read 1, 3, although the 1 arrived last.

In the SK definition, `Rev` reverses the pile numbers. `Pick` keeps a position when its pile equals the one sought. `P` subtracts one down to zero, `Len` counts entries and `Eq` tests for equality.

```text
Peak := Fold ([rt] Le r t t r) 0
Turn := [xft] f (Cons x t)
Rev := [w] Fold Turn I w Nil
Pick := [rfjqt] Eq r q (f (P j) (P q) (Cons j t)) (f (P j) q t)
Witness := [w] Fold Pick ([jqt] t) (Rev w) (Len w) (Peak w) Nil
Peak Ranks ↝ 3
Witness Ranks ↝ [2,4,5]
```

**How much freedom did we lose by keeping only the pile numbers?** Try using the pile numbers **1, 1, 2, 2, 3** as card values. The piles are still numbered the same way. There are now four longest selections: choose either 1 and either 2, then take the 3. In the original deck only positions 2, 4, 5 work. That selection works in *every* deck with these pile numbers. Here we count choices of positions even when two give the same values.

`Fewest` counts the cards in the last pile. Each has a chain that must work. `Most` counts every way to read 1, 2, …, up to the last pile in order. At a matching entry `Ways` adds the counts for taking it and skipping it. On an empty deck both answers are one, for the empty selection.

```text
Fewest := [w] w (K (K (Count (Peak w) w))) 1
Ways := [hfr] Eq h r (A (f r) (f (N r))) (f r)
Done := [mr] Eq r (N m) 1 0
Most := [w] Fold Ways (Done (Peak w)) w 1
Fewest Ranks ↝ 1
Most Ranks ↝ 4
```

To build a deck attaining the minimum, arrange the **positions** from smallest to largest card value. Insert each new first-pile position at the front. For any other pile, insert the position immediately after its parent in this order. Only that parent from the preceding pile will be small enough to use. `Order` keeps pairs of a pile number and an arrival position. `K` reads the pile from a pair and `Right` reads the position.

```text
AfterStep := [gle] l ([at] Cons a (Eq (N (a K)) (e K) (Cons e t) (g g t e))) Nil
After := AfterStep AfterStep
Slot := [el] Le (e K) 1 (Cons e l) (After l e)
Grow := [rfjl] f (N j) (Slot (Pair r j) l)
Order := [w] Fold Grow ([jl] Map ([e] e Right) l) w 1 Nil
Order Ranks ↝ [2,4,5,3,1]
```

So the smallest card goes at position 2, the next at 4, and so on. This gives our starting deck **5, 1, 4, 2, 3**.

Counts between the extremes can be missing. With pile numbers **1, 1, 2, 3, 3**, every longest selection must pass through the single card in pile 2. Either endpoint can follow it. One or two starts can precede it, so the count can only be two or four. Three is impossible. [Change the deck and compare both extremes](https://tertiozhang.github.io/algebra-in-sk/#numbers/patience-ranks) · [Proof for arbitrary finite decks](../../research/patience_ranks.md)

## Can a factorial end in exactly five zeros?

Write $4!=1\times2\times3\times4=24$. The exclamation mark says to multiply all the counting numbers up to that point. For convenience $0!=1$. In decimal, each trailing zero uses a factor of ten, one 2 paired with one 5. In $24!$, the multiples 5, 10, 15 and 20 supply four 5s. There are enough 2s to pair with all four. Multiplying once more by 25 supplies *two* new 5s. The zero count jumps from four to six. Earlier factorials have at most four, later ones at least six, so exactly five never occurs.

`Val p n` counts copies of the prime $p$ in $n!$. Divide $n$ by $p$ and call the whole quotient $q$. There are $q$ multiples of $p$; dividing those by $p$ leaves the numbers from 1 to $q$, where we can count the extra copies by the same rule. `Supply p a` groups the count into packets of $a$ copies. `DivMod` passes the quotient and remainder to its last argument, `Quot` reads the quotient, `A` adds and `Le` tests “at most.” `Zeros` takes a list of these operations. It returns the smallest supply on an input, starting from $n$ as an upper bound.

```text
ValueStep := [gpn] DivMod n p ([qr] q (K (A q (g g p q))) 0)
Val := ValueStep ValueStep
Supply := [pan] Quot (Val p n) a
Min := [xy] Le x y x y
Point := [hfgt] h (f t) (g t)
Zeros := Fold (Point Min) I
Decimal := Zeros (Cons (Supply 2 1) (Cons (Supply 5 1) Nil))
Decimal 24 ↝ 4
Decimal 25 ↝ 6
```

**Run the question backwards.** How far do we have to go to collect at least $t$ copies of 5? Five consecutive numbers contain one multiple of 5. A block of 25 starting at 1 contains six factors of 5; a block of 125 starting at 1 contains 31. Use place weights 1, 6, 31, …, each five times its predecessor plus one. Divide the demand successively by the weights that fit, largest first, always passing the remainder to the next place. Read the resulting digits in base 5 and multiply by 5 to get the first factorial index.

For demand 6 the digits are 1, 0. For demand 5 the only weight is 1, giving the unusual digit 5. Reading it as five units gives the same index 25. This exceptional digit signals a skipped demand for the prime. Demand 7 gives index 30, so exactly six zeros occur from $25!$ through $29!$. `Read` accepts another SK operator: `Cons` keeps the digits, while `Horner` turns them into a number. Here `B` multiplies Church numerals and `N` adds one.

```text
Climb := [gptwl] Le w t (g g p t (N (B p w)) (Cons w l)) l
Places := [pt] Climb Climb p t 1 Nil
Step := [hwfr] DivMod r w ([qd] h q (f d))
Read := [pthe] Fold (Step h) (K e) (Places p t) t
Digits := [pt] Read p t Cons Nil
Horner := [pdfm] f (A (B p m) d)
Block := [pt] Read p t (Horner p) I 0
First := [pt] B p (Block p t)
Digits 5 5 ↝ [5]
Digits 5 6 ↝ [1,0]
First 5 5 ↝ 25
First 5 6 ↝ 25
First 5 7 ↝ 30
```

**Change the base.** In base 12, a zero needs two 2s and one 3. Each prime power gives a first possible index. Take the later index since all supplies have to be ready. `Band` takes this combined operator and returns two endpoints, the first index with at least the requested count and the first with more. As before, `K` and `Right` pick the two entries of a pair.

```text
Axis := [pat] First p (B a t)
Max := [xy] Le x y y x
Merge := Point Max
Base := Fold Merge (K 0)
Band := [ft] Pair (f t) (f (N t))
Ten := Base (Cons (Axis 2 1) (Cons (Axis 5 1) Nil))
Twelve := Base (Cons (Axis 2 2) (Cons (Axis 3 1) Nil))
Band Ten 5 K ↝ 25
Band Ten 5 Right ↝ 25
Band Twelve 3 K ↝ 9
Band Twelve 3 Right ↝ 10
```

The interval from 25 up to but excluding 25 is empty. The interval from 9 up to but excluding 10 contains one index: only $9!$ has three trailing zeros in base 12.

**Why do bases 5, 10 and 120 agree forever?** They first show a zero at $5!$. There is a special rule when this first index is prime. If base $b$ first gives a zero at $p!$, with $p$ prime, then its zeros agree with base $p$ on *every* factorial. For $p=5$ the possible bases are exactly 5 times a divisor of 24. Base 120 asks for the whole packet $5!$. The [group-counting proof](../../research/factorial_zeros.md#a-two-factorial-test-for-agreement-everywhere) shows that every factor of 5 counted in a factorial comes with enough other factors to complete one such packet. A base that first appears at $5!$ divides that packet and also needs a 5 of its own. It gets exactly as many zeros as the number of packets.

```text
Match := [pf] Eq (f 1) p
Large := Base (Cons (Axis 2 3) (Cons (Axis 3 1) (Cons (Axis 5 1) Nil)))
Match 5 Large 1 0 ↝ 1
Match 5 Twelve 1 0 ↝ 0
```

`Match` takes a prime and a threshold operator. It tests whether the first index giving one or more zeros equals that prime. Its two branches above return 1 for yes and 0 for no. Bases 4 and 8 illustrate why the first index must be prime. Both first show a zero at $4!$, then give different counts at $6!$. The choice of inputs matters too. The integer 5 itself has one trailing zero in base 5 and none in base 120. Those bases agree on the entire factorial sequence. [Try the bases and targets](https://tertiozhang.github.io/algebra-in-sk/#numbers/factorial-zeros) · [All endpoint and gap proofs](../../research/factorial_zeros.md)

<a id="factorial-fiber"></a>
## Which multiplier first tells 5 and 10 apart?

In the last lesson, bases 5 and 10 gave the same trailing-zero count
for every factorial. Now multiply both numbers by the same positive
integer. Which factorial does each product first divide? Start each
test with the original numbers.

**Write the two numbers together.** As before, `Val p m` counts factors
of p in m!. `N` adds one and `∸` subtracts with a floor at zero.
`Min` and `Max` take the smaller and larger number. `Equal` picks the
first answer on a tie. `K` means no candidate yet. `Some a` remembers
a candidate, and `Add` keeps the smaller one.

```text
Some := [a z h] h a
Add  := [a t] t (Some a) ([b] Some (Min a b))
Exp  := [m p u v] N ((Val p m) ∸ (Max u v))
Try  := [m p u v t] Equal u v t (Add ((Exp m p u v) p) t)
Separate := [m r] r (Try m) K
FiveTen  := [h z] h 2 0 1 (h 5 1 1 z)
```

`FiveTen` gives `h` two facts. There are zero and one factors of 2 in
5 and 10 respectively. Both have one factor of 5. Skip equal counts.
For unequal counts, `Exp` asks how many more copies it takes to exceed
the supply on the side that already uses more.

```text
Separate 5 FiveTen 0 I
  →* Try 5 2 0 1 (Try 5 5 1 1 K) 0 I
  →* Add ((Exp 5 2 0 1) 2) K 0 I
  →* (Exp 5 2 0 1) 2
  ↝  3 2  ↝  8
```

`5! = 120 = 2 × 2 × 2 × 3 × 5`. The number 10 already uses one 2.
It can take two more, but a third is too many. Applying the iterator
`3` to the doubling operation `2` doubles the number of repetitions
three times, giving eight.

| Multiplier | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| First factorial index after multiplying 5 | 5 | 5 | 5 | 5 | 10 | 5 | 7 | 5 |
| First factorial index after multiplying 10 | 5 | 5 | 5 | 5 | 10 | 5 | 7 | 6 |

At multiplier 5 both products have to wait until 10!. At multiplier 8,
40 divides 120 while 80 has to wait until 720.

**What if we could pick any pair?** Choose distinct numbers that first
divide the same m!, with m at least 3. `Last` finds the multiplier
needed by the hardest pair. It passes a prime and an exponent to
another operation.

```text
Pick  := [m] Equal (N (Val 2 m)) m 3 2
Send  := [p m h] h p (Val p m)
Last  := [m] Send (Pick m) m
Power := [p e] e p

Last 7 Power ↝ 16          Last 8 Power ↝ 9
Last 16 K ↝ 3              Last 16 (K I) ↝ 6
```

At index 16 we can read out 3 and 6 directly. That gives 3⁶ = 729.
Why switch to 3? Divide m! by the chosen number. The leftover cannot
be a multiple of m, or the number would already divide the previous
factorial. At 16 we cannot even leave four factors of 2. This lets a
power of 3 overtake all the allowed powers of 2.

[Try a multiplier](https://tertiozhang.github.io/algebra-in-sk/#numbers/factorial-fiber) · [Why the switch occurs exactly at powers of two](../../research/factorial_fiber.md) · [Program](../../research/factorial_fiber.py)

## Which divisors can we add in two different ways?

The smaller positive numbers that divide 28 evenly are **1, 2, 4, 7, 14**. Add them all: $1+2+4+7+14=28$. A number with this property is called **perfect**. Now make 21 using each card at most once. Both $7+14$ and $1+2+4+14$ work. Cross out the common 14 and the two ways reduce to the equality $7=1+2+4$.

**Where did the 7 come from?** Split 28 into $4\times7$ by taking out all its factors of two. The small row 1, 2, 4 sums to 7. Start instead from the prime 7: adding one gives 8, and multiplying 7 by half of 8 gives back 28.

For an arbitrary even perfect number, write it as $h\times m$, where $h$ is a power of two and $m$ is odd. Every divisor of $m$ can be multiplied by each of $1,2,4,\ldots,h$ to obtain the full divisor list without repetition. This row of powers sums to $2h-1$. Let $s$ be the sum of the proper divisors of $m$. The sum of *all* divisors of a perfect number must be twice the number. Thus $(2h-1)(m+s)=2hm$, giving $m=(2h-1)s$. So $s$ is a positive proper divisor of $m$ and it occurs in the sum $s$. If it exceeded one, that sum would also contain 1 and would already be too large! Consequently $s=1$, and $m=2h-1$ is prime. [Euclid's construction](https://mathcs.clarku.edu/~djoyce/elements/bookIX/propIX36.html)

`Open` divides by two until an odd part remains, then sends both factors to another SK operator. `Gate` checks $h\ge2$, the equation $q=2h-1$, and primality using the [earlier SK prime test](../../research/factorial_marks.py). `DivMod` sends the quotient and remainder to its last argument, `N` adds one, and `P` subtracts one down to zero. `Some` supplies an answer and `None` selects the alternative. In these readings `I` keeps the answer, and 0 records rejection. The rejected candidate 15 equals $3\times5$.

```text
Double := B 2
Half := [x] DivMod x 2 K
Some := [uab] a u
None := [ab] b
Split := [gnhc] DivMod n 2 ([vr] r (K (c h n)) (g g v (Double h) c))
Open := [ncz] n (K (Split Split n 1 c)) z
Mate := [h] P (Double h)
Gate := [hqv] Le 2 h (Eq q (Mate h) (Prime q (Some v) None) None) None
Back := [n] Open n ([hq] Gate h q q) None
FromScale := [qh] Gate h q (B h q)
Build := [q] Open (N q) ([hu] FromScale q (Half h)) None
Build 7 I 0 ↝ 28
Back 28 I 0 ↝ 7
Build 7 Back None I 0 ↝ 7
Build 15 I 0 ↝ 0
```

**Which targets have two answers?** In the perfect number $h q$ the small row $1,2,4,\ldots,h$ makes each total from 0 to $q$ once. Each new power of two starts exactly where the preceding sums run out. The other row starts at $q$ and doubles up to $hq/2$; it makes $q$ times any whole number from 0 through $h-1$, once each. On the 28 deck these rows are [1,2,4] and [7,14]. Fixing the second-row sum gives four intervals, **0–7, 7–14, 14–21, 21–28**. Overlapping endpoints explain all three targets with two answers.

Divide the target by $q$. `Ask` sends each solution's small-row sum and second-row multiplier to the operator you give it. For target 21, reading both coordinates gives the pairs $(0,3)$ and $(7,2)$, since $0+7\times3=7+7\times2$. Changing just the reader to `Tick` counts the solutions.

```text
Extra := [qfzbr] r (K z) (b (K (f q (P b) z)) z)
Choose := [hfbrz] Le (N b) h (f r b z) z
Ask := [hqxfz] DivMod x q ([br] Le b h (Choose h f b r (Extra q f z b r)) z)
Tick := [abt] N t
Ways := [hqx] Ask h q x Tick 0
Low := [abt] Cons a t
High := [abt] Cons b t
Ways 4 7 20 ↝ 1
Ways 4 7 21 ↝ 2
Ways 4 7 28 ↝ 1
Ask 4 7 21 Low Nil ↝ [0,7]
Ask 4 7 21 High Nil ↝ [3,2]
```

**Recover the cards and their exchanges.** `Mask` chooses successive cards with values $x,2x,4x,\ldots$. An odd remainder keeps the current card and an even remainder skips it. `Cards` does this for both rows. `Rule` takes an index starting at zero and gives a single card together with all the smaller cards that replace it. Read the number with `K` and the list with `Right`. For 28 the following are all the exchanges left after cancelling common cards.

```text
MaskStep := [gmxz] m (K (DivMod m 2 ([ur] r (Cons x) (g g u (Double x) z)))) z
Mask := MaskStep MaskStep
Cards := [qab] Mask a 1 (Mask b q Nil)
Exchange := [quc] c (B q u) (Cards q q (P u))
Rule := [qt] Exchange q (t Double 1)
Cards 7 0 3 ↝ [7,14]
Cards 7 7 2 ↝ [1,2,4,14]
Rule 7 0 K ↝ 7
Rule 7 0 Right ↝ [1,2,4]
Rule 7 1 K ↝ 14
Rule 7 1 Right ↝ [1,2,4,7]
```

For 496 the odd factor is 31. Exactly fifteen totals have two selections: the positive multiples of 31 below 496. After cancellation, those fifteen pairs use just **four** exchanges, one for each single card 31, 62, 124 and 248. [Try other sums](https://tertiozhang.github.io/algebra-in-sk/#numbers/perfect-divisors) · [Proof that every fixed exchange is needed](../../research/perfect_divisors.md)

## Which residues can tell factors apart?

Square 6 to get 36 and divide by 15. The remainder is 6 again. A residue that survives squaring this way is called **idempotent**. Why does 6 work? Write 15 as $3\times5$. The remainder of 6 is 0 modulo 3 and 1 modulo 5. Squaring leaves both 0 and 1 unchanged. Conversely, among the numbers from 0 to 14, only 6 is both a multiple of 3 and one more than a multiple of 5.

**Read factors from a residue and build the residue from its factors.** If $n$ divides $x^2-x=x(x-1)$, each whole prime power in $n$ must divide one side of this product, since consecutive integers have no common prime factor. For example, the entire factor 4 in 12 must divide either $x$ or $x-1$. Testing only the prime 2 can mislead us. The number 2 has remainder 0 modulo 2, yet squaring it changes its remainder modulo 4 from 2 to 0.

Use the earlier SK names to define the new ones. `Clock r m` describes numbers with remainder $r$ and period $m$. `Meet` intersects two such schedules. `Gcd` takes a greatest common divisor, `DivMod` hands its quotient and remainder to a receiver, and `Rem` keeps the remainder. `P` subtracts one, stopping at zero. `Make a b` asks for zero modulo $a$ and one modulo $b$, returning the least nonnegative representative and its period. `Split n x` returns the products of the factors of $n$ assigned to $x$ and $x-1$. Read the first entry with `K` and the second with `Right`. The fallback 99 makes failure visible in these examples.

```text
Make := [ab] Meet (Clock 0 a) (Clock (Rem 1 b) b)
Quot := [bd] DivMod b d K
Child := [bhd] h d (Quot b d)
Cut := [ebh] Child b h (Gcd b e)
Check := [xhzdv] (Rem (P x) v) (K z) (h d v)
Split := [nxhz] Cut x n (Check x h z)
Make 3 5 K 99 ↝ 6
Make 3 5 Right 99 ↝ 15
Make 2 4 K 99 ↝ 99
Split 15 6 K 99 ↝ 3
Split 15 6 Right 99 ↝ 5
Split 15 2 K 99 ↝ 99
```

For `Split 15 6`, the first product is $\gcd(15,6)=3$ and the remaining product is $15/3=5$. Since 5 divides $6-1$, the split succeeds. With input 2 the products would be 1 and 15, but 15 does not divide $2-1$. The reverse question can also fail. An even number cannot be one more than a multiple of 4.

**What information does one residue reveal?** Modulo 30, the residue 6 splits the factors into two groups with products 6 and 5. It leaves 2 and 3 together. A second residue, 10, is divisible by 2 and leaves 1 modulo 3, so it separates them. `Fork` hands the two group products to a supplied operator. Give the second split to the first as its receiver, and use `Cons` to collect the results in a list ending at `Nil`.

```text
PairFold := [fzdv] f d (f v z)
Fork := [efbz] Cut e b (PairFold f z)
Fork 6 Cons 30 Nil ↝ [6,5]
Fork 6 (Fork 10 Cons) 30 Nil ↝ [2,3,5,1]
Fork 6 (Fork 6 Cons) 15 Nil ↝ [3,1,1,5]
```

The four positions mean “zero then zero, zero then one, one then zero, one then one.” A product of 1 marks an empty group. Repeating the same question leaves the same factors together. In general $k$ residues allow at most $2^k$ different answers. To distinguish $r$ whole prime powers this way we need $2^k\ge r$. That many questions also suffice. Give each prime power a different sequence of answers, then use `Make` to construct the residue for each column. This construction starts with the factorization in hand.

**What operation can the number perform?** `Project n e` multiplies its input by $e$ and takes the remainder. It preserves the input on factors where $e$ is one, and clears it on factors where $e$ is zero. Applying it twice has the same effect as applying it once. `Flip` interchanges the groups. `Sub` subtracts on natural numbers, stopping at zero.

```text
Project := [nex] Rem (B e x) n
Flip := [ne] Rem (Sub (N n) e) n
Project 15 6 2 ↝ 12
Project 15 6 12 ↝ 12
Flip 15 6 ↝ 10
Project 15 6 10 ↝ 0
```

Modulo 15, the residues 6 and 10 preserve opposite groups. Passing a number through both projections leaves zero. [Try separating the factors of 30](https://tertiozhang.github.io/algebra-in-sk/#numbers/idempotent-splits) · [Proof and experiment](../../research/idempotent_splits.md)

## Can squaring skip a power?

Start at 2, multiply by 2 each time, and keep the remainder modulo 56. The sequence begins **2, 4, 8, 16, 32, 8**. The residue 8 is special. Its square is 64, which leaves 8 again. We call it **idempotent**. Now square the current number at every step. This time we see **2, 4, 16, 32, 16**, and the last two repeat. How did we miss the cube of 2? Squaring samples exponents 1, 2, 4, 8, 16 and so on. It skips every multiple of 3.

**Find 8 before computing any of the powers.** Divide 56 by its greatest common divisor with 2, then repeat with the quotient. The successive moduli are $56\to28\to14\to7$. At 7 there is no common factor left. The three divisions tell us it takes three copies of 2 before their product is zero modulo 8. On the remaining modulus 7, the powers 2, 4, 1 return to one after three steps. The exponent must be at least 3 and a multiple of 3. The first one is 3. The previous lesson's `Make 8 7` directly constructs the residue that is zero modulo 8 and one modulo 7. This is 8 modulo 56.

`Quot` takes a quotient, `Gcd` takes a greatest common divisor and `Eq` chooses a branch by equality. `N` adds one and `P` subtracts one, stopping at zero. For coprime inputs with $u>1$, `Order u a` gives the least positive exponent returning one modulo $u$. Assign period one to modulus one. Applied to two numerals, `B` multiplies them. In the definitions below, `Peel a n` passes the number of divisions and the surviving modulus to a receiver. `Profile` also supplies the period. `First` gives the first suitable positive exponent and `Target` recovers the idempotent from the coprime factors. `Power` repeats the operator that multiplies by the base and takes the remainder.

```text
Layer := [an] Quot n (Gcd n a)
Advance := [gantcv] Eq v 1 (c t n) (g g a (Quot n v) (N t) c)
Walk := [gantc] Advance g a n t c (Gcd n a)
Peel := [an] Walk Walk a n 0
Unit := [ua] Eq u 1 1 (Order u (Rem a u))
Profile := [naf] Peel a n ([hu] f h u (Unit u a))
First := [hl] B l (N (Quot (P h) l))
Target := [nu] Make (Quot n u) u
Power := [naj] j (Project n a) (Rem 1 n)
Layer 2 56 ↝ 28
Layer 2 28 ↝ 14
Layer 2 14 ↝ 7
Layer 2 7 ↝ 7
Profile 7 2 ([hul] l) ↝ 3
First 3 3 ↝ 3
Target 56 7 K 99 ↝ 8
Power 56 2 3 ↝ 8
```

**Change the step and the destination may change.** Call the number of divisions $h$ and the period $l$. Raising to the $d$-th power each time samples exponent $d^t$ at step $t$, counting the starting residue as step zero. Wait until $d^t\ge h$. We also need $l$ to divide $d^t$. Apply the same `Peel` to $l$, dividing out everything that $d$ can supply, and call what survives $c$. If $c=1$, the first hit comes when both waits are over. If $c>1$, the steps will always skip the target. `Timing` returns the step where the cycle begins, the surviving factor $c$ and the cycle length. `Max` takes the larger number and `Le` tests less than or equal.

```text
Climb := [gdhtx] Le h x t (g g d h (N t) (B d x))
Wait := [dh] Climb Climb d h 0 1
ReadClock := [dhfrc] f (Max (Wait d h) r) c (Unit c d)
Timing := [dhlf] Peel d l (ReadClock d h f)
Timing 2 3 3 ([tcp] t) ↝ 2
Timing 2 3 3 ([tcp] c) ↝ 3
Timing 2 3 3 ([tcp] p) ↝ 2
Timing 3 3 3 ([tcp] t) ↝ 1
Timing 3 3 3 ([tcp] c) ↝ 1
```

Modulo 56, two squarings enter a cycle of length two. Cubing reaches 8 in one step and stays there. Even a fixed point can miss the idempotent. Modulo 3, cubing 2 gives 2 again, yet its square is 1.

**Can one exponent work for every base?** The least positive exponent sending all residues coprime to a modulus back to one is called the exponent of its unit group. For 24 it is 2. Every number coprime to 24 is odd, and its square is one modulo both 8 and 3. But the square of 2 is 4, and squaring 4 gives 16, a different residue modulo 24. A common exponent must also clear the deepest prime-power component. Since $2^3$ divides 24, take the first positive even exponent at least 3. That gives 4. The same `First` computes the common exponent.

```text
First 3 2 ↝ 4
Power 8 2 2 ↝ 4
Power 8 2 4 ↝ 0
Power 24 2 2 ↝ 4
Power 24 2 4 ↝ 16
```

Among all positive moduli, only **8 and 24** require raising the exponent of the unit group, from 2 to 4 in both cases. The proof covers arbitrarily large moduli. [Change the power at each step](https://tertiozhang.github.io/algebra-in-sk/#numbers/power-arrivals) · [Why only two exceptions occur](../../research/power_arrivals.md)

<a id="power-meetings"></a>
## Same arrival times. Same paths?

```text
M     := [a d] Sub a d
Odd   := [a d u] LE (M a d) (A (Order 2 d) 2) 1 (Rem (d u) (M a d 2))
Land  := [a d u] B (Odd a d u) (d 2)
Meet  := [a d b] LE a (A d (A (Order 2 d) b))
```

At each step raise the current number to power d and keep its remainder modulo 2ᵃ. Start at twice an odd number, 2u, with d positive, even and less than a. `Land a d u` computes the first stop. Use A for addition, B for multiplication, Sub for subtraction, Rem for remainder and LE for “at most”. `Order 2 d` counts how often we can divide d by 2 without a remainder.

Remember that a natural number can act on another number. `d u` gives u to power d, and `d 2` gives 2 to power d. Pull out the factor 2ᵈ. For the odd part we only need the remainder modulo 2 to power a−d. When the remainder must be 1, `Odd` selects 1 directly. For example, every odd square leaves remainder 1 on division by 8.

Take a = 11, so we divide by 2048. To start at 2 and 6 use u = 1 and 3.

```text
Land 11  6 1 ⇒   64       Land 11  6 3 ⇒ 1600
Land 11 10 1 ⇒ 1024       Land 11 10 3 ⇒ 1024

Meet 11  6 2 ⇒ LE 11 (6 + 1 + 2)  ⇒ no
Meet 11 10 2 ⇒ LE 11 (10 + 1 + 2) ⇒ yes
```

Both paths reach 0 after two steps. Power 6 sends them through 64 and 1600 separately. Power 10 brings them together at 1024 one step earlier. Looking only every second step hides the difference.

`Meet` asks if 2 and `2 × (2ᵇ − 1)` meet after one step, for b at least 2. Taking b = 2 gives our pair 2 and 6. Addition and comparison suffice once we have counted the factors of 2. If each reply selects the next b, [three questions distinguish eight diagrams](../../research/power_meetings.md). A fixed list needs at least seven.

[Change the time interval](https://tertiozhang.github.io/algebra-in-sk/#numbers/power-meetings) · [Code and checks](../../research/power_meetings.py)

## How can a route describe an integer solution?

Look for three positive integers $x,y,z$ in increasing or equal order such that $x^2+y^2+z^2=3xyz$. For $(1,2,5)$ both sides equal 30. A solution is called a **Markov triple**. Keep 2 and 5 and replace 1 by $3\times2\times5-1=29$. This gives another solution, $(2,5,29)$. Replacing 29 by the same rule gives back 1.

**Why does the swap work?** Keep $x,y$ fixed and rearrange the equation as $z(3xy-z)=x^2+y^2$. Its two factors can trade places. Both $z$ and $3xy-z$ can therefore serve as the third number. This is the operator `Other`. Below, `B` on two numerals multiplies them. `Sub` subtracts, stopping at zero. `Triple` hands three numbers to a receiver, and `[xyz] z` selects the third. On a solution the subtraction always leaves a positive number.

```text
Other := [xyz] Sub (B 3 (B x y)) z
GoL := [t] t ([xyz] Triple x z (Other x z y))
GoR := [t] t ([xyz] Triple y z (Other y z x))
Other 2 5 29 ↝ 1
Other 2 5 1 ↝ 29
GoL (Triple 1 1 2) ([xyz] z) ↝ 5
GoR (Triple 1 2 5) ([xyz] z) ↝ 29
```

**Why do we find every solution?** For a sorted solution other than $(1,1,1)$ and $(1,1,2)$, replacing the largest number gives a number smaller than the old middle one. Replacing either of the others makes the maximum grow. Every solution except the root $(1,1,1)$ therefore has one smaller neighbor. For example, $(2,5,29)$ goes back to $(1,2,5)$, then to $(1,1,2)$ and finally to $(1,1,1)$. The decreasing numbers cannot fall forever. [Proof of the descent inequality](../../research/markov_routes.md#descent-and-its-two-exceptions)

For the outward route from $(1,1,2)$, write L to keep the smallest and largest numbers, or R to keep the middle and largest. The first two entries coincide at the start, so we name that single turn L. Thus **LR** is the complete address of $(2,5,29)$. The address describes the entire sorted triple. Given only its largest member, we lack the two other inputs to the return rule.

`Step` checks one move. It selects `a,b` at the two starting triples, passes the parent to `l` or `r` when it can continue, and selects `m` on failure. Here `Le` tests less than or equal, `Eq` tests equality, and `N` adds one. `Route` puts these choices together. Supply “add one” for both turns to read the length. The value 99 marks failure in the examples. The candidate $(1,4,10)$ passes the first step but reaches $(1,2,4)$, where the next step fails.

```text
Return := [xylrmu] u (K (Le (N u) y (Le x u (l (Triple x u y)) (r (Triple u x y))) m)) m
Tip := [zabm] Eq z 1 a (Eq z 2 b m)
Case := [ablrmxyz] Le 1 x (Le x y (Le y z (Eq y 1 (Tip z a b m) (Return x y l r m (Other x y z))) m) m) m
Step := [tablrm] t (Case a b l r m)
Fold := [gablrhmt] Step t (h a) (h b) (g g a b l r (B h l) m) (g g a b l r (B h r) m) m
Route := [tablrm] Fold Fold a b l r I m t
Step (Triple 2 5 29) 0 0 I I 99 ([xyz] z) ↝ 5
Route (Triple 2 5 29) 0 0 N N 99 ↝ 2
Route (Triple 1 4 10) 0 0 N N 99 ↝ 99
```

**The same LR can act on functions.** Write two numbers $(u,v)$ on a slip of paper. `Upper` changes them to $(u+v,v)$ and `Lower` changes them to $(u,u+v)$. Now keep two functions $X,Y$ that act on these slips. L retains $X$ and the composite $X\circ Y$. R retains $Y$ and $X\circ Y$. Here `B X Y` means to run $Y$ first and then $X$.

How do we read a number from a function? Supply $(1,0)$ and $(0,1)$. Add the first entry of the first output and the second entry of the second output. The sum is called the **trace** of the matrix. For example, running `Lower` and then `Upper` gives outputs $(2,1)$ and $(1,1)$, with trace $2+1=3$. On this tree the traces of $X,Y,X\circ Y$, each divided by three, give the triple. Below, `Right` takes the second entry and `Quot` takes a quotient. The last line feeds the route read from three numbers directly to the function actions, without first printing LR.

```text
Upper := [p] p ([xy] Pair (Plus x y) y)
Lower := [p] p ([xy] Pair x (Plus x y))
Seed := Pair (B Upper Lower) (B Lower Upper)
Keep := [p] p ([xy] Pair x (B x y))
Swap := [p] p ([xy] Pair y (B x y))
East := Pair 1 0
North := Pair 0 1
Trace := [f] Plus (f East K) (f North Right)
Label := [f] Quot (Trace f) 3
Decode := [p] p ([xy] Triple (Label x) (Label y) (Label (B x y)))
Trace (B Upper Lower) ↝ 3
Decode Seed ([xyz] z) ↝ 2
Decode (Keep Seed) ([xyz] z) ↝ 5
Decode (Swap (Keep Seed)) ([xyz] z) ↝ 29
Decode (Route (Triple 2 5 29) 0 Seed Keep Swap 99) ([xyz] z) ↝ 29
```

One realization grows by multiplication and subtraction. The other grows by selecting and composing functions. Both decode to the same three numbers at every node. Reduction cost depends on how the result is observed. [Compare the two realizations](https://tertiozhang.github.io/algebra-in-sk/#numbers/markov-routes) · [Why traces follow the same swaps](../../research/markov_routes.md#lifting-the-route-to-column-actions)

## Where does the first large coefficient come from?

In $1-t+t^2$, the number multiplying $t$ is $-1$. We call it a **coefficient**. How large can these numbers be in a factor of $t^n-1$? Give each divisor of $n$ its own factor. At index 1 take $t-1$. At each later index divide $t^n-1$ by the factors already assigned to its smaller divisors. For instance, $t^3-1=(t-1)(1+t+t^2)$, so the factor at index 3 is $1+t+t^2$. The factor assigned to index $n$ is called the **cyclotomic polynomial** $\Phi_n$.

We can ask for one coefficient without writing the whole polynomial. Use the [coefficient streams from the forward-step lesson](#what-if-we-can-only-move-forwards). `Unit` has one at position zero and zeros thereafter, `Zeros Zeros` contains only zeros, and `At` reads one position. `Pad` puts a zero at the front, `Zip Zip` adds matching positions, and `Allow d` adds copies shifted by $0,d,2d,\ldots$. Every symbol expands to S, K and application.

```text
ZeroRow := Zeros Zeros
Seed := Pair Unit ZeroRow
Sum := Zip Zip
Cross := [dab] Pair (Sum a (d Pad b)) (Sum b (d Pad a))
Cut := [dt] t (Cross d)
Spread := [dab] Pair (Allow d a) (Allow d b)
Fill := [dt] t (Spread d)
Read := [jt] t ([ab] Pair (At j a) (At j b))
```

In the next two blocks, K selects the first entry of a pair and Right selects the second. A pair of streams stores two counts at each position. Their difference is the coefficient. `Cut d` multiplies by $1-t^d$. It copies each stream to the other side, shifted by $d$, so that the shifted copy is subtracted. `Fill d` divides by the same factor, using the shifted copies from `Allow`. A positive and a negative contribution may arrive at the same position.

```text
Base := [dab] a d
Fresh := [pgdab] B (g (B p d) a b) (g d b a)
Lift := [pgd] g (B p d)
Phi9 := (Lift 3 (Fresh 3 Base)) 1 Cut Fill Seed
Phi105 := (Fresh 7 (Fresh 5 (Fresh 3 Base))) 1 Cut Fill Seed
Read 3 Phi9 K ↝ 1
Read 7 Phi105 K ↝ 1
Read 7 Phi105 Right ↝ 3
Read 8 Phi105 K ↝ 2
Read 8 Phi105 Right ↝ 3
Trim := [p] p ([ab] Pair (b P a) (a P b))
Trim (Read 7 Phi105) K ↝ 0
Trim (Read 7 Phi105) Right ↝ 2
```

How does the index enter the calculation? Start with `Base`, the instruction for $1-t$. On introducing a fresh prime $p$, take the old expression with $t$ replaced by $t^p$ and divide it by the old expression. In `Fresh`, swapping the inputs `a,b` exchanges multiplication and division. If the prime already occurs, `Lift` only replaces $t$ by $t^p$. Thus $9=3\times3$ uses one of each instruction, whereas $105=3\times5\times7$ uses three fresh primes. The initial sign convention gives $1-t$ at index 1; switching the two streams there returns $\Phi_1=t-1$.

The last two readings use the predecessor `P`, which subtracts one down to a minimum of zero. `Trim` cancels equal numbers of positive and negative contributions inside SK. It turns the two counts $(1,3)$ into $(0,2)$, the signed representation of $-2$.

**Why does degree seven give $-2$?** Through degree seven the factor at 105 acts like $(1-t^3)(1-t^5)(1-t^7)/(1-t)$. Dividing by $1-t$ puts a 1 in every position. Each of the three shifts, by 3, 5 and 7, now subtracts one at position seven. No two shifts fit together there. The SK readings give $1-3=-2$. At degree eight the shifts by 3 and 5 fit together for the first time. A double subtraction contributes one positive copy, so the readings give $2-3=-1$.

Before index 105 every coefficient has magnitude at most one. The same counting idea also constructs a coefficient equal to **any chosen integer** at a suitable index. For instance, at degree 23 the five primes 11, 13, 17, 19 and 23 each contribute one subtraction and no two fit together. Their product has coefficient $1-5=-4$ there. Doubling this odd index flips the sign at every odd degree and gives $+4$. [Try these coefficients](https://tertiozhang.github.io/algebra-in-sk/#numbers/cyclotomic) · [Why 105 is first and why the construction continues](../../research/cyclotomic_streams.md)

## How many positions certify an infinite cover?

Put a mark on every even number. On a second line, mark 1, 4, 7 and every third number after that. Read the two lines together starting at zero. The counts are **1, 1, 1, 0**. Three positions looked perfect, but 3 has no mark. A row $(a,m)$ marks $a,a+m,a+2m,\ldots$ for $0\le a<m$. An **exact cover** gives every nonnegative integer exactly one mark.

Use the [streams for forward steps](#what-if-we-can-only-move-forwards). `Unit` has a single 1 at the start. `Allow m Unit` puts a 1 at each multiple of $m$. Applying `Pad` another $a$ times shifts all those marks to the right. `Sum = Zip Zip` adds corresponding counts. A package holds two things: a safe number of positions to check, selected by `K`, and the counts, selected by `Right = S K`. `P` subtracts one down to zero.

```text
Row := [am] a Pad (Allow m Unit)
Start := Pair 1 (Zeros Zeros)
Put := [amdt] Pair (Plus d (P m)) (Sum (Row a m) t)
Insert := [amu] u (Put a m)
Bad := Insert 1 3 (Insert 0 2 Start)
Good := Insert 3 4 (Insert 1 4 (Insert 0 2 Start))
At 2 (Bad Right) ↝ 1
At 3 (Bad Right) ↝ 0
Good K ↝ 8
```

Why does a finite test work? For each period $m$, write the fractions $0/m,1/m,\ldots,(m-1)/m$ and cross out duplicates across all the rows. Include zero even for an empty list. Call the number left $W$. If the first $W$ counts are one, every later count is one too. The reason is that the difference from the all-ones stream is a fraction of polynomials with numerator of degree less than $W$. If its first $W$ coefficients vanish, that numerator must be zero. For periods 2 and 3, the distinct fractions are $0,1/2,1/3,2/3$. The gap at position 3 shows why the fourth check matters. [The prefix proof](../../research/exact_covers.md#why-a-finite-prefix-suffices)

The SK package computes its own safe bound. All the rows share zero, so inserting period $m$ can add at most $m-1$ fractions. Start at 1 and add $m-1$ per row. `Test` compares this many entries with ones. At a mismatch it passes the position and both counts to the receiver. In these examples 99 signals success. `Eq` selects its first branch when two numerals are equal, `N` adds one, and `Tail` drops the first entry.

```text
OnesStep := [gh] h 1 (g g)
Ones := OnesStep OnesStep
Stop := [uviyf] y
Walk := [guviyf] ([ab] Eq a b (g (Tail u) (Tail v) (N i) y f) (f i a b)) (u K) (v K)
Same := [duv] d Walk Stop u v 0
Test := [u] u ([dt] Same d t Ones)
Test Bad 99 ([iab] i) ↝ 3
Test Bad 99 ([iab] a) ↝ 0
Test Good 99 ([iab] i) ↝ 99
```

**Why must the largest period repeat?** Group the positions in one common period into a polynomial. A row contributes one power of $t$ for each mark, and exact coverage gives $1+t+\cdots+t^{L-1}$. The cyclotomic factor from the previous lesson cancels the contributions of every smaller period when we evaluate at a primitive root of the largest period $m>1$. The remaining marks from period $m$ must cancel each other. A single mark contributes a nonzero power, so there must be at least two. [Why these terms cancel](../../research/exact_covers.md#why-a-maximal-modulus-repeats)

For a power of a prime the marks must come in complete groups. For example, at largest period 8, a row starting at 3 forces one starting at 7. They merge into the numbers starting at 3 with period 4. Read the code in the opposite direction: `Split a m p` replaces one row by $p$ rows of period $mp$, starting at $a,a+m,\ldots,a+(p-1)m$. It inserts these rows into the supplied package. The last calculation proves that the two count streams in the example agree forever, since eight positions suffice for periods 4 and 8.

```text
Grow := [mdbu] Pair (Plus b m) (Insert b d u)
Advance := [mdv] v (Grow m d)
Split := [ampu] p (Advance m (B m p)) (Pair a u) Right
Fine := Split 3 4 2 Start
Coarse := Insert 3 4 Start
Same 8 (Fine Right) (Coarse Right) 1 ([iab] 0) ↝ 1
```

There is a shortcut when the only other row covers the even numbers. The rows with period 8 must then cover all the odd numbers. The four rows starting at 1, 3, 5 and 7 combine directly into one row of period 2. In general the combined marks at one period must also repeat with the common period of the other rows.

For two allowed periods $m,n$, the sufficient number is exactly $m+n-\gcd(m,n)$ in the worst case. For 101 and 103 this gives 203 positions out of a common period of 10,403. There are choices of rows that match at the first 202 positions and fail at the next. [Inspect the counts](https://tertiozhang.github.io/algebra-in-sk/#numbers/exact-covers) · [Construct the last possible gap or overlap](../../research/exact_covers.md#two-periods-attain-the-bound)

## What divides every value of a polynomial?

Multiply three consecutive integers. At inputs 0, 1, 2 and 3, the expression $x(x-1)(x-2)$ gives 0, 0, 0 and 6. Why can we stop there? One out of every three consecutive integers is a multiple of 3, and at least one is even. So **every product is divisible by 6**. Since 6 itself occurs, no larger positive number divides them all. This greatest common divisor is called the *fixed divisor*.

First give the polynomial an SK name. The list entries multiply the expressions $1,x,x(x-1),x(x-1)(x-2),\ldots$ in order. A pair represents its first count minus its second. `Mag` takes the absolute value, `Up` adds one and `Down` subtracts one. `N` and `P` advance and retreat one natural count. `Eq a b yes no` chooses the first answer when the counts agree. `FoldList` applies one operation per list entry, starting with the head and giving the operation the folded tail. `Nest c f x` computes $c+x f(x-1)$, returning $c$ immediately at zero. [Signed addition and multiplication](#what-changes-when-we-allow-subtraction) · [The SK list fold](../../research/partitions.py)

```text
Z0 := Pair 0 0
Z1 := Pair 1 0
Mag := [v] Trim v Plus
Up := [v] v ([ab] b (K (Pair a (P b))) (Pair (N a) b))
Down := [v] v ([ab] a (K (Pair (P a) b)) (Pair a (N b)))
Nest := [cfx] x ([ab] Eq a b c (Add c (ZMul x (f (Down x)))))
Value := [l] FoldList Nest (K Z0) l
Cubic := Cons Z0 (Cons Z0 (Cons Z0 (Cons Z1 Nil)))
Mag (Value Cubic (Pair 3 0)) ↝ 6
```

For an integer polynomial of degree at most $d$, any $d+1$ consecutive values suffice. A *degree* is the largest exponent after expanding. For degree three the fourth difference vanishes, so each next value is obtained from the previous four by integer additions and subtractions. The same equality also gives the preceding value. Any common divisor of four consecutive values therefore divides every value in both directions.

```text
Stop := [xg] g
Probe := [fhxg] Eq g 1 1 (h (Up x) (Gcd g (Mag (f x))))
Scan := [nfxg] n (Probe f) Stop x g
All := [dfx] Scan (N d) f x 0
FactStep := [hbw] h (N b) (B b w)
Fact := [d] d FactStep (K I) 1 1
Monic := [dfx] Scan d f x (Fact d)
All 3 (Value Cubic) Z0 ↝ 6
Monic 3 (Value Cubic) Z0 ↝ 6
```

`All` starts the running gcd at 0. Once the gcd reaches 1, `Probe` returns 1 immediately. If the leading coefficient is 1 (a *monic* polynomial), start at $d!$ instead. Here $3!=1\times2\times3=6$. The third difference of any monic cubic is 6, so combining 6 with its first three values suffices. `Monic` gets 6 from the three zeros. Giving the correct degree matters. If we call $x(x-1)$ linear, the inputs 0 and 1 both give zero and we miss the 2 at the next input.

When the coefficient list itself is available, multiply entry number $k$ by $k!$, starting with $0!=1$, and take the gcd. For our list the weighted entries are $0,0,0,6$. Adding 2 to the polynomial changes only the first entry. Its fixed divisor drops to $\gcd(2,6)=2$.

```text
End := [bwg] g
Weigh := [chbwg] Eq g 1 1 (h (N b) (B b w) (Gcd g (B w (Mag c))))
Weights := [l] FoldList Weigh End l 1 1 0
Weights Cubic ↝ 6
Weights (Cons (Pair 2 0) (Cons Z0 (Cons Z0 (Cons Z1 Nil)))) ↝ 2
```

For a particular polynomial, two well-chosen values can always give the right gcd. Finding the right pair depends on the polynomial. For $x^2+5x+12$, inputs 0 and 1 give 12 and 18, with gcd 6. Change the second input to 2 and the values become 12 and 26. Their gcd is 2, which is the fixed divisor. [Why a suitable pair always exists](../../research/fixed_divisors.md#two-well-chosen-values-for-a-particular-polynomial)

[Try eight polynomials](https://tertiozhang.github.io/algebra-in-sk/#numbers/fixed-divisors) · [Proof, including why two adaptive queries cannot suffice for every monic cubic](../../research/fixed_divisors.md)

## When does a remainder map stay reversible?

Put each input into a box labelled by its remainder on division by 3. The expressions $x$, $x^3$ and $x+3x^2$ all send boxes 0, 1 and 2 back to themselves. Now split each box into three. For instance, box 1 contains the residues 1, 4 and 7 modulo 9. Which expressions still hit every output exactly once? Such a rearrangement is a **permutation**. Each output leads back to a unique input.

Start with three actions. The identity `I = S K K` returns its input. On natural numbers `B` multiplies and `Plus` adds. `Value p f a` gives input $a$ to the expression $f$ and takes its remainder modulo $p^2$. An arrow reads the resulting numeral by applying it to two fresh symbols. [The SK remainder operator](../../research/number_remainder.py)

```text
Cube := [x] B x (B x x)
Square := [x] B x x
Shift := [x] Plus x (B 3 (Square x))
Value := [pfa] Rem (f a) (B p p)
Value 3 Cube 1 ↝ 1
Value 3 Cube 4 ↝ 1
Value 3 I 4 ↝ 4
Value 3 Shift 4 ↝ 7
```

Cubing sends both 1 and 4 to 1 modulo 9, so the output cannot tell them apart. More generally, within one box the inputs advance from $a$ to $a+p$ to $a+2p$. **Each step changes the output by the same amount modulo $p^2$.** When a polynomial is expanded, all terms containing two factors of $p$ vanish modulo $p^2$. Below, `r` and `u` stand for the first two outputs. `Sub m r u` gives the nonnegative remainder of $u-r$ modulo $m$. The step number `t` starts at zero.

```text
Sum := [mxy] Rem (Plus x y) m
Sub := [mxy] Rem (Plus y (B (P m) x)) m
Affine := [mrut] Sum m r (B t (Sub m r u))
Affine 9 1 1 2 ↝ 1
Affine 9 1 4 2 ↝ 7
```

The first calculation recovers the cube at input 7. The second recovers the identity there. Divide the change in output by $p$. If the result is zero modulo $p$, the whole box collapses to one output. Otherwise, since $p$ is prime, the steps visit every output in that box. Check also that different boxes have different low output digits. Together these tests decide the permutation. The proof shows that once an integer polynomial passes at this level, it passes at every higher power of the same prime.

```text
Not := [v] v (S K) K
Step := [qha] q a (h (N a)) 0
Every := [nq] n (Step q) (K K) 0
Fresh := [lab] Not (Eq (l a) (l b))
RowOK := [lrua] Eq (r a) (u a) 0 (Every a (Fresh l a))
Check := [pru] Every p (RowOK ([a] Rem (r a) p) r u)
Test := [pf] Check p (Value p f) ([a] Value p f (Plus a p))
Test 3 I 1 0 ↝ 1
Test 3 Cube 1 0 ↝ 0
Test 3 Shift 1 0 ↝ 1
```

`Every n q` checks the predicate at 0 through $n-1$, stopping at the first false answer. `K` selects true and `0 = K I` selects false. The `S K` inside `Not` also selects its second argument. `RowOK` checks for a collision within the current box and uses `Fresh` to compare its low digit with those of earlier boxes. The final `1 0` reads the truth value as a number. One input to `Test` is an executable expression. Replacing that input compares different implementations of the same table modulo 3.

[Switch prime or expression](https://tertiozhang.github.io/algebra-in-sk/#numbers/permutation-lifts) · [Why two probes per box are sharp and how many permutations exist modulo 9](../../research/permutation_lifts.md)

## Which points can you see from the origin?

Mark $(2,3)$ on squared paper by moving two squares right and three up. Draw a straight segment back to the origin. It meets no other lattice point along the way. Now continue on the same ray to $(14,21)$. Both coordinates of $(2,3)$ have been multiplied by 7, and you pass its first six multiples before reaching the seventh. The first point is **visible** and the second is **hidden**.

```text
Visible := [xy] Eq (Gcd x y) 1
Between := [xy] P (Gcd x y)
Visible 2 3 1 0 ↝ 1
Visible 14 21 1 0 ↝ 0
Between 14 21 ↝ 6
```

`Gcd` finds the greatest common divisor of the coordinates. It tells us how many copies of the smallest integer step make up the segment. Subtract one to count the points strictly between its ends. `Eq` checks equality, `P` steps a natural number back by one, and the final `1 0` reads true or false as a number. [Euclid's algorithm in SK](../../research/euclid.py)

**Can you draw a pattern and find somewhere it occurs?** Start with four corners of a unit square. There is one even and one odd horizontal coordinate, and likewise for the vertical coordinates. One corner necessarily has two even coordinates. All four cannot be visible. All four *can* be hidden: at lower left $(14,20)$ their gcds in row order are 2, 5, 7 and 3. Of the 16 possible patterns of four lights, only the all-visible one is impossible. [Toggle the four corners](https://tertiozhang.github.io/algebra-in-sk/#numbers/visible-patches)

Record the required lights by their offsets from the lower left. `Pair i j` holds two coordinates, `Cons` adds a list entry and `Nil` is the empty list. Start with a blank for every pair of remainders modulo $p$. `Block` crosses out the pair occupied by one light. `FoldList` does this for the entire list. `Gap` asks whether a blank remains. `Any p q` gives the numbers 0 through $p-1$ to a predicate $q$ and returns true as soon as one passes.

```text
Try := [qha] q a K (h (N a))
Any := [nq] n (Try q) (K 0) 0
Free := [ab] K
Block := [pvh] v ([ijab] Eq (Rem i p) a (Eq (Rem j p) b 0 (h a b)) (h a b))
Gap := [pm] Any p ([a] Any p (m a))
Fits := [pl] Gap p (FoldList (Block p) Free l)
Three := Cons (Pair 0 1) (Cons (Pair 1 0) (Cons (Pair 1 1) Nil))
Four := Cons (Pair 0 0) Three
Fits 2 Four 1 0 ↝ 0
Fits 2 Three 1 0 ↝ 1
```

Why must a blank remain? A translation rearranges the residue pairs. If lights cover every pair, some light always lands at a point with both coordinates divisible by $p$. Conversely, if there is a blank for every prime, the Chinese remainder theorem gives a placement that keeps every required light visible. Any finite collection of other specified points can be made hidden there. In growing squares the fraction of visible points approaches 60.8%, yet elsewhere arbitrarily large squares can be completely hidden. [Build a placement and count the visible fraction](../../research/visible_patches.md)

With $n$ lights, only moduli satisfying $m^2\le n$ need to be checked. A larger table necessarily has a blank. It suffices to try consecutive moduli starting at 2. A full table for a composite would give a full table for each prime dividing it. `B m m` gives $m^2$. Applying `P` to it $n$ times leaves a positive number when the table is too large to fill. At that point the check succeeds. The empty list says that any finite collection of specified points can all be hidden.

```text
Length := FoldList ([xh] N h) 0
Step := [lnhm] (n P (B m m)) (K K) (Fits m l (h (N m)) 0)
Bounded := [ln] n (Step l n) (K K) 2
Allowed := [l] Bounded l (Length l)
Allowed Four 1 0 ↝ 0
Allowed Three 1 0 ↝ 1
Allowed Nil 1 0 ↝ 1
```

[The general test and the 377 patterns in a three-by-three square](../../research/visible_patches.md#what-can-and-cannot-occur)

## Can counting dots recover an area?

Draw a triangle from $(0,0)$ to $(1,0)$ to $(0,1)$ and back. Two copies make a unit square, so its area is one half. We can store its boundary as an action: give it a rule for an edge and it applies the rule along the sides. `Pair x y` names a vertex. `Via` adds a stop and `End` closes the final side back to the first vertex. `Loop` starts the walk. `Join` lets two boundary walks contribute to the same calculation.

```text
End := [apfz] f p a z
Via := [qhapfz] f p q (h a q f z)
Loop := [ahfz] h a a f z
Join := [uvfz] u f (v f z)
Unit := Loop (Pair 0 0) (Via (Pair 1 0) (Via (Pair 0 1) End))
```

**Give the triangle two different rules.** The first adds up boundary points. On an edge that goes three places across and two up, the `Gcd` of 3 and 2 is 1: there is one primitive step. Adding the step counts around the boundary counts each boundary point once. The second rule measures area. On the edge from $(a,b)$ to $(c,d)$, keep the products $ad$ and $bc$ in two separate sums. Their difference in absolute value is twice the area after the walk closes. `Dist` gives the absolute difference of two natural numbers. `B` multiplies them. The receivers `K` and `0 = K I` read the first and second results.

```text
Dist := [ab] Plus (a P b) (b P a)
Rim := [pqz] p ([ab] q ([cd] Plus (Gcd (Dist a c) (Dist b d)) z))
Pos := [pqz] p ([ab] q ([cd] Plus (B a d) z))
Neg := [pqz] p ([ab] q ([cd] Plus (B b c) z))
Measure := [wf] f (Dist (w Pos 0) (w Neg 0)) (w Rim 0)
Measure Unit K ↝ 1
Measure Unit 0 ↝ 3
```

The triangle has double area 1 and three dots on its edges. More generally, in a filled lattice polygon you can go the other way: count each interior dot as one square unit, count each boundary dot as half a square unit, and subtract one. This is **Pick's theorem**. To see why, divide the polygon into triangles until their only lattice points are their corners. Each small triangle has area one half. Counting how the triangles share edges gives the formula. For a connected region add one more square unit per hole. To measure it with `Join`, walk around the holes in the opposite direction to the outside. [Why the small triangles have the same area](../../research/lattice_area.md#why-an-empty-lattice-triangle-has-area-one-half)

A narrow $1\times7$ rectangle has 16 boundary dots and none inside. A $3\times3$ square with the interior of the central unit square removed also has 16 boundary dots and none inside. Their areas are 7 and 8. Counting the hole makes the difference.

**Enlarge a drawing.** Multiplying each coordinate by $n$ multiplies the area by $n^2$ and the boundary dot count by $n$. Below, $h$ counts holes, $d$ is the original double area, and $b$ is the original boundary count. `Inside` gives the interior dots at scale $n$, and `Count` includes the boundary. In these formulas $n$ is a positive integer. `P` subtracts one natural step and `Half` takes the quotient on division by two.

```text
Half := [x] Div x 2 K
Inside := [hdbn] Half ((Plus (B n b) (B 2 h)) P (Plus (B n (B n d)) 2))
Count := [hdbn] Plus (B n b) (Inside h d b n)
Bend := [abc] (B 2 b) P (Plus a c)
Measure Unit ([db] Count 0 d b 2) ↝ 6
Count 1 16 16 2 ↝ 48
Count 0 17 13 2 ↝ 48
Bend 16 48 96 ↝ 16
Bend 16 48 97 ↝ 17
```

The frame and a solid pentagon both give 16 dots at scale 1 and 48 at scale 2. Scale 3 finally separates them. The frame gives 96: the two increases are 32 and 48, so the increase itself grows by 16. The pentagon gives 97: its increases are 32 and 49, so their difference is 17. `Bend` reads that second difference. It always equals twice the original area, even when the number of holes is unknown. [Compare the two outlines](https://tertiozhang.github.io/algebra-in-sk/#numbers/lattice-area) · [The dilation proof and a solid where the planar rule fails](../../research/lattice_area.md#recovering-area-by-observing-dilations)

## Can everyone have the requested number of friends?

Four people labelled 1, 2, 3 and 4 would like 2, 2, 1 and 1 friends respectively. Each friendship uses one place at each end. Draw a line for that friendship. The number of lines meeting a person is their **degree**.

Represent the graph itself as an action. Give it a rule `f` and a starting value `z`, and it applies `f i j` once for every edge. `Star v q h` attaches vertex `v` to each person on list `q`, extending graph `h`. In `Net`, `Tags` labels the requests before `Sort` arranges them by decreasing degree. `Round` constructs a graph one vertex at a time. `Scan` gives the resulting graph a counting rule. Its last argument is the value to return if the requests are impossible. [Expand the SK definitions of Tags, Sort and Round](../../research/degree_lists.md#the-sk-constructor)

```text
Star := [vqhfz] FoldList ([jt] f v j t) (h f z) q
Net := [w] Round Round (Sort (Tags w))
Scan := [wfzh] Net w ([g] g f z) h
Tick := [ijt] N t
Touch := [vijt] Equal v i (N t) (Equal v j (N t) t)
Possible := [w] Net w (K 1) 0
Four := Cons 2 (Cons 2 (Cons 1 (Cons 1 Nil)))
Crowded := Cons 3 (Cons 3 (Cons 1 (Cons 1 Nil)))
```

**Start with the person who needs the most friends.** Join person 1 to people 2 and 3. Set person 1 aside. Person 2 still needs one friend, person 3 has enough, and person 4 still needs one. Add the edge 2–4. All four requests are met. Giving person 1 both of the degree-one partners instead would leave person 2 stranded. Choosing partners with the most unfilled places always preserves an existing solution. [Why this choice works](../../research/degree_lists.md#one-choice-suffices-at-each-step)

```text
Possible Four ↝ 1
Scan Four Tick 0 r ↝ 3
Scan Four (Touch 1) 0 r ↝ 2
Possible Crowded ↝ 0
Scan Crowded Tick 0 r ↝ r
Scan Nil Tick 0 r ↝ 0
```

`Tick` counts three edges. Give the same graph `Touch 1` and it counts the two edges incident to person 1. In `Crowded`, both of the first two people have to know everyone. The last two people would then each have at least two friends, exceeding their requests. This failure returns the reserved marker `r`. The empty list succeeds and its graph has zero edges. Three requests of zero give the same edge count. Keep the original list length to tell how many isolated people there are in these two examples.

**What can degrees hide?** Six people with two friends each can form two separate triangles. Open one edge in each triangle and reconnect their four endpoints across the gap to make a six-person ring. Nobody's friend count changes. Every person has two edges, so each component is a cycle of at least three people. Six people can form only these two shapes. There are 20 choices of a first triple. Exchanging the two triples gives the same graph, leaving 10 pairs of triangles. For a ring, fix person 1 at the start. The five others have 120 orders, and reversal gives the same ring, leaving 60. The degree list therefore has exactly 70 labelled realizations. More generally, any two graphs on the same labelled people with the same degree at each label can be joined by a sequence of such legal switches. [Switch two edges](https://tertiozhang.github.io/algebra-in-sk/#numbers/degree-lists) · [Proof for all finite graphs](../../research/degree_lists.md#from-one-realization-to-every-other)

## Can eight letters contain every three-letter word?

Choose A or B three times and you can make eight words. Write letters in a ring. Start at any position and read three letters clockwise. Eight different words need at least eight starting positions. Can eight letters really suffice?

Label A and B by 0 and 1. The term `Ring q n` returns a list of letters for a ring covering all length-n words over q symbols. To build the example, remember the last two letters. Number AA, AB, BA and BB as 0, 1, 2 and 3. `Shift` slides the window. Appending A at AB reads the word ABA and leaves BA as the next ending.

```text
Shift := [qmva] Div (Plus (B q v) a) m Right
Run := [qml] Walk (Bank q m l) 0
Down := [n] n ([fd] Cons (P d) (f (P d))) (K Nil) n
Uniform := [qm] Run q m (m (Cons (Down q)) Nil)
Ring := [qn] Uniform q ((P n) (B q) 1)
AB := Cons 0 (Cons 1 Nil)
```

`Down 2` lists B first and A second. `Uniform` gives every ending its own copy of this list. `Bank` computes the next ending for each choice. `Walk` uses up one entry on each step, so a return to the same ending must take the next entry. `Right` selects the remainder after division, `B` multiplies in this expression and `P` takes the predecessor. [Expand Bank and Walk into SK](../../research/word_rings.md#the-sk-constructor)

```text
Down 3 ↝ [2,1,0]
Shift 2 4 1 0 ↝ 2
Ring 2 3 ↝ [1,1,1,0,1,0,0,0]
Run 2 4 (4 (Cons AB) Nil) ↝ [0,1,0,0]
Ring 3 2 ↝ [2,2,1,2,0,1,1,0,0]
```

The third line emits **BBBABAAA**. Rotate the same ring to start at AAA and it reads **AAABBBAB**. Its eight successive windows are **AAA, AAB, ABB, BBB, BBA, BAB, ABA, BAA**. The last two cross the seam. All eight starting places are used. A ring with this property is a **de Bruijn cycle**.

**Why save A for last?** Suppose the walk returned to AA and ran out of exits there too soon. The used edges form a closed walk, so arrivals match departures at every ending. The unused edges still balance as well. From any ending with an unused departure, the last A remains available. Follow it. That unused arrival means the next ending also has an unused departure. At most two appended As lead to AA, contradicting exhaustion there. In the fourth line each ending instead prefers A. It emits ABAA and stops. The last exit from BB leads back to BB itself.

With three symbols the last line uses nine positions to cover all two-letter words. With two symbols and words of length three there are exactly two rings up to rotation. The other one starts **AAABABBB**. [Change the four preferences](https://tertiozhang.github.io/algebra-in-sk/#numbers/word-rings) · [Count all the rings](../../research/word_rings.md#counting-the-rings)

[Continue to Lesson 8](08-counting.md) to give one number to another. That lesson builds a different addition term by bracket abstraction. Both terms give `m f (n f x)`.

## Can everyone choose a different slot?

Three people each need a slot. Person 1 can take A or B, person 2 can take B or C, and person 3 can take only A. Imagine 1 taking A and 2 taking B. How can 3 get in?

Write 0, 1, 2 for A, B, C. Each row lists one person's choices. `Offer` is the three rows above. `Blocked` removes C from the second row. `Report` tries to seat everyone and then reads the requested slots in order.

```text
OneSlot := [a] Cons a Nil
TwoSlots := [ab] Cons a (OneSlot b)
ThreeRows := [abc] Cons a (Cons b (Cons c Nil))
Slots := Cons 0 (TwoSlots 1 2)
Offer := ThreeRows (TwoSlots 0 1) (TwoSlots 1 2) (OneSlot 0)
Blocked := ThreeRows (TwoSlots 0 1) (OneSlot 1) (OneSlot 0)
Report := [la] Match l ([m] Cons 1 (Map ([j] m j ([c] c K) 0) a)) (Cons 0)
```

`[a]` means “give this expression the name a for its input”. `Cons` puts one item at the front of a list and `Nil` ends it. `Match` processes one person at a time. Its two arguments after l say what to do with a completed assignment or a group competing for too few slots. The first applies the assignment m to each requested slot using `Map`. The second puts 0 in front of the group of people. [Expand Match into S and K](../../research/distinct_representatives.md#the-closed-sk-term)

```text
Report Offer Slots ↝ [1,3,1,2]
Report Blocked Slots ↝ [0,2,1,3]
Report (Cons Nil Nil) Slots ↝ [0,1]
Report Nil Slots ↝ [1,0,0,0]
```

Read the first line as “success, with people 3, 1 and 2 in slots A, B and C”. The moves work backwards from the empty slot. Move 2 from B to C, move 1 from A to B, then give A to 3. Refusing to change an earlier choice would have lost this solution.

The second line begins with 0. The people named after it can use only A and B between them. Three people cannot share two slots under our rule. Cross out **any one** of the three and the others can be seated. The third line shows how a single person with no choices gives a one-person shortage. In the last line nobody applied, so the assignment succeeds and all three slots are empty.

For any group, count the different slots on all its rows together. Everyone can be seated exactly when each group has at least as many slots as people. This is **Hall's marriage theorem**. At the first failed arrival the SK search finds the smallest group responsible. Within the prefix processed so far, removing exactly one person repairs the assignment precisely when that person belongs to the reported group. [Change the allowed slots](https://tertiozhang.github.io/algebra-in-sk/#numbers/representatives) · [Why the group is unique](../../research/distinct_representatives.md#why-failure-identifies-the-least-deficient-group)

<a id="prime-run"></a>
## Which end should choose first?

Give 24, 25, 26 and 27 different prime divisors. If 24 takes its largest prime, 3, then 27 has nothing left. Group the factors in 24 = 2 × 2 × 2 × 3. The three twos give 8, which beats 3. Rank the primes by the size of these groups multiplied out. Now the four numbers take 2, 5, 13 and 3.

Each number gets a list. `Push` puts an option first and `Node` puts a list first. `Member` uses `Equal` to check whether a label is taken. `Scan` makes one pass. `Both` can start over from the other end.

```text
I        := S K K
B        := S (K S) K
Member   := [i l] Fold ([a t] Equal a i K t) 0 l
Empty    := [t u n] n
Push     := [p g t u n] Member p u (g t u n) (t (Cons p u) n)
Node     := [r w h z] h r (w h z)
Back     := [r t g] t (r g)
Done     := [i u n] Cons i u
Scan     := [w i d n] w d I (Done i) Nil n
Both     := [w] Scan w 1 B (Scan w 2 Back Nil)
R        := Push 4 (Push 1 (Push 3 (Push 2 Empty)))
W        := Node R (Node (Push 2 Empty) (Node (Push 4 Empty) 0))
```

Read `Push` with p as the current label and u as the list of used labels. If p is taken, try the remaining options g. Otherwise record p and continue to the next row t. When a row runs out, return n. Putting the opposite scan in that position gives `Both`.

Try the numbers from 2184 through 2197. Set aside a number if its first choice appears nowhere on any other list. It always gets that choice. Repeat until only three lists remain.

| Number | Grouped factors | Preference |
|---|---|---|
| 2184 | 13 × 8 × 7 × 3 | 13, 2, 7, 3 |
| 2187 | 3⁷ | 3 |
| 2197 | 13³ | 13 |

Number the primes 2, 3, 7, 13 as 1, 2, 3, 4 to get W above. The host prepares the lists and labels. SK makes the choices.

```text
Scan W 1 B Nil    ↝ []
Scan W 2 Back Nil ↝ [2,1,2,4]
Both W            ↝ [2,1,2,4]
```

The empty list means the forward pass got stuck. After 2184 takes 13, nothing remains for 2197. The first 2 on the second line means we started from the right. Each newly chosen label goes at the front, so the remaining 1, 2, 4 now read in increasing order of the original numbers. They assign 2, 3, 13 to 2184, 2187, 2197.

For up to 30 consecutive composite numbers, at least one direction works, however large the starting number. [Change direction](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-run) · [Why a finite check suffices](../../research/prime_run.md)

## How small can the shared multiplier be?

Four cards read **2, 4, 8, 15**. Label each card with a prime that divides its number. No two cards may have the same label. The first three cards can only use 2. Suppose we can multiply all four numbers by the same positive integer. How small can it be?

Use the seats from the previous section. Each card is a seat, and this time the primes choose seats. We write 1 as `I` and add one with `N`. Brackets name the inputs. Use `Pair` to put a prime next to its list of possible seats and `Four` to make a list of four items.

```text
I     := S K K
0     := K I
B     := S (K S) K
1     := I
N     := S B
2     := N 1
Pair  := [a b h] h a b
Nil   := 0
Cons  := [a t h z] h a t
Four  := [a b c d] Cons a (Cons b (Cons c (Cons d Nil)))
Slots := Four 1 2 3 4
Rows  := Four (Pair 7 Nil)
              (Pair 5 (Cons 4 Nil))
              (Pair 3 (Cons 4 Nil))
              (Pair 2 (Cons 1 (Cons 2 (Cons 3 Nil))))
```

Read `Rows` from the largest prime down. There is no seat for 7. The prime 5 takes seat 4. The only seat for 3 is taken and 5 has nowhere else to go. The prime 2 takes the first of its three possible seats. Stack the primes that could not sit down, smallest on top. Seats 2 and 3 are empty, so take 3 and 7 off the stack in that order. Multiplying every card by both primes makes both labels available everywhere.

<details>
<summary>Expand the definition of Run</summary>

```text
Offer  := [c t m w] Seek Seek m c Nil
            ([v] t v w)
            ([v] t m (Cons (c K) w))
Fill   := [z f m j g w] m j
            ([c] f (z (c K) I) (g w))
            (w ([p t] f p (g t)) Nil)
Finish := [z f e a m w] FoldList (Fill z f m) (K e) a w
Run    := [z f e a r] FoldList Offer (Finish z f e a) r (K 0) Nil
Assign := Run K Cons Nil
Price  := Run 0 B I
```

`Offer` passes one prime at a time to [the previous search Seek](../../research/distinct_representatives.md#the-closed-sk-term). Seated primes may move. On success we update the seat map. On failure we save the prime. `FoldList` processes a list one item at a time. `Fill` reads the seats in card order, taking a saved prime at each empty seat. An occupied seat gives `z` a choice between its label and 1. The term `K` picks the former and `0 = K I` the latter.

</details>

```text
Assign Slots Rows    ⇓ [2,3,7,5]
Run 0 Cons Nil Slots Rows  ⇓ [1,3,7,1]
Price Slots Rows     ⇓ 21
```

The first line reads off the labels. The second gives the factor each card needs, counting a label it already had as 1. The third replaces the list builder `Cons` with multiplication `B` and the empty list with 1. This computes the multiplier during the assignment. Give the result any action `f` and starting point `x`. The right side means to perform the action 21 times.

```text
B 1 (B 3 (B 7 (B 1 I))) f x  ⇓  f⁽²¹⁾ x
```

**Why can't we do better than 21?** Look at the first three cards. Only one can use 2, so the multiplier must supply two distinct odd primes. Now look at all four. They originally have just three primes between them, 2, 3 and 5. At least one prime in the multiplier must reach 7. It can also count as one of the two odd primes. The other must be at least 3. This forces a multiplier of at least 3 × 7. Indeed 42, 84, 168 and 315 are divisible by 2, 3, 7 and 5 respectively.

Using only primes that had never appeared would have cost 7 × 11. **Since 15 can take 5, we can reuse its factor 3 on another card.** [Replace 15 with 35](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-multiplier) · [Why descending order always gives the minimum](../../research/prime_multiplier.md#one-scan-gives-a-lower-bound-at-every-threshold)

<!-- gcd-recovery-start -->
<a id="gcd-recovery"></a>
## Can we reconstruct hidden numbers from pairwise gcds?

Four cards are face down. The first pair has greatest common divisor 9 and the second pair has greatest common divisor 7. Any two from different pairs have gcd 1. Give the cards distinct positive numbers and keep the largest as small as possible.

Start with 9, 9, 7, 7. Every gcd is right, but two numbers repeat. We need to increase one 9 and one 7.

- Multiplying 9 by 2 gives 18. Multiplying by 3 gives 27 and still leaves a gcd of 9 with the other 9.
- Multiplying 7 by 2 gives 14. Using 3 would create a common factor with 9. Using 4 still needs a factor of 2. The next choice avoiding 2 is to multiply by 5, giving 35.
- Both pairs cannot use 2 because two cards from different pairs would become even.

**Giving 2 to the 9 first costs 35. Saving it for the 7 costs only 27.** With a limit of 26 both requests need the prime 2, so the largest entry of 9, 27, 7, 14 is already as small as possible.

### Use primes as seats

Reuse the [SK seating operator](#can-everyone-choose-a-different-slot). Number the primes 2, 3 and 5 as seats 1, 2 and 3. Request 1 comes from the 9 and request 2 from the 7. The two calculations use limits of 26 and 27.

```text
Report := [la] Match l ([m] Cons 1 (Map ([j] m j ([c] c K) 0) a)) (Cons 0)
Report [[1],   [1]] [1,2,3] ⇓ [0,1,2]
Report [[1,2], [1]] [1,2,3] ⇓ [1,2,1,0]
```

A leading 0 means that requests 1 and 2 together have too few seats. A leading 1 signals success. The remaining entries 2, 1, 0 seat the second request first, the first request second and leave the third seat empty.

### What if every three cards work?

Change both within-pair gcds to 2 and keep the cross-pair gcds at 1. Take any three cards. Give the complete pair 2 and 4 and the remaining card 1. Yet all four cards together would have to be even. How could cards from different pairs have gcd 1?

Every impossible table contains a contradiction on at most four cards. [Why four suffice](../../research/gcd_recovery.md#four-positions-suffice-to-detect-every-contradiction)
<!-- gcd-recovery-end -->

<!-- prime-pairs-start -->
<a id="prime-pairs"></a>
## Can four primes serve eight cards?

Arrange eight cards into four pairs. Partners must be coprime, meaning that their gcd is 1. Cards from different pairs must share a prime factor. Each prime can be used many times.

Reuse [Euclid's calculation](#which-totals-can-we-reach). `First` keeps only the gcd. `Equal` selects the first answer when the numbers agree.

```text
I := S K K        1 := I        0 := K I
First := [d u v] d
Gcd := [m n] Euclid m n First First
T := S (K (S I)) K
V := S (S S) (K (S K))
Equal := [m n] m T (S V (K (K (K 0)))) (n T (K 0)) (K K) 0

Equal (Gcd 6 35) 1 yes no ⇓ yes
Equal (Gcd 6 10) 1 yes no ⇓ no
```

Try three pairs first. In each pair, give every prime from 2, 3, 5 and 7 to just one side.

| Left | Right |
|---|---|
| 2 × 3 = 6 | 5 × 7 = 35 |
| 2 × 5 = 10 | 3 × 7 = 21 |
| 2 × 7 = 14 | 3 × 5 = 15 |

Why can we not add a fourth pair? Each card must meet both sides of another pair. Those sides share no prime, so every card needs at least two primes. With only four primes available, each partner must get exactly two. Put the card with 2 on the left. The other prime on that card can only be 3, 5 or 7. Two left sides cannot use the same primes, or one would be coprime to the other's right side.

Add a fifth prime, 11, and four pairs become possible.

```text
(6, 385)   (10, 231)   (14, 165)   (22, 105)
```

Yet if we remove any one of the eight cards before writing the numbers, four primes suffice. Use the table for the three intact pairs and give the unpaired card `2 × 3 × 5 × 7 = 210`. It shares a factor with every other card.

[General rule and proof](../../research/prime_pairs.md)
<!-- prime-pairs-end -->

<!-- gcd-windows-start -->
<a id="gcd-windows"></a>
## If the tables agree today, will they agree tomorrow?

Hide seven consecutive numbers and report only the greatest common divisor of each pair. Consider these rows.

```text
 1   2   3   4   5   6   7
13  14  15  16  17  18  19
37  38  39  40  41  42  43
```

All 21 answers agree across the three rows. A common divisor also divides the difference, at most 6. We only need to know which positions share 2, 3, 4 or 5. The checks for 2 and 3 already tell us about 6.

In the first row no pair shares 4. Cards 2, 4 and 6 are even. If card 2 were divisible by 4, card 6 would be too. So the only multiple of 4 must be card 4. The starting number leaves remainder 1 upon division by 4. Cards 3 and 6 share a factor of 3, so the start also leaves remainder 1 upon division by 3.

Only cards 1 and 6 or cards 2 and 7 could share 5. Neither pair does. A single multiple of 5 can sit on card 3, 4 or 5, allowing remainders 3, 2 or 1 for the start.

Reuse `Open` from [two clocks](#when-do-two-clocks-ring-together) and `Euclid` from [the gcd calculation](#which-totals-can-we-reach). `Clock a m` rings every m ticks starting at a. `Meet` keeps the shared ticks.

```text
Clock := [a m h z] h a m
Meet := [x y h z] x (Open y h z) z
First := [d u v] d
Gcd := [m n] Euclid m n First First

Meet (Clock 1 4)  (Clock 1 3) ⇓ Clock 1 12
Meet (Clock 1 12) (Clock 1 5) ⇓ Clock 1 60
Meet (Clock 1 12) (Clock 2 5) ⇓ Clock 37 60
Meet (Clock 1 12) (Clock 3 5) ⇓ Clock 13 60
```

All possible starts are 1, 13 and 37, each plus any nonnegative multiple of 60.

Drop the first card from each row, append the next integer and ask about the new cards 2 and 7.

```text
Gcd  3  8 ⇓ 1
Gcd 15 20 ⇓ 5
Gcd 39 44 ⇓ 1
```

The second row stands out. Shift once more. Cards 2 and 7 of the other two rows now read 4 and 9 versus 40 and 45. They too give different answers. **To predict tomorrow, remembering today's table is not enough.**

[General count and counterexample](../../research/gcd_windows.md)
<!-- gcd-windows-end -->

<!-- distinct-cycles-start -->
<a id="distinct-cycles"></a>
## Can every circle have a different size?

Arrange 21 seats in circles. Everyone moves forward one seat at each step. How long can we wait before everyone returns together for the first time? A person alone in a circle stays put.

Use 19 seats for circles of sizes 3, 4, 5 and 7. All four sizes must divide the return time. No two share a factor greater than one, so the first return takes 3 × 4 × 5 × 7 = 420 steps. Seating the two remaining people separately would repeat size 1.

Use the SK operator from [our five sums](#look-at-the-five-sums-again) on the seats left over. `Cons` puts a number at the front of a list and `Nil` is empty. When `Insert Insert` meets an equal number, it combines the two and tries to insert their double. The arrow `⇒` shows the list read after reduction.

```text
Pack := Fold (Insert Insert) Nil
U    := Cons 1 Nil
V    := Cons 1 U
W    := Cons 1 V

Pack U ⇒ [1]
Pack V ⇒ [2]
Pack W ⇒ [1,2]
```

For `Pack V` the second 1 meets the first, so we insert 2 instead. The sizes are now **2, 3, 4, 5, 7**. Whenever the circle of four returns, the pair has already made a whole number of turns. We still wait 420 steps!

The [seat budget calculation](../../research/distinct_cycles.md) gives a maximum of 420 steps for every size from 19 through 22. Now require everyone to move.

| Seats | How to wait 420 steps |
|---|---|
| 19 | 3, 4, 5, 7 |
| 20 | Impossible. The best is 280 steps with 5, 7, 8 |
| 21 | 2, 3, 4, 5, 7 |
| 22 | 4, 5, 6, 7 |

With 22 seats, `Pack W` leaves a 1. Give all three spare seats to the circle of three instead. Changing 3 to 6 adds a factor of two already covered by 4.

**Why can distinct sizes alone always attain the longest wait?** Factor the maximum time into primes. Multiply all copies of each prime together to get one circle per prime, as in 4, 3, 5, 7 for 420. If there is an even circle, fewer seats remain than its size. Otherwise doubling it would double the wait! Every size made by merging ones is a power of two smaller than that circle and divides its size. If all circles are odd, at most one seat remains, since adding a pair would double the wait.
<!-- distinct-cycles-end -->

<!-- midy-start -->
<a id="midy"></a>
## When do the halves of a repetend add up to nines?

Reuse `Cycle` from [long division](#how-do-we-make-a-decimal-repeat-every-twelve-places). `B 10 r` multiplies the remainder by ten. `DivMod` passes the quotient and new remainder to `Emit`. It writes the quotient with `Cons` and ends the list with `Nil` when the remainder returns to 1. The arrow `⇒` reads out the digits after SK reduction.

```text
Emit   := [gmqr] Cons q (Eq r 1 Nil (g g m r))
Walk   := [gmr] DivMod (B 10 r) m (Emit g m)
Cycle  := [m] Walk Walk m 1

Cycle 7   ⇒ [1,4,2,8,5,7]
Cycle 21  ⇒ [0,4,7,6,1,9]
Cycle 77  ⇒ [0,1,2,9,8,7]
```

For 21, dividing 10 by 21 gives 0 with remainder 10. Dividing 100 by 21 gives 4 with remainder 16. Dividing 160 by 21 gives 7 with remainder 13. We are halfway around. Keep the leading zero and cut the six digits into two blocks of three.

| Fraction | Add the blocks | Divide by 999 |
|---|---|---|
| 1/7 | 142 + 857 = 999 | 1 |
| 1/21 | 047 + 619 = 666 | 2/3 |
| 1/77 | 012 + 987 = 999 | 1 |

Look at the middle row. Reducing 666/999 leaves a denominator of 3. Now try subtraction and change the divisor from one below 1000 to one above it.

```text
(619 + 047) / 999  = 666/999  = 2/3
(619 − 047) / 1001 = 572/1001 = 4/7
```

**The two denominators multiply back to 21.** Why 3 and 7? The halfway remainder is 13. Subtract the starting remainder 1 and we get 12, a multiple of 3. Add 1 and we get 14, a multiple of 7. So the remainder returned to its starting position modulo 3 and reached its negative modulo 7.

Take any positive proper fraction in lowest terms with denominator coprime to 10 and an even shortest period. Use one nine per digit in a half for the sum divisor. Add two to that divisor for the difference. Reduce both fractions. Their denominators always multiply back to the original denominator. **The blocks add up to all nines exactly when the sum fraction reduces to denominator 1.**

[Why this works](../../research/midy.md) · [Replay](../../research/midy.py)
<!-- midy-end -->

<!-- sparse-digits-start -->
<a id="sparse-digits"></a>
## Can three ones pass three divisibility tests together?

Use only decimal digits 0 and 1, with exactly three ones. Reuse the [SK digit readers](#suffix-tests). For division by 7, `Q0` through `Q6` select the first through seventh inputs respectively. `D0` and `D1` append a zero or a one.

```text
Q0 := [a b c d e f g] a
Q1 := [a b c d e f g] b
...
Q6 := [a b c d e f g] g
D0 := [q] q Q0 Q3 Q6 Q2 Q5 Q1 Q4
D1 := [q] q Q1 Q4 Q0 Q3 Q6 Q2 Q5

D1 Q0 →* Q1
D0 Q1 →* Q3
D0 Q3 →* Q2
D1 Q2 →* Q0
```

These four steps read 1001. Each step multiplies the old remainder by ten, adds the new digit and takes the remainder modulo 7. Returning to `Q0` tells us that 7 divides 1001. We still need one more 1.

Put three cards on the table marked 7, 29 and 43. For any two cards we can write a number with exactly three ones that both numbers divide. Count places from the right, starting at zero. The first row represents 1000000100001.

| Cards | Positions of the ones |
|---|---|
| 7 × 29 | 0, 5, 12 |
| 7 × 43 | 0, 14, 28 |
| 29 × 43 | 0, 12, 33 |

**No length works for all three cards together.** Drop trailing zeros since they cannot affect any of these tests. The powers 1, 10, 100, … repeat every 42 steps modulo 7 × 43. Checking one cycle shows that apart from the units digit the two positions must leave remainders 14 and 28 in some order when divided by 42.

Both positions are multiples of 14. But ten to the power 14 is one short of a multiple of 29. Every jump of 14 places flips the sign modulo 29. Each of the three ones therefore contributes +1 or −1. No three such signs can add up to a multiple of 29.

Allow four ones and positions 0, 19, 22, 27 work. Minimize the number itself and the answer `110100111010001` uses eight ones.

[Full check and generalization](../../research/sparse_digits.md) · [Replay](../../research/sparse_digits.py)
<!-- sparse-digits-end -->

<!-- divisor-generators-start -->
<a id="divisor-generators"></a>
## How many of the 24 divisors of 360 can four cards make?

Pack 360 beans into equal bags with nothing left over. How many beans could go in one bag? For example, 8, 15, 18 and 20 all work. Such numbers are the positive divisors of 360. There are 24.

### Write a card as an action that answers questions

Ask six questions in order. Is the number divisible by 2, 4, 8, 3, 9 or 5? Since 360 = 8 × 9 × 5 these answers recover any divisor. For 18 we get yes for 2, 3 and 9. Keep the highest power of each prime that got a yes. This gives 2 × 9 = 18.

Use Y for yes and N for no. `Q₅` asks about 5 by choosing the sixth slot. `Q₉` chooses the fifth slot. The row of numbers below labels the slots.

```text
I := S K K        Y := K        N := K I
Q₂ := [abcdef] a
Q₅ := [abcdef] f
Q₉ := [abcdef] e

            2 4 8 3 9 5
C₈  := [h] h Y Y Y N N N
C₁₅ := [h] h N N N Y N Y
C₁₈ := [h] h Y N N Y Y N
C₂₀ := [h] h Y Y N N N Y

Meet := [xyi] x i (y i) N
Join := [xyi] x i Y (y i)
```

`Meet` needs a yes from both cards. `Join` needs a yes from at least one card. Try 15 and 20.

```text
Meet C₁₅ C₂₀ Q₅ →* Y (C₂₀ Q₅) N →* Y
Meet C₁₅ C₂₀ Q₉ →* N (C₂₀ Q₉) N →* N

Meet C₁₅ C₂₀  ⇒ 5
Join C₁₈ (Meet C₁₅ C₂₀) ⇒ 90
```

Only 5 survives both cards. This gives the **greatest common divisor**. Combine the answers of 18 and 5. The positive answers are 2, 3, 9 and 5. Read them as 2 × 9 × 5 = 90, the **least common multiple**. The questions use prime powers for a reason. Asking directly about 6 would fail. Neither 2 nor 3 is divisible by 6, yet their least common multiple is 6.

### Why do 9 and 45 stay out of reach?

Start with the four cards above. Pick any pair and apply `Meet` or `Join`. Keep all the cards and repeat as often as you like.

Only 18 starts out divisible by 9, and it is even. If a `Meet` result contains 9, both inputs contain 9, so both are even. If a `Join` result contains 9, at least one input contains 9, so its factor of 2 comes along. **However many steps we take, the factor of 9 always brings a factor of 2.**

Both 9 and 45 are odd. The other 22 cards are reachable. The four calculations below give 2, 4, 3 and 5. Combine them with the original 8 and 18 to make all the others.

```text
Meet C₈ C₁₈ ⇒ 2        Meet C₈ C₂₀  ⇒ 4
Meet C₁₅ C₁₈ ⇒ 3       Meet C₁₅ C₂₀ ⇒ 5
```

Add either 9 or 45 and we can make the other. Could a different set of four starters make all 24? Count the factors of 2. The gcd takes the smaller count and the lcm takes the larger. Neither invents a missing count. We need one starting card each with 0, 1, 2 and 3 factors of 2.

The only odd card must contain both 9 and 5 to produce the odd numbers 9 and 5. The only multiple of 8 must have no factor of 3 or 5, or that factor will always accompany 8. The other two must separate 9 and 5. One needs 9 without 5 and the other needs 5 without even a single 3. This leaves no card with exactly one factor of 3. We cannot make 3.

### A question can turn into a card

Give `Force` the four starters. `Cons` puts one card at the front of a list and `Nil` is the empty list. `Force G i j` asks whether every starting card that answers yes to i also answers yes to j.

```text
Nil  := N
Cons := [xtfz] f x (t f z)
G    := Cons C₈ (Cons C₁₅ (Cons C₁₈ (Cons C₂₀ Nil)))
Force := [gij] g ([db] d i (d j b N) b) Y

Force G Q₉ Q₂ →* Y
Force G Q₉ Q₅ →* N
Force G Q₉    ⇒ 18
```

Every starting multiple of 9 contains 2, but some starting multiple of 9 lacks 5. Leave the last question open and `Force G Q₉` itself answers questions just like a card. Its six answers agree with those of 18. The arrow `⇒` gives the number read from those answers.

[Choose the fifth card](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-generators) · [An SK action that turns a question into a card](../../research/divisor_generators.md#sk-realization) · [General proof](../../research/divisor_generators.md)
<!-- divisor-generators-end -->

<!-- signed-powers-start -->
<a id="signed-powers"></a>
## Why does 11 have three shortest sums, but 27 only one?

Take the numbers 1, 2, 4, 8, 16, 32, … Each is twice the previous one. Use each at most once. You can add it or subtract it. How few numbers will make the target? For example, 8+4+2+1 takes four terms to make 15. The sum 16−1 takes only two.

### Write the number as a sequence of actions

Start with an empty sequence. `U` doubles the current value. `V` doubles it and adds one. Inside the brackets z is the starting point and u and v are the two actions. Build 11, then prepare two readings. `Ways` asks how many shortest sums we have. `Cost` asks how many terms each needs. [Full SK definition of Read](../../research/signed_powers.md#closed-sk-program)

```text
Empty := [zuv] z
U     := [wzuv] u (w z u v)
V     := [wzuv] v (w z u v)
W₁₁   := V (V (U (V Empty)))

I    := S K K
B    := S (K S) K
Add  := B S (B B)
Next := S B
Zero := K I
Ways := [w] Read w I I I I Add
Cost := [w] Read w Zero I Next Next K
```

Read from the innermost parentheses outwards. We build 11 by going 0 → 1 → 2 → 5 → 11. Now give the same sequence to `Read`. Let e stand for the empty sum. The letter d doubles every term, p doubles then adds 1, and m doubles then subtracts 1. At j keep the choices on both sides.

```text
Read W₁₁ e d p m j
  →* j (p (p (d (p e)))) (m (d (j (p (p e)) (m (d (p e))))))

11 =  8 + 2 + 1
   =  8 + 4 − 1
   = 16 − 4 − 1

Ways W₁₁ f x →* f (f (f x))
Cost W₁₁ f x →* f (f (f x))
```

Start with the left branch `p (p (d (p e)))`. From zero we reach 1, 2, 5 and 11. Expanding gives 8+2+1. The right branch contains another j, so it gives two sums.

How do we count them? There is one empty sum. Doubling, adding one or subtracting one preserves the number of choices. At j we add the two counts. To count terms instead, start at zero and charge one for adding or subtracting one. Both sides of j have the same cost, so K can take the left one. **Both answers happen to be 3.** Try 15 for a contrast. It has one shortest sum of two terms.

### Finding one winner and finding them all

11 is odd, so we must use 1. Remove it and every remaining term can be halved.

- Choose +1. This leaves 10. Half is 5, with just one shortest sum, 4+1.
- Choose −1. This leaves 12. Half is 6, with two shortest sums, 4+2 and 8−2.

Both sides need two terms, so keep both. For 27 we compare 13 with 14. The first needs at least three terms while 14 needs only 16−2. So **27 = 32−4−1** wins alone.

Both 11 and 27 leave remainder 3 on division by 4. Choosing −1 works for both if one winner is enough. Can +1 tie? Even dividing by 16 gives the same remainder, 11, for both numbers. Keep doubling the divisor. Each time exactly two odd remainders still leave the tie question open.

### Can we test both signs without listing the sums?

Check whether the outermost operation in the tree is j. Give j a rule that returns K immediately. Every other case returns No. This skips the choices deeper in the tree.

```text
No   := K I
Skip := K No
Both := [w] Read w No Skip Skip Skip (K (K K))

Both W₁₁ yes no →* yes
```

Ordinary arithmetic also works. For an odd target, multiply it by 3. Of the two neighbours of the result, take the one divisible by 4. Halve until the number is odd.

- For 11 we get 32 → 16 → 8 → 4 → 2 → 1. Five halvings, an odd count. Both signs work.
- For 27 we get 80 → 40 → 20 → 10 → 5. Four halvings, an even count. Only one sign works.

The two tests agree for every odd target. [Why count the halvings?](../../research/signed_powers.md#a-halving-test-for-both-signs)

[Choose a target and filter by sign](https://tertiozhang.github.io/algebra-in-sk/#numbers/signed-powers) · [Why two remainders always remain](../../research/signed_powers.md#exactly-two-unresolved-odd-residues)
<!-- signed-powers-end -->

<!-- schur-boxes-start -->
<a id="schur-boxes"></a>
## Why can 7 take any color, yet 14 take none?

Color the numbers starting at 1 with three colors A, B and C. Whenever two numbers add to a third in the row, the three cannot all have the same color. We can use the same number twice. Since 1 + 1 = 2, the colors at 1 and 2 must differ.

```text
 1  2  3  4  5  6  7  8  9 10 11 12 13
 A  B  B  A  C  C  ?  C  C  A  B  B  A
```

Which color goes at 7? All three work. We can leave that question open until the end, or even leave it open forever.

### How can we check an unfinished pattern?

Reuse addition on the natural numbers. For one sum and one color, mark each position `T` if that color is allowed there and `F` otherwise. `Safe` returns `F` only when all three positions allow the color.

```text
T := K                        T u v → u
F := S K                      F u v →* v
Safe := [x y z] x (y (z F T) T) T

Safe T F T →* F (T F T) T →* T
Safe T T T →* T (T F T) T →* F
```

For example, check A in 1 + 6 = 7. Position 1 is A, position 6 is C, and 7 allows A. That gives `T F T` in the first calculation. The middle `F` rules out three A's. If every sum passes for every color, all open cells can be filled independently. Conversely, if one color is allowed at all three positions, we can make a bad filling.

### Add one more position

Try coloring 14. A pair of numbers blocks each possible color.

```text
A     1 + 13 = 14
B     2 + 12 = 14
C     5 +  9 = 14
```

Changing 7 cannot change those three pairs. Could we rearrange everything else? The search found every valid row through 13, counting global renamings as the same answer. They all fit the pattern above. So 13 is the limit with three colors.

With four colors the limit is 44, with 273 answers. Write the choices for each cell in brackets, so `[BD]` allows either B or D independently of the other cells. **Just 42 patterns describe every answer, and 41 cannot suffice.**

How do we rule out 41? The program found 42 answers such that no two can share a pattern. For example, two answers both have B at 7. At 37 and 44 one has B,A and the other D,B. Merging their lists would allow B at both positions. Then 7 + 37 = 44 has three B's. The program also checked every way of renaming the colors.

[Try the colors](https://tertiozhang.github.io/algebra-in-sk/#numbers/schur-boxes) · [See the 42 patterns](../../research/schur_boxes.txt) · [Proof and checks](../../research/schur_boxes.md)
<!-- schur-boxes-end -->

<!-- schur-weights-start -->
<a id="schur-weights"></a>
## Why leave a gap when turning multiplication into addition?

In the [previous puzzle](#schur-boxes) the three numbers in an addition could not all have one color. Now start at 2 and apply the same rule to multiplication too. For instance, 3, 7 and 10 cannot all have one color, and neither can 3, 7 and 21. Using a number twice is still allowed.

Give each prime a positive whole number of points, its weight. Factor a number into primes and add their weights, counting every copy. Use the total to look up a color. For example, 21 = 3 × 7 scores 5 + 1 = 6, so it gets A.

```text
   p   2  3  5  7 11 13 17 19
W(p)   2  5  1  1  3  3  1  1

   i   1  2  3  4  5  6  7  8  9 10 11 12
P[i]   B  A  C  B  A  A  B  C  C  C  –  B
```

### Read a color with SK

Reuse [Fold on lists](#look-at-the-five-sums-again). `Plus` adds natural numbers, so `Total` adds up the weights. `Cell u v` offers a color u and the remaining table v to a selector. `K` takes the first and `S K` takes the second. Put a blank at position 0 of P. `At` skips the requested number of cells and takes the next color. The arrow `⇒` shows the reading.

```text
Total    := Fold Plus 0
Cell u v := S (S I (K u)) (K v)
Tail     := [t] t (S K)
At       := [i t] i Tail t K

Total [5,1]   ⇒ 6       At (Total [5,1])   P ⇒ A
Total [2,5,5] ⇒ 12      At (Total [2,5,5]) P ⇒ B
Total [3]     ⇒ 3       At (Total [3])     P ⇒ C
```

The three lines read 21, 18 and 11. **Position 11 is blank, yet the number 11 has a color.** It is a prime worth three points.

### Two kinds of addition

Multiplying numbers combines their prime factors, so the scores add. If no sum among the filled positions has all three colors equal, the original numbers cannot have a monochromatic product. We must still check sums of the original numbers separately. For example, 10 = 2 × 5 scores 3.

```text
3 × 7 = 21      A  B  A
3 + 7 = 10      A  B  C

A     5 + 6 = 11
B     4 + 7 = 11
C     3 + 8 = 11
```

The last three lines explain why we cannot fill position 11. Each possible color would create a forbidden sum. None of the numbers from 2 to 21 scores 11, so leaving it blank works. What if we give every prime one point? Then 2, 3 and 5 have the same color and 2 + 3 = 5 breaks the rule.

With three colors the largest possible endpoint is 21. Insisting on every position from 1 to the end of the table being filled limits us to 20, whatever positive integer weights we choose. This table with one gap reaches 21, and 12 is the shortest possible table length for this method.

[How to rule out all full tables](../../research/schur_weights.md) · [Replay](../../research/schur_weights.py)
<!-- schur-weights-end -->

<!-- multiplication-labels-start -->
<a id="multiplication-labels"></a>
## Why must 42 stay empty when 43 and 44 can be used?

Replace the colors in the [previous puzzle](#schur-weights) with numbers. Give each number from 2 through 21 a different positive whole-number label. Add two labels and look up their sum. If the product is in our range, we must read the product. If it exceeds 21, we must read 0, meaning no match.

Keep `Cell`, `Tail` and `Fold` from the previous section. `Total` adds the points for the prime factors, `Plus` adds two labels and `At` reads the table. Each request to `Zeros Zeros` gives a zero and another copy of the same stream. This covers every position past the end.

```text
B     := S (K S) K
Plus  := B S (B B)
Total := Fold Plus 0
At    := [i t] i Tail t K
Zeros := [g h] h 0 (g g)
```

### Find the labels, then read the columns upside down

The program found the points for the primes. To keep 2 × 2 = 4 true, the label for 4 has to be 11 + 11 = 22. Likewise, the label for 9 is 14 + 14 = 28. Once the primes have their points, every other label is forced.

```text
   p   2  3  5  7 11 13 17 19
W(p)  11 14 21 26 31 34 38 41

   x   2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21
W(x)  11 14 22 21 25 26 33 28 32 31 36 34 37 35 44 38 39 41 43 40
```

Use `Cell` to build a table T from position 0 through 44, followed by `Zeros Zeros`. Read each column from the bottom up. The label tells us where to write the original number. Put zero in each unused position. For example, position 22 holds 4 and position 21 holds 5.

```text
5 × 5    At (Plus (Total [21])    (Total [21]))    T ⇒ At 42 T ⇒ 0
4 × 5    At (Plus (Total [11,11]) (Total [21]))    T ⇒ At 43 T ⇒ 20
4 × 4    At (Plus (Total [11,11]) (Total [11,11])) T ⇒ At 44 T ⇒ 16
```

**Put any of our numbers at position 42 and 5 × 5 will pretend to be that number.** Try 2 × 11 and 3 × 9. The sums 11 + 31 and 14 + 28 use the very same empty position.

### Could we just check whether the sum passes the end?

Yes, at the cost of a longer table. Call the label of 2 a. Doubling any of the eleven numbers from 11 through 21 goes out of range. For all eleven labels to go past the end when we add a, they must fit into the last a positions. So a is at least 11.

Now compare 20 and 25. The label of 20 = 2 × 2 × 5 is twice a plus the label of 5. The sum for 25 = 5 × 5 must be even larger. So the label of 5 must exceed twice a, making it at least 23. The label of 20 alone needs position 11 + 11 + 23 = 45 or higher.

Giving the primes `11,16,23,24,36,37,41,42` points in increasing prime order achieves 45. Allowing out-of-range products to land on unused positions brings the maximum down to 44. Checking every assignment with maximum at most 44 shows that none is shorter and **every shortest one gives 5 exactly 21 points**. This forces position 42 to stay empty. We are measuring the largest label alone. Storage and lookup costs are separate questions.

[Proof and independent check](../../research/multiplication_labels.md) · [Replay all 400 input pairs](../../research/multiplication_labels.py)
<!-- multiplication-labels-end -->

<!-- successor-clues-start -->
<a id="successor-clues"></a>
## How many clues bring back the addition table?

Write 1 through 26 on cards. Record every multiplication whose answer is also in the deck. Erase the numbers, keeping all those facts about the cards. You may see that one card times itself gives another, without yet knowing whether they are 2 and 4 or 3 and 9.

We can give a few more clues. Each says that one card comes immediately after another. We write `22 → 23` to identify the two cards chosen by the teacher. The player sees only an arrow between the cards.

### Try two arrows

Reuse the three-way comparison `Q`. On natural numbers `B` multiplies and `N` takes the next number. `Eq m n yes no` picks `yes` for equal numbers and `no` otherwise.

```text
B := S (K S) K           N := S B
T := S (K (S I)) K       D := K 0
V := S (S S) (K (S K))   W u := S V (K u)
Q m n u := m T (W u) (n T D)
Eq m n  := Q m n (K (K 0)) (K K) 0
```

How many cards can multiply a given prime and still give an answer in the deck? Both 11 and 13 can multiply 1 and 2. The primes 17, 19 and 23 can only multiply 1. For 2, 3, 5 and 7 the counts are 13, 8, 5 and 3 respectively. These counts identify all four, so we can also recognize 20 = 2 × 2 × 5.

- `19 → 20` identifies 19.
- In `22 → 23` the left card is twice either 11 or 13. Trying 13 gives 26, which has no successor in the deck. That leaves 22, identifying both 11 and the right card 23.

There is only one place left for each of 13 and 17. Could one arrow suffice? No two of 17, 19 and 23 are consecutive. One arrow can touch at most one of them. The other two can still exchange names. **Two clues are exactly enough.** Once we recover every name we can add the numbers on any two cards and find the matching card if the sum is within 26.

### When two swaps hide each other

Expand the deck to 82 cards. Multiplication allows us to swap 31 with 37 and also 61 with 73. When a prime moves, its multiples move with it. Consider two arrows.

```text
Eq (N 61) (B 2 31) yes no  ⇒ yes     61 + 1 = 62 = 2 × 31
Eq (N 73) (B 2 37) yes no  ⇒ yes     73 + 1 = 74 = 2 × 37
```

Swap only 31 and 37. The first arrow now claims that 74 follows 61. Swap only 61 and 73 instead and it claims that 62 follows 73. Both fail. **Make both swaps together and the two arrows exchange places. Both are true again.**

How can we tell the numberings apart? Add `72 → 73`. The card 72 is already known since its only prime factors are 2 and 3. Now the two readings disagree.

```text
Eq (N 72) 73 yes no  ⇒ yes
Eq (N 72) 61 yes no  ⇒ no
```

Eight well-chosen arrows on this deck can rule out every individual prime swap. Yet every choice of eight arrows still allows some wrong numbering. Nine are necessary and sufficient. The proof below explains why the obstruction applies to every choice of eight.

[Proof and independent check](../../research/successor_clues.md) · [Replay](../../research/successor_clues.py)
<!-- successor-clues-end -->

<!-- divisor-arrows-start -->
<a id="divisor-arrows"></a>
## Which card divides the other?

Write 1 through 8 on cards. Join two cards if one number divides the other. For example, join 2 and 6 because 2 × 3 = 6. Then erase the numbers and the arrowheads. Can we still tell which card to pick when we multiply two cards?

### Reading multiplication from arrows

Keep `Eq` from the [previous puzzle](#successor-clues). `Plus` adds natural numbers. `Eq (Plus i j) k hit miss` gives `hit` if i + j = k and `miss` otherwise.

```text
B    := S (K S) K
Plus := B S (B B)
Eq m n := Q m n (K (K 0)) (K K) 0
```

With the arrows in place we can see a chain 2 → 4 → 8. Each arrow points from a divisor to a multiple, so there is also an arrow 2 → 8. Count how many cards in this chain divide each number, including the card itself. We get one for 2, two for 4 and three for 8. These are the numbers of copies of the prime 2 in their factorizations.

```text
2 × 2     Eq (Plus 1 1) 2 hit miss ⇒ hit
2 × 2     Eq (Plus 1 1) 3 hit miss ⇒ miss
2 × 4     Eq (Plus 1 2) 3 hit miss ⇒ hit
```

Check each prime this way. Pick the card matching every count. If none matches, the product is outside the deck.

### Why does the twelfth card settle it?

In the eight-card deck, 4 and 8 are joined only to each other and to 1 and 2. Swap their names and every line stays in place. The lines alone cannot tell us which card to choose for 2 × 2. Adding 9, 10 and 11 still fails to distinguish them.

With twelve cards, 1 is the card joined to every other card. The next most connected card is 2. This identifies the even cards too. Every line between an odd and an even card must point from odd to even. Here are two deductions, using the original names so we can follow along.

1. We know 3 → 12. If 12 → 4, we would need 3 → 4. There is no such line. So 4 → 12.
2. If 8 → 4, we would now need 8 → 12. That line is missing too. So 4 → 8.

**The arrival of 12 separates 4 from 8. At 16, the cards 8 and 16 become indistinguishable.** It takes 24 = 3 × 8 to separate them.

In any deck of at least eight cards, take the largest power of two present and call half of it a. If 3a is absent, the only uncertain arrow is the one between a and 2a. Once 3a is present every arrow is determined. We can then recover the entire multiplication table even if some primes still have no individual names.

[Proof and smaller decks](../../research/divisor_arrows.md) · [Replay both eight-card tables and the twelve-card table](../../research/divisor_arrows.py)
<!-- divisor-arrows-end -->

<!-- coprime-cards-start -->
<a id="coprime-cards"></a>
## Why can drawing the same card three times be easier?

Write the numbers 1 through 8 on the backs of cards. Mark the card for 1. For the rest we can only tell whether two cards are coprime. Coprime numbers share no prime factor, like 4 and 9. Draw three times, replacing the card each time. Can the product be found in the deck?

Reuse the [three-way comparison Q](#successor-clues). `B` multiplies two natural numbers. The second line below gives `yes` when m is at most n and `no` otherwise. Here the answers will be lists of candidate cards, with `[]` for an empty list.

```text
B := S (K S) K
Q m n (K (K yes)) (K yes) no
```

### Recognize a group of cards

For each card except 1, list all the cards that are not coprime to it, including itself. Here are a few lists, with the numbers temporarily visible for checking.

```text
2, 4, 8   →  {2,4,6,8}
3         →  {3,6}
6         →  {2,3,4,6,8}
```

The three cards on the first line give identical lists. Combining the first two lists gives the third because 6 has both 2 and 3 as prime factors. Each list that contains no smaller nonempty list from the deck corresponds to a single prime.

Call the three cards on the first line X, Y and Z. They carry 2, 4 and 8 in some order. Any rearrangement preserves every coprimality fact. Each calculation must keep the same assignment throughout.

### Try the smallest possible product

Drawing X three times gives a minimum of 2 × 2 × 2 = 8. Drawing X twice and Y once, we cannot give 2 to both cards. Give the smallest number 2 to the more frequent card X and 4 to Y. Even this gives 16.

```text
X × X × X     m := B (B 2 2) 2
Q m 8 (K (K [Y,Z])) (K [Y,Z]) []  ⇒ [Y,Z]

X × X × Y     m := B (B 2 2) 4
Q m 8 (K (K [Z]))   (K [Z])   []  ⇒ []
```

The first draw pattern can return Y or Z. Give X the number 2 and place 8 on whichever card you want as the result. If X carries 4 or 8 the product is outside the deck. The second pattern always goes outside. **The list contains all possible cards. Overflow is considered separately.**

### Two possible steps can be impossible together

Shrink the deck to 1 through 4. Now X and Y carry 2 and 4 in some order. X × X could give Y, and Y × Y could give X. Could multiplying four copies of X give X?

No. The first step requires X to carry 2 and the second requires it to carry 4. Even the smallest fourth power here is 16. **When splitting a calculation into steps, keep track of which assignments make each step possible.**

[Method and proof for any number of factors](../../research/coprime_cards.md) · [Program](../../research/coprime_cards.py)
<!-- coprime-cards-end -->

<!-- coprime-quotient-start -->
<a id="coprime-quotient"></a>
## How can adding a number leave fewer classes?

This time the numbers on the cards are visible. We want to group them into classes. Cards in one class must agree on coprimality with every number in the deck. Also, when we multiply two classes, choosing any card from each must always give the same result class. All products above the limit share one extra class called overflow.

### Write a number as an action

Reuse `DivMod` from [How many full bags?](#how-many-full-bags). The subscript x means we put the number x into the expression. `Dₓ` takes t and counts how many full groups of x fit in t. `B` composes two actions. The arrow `⇒` shows a reading.

```text
B  := S (K S) K
Dₓ := [t] DivMod t x K

B Dₓ Dᵧ t →* Dₓ (Dᵧ t)
B D₈₀ D₃ 299  ⇒ 1
B D₁₀₀ D₃ 299 ⇒ 0
B D₈₀ D₃ 300  ⇒ 1
B D₁₀₀ D₃ 300 ⇒ 1
```

Put 299 beans into bags of 3. That gives 99 full bags. We can fill one box holding 80 bags, but no box holding 100 bags. Starting with 300 beans gives 100 full bags. Now either box size lets us fill one box.

### Which cards can share a class?

80 = 2 × 2 × 2 × 2 × 5 and 100 = 2 × 2 × 5 × 5. Both have just the primes 2 and 5, so no coprimality test separates them. Try multiplying by 3.

- With limit 299, the product 80 × 3 = 240 fits and 100 × 3 = 300 overflows. Keep the two cards apart.
- With limit 300, both cards can be multiplied by 1, 2 and 3. Both overflow at 4 and above. They can join the same class.

In general, remember **which primes occur** and **the largest multiplier that fits**. Losing a distinction in either part can give a wrong answer. To multiply, combine the two sets of primes and compose the two packing actions. This is enough to answer coprimality questions and keep multiplying.

Starting at the limit and packing repeatedly, we only reach whole quotients of the limit by positive integers. On arbitrary inputs, `D₈₀ 80` gives 1 while `D₁₀₀ 80` gives 0. But 300 divided by 3 gives 100 and divided by 4 gives 75, skipping 80. **Whether two actions are interchangeable depends on the observations we allow.**

### What happens when we add 300?

These are all the classes that change. Each pair of braces encloses one class.

```text
299    {80}       {100}       {120}       {150,180,240,270}
300    {80,100}               {120,150}   {180,240,270,300}
```

The new card 300 joins an existing group. The card 150 changes groups, and 80 and 100 merge. Four groups become three. All others stay put. The number of classes inside the deck drops from 283 to 282, with overflow counted separately. This is the first drop, and there are infinitely many more.

[Why two observations suffice and why the drop repeats](../../research/coprime_quotient.md) · [Replay](../../research/coprime_quotient.py)
<!-- coprime-quotient-end -->

<!-- quotient-density-start -->
<a id="quotient-density"></a>
## If every pair eventually separates, how can we still save about 7.2%?

Take the cards 18 and 24. We have 18 = 2 × 3 × 3 and 24 = 2 × 2 × 2 × 3. Both have just the primes 2 and 3. To decide whether these cards can share a place, we only need to compare how many bags we can fill.

Use the packing action `Dₓ` from the last section and the [three-way choice](#a-comparison-can-choose-a-computation) `C`. On a tie, `C` chooses the middle slot, `K`, which keeps the first answer. Either other slot gives `0`, which keeps the second.

```text
Dₓ   := [t] DivMod t x K
Same := [ab] C a b 0 K 0
0    := K I

D₁₈ 48 ⇒ 2       D₂₄ 48 ⇒ 2
D₁₈ 54 ⇒ 3       D₂₄ 54 ⇒ 2
```

Give the two packing expressions directly to `Same`. The words `yes` and `no` are labels to choose from.

```text
Same (D₁₈ 48) (D₂₄ 48) yes no →* K yes no → yes
Same (D₁₈ 54) (D₂₄ 54) yes no →* 0 yes no →* no
```

Start at 24 and raise the limit. The answer changes several times.

| Limit | Full bags of 18 | Full bags of 24 | Can we merge? |
| --- | --- | --- | --- |
| 24 to 35 | 1 | 1 | Yes |
| 36 to 47 | 2 | 1 | No |
| 48 to 53 | 2 | 2 | Yes |
| 54 | 3 | 2 | No |

Can they ever tie at three? Three large bags require 72 beans. By then we can fill four small bags. Every further 24 beans fill at least one more small bag. The large bags can never catch up.

For any two different bag sizes, enough beans will eventually force the counts apart. But raising the limit also adds larger numbers to the deck. **Old pairs separate while new ones can merge.**

Keep the largest card in each class and cross out the others. A class of three saves two places. As the limit grows, the fraction crossed out approaches a fixed number. Rounded to one decimal place as a percentage, it is **7.2%**. This counts the places saved by storing one card per class. Any particular deck can give a different percentage.

[Why the fraction settles down](../../research/quotient_density.md) · [Replay the calculations](../../research/quotient_density.py)
<!-- quotient-density-end -->

<!-- product-sum-start -->
## How many ways can the same minimum win?

Write down 61 positive integers. Repetitions are allowed. Add them all, then multiply them all. The two answers must agree and be as small as possible. Reordering the list counts as the same solution.

Recall [two triples with the same sum and product](#can-three-numbers-hide-behind-the-same-sum-and-product). Both 1, 6, 6 and 2, 2, 9 add to 13 and multiply to 36. Append a 2 to each. The sum is now 15 and the product is 72. **Append 57 ones and the sum catches up with the product.** Count the four earlier numbers too and we have exactly 61. There is a third way. Take 3, 3, 8 and 58 ones!

Let SK list the three solutions. To save writing out the ones, subtract one from each entry and keep only positive results. For example, 6, 6 becomes 5, 5. We can work out how many ones to include at the end.

<details>
<summary>Expand the definitions of numbers, pairs and lists</summary>

```text
I        := S K K
0        := K I
1        := I
B        := S (K S) K
N        := S B
Add      := B S (B B)
Pair     := [a b h] h a b
Nil      := 0
Cons     := [x t c h] c x t
Act      := [g f l x t] f x (g g f l t)
Step     := [g f l t] t (Act g f l) l
FoldList := Step Step
```

Start at 1 and use `N` repeatedly to add one. Brackets name the inputs. `Cons` puts an item at the front of a list, and `Nil` is the empty list. `FoldList` starts with a value at the end and combines each item with the result for the rest of the list.

</details>

```text
Top      := [w] w K Nil
Pop      := [w] w 0 Nil
Push     := [w] Cons (Cons 1 (Top w)) w
Open     := [t j l] Top (j Pop (t Push (Cons l Nil)))
Factors  := FoldList ([x t] Cons (N x) t) Nil
Put      := [x w] w ([a n] Pair (Add x (B (N x) a)) (Add n (B x a)))
State    := FoldList Put (Pair 0 1)
Report   := [l] State l ([a n] Cons (N a) (Cons n Nil))
```

Write 72 as 9 × 2 × 2 × 2. We have three twos to spend. Let `t` count the available twos and `j` count the twos already inside the chosen numbers. The 9 uses none. Each 6 in the second list uses one. The 8 in 3, 3, 8 uses three.

`Push` copies the top list, adds a 1 (the code for 2) at the front and stacks this new list above the original. `Pop` removes the top list. In `Open`, the number t performs the pushes and j performs the pops. If there are enough twos, the top list now includes exactly t−j extra twos. Otherwise we read an empty list. `Factors` adds one back to each code. On nonempty inputs, `Report` computes the common value and total length directly from the codes.

```text
Nine   := Cons 8 Nil
Sixes  := Cons 5 (Cons 5 Nil)
Third  := Cons 2 (Cons 2 (Cons 7 Nil))

Factors (Open 2 3 Third) ⇓ []
Factors (Open 3 0 Nine)   ⇓ [2,2,2,9]
Factors (Open 3 2 Sixes)  ⇓ [2,6,6]
Factors (Open 3 3 Third) ⇓ [3,3,8]
Report  (Open 3 0 Nine)   ⇓ [72,61]
Report  (Open 3 2 Sixes)  ⇓ [72,61]
Report  (Open 3 3 Third) ⇓ [72,61]
```

The first line gives us only two twos, too few to make an 8. With one more, the third solution appears. Take 2, 2, 2, 9 from the second line. Their product is 72. Subtracting one from each leaves 1, 1, 1, 8, a total of 11. For the sum to reach 72 we need 72−11 = 61 entries.

**Why is 72 the minimum?** The sum of 61 positive integers is at least 61. If the common value is p, subtracting one from each entry leaves a total of p−61. We need only split each number from 61 through 71 into factors greater than one and check those totals. For instance, 70 splits into 2, 5, 7. Subtracting one from each leaves 11, already more than 9. Combining factors a and b increases the total left over by (a−1)(b−1). Splitting each candidate all the way down to primes therefore gives the smallest possible total, shown in the last row.

```text
p        61  62  63  64  65  66  67  68  69  70  71
p−61      0   1   2   3   4   5   6   7   8   9  10
min      60  31  10   6  16  13  66  18  24  11  70
```

Every entry in the last row exceeds the allowance p−61 above it. This rules out all smaller values.

[Try adding another 2](https://tertiozhang.github.io/algebra-in-sk/#numbers/product-sum). At the sixth step there are five ways to attain the minimum, and those five persist forever. With other starting numbers we can get as many ties as we like. [General proof](../../research/product_sum.md#arbitrarily-many-minimizers)
<!-- product-sum-end -->

<!-- repunits-start -->
## How can five ones and three ones both mean 31?

In base ten, write 1 and put another 1 on its right. To get eleven you multiplied by ten and added one. Change ten to five and you are writing in base five. Now `11` means six. Add another digit 1 and the result is thirty-one. Can a different string of ones give the same number in another base?

### Put a 1 on the right

As before, `N` adds one and `B` multiplies two numerals. Brackets name the inputs so we can see who does what. Every definition expands into S, K and application.

```text
I := S K K
B := S (K S) K
N := S B
0 := K I
1 := I
2 := N 1
3 := N 2
4 := B 2 2
5 := N 4
7 := N (B 2 3)
8 := B 2 4
9 := N 8
10 := B 2 5
11 := N 10
13 := N (B 3 4)
88 := B 8 11
90 := B 9 10

Append := [b t] N (B t b)
Run := [h n] n h 0
```

`Append b t` puts a 1 on the right of t in base b. It multiplies t by b and adds one. `Run h n` starts at zero and lets the numeral n perform the action h exactly n times. Supply the action first, then let a number run it.

```text
Append 5 0 ⇓ 1
Append 5 1 ⇓ 6
Append 5 (Append 5 1) ⇓ 31
Run (Append 5) 3 ⇓ 31
Run (Append 2) 5 ⇓ 31
```

Here are the numbers the last two lines pass through.

| Ones written | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Multiply by 5 and add 1 | 0 | 1 | 6 | **31** | 156 | 781 |
| Multiply by 2 and add 1 | 0 | 1 | 3 | 7 | 15 | **31** |

So `111` in base five and `11111` in base two name the same number. Zero is our starting value before we write any digits.

### Can we keep just a remainder?

Try bases 2 and 90. They differ by 88. For any whole number t, multiplying by 90 adds exactly t more groups of 88 than multiplying by 2. Adding one to both still leaves the same remainder on division by 88. We can even discard whole groups after each step. They would still be whole groups at the next step.

<details>
<summary>Expand the SK definition of remainder</summary>

```text
W := S (S I (K K)) I
C := S (S (K S) (S B (K N))) (K W)
Rem := [n d] d C (K (n (S I (K (d K I K))) (d K I K))) 0
Tick := [b d t] Rem (Append b t) d
```

`Rem n d` takes the remainder on dividing n by a positive d. `Tick b d` appends a 1 and takes the remainder. Give this action to the same `Run` to pass only the remainder to the next step.

</details>

Starting from zero, both bases give this row of remainders.

```text
0 → 1 → 3 → 7 → 15 → 31 → 63 → 39 → 79 → 71 → 55 → 23 → 47 → 7
```

Step 3 reaches 7. Step 13 reaches 7 again. The same action on the same remainder must give the same next remainder. Starting at step 3 the row repeats every 10 steps.

How many ones in base two could match three ones in base 90? Three ones in base two give only 7, so we need a longer string. The next possible lengths are 13, then 23. By step 15 the base-two value is already 32767, larger than three ones in base 90. Only length 13 remains to check.

```text
Run (Tick 2 88) 3 ⇓ 7
Run (Tick 2 88) 13 ⇓ 7
Run (Tick 90 88) 3 ⇓ 7
Run (Append 2) 13 ⇓ 8191
Run (Append 90) 3 ⇓ 8191
```

The string `111` in base 90 means 1 + 90 + 8100. It agrees with thirteen ones in base two. Both give 8191.

### Is a matching remainder enough?

Switch to bases 2 and 10. Their difference is 8. The row starts with 0, 1, 3 and then stays at 7. Compare steps 7 and 3.

```text
Run (Tick 2 8) 7 ⇓ 7
Run (Tick 10 8) 3 ⇓ 7
Run (Append 2) 7 ⇓ 127
Run (Append 10) 3 ⇓ 111
```

The difference between 127 and 111 is two groups of 8, invisible in the remainders. **Different remainders rule out a match. Equal remainders leave a calculation to do.** There is more information in the row. When the bases share a factor greater than one and the values genuinely agree, the shorter string has exactly as many digits as the step at which the cycle begins. The proof is linked below.

[Try another pair of bases](https://tertiozhang.github.io/algebra-in-sk/#numbers/repunits) · [Why the cycle entry gives the shorter length](../../research/repunit_orbits.md#why-the-cycle-entry-gives-the-shorter-length)
<!-- repunits-end -->

<!-- suffix-tests-start -->
<a id="suffix-tests"></a>
## What is the smallest positive multiple of 12 written with zeros and ones?

We are writing decimal numbers. `10` means ten. Start with 1 and append either 0 or 1 on the right at each step. How much of the beginning do we need to remember?

### Let a number choose the next move

Use five selectors for five possibilities. `Q0` takes its first input, `Q1` its second, and so on. `D0` and `D1` append one digit. `Hit` asks whether 12 divides the result. The empty string `ε` adds no digits.

```text
I := S K K                B := S (K S) K
Yes := K                  No := S K
Q0 := [a b c d e] a
Q1 := [a b c d e] b
Q2 := [a b c d e] c
Q3 := [a b c d e] d
Q4 := [a b c d e] e

D0 := [q] q Q1 Q2 Q2 Q3 Q4
D1 := [q] q Q3 Q3 Q3 Q4 Q0
Hit := [q] q No No Yes No No

Word(ε) := I
Word(w0) := B D0 (Word(w))
Word(w1) := B D1 (Word(w))
Probe(w) := B Hit (Word(w))
```

Why five? Twelve is three times four. We need both divisibility tests to pass.

- Use `Q3` and `Q4` for remainders 1 and 2 on division by three. Appending 0 multiplies by ten, keeping the remainder. Appending 1 advances it one place around the cycle.
- For remainder zero, count trailing zeros. Use `Q0` for none, `Q1` for one and `Q2` for at least two. Removing all trailing zeros leaves an odd number ending in 1. Each zero supplies one factor of two, so we need at least two zeros.

Start at `Q2`, the state of the value zero. Write `11100`. Expand the first step to see `Q2` pick the third argument.

```text
D1 Q2 →* Q2 Q3 Q3 Q3 Q4 Q0 →* Q3
D1 Q3 →* Q4
D1 Q4 →* Q0
D0 Q0 →* Q1
D0 Q1 →* Q2
Hit Q2 →* Yes

Probe(0)  Q0 →* Hit Q1 →* No
Probe(00) Q0 →* Hit Q2 →* Yes
```

Both final questions start at `Q0`. For instance, appending one zero to `111` falls short. Two suffice. **A state is an SK term that can choose the next move.** The same selector can return a new state or a yes/no answer.

### Why is this the smallest?

The remainder modulo three depends only on the count of ones. We need at least three ones and two final zeros. Five digits just fit, leaving only one arrangement. Indeed `11100 = 12 × 925`.

For another divisor, begin at `1`, try shorter words first and try 0 before 1 at equal length. Once two beginnings reach the same state, any common ending gives the same answer. Keep only the first arrival, recording its parent so we can reconstruct the least multiple.

### Seven possibilities in three questions?

Start each question from the original number. Ask only whether appending a chosen string makes the number divisible. You can also append nothing.

- For 64 we need six trailing zeros. Count from zero to six, grouping all higher counts with six. Appending `00` tests whether we already have at least four. Depending on the answer, two more questions suffice to locate the count.
- For 7 there are also seven states. Yet any fixed ending sends just one initial remainder to zero. Multiplying by ten permutes the seven remainders, as does adding a fixed digit. Each negative answer eliminates just one possibility. Six questions may be needed.

To choose a question according to the previous answer, give two continuations to the same expression.

```text
Branch p L R := S (S p L) R
Branch p L R q →* p q (L q) (R q)
```

The suffix test `p` returns `Yes` to select `L q` or `No` to select `R q`. Both receive the original q. Fix all the questions in advance and both problems need six. What matters is how the permitted questions split the possibilities.

[Try the questions](https://tertiozhang.github.io/algebra-in-sk/#numbers/suffix-tests) · [General proof and checks](../../research/suffix_tests.md)
<!-- suffix-tests-end -->

<!-- weird-numbers-start -->
<a id="weird-numbers"></a>
## The proper divisors add up to 74. Can we keep exactly 70?

Seven positive integers smaller than 70 divide it evenly. Use each at most once.

```text
1 + 2 + 5 + 7 + 10 + 14 + 35 = 74
```

To keep 70, can we leave out 4? The two smallest entries add up to only 3, and the next entry is already 5. A **weird number** has proper divisors whose sum exceeds it, yet no subset adds up to the number itself.

### Turn the question into an operator

Consider `2ⁱ × p × q` with i at least 1 and distinct odd primes p and q, the smaller one first. Call the sum of `1, 2, 4, …, 2ⁱ` M. Use `Fit` when p exceeds M and the proper divisors add up to more than the original number. `Yes` means we can make the number and `No` means we cannot. On a first reading, feel free to skip to the calculations.

<details>
<summary>Expand the SK definition of Fit</summary>

Reuse `Rem` from [remainders](#any-positive-group-size) and `DivMod` from [getting both numbers](#getting-both-numbers-in-one-pass). `A` adds, `B` multiplies, `Sub` subtracts down to zero and `Le a b` asks whether a is at most b. `P` steps back by one. `P (N i 2)` gives M.

```text
I := S K K       B := S (K S) K       N := S B
0 := K I         1 := I               2 := N 1
Yes := K         No := K I            A := B S (B B)
T := S (K (S I)) K
D := K 0
H := S (K T) (T N)
P := [n] n H D I
Sub := [a b] b P a
Le := [a b] a T 0 (b T D) (K K) 0

Exit := [m p r a j] Le r m Yes
          (Le (B 2 a) p
            (Le r (A m (B j a)))
            (Le (A p (B j a)) (A r (B j p))))
Test := [m p q e] Exit m p (Rem e p) (Rem q p) (DivMod e q K)
Excess := [m p q] Sub (B m (N p)) (B (Sub p m) q)
Full := [m p q] Test m p q (Excess m p q)
Fit := [i] Full (P (N i 2))
```

</details>

We have `70 = 2 × 5 × 7` and `572 = 4 × 11 × 13`. Read `⇓` as the answer we observe. A `≃` sign replaces intermediate numerals with others of equal value.

```text
Fit 1 5 7     ⇓ No
Fit 2 11 13   ⇓ Yes

Excess 7 11 13 ⇓ 32
Test 7 11 13 32 ≃ Exit 7 11 10 2 2
Exit 7 11 10 2 2 ≃ Le 10 (A 7 (B 2 2)) ⇓ Yes
```

### How can we leave out 32?

The proper divisors of 572 sum to 604. We need to omit 32. The smallest entry containing both prime factors is 143, already too large. That leaves three rows.

| Unit | Entries available | Most units |
|---|---|---:|
| 1 | 1, 2, 4 | 7 |
| 11 | 11, 22, 44 | 7 |
| 13 | 13, 26, 52 | 7 |

Each row gives any number of units from 0 to 7. For instance, 2 units and 4 units make 6. Choose how many units of 13 to omit, take as many units of 11 as possible, then check whether the first row can supply the remainder.

| Units of 13 | Left to omit | Remainder after taking units of 11 |
|---:|---:|---:|
| 0 | 32 | 10, too large |
| 1 | 19 | 8, too large |
| 2 | 6 | 6, fits |

Leave out `26 + 4 + 2`. The rest add up to 572. Since `13 = 11 + 2`, each extra unit of 13 moves the remainder down by two here. Starting at 10 with two steps available, can we reach 7 or less? This asks whether `10 ≤ 7 + 2 × 2`, exactly the last SK calculation above.

### Can we just check the endpoints?

For 7144 we need to omit 112. Each row allows 15 units and the primes are 19 and 47. Take zero, one or two units of 47, then divide what remains by 19. The remainders are **17, 8, 18**. Looking only at the endpoints misses the middle 8. Omitting `47 + 38 + 19 + 8` works.

`Exit` asks whether we can afford to reach the allowed range for the **first** time. The remainder can also move upward and wrap around to zero. See the [first-exit calculation](../../research/weird_numbers.md#first-exit) for why one comparison suffices once we know the direction.

[Try nine examples](https://tertiozhang.github.io/algebra-in-sk/#numbers/weird-numbers)
<!-- weird-numbers-end -->

<!-- divisor-halves-start -->
<a id="divisor-halves"></a>
## We cannot make 70. How can we still split the divisors equally?

Include 70 itself this time. Put 70 on the left and the other seven divisors on the right. The right side totals 74. Move 2 to the left. One side gains 2, the other loses 2, and the difference shrinks by 4.

```text
70 + 2 = 1 + 5 + 7 + 10 + 14 + 35 = 72
```

Keep the original number on the left so we count each split once. If the starting difference is t, we need to move half of t. A number whose positive divisors can all be shared out this way is a **Zumkeller number**.

### Let the remainder flip a switch

Keep the same `M, p, q` and `Test` as in the [previous section](#weird-numbers). There is an important condition on `Count`. **First check that we cannot make the whole difference t with the proper divisors.** Use the shortcut only when `Test` answers `No`.

```text
I := S K K        B := S (K S) K        N := S B
0 := K I          1 := I                2 := N 1
Flip := [x] x (S K) K
Gate := [r j] r Flip K (N j) 0
Count := [p q t] Gate (Rem t p) (DivMod t (B 2 q) K)
```

`Flip K` gives `S K` and `Flip (S K)` gives `K` again. The first switch position `K` chooses the first option. The second position `S K` chooses the second. `Rem t p` gives the remainder r. `DivMod t (B 2 q) K` gives the whole number j of times twice q fits into t. The numeral r itself flips the switch r times to select `j + 1` or `0`.

```text
Test 3 5 7 4 ⇓ No
Count 5 7 4 ≃ Gate 4 0
            ≃ 4 Flip K (N 0) 0
            ≃ K (N 0) 0
            ⇓ 1
```

Dividing 4 by 5 leaves 4. Four flips put us back where we started. Moving 2 is the only split.

### Even totals can still fail

73616 is `16 × 43 × 107`. The difference is 80, so we need to move 40. The divisors below 43 are 1, 2, 4, 8 and 16. They add up to just 31. The next divisor, 43, is too large.

```text
Test 31 43 107 80 ⇓ No
Count 43 107 80 ≃ Gate 37 0
                 ≃ (S K) (N 0) 0
                 ⇓ 0
```

Dividing 80 by 43 leaves 37. An odd number of flips selects zero.

### When there is more than one choice

4486208 is `64 × 191 × 367`. The difference is 896, so we need to move 448. We can take zero or one unit of 367. Both work.

```text
Test 127 191 367 896 ⇓ No
Count 191 367 896 ≃ Gate 132 1 ⇓ 2

448 = 2 + 64 + 382
448 = 1 + 16 + 64 + 367
```

How can one switch decide both choices? Start with the full difference of 896. Take away zero, one or two units of 367, then divide by 191. The remainders **132, 147, 162** all exceed 127. To make half the target with zero or one unit of 367, look at the original rows for zero and two units. Both 132 and 162 are even. Halving gives 66 and 81, both within 127.

In this family, when the full difference is out of reach, the remainders change by the same amount at each step. Every other row has the same parity. Even remainders all work. Odd ones have to gain an extra p before halving, so all exceed M after halving. Skip the initial check and 3496 gives the wrong answer. Only four of five choices work.

[Move the divisors](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-halves) · [Proof and checks](../../research/divisor_halves.md)
<!-- divisor-halves-end -->

<!-- amicable-start -->
## Why do 220 and 284 lead back to each other?

Take a positive integer. Add up all the positive numbers smaller than it that divide it exactly. These are its **proper divisors**. For example, the proper divisors of 6 are 1, 2 and 3. They add up to 6 again. Can a number change on the first step and come back on the second?

### Apply the same term twice

Call the sum of the proper divisors `Sum`. We use B for multiplication and `N` to add one. Brackets abbreviate the usual removal of parameters. We write 220 as the product of 4, 5 and 11. The program uses that product to repeat actions. It never inspects the factors used to write it.

```text
I := S K K
B := S (K S) K
Plus := B S (B B)
N := S B
0 := K I
1 := I
2 := N 1
3 := N 2
4 := B 2 2
5 := N 4
6 := B 2 3
7 := N 6
10 := B 2 5
11 := N 10
28 := B 4 7
36 := B 6 6
71 := N (B 7 10)
220 := B 4 (B 5 11)
284 := B 4 71
```

<details>
<summary>Expand division, counting and comparison into SK</summary>

```text
Send := S (K (S I)) K
Slot := [i q] i K (S (S I (K q)) (K i))
Load := S (S (K S) (S B (K N))) (K Slot)
DivMod := [n m] m Load (K (n (S I (K (S (S (K (m K)) (S (K Send) N)) (K K)))) (m K (S I (K 0)) K))) 0
First := [a b c] a
Shift := [g a b c] g b c c
Case := [e] e Shift First
V := S (S S) (K (S K))
Cmp := [m n a b c] m Send (S V (K (K (K a)))) (n Send (K 0)) (K b) c
```

`DivMod n d h` gives the quotient and remainder to h. The term `Case n` selects the first, second or third option when n is zero, one or at least two. The term `Cmp d q` does the same when d is smaller than, equal to or greater than q.

</details>

```text
Visit := [g n d q r] Cmp d q (r (K (g g n (N d))) (Plus (Plus d q) (g g n (N d)))) (r (K 0) d) 0
Walk := [g n d] DivMod n d (Visit g n d)
Sum := [n] Case n 0 0 (N (Walk Walk n 2))
```

`Sum` returns 0 for 1. We also set its value at 0 to 0 to allow another step. For larger numbers it starts with 1 and tries possible divisors from 2 upwards. The self-application `Walk Walk` lets the program continue with the next trial. In each nested expression below, the result of the inner application goes straight into the outer one.

```text
Sum 6 ⇓ 6
Sum 28 ⇓ 28
Sum 36 ⇓ 55
Sum 220 ⇓ 284
Sum 284 ⇓ 220
Sum (Sum 220) ⇓ 220
Sum (Sum 284) ⇓ 284
```

### How do we know when to stop?

For 220, first pair 1 with 220 and keep only 1. Here are all the successful divisions before the partners cross.

| Trial divisor d | Quotient q | Amount added |
| ---: | ---: | ---: |
| 2 | 110 | 112 |
| 4 | 55 | 59 |
| 5 | 44 | 49 |
| 10 | 22 | 32 |
| 11 | 20 | 31 |

By the time we try 15, the quotient is only 14. Every later divisor has already appeared as the other member of a pair. We get 1 + 112 + 59 + 49 + 32 + 31 = 284. In the other direction the proper divisors of 284 are 1, 2, 4, 71 and 142. Their sum is 220.

What if d equals the quotient? Dividing 36 by 6 leaves no remainder, and we count 6 just once. Dividing 28 by 5 also gives a quotient of 5, but the remainder is 3. We must skip 5. This is why even the middle branch of `Visit` checks the remainder.

A number like 6 or 28 that returns in one step is **perfect**. Two distinct numbers like 220 and 284, each the sum of the proper divisors of the other, are **amicable**.

[Choose a starting number](https://tertiozhang.github.io/algebra-in-sk/#numbers/amicable) · [How two unit fractions can lead to an amicable pair](../../research/amicable.md#working-backwards-from-a-fraction)
<!-- amicable-end -->

<!-- opposite-divisors-start -->
## If 3 and 5 work, does 15 work too?

A unit fraction has 1 on top. Can we write a given fraction as a sum of two unit fractions? We will ask the same SK term two questions. Is a split possible? If so, what are the two denominators?

### A denominator that offers its divisors

Try 16. Whenever we find a divisor, keep its partner too. For example, 2 comes with 8 because their product is 16. Brackets abbreviate the translation that removes parameters and leaves S and K. A number counts repetitions, so applying `B` to two numbers multiplies them.

```text
I := S K K
B := S (K S) K
Plus := B S (B B)
N := S B
0 := K I
1 := I
2 := N 1
3 := N 2
5 := N (N 3)
15 := B 3 5

Atom := [p h z] h 1 p (h p 1 z)
Join := [m n h] m ([u v] n ([w t] h (B u w) (B v t)))
P := Atom 2
Deck := Join (Join (Join P P) P) P
```

`Atom 2` offers two rows (1, 2) and (2, 1) to the action h. To see the first row, let h take the first two numbers and discard the rest. `Join` takes one row from each side and multiplies column by column. Combining (2, 1) and (1, 2) gives (2, 2). The four copies of P in `Deck` produce every divisor of 16. Some rows occur more than once.

### Which two rows go together?

Start with 5 on top. Take (1, 16) and (4, 4) from the same table. The first entries add to 5. Divide by the numerator 5 to get quotient 1 and remainder zero. **Multiply both second entries by the quotient** to get the denominators 4 and 16. Check it. One quarter is four sixteenths, and one more sixteenth gives 5/16.

<details>
<summary>Expand the earlier division program</summary>

```text
Send := S (K (S I)) K
Slot := [i q] i K (S (S I (K q)) (K i))
Load := S (S (K S) (S B (K N))) (K Slot)
DivMod := [n m] m Load (K (n (S I (K (S (S (K (m K)) (S (K Send) N)) (K K)))) (m K (S I (K 0)) K))) 0
```

`DivMod n m h` hands the quotient and the remainder to h, in that order. Here m is positive.

</details>

```text
Test := [a b d f e g z] DivMod (Plus d e) a ([q r] r (K z) (b (B q g) (B q f)))
Run := [a n b z] n ([d f] n (Test a b d f)) z
Yes := [x y] K
No := K I
Nil := [c h] h
Cons := [x t c h] c x t
Both := [x y] Cons x (Cons y Nil)
```

`Test` tries rows (d, f) and (e, g). When the remainder r is zero, `r (K z)` does nothing, so the reader b gets the two denominators. A positive remainder lets `K z` switch to the remaining choices z. `Run` uses the same denominator program twice to obtain the two rows.

```text
Run 3 Deck Yes No    ⇓ true
Run 3 Deck Both Nil  ⇓ [8, 16]
Run 5 Deck Yes No    ⇓ true
Run 5 Deck Both Nil  ⇓ [4, 16]
Run 15 Deck Yes No   ⇓ false
Run 15 Deck Both Nil ⇓ []
```

`Yes` just reports success. `Both` returns the denominators. Running out of choices returns the supplied default, false or an empty list. So 3/16 is 1/8 plus 1/16, and 5/16 is 1/4 plus 1/16. Yet putting their product 15 on top gives an empty list.

### How do we know we did not miss a split?

If $a/n=1/x+1/y$, divide x and y by their greatest common divisor to get d and e. They are coprime, so each is also coprime to d+e. Clearing denominators shows that d and e both divide n. If we started with a fraction in lowest terms, a must also divide d+e. Thus every solution supplies two rows of the kind we tested.

The only divisors of 16 are 1, 2, 4, 8 and 16. Their remainders on division by 15 are just 1, 2, 4 and 8. We would need 14, 13, 11 or 7 as a partner. None is there. Doubling once more brings the remainder back to 1. This shows at once that **no larger power of two can help**.

[Change the fraction](https://tertiozhang.github.io/algebra-in-sk/#numbers/opposite-divisors) · [The proof and the exception at 12](../../research/opposite_divisors.md#when-local-tests-suffice)
<!-- opposite-divisors-end -->

<!-- late-labels-start -->
## Can waiting save two programs?

Turn over three cards, one at a time. Each shows a number from 1 to 8. Multiply them all by the same positive integer. Label each product with a prime that divides it. All three labels must be different. Use the smallest possible multiplier. By the time the last card arrives, the first two are face down. You can leave yourself a program waiting for the last card.

### Two hands, one SK term

Here is one such program. Brackets abbreviate the translation that removes the arguments and leaves only S and K. Numbers count repetitions. Each `Row` gives the multiplier followed by the three labels in card order.

```text
I := S K K
B := S (K S) K
0 := K I
1 := I
2 := S B 1
3 := S B 2
5 := S B (S B 3)
7 := S B (S B 5)
8 := S B 7
10 := S B (S B 8)

Pair := [a b h] h a b
Tail := [t] t 0
At := [t j] j Tail t K
Nil := [c h] h
Cons := [x t c h] c x t
Row := [d a b c] Cons d (Cons a (Cons b (Cons c Nil)))

A := Row 10 2 3 5
D := Row 5 5 3 2
E := Row 2 2 3 5
F := Row 2 2 3 7
T := At (Pair I (Pair A (Pair D (Pair A (Pair D (Pair E (Pair D (Pair F (Pair D I)))))))))
```

`Pair a b K` takes the left part `a`. The term `Tail (Pair a b)` takes the right part `b`. The number supplied to `At` says how many times to go right before K takes the entry there. The initial I occupies position zero. Try 2. Skip I and A to reach D. Reading the row gives four numbers.

```text
T 1 ⇓ [10, 2, 3, 5]
T 2 ⇓ [5, 5, 3, 2]
T 5 ⇓ [2, 2, 3, 5]
T 7 ⇓ [2, 2, 3, 7]
T 8 ⇓ [5, 5, 3, 2]
```

Which two hands can leave behind the very same T? Try **(3, 3)** and **(1, 3)**. With 2 as the last card, T multiplies by 5 and uses labels 5, 3, 2 in order.

- (3, 3, 2) becomes (15, 15, 10). Label the first 15 with 5, the next with 3 and the 10 with 2.
- (1, 3, 2) becomes (5, 15, 10). The same labels still work.

We started with just two primes, 2 and 3. We need a third, and 5 is the smallest we can add. The first hand also admits (3, 5, 2). A rule that always prefers the smallest possible label at the first difference forces that choice. But the second hand cannot put 3 on 5. The extra rule forces us to remember which hand we saw.

### What about the other seven last cards?

At most one of the two 3s can use its own prime 3. Reserve that opportunity for the second card, swapping the first two labels if necessary. Now we can replace the first card with 1. Conversely, any prime dividing the multiplier also divides three times the multiplier. The two hands can share an answer for every last card.

There are 64 possible starts. Reporting only the minimum multiplier takes 14 programs. Insisting on the preferred labels takes 29. Accepting any optimal labeling takes just **27**. We counted how many situations must be distinguished once the first two cards are face down. The length of an SK program is a separate question.

[Change the last card](https://tertiozhang.github.io/algebra-in-sk/#numbers/late-labels) · [Why 27 is the minimum](../../research/late_labels.md#why-the-minimum-is-exact)
<!-- late-labels-end -->

<!-- greedy-ratios-start -->
## Why does 36 get skipped twice?

Write down the positive integers in order, starting at 1. Before adding a number, look for two numbers you kept that would lead up to it by multiplying twice by the same factor greater than 1. If you find them, skip the new number. You keep 1, 2 and 3. You skip 4 because 1 times 2 gives 2, and 2 times 2 gives 4. The three numbers form a **geometric progression**. The factor is its **common ratio**.

Can you decide about 36 without looking back at the list? Store the number as an SK term that accepts questions. The letters in square brackets receive inputs in order.

```text
I      := S K K
B      := S (K S) K
0      := K I
1      := I
2      := S B I
3      := S B 2
Add    := B S (B B)
End    := K I
Pack   := [p e t r] B (r p e) (t r)
E2     := [u v w z] w z
E5     := [u v w z] w (v z)
T32    := Pack 2 E5 End
T36    := Pack 2 E2 (Pack 3 E2 End)
Grow   := [c x] B c (B x (B x x))
First  := [p e] e (Grow 1) (Grow p) (Grow 1) 1
Ratio  := [p e] e (Grow 1) (Grow 1) (Grow p) 1
Keep   := [p e] e I I (K 0) 1
Middle := [t] B (t First) (t Ratio)
```

Here `B` multiplies. Give `Pack` a prime, a description of how often it occurs, and the remaining factors. To make 32, use five copies of 2. For 36, use two copies each of 2 and 3. Ask `Keep` for 1 to keep or 0 to skip. If you skip a number, ask for the two earlier numbers and their ratio.

```text
T32 Keep    ⇓ 0
T32 First   ⇓ 8
T32 Ratio   ⇓ 2
Middle T32  ⇓ 16
T36 Keep    ⇓ 0
T36 First   ⇓ 1
T36 Ratio   ⇓ 6
Middle T36  ⇓ 6
```

So 8, 16, 32 multiply by 2 each time. The numbers 1, 6, 36 multiply by 6.

**Why E5 for five?** In base three we make bundles of three. Five objects make one bundle with two left over, written 12. Give each digit an action, u for 0, v for 1 and w for 2. Now `E5` applies v and then w. The person asking the question gets to choose the actions.

`Grow c x` gives c × x × x × x. Start at 1. The reader `First` multiplies by an extra copy of the prime at digit 1. The reader `Ratio` does that at digit 2. For the prime 2 in 32, the first reader gets 2, then 2 × 2 × 2 = 8. The second gets 1, then 2. Multiply these answers to get the middle number, 16.

**Could other pairs work?** The numbers 16, 24, 36 multiply by 3/2 each time. That gives a second reason to skip 36. If we allow only integer ratios, the first reason still works. For 32 we also have 2, 8, 32. Our reader gives one reason and can miss the smallest starting point.

Ask the same exponent to count. For now allow ties and reverse order. Require both a and b to belong to the kept set and b × b to equal a times the target. Count separately for each prime, then multiply.

```text
Pair  := [x y f] f x y
J0    := [t] t ([x y] Pair x x)
J1    := [t] t ([x y] Pair x (Add x y))
J2    := [t] t ([x y] Pair (Add x y) y)
Count := [p e] e J0 J1 J2 (Pair 1 1) K

T32 Count   ⇓ 3
T36 Count   ⇓ 4
```

The left slot stores the count at the current exponent and the right slot stores the count at the next exponent. For each exponent 2 in 36, `J2` changes (1, 1) to (2, 1). Read 2 from the left slot, so the two primes give 2 × 2 = 4. The four pairs are (1, 6), (16, 24), (81, 54) and (1296, 216). Only the first two occur before 36.

**Can we count earlier pairs with an integer ratio directly?** Three slots suffice.

```text
Triple := [x y z f] f x y z
Head   := [x y z] x
R0     := [t] t ([x y z] Triple x y y)
R1     := [t] t ([x y z] Triple x y (Add x z))
R2     := [t] t ([x y z] Triple (Add x z) (Add x z) z)
Whole  := [p e] e R0 R1 R2 (Triple 1 0 0) Head
Strict := [t] t Keep (K 0) (t Whole)

Strict T32  ⇓ 2
Strict T36  ⇓ 1
```

Watch a single prime. The first slot counts choices where its exponent in the ratio is at least zero. The second counts only strictly positive exponents in the ratio. The third uses the second rule with the target exponent increased by one. For 32 read the exponent 12 in base three. First `R1` takes (1, 0, 0) to (1, 0, 1). Then `R2` gives (2, 2, 1). Read two choices from the first slot. For 36 both primes apply only `R2`, so each first slot gives 1. Multiplying gives one choice. If the target is kept, the only pair gives a tie and `Strict` returns zero.

[Compare 288 and 800](https://tertiozhang.github.io/algebra-in-sk/#numbers/greedy-ratios) · [Why these counting actions work](../../research/greedy_ratios.md#one-digit-at-a-time)
<!-- greedy-ratios-end -->

<!-- integer-complexity-start -->
## What changes when every 1 becomes a 2?

Use only ones, addition, multiplication and parentheses. How few ones will do? For 4 we can write $1+1+1+1$ or $(1+1)\times(1+1)$. Both use four ones. Replace every 1 with 2 and the first gives 8 while the second gives 16.

We can keep both expressions. Call each position occupied by a 1 the input x. Write a for addition and m for multiplication. The names in brackets receive inputs in order. Here are two slightly larger examples written this way.

```text
I      := S K K
1      := I
B      := S (K S) K
Add    := B S (B B)
2      := S B I
F      := [x a m] a x (a x (m (a x (a x x)) (a x (a x x))))
G      := [x a m] a x (m (a x x) (m (a x (a x (a x x))) (a x (a x (a x x)))))
Lift   := [f x a m] m (a x (a x x)) (f x a m)
Value  := [f x] f x Add B
Cost   := [f] f 1 Add Add
```

`Value` passes the chosen number, addition `Add` and multiplication `B` to a formula. `Cost` puts 1 in every position and uses addition for both operations. This counts how many ones we wrote. `Lift` takes a formula and returns a new formula that multiplies the old answer by x+x+x.

```text
Value F 1          ⇓ 11
Cost F             ⇓ 8
Value (Lift F) 1   ⇓ 33
Value G 1          ⇓ 33
Cost (Lift F)      ⇓ 11
Cost G             ⇓ 11
Value F 2          ⇓ 40
Value (Lift F) 2   ⇓ 240
Value G 2          ⇓ 258
```

**Open the parentheses.** F adds two ones to the product of two groups of three ones. That gives 1+1+3×3 = 11 using eight ones. Write three more ones and multiply 11 by 3 to get 33. G first makes 32 as 2×4×4 and then adds 1. Both routes use eleven ones.

Why can't ten suffice? Split the ten ones into two groups in every possible way. Find the maximum for each group. The final step can only add or multiply those two results. Using the maxima for smaller groups fills this table.

| Number of ones | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Largest value | 1 | 2 | 3 | 4 | 6 | 9 | 12 | 18 | 27 | 36 |

Ten ones reach 36, yet they cannot make 33. If the last operation is addition, the table gives a maximum of 1+27 = 28. Multiplying by 1 wastes a step, so the only possible final product is 3×11. The 3 uses three ones. Can seven ones make 11? Since 11 is prime, its last step must add. Two groups using seven ones can add to at most 1+9 = 10. Both routes to 33 really are shortest.

**Keep the formula and change the input.** At x = 2, F gives 2+2+6×6 = 40. Then `Lift F` gives 6×40 = 240, while G gives 2+4×8×8 = 258.

Count two formulas as one if they agree at every natural number x. There are exactly three shortest forms for 11 and six for 33. Three come from 11 and three from 32+1. Recall the two ways to write 4. What happens if you rewrite neither, one or both copies of 4 in 2×4×4?

[Change inputs and expand the rows](https://tertiozhang.github.io/algebra-in-sk/#numbers/integer-complexity) · [Why every tripling after 33 keeps exactly six forms](../../research/integer_complexity.md#why-eleven-gives-three-and-thirty-three-gives-six)
<!-- integer-complexity-end -->

## Why does allowing four add three assignments?

Number four people and four slots from 1 to 4. Allow a person to take a slot if their numbers have no shared divisor larger than 1. For instance, person 2 can take slot 3, but not slot 4, because 2 divides both 2 and 4. The largest shared divisor is called the **greatest common divisor**, or gcd.

Use K to mark an allowed choice and 0 for a forbidden one. `Four` makes a list. Each inner list in `Grid` is a slot's column, read from person 1 to person 4. Its last entry z controls whether person 4 may take slot 4. The lists `OnlyOne` and `AllowFour` record the same two rules by giving just one answer for each possible gcd.

```text
TwoEntries := [ab] Cons a (Cons b Nil)
Four := [abcd] Cons a (Cons b (Cons c (Cons d Nil)))
Grid := [z] Four (Four K K K K) (Four K 0 K 0) (Four K K 0 K) (Four K 0 K z)
OnlyOne := Four K 0 0 0
AllowFour := Four K 0 0 K
Delta := [cfv] Sub (f (Bump c v)) (f v)
Ways := [c] Cover c (Map (K 0) c)
CountRule := [l] Ways (Table l)
GcdOdd := [l] All (Recover l)
Dark := [g] Cons 0 (g g)
OnlyOneForever := Cons K (Dark Dark)
```

`Ways` counts complete assignments. Its helper `Cover` applies one `Delta` per slot. Imagine offering one more slot to the people marked in column c. `Bump` adds one to each of their option counts in v. Subtracting the old count from the new retains exactly the choices that use the added slot. Once all four slots must be used by four people, each has one occupant. `GcdOdd` returns a selector. Give it 1 and 0 to read the answer as a numeral. `Fault` gives the first gcd where the permission differs from “allow exactly the squares”, or 0 if the supplied list agrees to its end. [Expand the counting and parity operators](../../research/gcd_assignments.md#closed-sk-operators)

```text
Delta (TwoEntries K K) Product (TwoEntries 2 1) ↝ 4
Ways (Grid 0) ↝ 4
Ways (Grid K) ↝ 7
CountRule (Cons K (TwoEntries 0 0)) ↝ 3
GcdOdd AllowFour 1 0 ↝ 1
Fault AllowFour ↝ 0
Fault OnlyOne ↝ 4
Fault OnlyOneForever ↝ 4
```

In the first line two people start with two and one private options. Opening a shared slot gives 3 × 2 choices. Subtract the 2 × 1 choices that ignore it and four remain, including both people choosing the new slot.

The second line counts assignments on the four-person board. People 2 and 4 need the odd slots, 1 and 3. They can take them in either order. People 1 and 3 then take slots 2 and 4 in either order. That gives 2 × 2 assignments. Allowing gcd 4 opens just one cell. If person 4 takes slot 4, the first three people can take slots in exactly these orders: (1,3,2), (2,3,1), (3,1,2). The line starting with `CountRule` obtains this three straight from the three gcd permissions. It builds the board in SK and counts it. That adds three to the original four.

**Why squares?** The divisors of 6 pair as 1 with 6 and 2 with 3. The divisors of 9 pair as 1 with 9, leaving 3 paired with itself. Exactly the squares have an odd number of divisors. A factorization of the gcd table shows that the assignment count is odd precisely when every gcd permission through the current size agrees with this divisor parity. This explains why changing permission 4 changed the answer from even to odd. [Read the factorization](../../research/gcd_assignments.md#why-only-the-squares-work)

In the last line, `Dark Dark` keeps producing forbidden entries forever. The calculation still finishes at 4. No matter what permissions follow the first four, **keeping 4 forbidden after allowing only 1 through position 3 makes the count even at every size from four onward**. If you allow exactly 1, 4 and 9 on a nine-person board, there are 8,687 assignments. Their parity follows from the nine permissions alone. [Change the gcd permissions](https://tertiozhang.github.io/algebra-in-sk/#numbers/gcd-assignments)

## Where do the prime factors of a Pascal row come from?

Eight objects are on a table. There are eight ways to pick one, 28 ways to pick two, and 56 ways to pick three. Counting every possible group size, starting with the empty group, gives Pascal's row 8:

**1, 8, 28, 56, 70, 56, 28, 8, 1.**

What is the smallest positive number that every entry divides exactly? This number is the **least common multiple** (LCM). The middle entry, 70, leaves a remainder when divided by 8. To find the LCM, ask how many copies of each prime the most demanding entry needs.

```text
Box := [pn] Walk Walk p (N n)
Row := [np] Box p n (K (K 0)) Advance 0
Count := [pn] Box p n 1 (Width p)
Pick := [pn] Box p n Top (Low p)
At := [pnj] Pick p n j ([u] Cons u Nil) Nil
Factors := [n] FoldPrimes n (Row n) Cons Nil
Value := [n] FoldPrimes n (Row n) Scale 1
```

`Row n` represents the answer as a function. Supply a prime and it tells you how many copies are needed. `Box` reads the digits of n+1 in that prime's base. `Row`, `Count` and `Pick` use the same digits to find the largest exponent, count its columns and select a column by rank. Rank zero gives the first such column from the left. `At` wraps a successful answer in a one-item list. An empty list means the requested rank has run past the end. [Expand the helpers into SK](../../research/pascal_lcm.md#closed-sk-terms)

```text
Row 8 2 ↝ 3
Row 8 3 ↝ 0
Count 2 8 ↝ 4
At 2 8 2 ↝ [5]
At 2 8 4 ↝ []
At 3 8 0 ↝ [0]
Factors 8 ↝ [2,2,2,5,7]
Value 8 ↝ 280
```

The first line says the LCM needs three copies of 2. Four entries contain all three copies: the 8s and the 56s, at columns 1, 3, 5 and 7. Rank two gives the third of these, column 5. No entry contains a factor of 3. The maximum exponent of 3 is therefore zero, every column attains it, and its first column really is column 0. Finally, the same function supplies factors for a list or for a multiplication: 2 × 2 × 2 × 5 × 7 = **280**.

**How can the digits give all four odd columns?** Write 8+1 = 9 in base two: 1001. For a maximum, the leftmost digit of the column label must be smaller than the leading 1. Each remaining digit must be at least the digit directly below it in 1001. The choices are 0001, 0011, 0101 and 0111. In ordinary counting these are 1, 3, 5 and 7. You have selected every entry divisible by eight without computing a single binomial coefficient.

For a second way to get the LCM, take the least common multiple of 1 through 9 and divide by 9. This gives 2,520 ÷ 9 = 280. The rule works for every row, with n+1 in place of 9. [Change the row, prime and rank](https://tertiozhang.github.io/algebra-in-sk/#numbers/pascal-lcm) · [Why the formula holds](../../research/pascal_lcm.md#recovering-the-whole-integer)

## What is the smallest integer with eight divisors?

A positive divisor divides a number with nothing left over. The eight divisors of 24 are **1, 2, 3, 4, 6, 8, 12 and 24**. Could a smaller positive integer also have eight? The following names abbreviate SK expressions. `Each d h z` passes candidate integers to your operation `h`, starting with `z`. `Smaller` keeps the lesser of two integers. Supply a list constructor instead and you can see every candidate that survived the ordering rule below. [Definitions of Search, Seed and TakeStep](../../research/least_divisor_counts.md#closed-sk-terms)

```text
Each := [dhz] Search Search d d 1 2 h z
Smaller := [xy] Le x y x y
Least := [d] Each d Smaller ((P d) 2)
Offers := Seed Seed
Use := [pnhz] n (TakeStep h) (K z) (Offers p)
Prefix := [pn] Use p n Cons Nil
Minimum := [pn] (P p) (Use p n B 1)
```

Take the number 24 apart: 2 × 2 × 2 × 3. To make a divisor, choose **zero, one, two or three** copies of 2, and **zero or one** copy of 3. Four choices times two choices give eight divisors. To run this arithmetic backwards, split eight choices into groups. Apart from order, the only products are 2 × 2 × 2, 4 × 2, and 8 alone. For the smallest number, use the first primes and put the largest exponent on the smallest prime. The three products then give 2 × 3 × 5 = 30, 2³ × 3 = 24, and 2⁷ = 128.

```text
Each 8 Cons Nil  ⇓ [30, 24, 128]
Least 8          ⇓ 24
Least 6          ⇓ 12
Prefix 2 0       ⇓ []
Prefix 2 3       ⇓ [2, 3, 4]
Minimum 2 3      ⇓ 24
Minimum 2 4      ⇓ 120
Prefix 3 5       ⇓ [2, 3, 5, 7, 8]
```

Why does `Prefix 2 3` return a **4** between two primes? Starting with 6 = 2 × 3, you have four divisors. To double their number, you could introduce 5, at a cost of multiplying by 5. Or you could increase the exponent of 2 from one to three, giving four choices for that exponent instead of two. It costs only a factor of 4. This gives 6 × 4 = **24**. Repeating the process chooses 5 next and gives **120**, with sixteen divisors.

`Offers 2` is a finite expression describing an endless list of such factors. `Prefix` asks it for a finite list; `Minimum` asks it for the product. With three choices at each stage, use `Offers 3` and square the product of the labels. Its fifth entry is 8, the first cube of an earlier prime. Buying five levels gives 243 divisors. The proof explains why taking the cheapest levels works when the required count is a power of one prime. [Try another divisor count](https://tertiozhang.github.io/algebra-in-sk/#numbers/least-divisor-counts) · [The exchange argument](../../research/least_divisor_counts.md#when-each-increase-has-a-price)

## Can the same counts come from different part sizes?

With as many ones and threes as you want, there are two ways to make 3. You can take three ones or one three. Changing the order of a sum gives the same partition. Now erase the sums and keep just the number of ways to make each total. Can you recover the sizes you were allowed to use?

`Allow` adds a size with unlimited copies. `Cap r` adds a size with at most r−1 copies. To see why, take the old counts and add r copies of their list, shifted by zero, one, …, r−1 times the new size. Each shift counts the partitions using that many copies. `Sample` starts at total zero, so its first entry counts the one empty sum. The bracketed definitions below expand into S and K. [Definitions of the stream and decoding steps](../../research/partition_alphabets.md#closed-sk-terms)

```text
Cap := [rdt] r ([u] Zip Zip t (d Pad u)) (Zeros Zeros)
Counts := [hv] Fold h Unit v
Sample := [nv] Take (N n) (Counts Allow v)
Decode := [hv] v ([av] Equal a 1 (Walk Walk h 1 Unit v I) (Bad 0 1 1 a)) (Cons 1 Nil)
Compare := [rnv] Decode (Cap r) (Sample n v)
A := Cons 1 (Cons 3 Nil)
Table := Sample 4 A
Reach := [rvn] IsZero n 0 (Member n v K (Up Up r ([a] Member a v) n (K K) 0))
```

`Decode` takes a rule and the count list. Its first output entry is a label. **1** means the remaining entries are the forced sizes through the last total read. **0** introduces four numbers giving the first impossible total, its two possible counts, and the count actually observed. `Compare` puts counting and decoding together. `Clash` looks for two source sizes that one can reach from the other by repeated multiplication by r.

```text
Table                 ⇓ [1, 1, 1, 2, 2]
Decode Allow Table    ⇓ [1, 1, 3]
Compare 2 4 A         ⇓ [1, 1, 2, 3, 4]
Compare 3 2 A         ⇓ [1, 1]
Compare 3 4 A         ⇓ [0, 3, 0, 1, 2]
Compare 4 4 A         ⇓ [1, 1, 3, 4]
Clash 2 A             ⇓ []
Clash 3 A             ⇓ [1, 3]
Reach 2 A 12 1 0      ⇓ 1
Reach 2 A 5 1 0       ⇓ 0
```

**At most one copy.** The counts at totals 1 and 2 are both one. You need a 1 and, since you cannot reuse it, a 2. They already make 3 in one way, as 1+2. The second way forces size 3 in. At total 4 only 1+3 works so far, so the second way forces size 4 in. Continuing gives the two disjoint lists 1, 2, 4, 8, … and 3, 6, 12, 24, …. Any pile of ones or threes can be grouped using powers of two. Every total keeps exactly its original number of partitions. A finite expression, `Reach 2 A`, now represents the entire infinite set of sizes. Ask about 12 and it answers yes, because 12 = 3 × 2 × 2. Ask about 5 and it answers no.

**At most two copies.** You still need 1. Now 1+1 already accounts for the only way to make 2, so size 2 must be absent. At total 3 the smaller sizes give zero ways. Adding size 3 gives one, but the count list asks for two. No choice beyond 3 can fix this. Notice how the earlier read through total 2 succeeded. It told us exactly which sizes were possible *up to that point*. [Change the limit or the last total read](https://tertiozhang.github.io/algebra-in-sk/#numbers/partition-alphabets)

## How long can the wait for a coprime integer be?

Write the counting numbers from 1 to 7. Cross out every multiple of 2 or 3. You keep 1, 5 and 7. The distance from 1 to 5 is four steps, and from 5 to 7 it is two. The pattern then repeats, since adding 6 preserves divisibility by 2 and 3. The survivors are **coprime to 6**, meaning that their only common positive divisor with 6 is 1.

Use `Wheel m` to write down the surviving distances over one period, starting from 1. `Locate m q w` takes the old distance list w and finds the endpoints of a longest gap after you cross out multiples of a new prime q. `Freq q w n` counts the gaps of length n in the enlarged period. The square brackets on the right of a definition bind inputs. The full expansions use S and K. [Definitions of the helper symbols](../../research/coprime_gaps.md#closed-sk-terms)

```text
Wheel  := [m] m (Scan m) (K (K Nil)) 2 1
Locate := [m q w] Cert q w (Place m q)
Freq   := [q w n] Events q w ([d c a] Equal d n (Plus c a) a)
                            ([x d v a] Equal v n (N a) a) 0
W      := Wheel 6
```

```text
W             ⇓ [4,2]
Locate 6 5 W  ⇓ [1,7]
Freq 5 W 6    ⇓ 2
```

Crossing out multiples of 5 removes the 5 between 1 and 7. The two old distances join to give 4+2=6. Inside that gap sit **five** consecutive integers, 2, 3, 4, 5, 6, each sharing a factor with 30. Could a longer run occur farther on? Two successive old survivors are 4 or 2 apart. Two multiples of 5 cannot be either distance apart. So each new deletion joins just two neighboring gaps, and their sum is always 6. This proves the upper bound. The second gap of length 6 in the same period runs from 23 to 29.

Now take 70 and add the factor 3. Among the old survivors 1, 3, 9, 11, the middle two disappear together. Three distances join to give 2+6+2=10. Here **nine** consecutive integers share a factor with 210. The old distances are 2, 4 and 6. Only the 6s can connect two multiples of 3, and each 6 has a 2 on both sides. This also rules out a longer gap. Change the new prime to 11, and every deletion is isolated again. [Try both primes](https://tertiozhang.github.io/algebra-in-sk/#numbers/coprime-gaps) · [Read the proof for every prime](../../research/coprime_gaps.md#all-primes-for-the-starting-number-70)

## Which Fibonacci number is the first multiple of six?

Start with 0 and 1. Add the last two numbers to get the next one. Give the initial 0 position zero, and the two ones positions 1 and 2. We want the first **positive position** where the number is a multiple of six.

The names below expand into S and K. Given a pair x, y, `Step` passes y and x+y to the next step. At the end `Fib` uses K to read the left number. `Advance` keeps just the remainder after dividing the sum by m. `Hit m n` asks whether the remainder at position n is zero. Supply `1 0` to read yes as 1 and no as 0. [Expand the helper symbols](../../research/fibonacci_entry.md#closed-sk-terms)

```text
Step     := [h x y] h y (Plus x y)
Fib      := [n] n Step K 0 1
Advance  := [m h x y] Div (Plus x y) m ([q r] h y r)
Hit      := [m n] IsZero (n (Advance m) K 0 (Equal m 1 0 1))
First    := [m n] Exact (Hit m) n (Probes n)
Rank     := [m n] Shrink (Hit m) n (Factors n)
Basis    := [w] w Start (Cons 1 Nil)
Together := [n v l] Exact (Sync l) n v
```

```text
Position  0  1  2  3  4  5  6   7   8   9  10  11   12
Value     0  1  1  2  3  5  8  13  21  34  55  89  144
```

```text
Fib 12                   ⇓ 144
Probes 12                ⇓ [6,4]
Hit 6 12 1 0             ⇓ 1
Hit 6 6 1 0              ⇓ 0
Hit 6 4 1 0              ⇓ 0
First 6 12 1 0           ⇓ 1
First 4 12 1 0           ⇓ 0
Rank 4 12                ⇓ 6
Basis [[16,3],[2,9]]     ⇓ [9,6,16]
```

**Why do three checks suffice?** First, 144 is 6 × 24. If an earlier multiple of six occurred, its first positive position would divide 12. The smaller divisors of 12 are 1, 2, 3, 4 and 6. Every one divides 6 or 4. It suffices to check positions 6 and 4. Their values are 8 and 3, and neither is divisible by six. So position 12 really is the first. Now try the divisor 4. The 8 at position 6 already rules out 12 as the first hit. Starting at a known hit, `Rank 4 12` finds the first one, 6.

**Why are all hit positions multiples of the first?** Start with the remainder pair (0,1). When the left entry first returns to 0, call the right entry u. Each subsequent addition reproduces the original calculation multiplied by u, taking remainders as we go. Consecutive Fibonacci numbers are coprime, since the step from x,y to y,x+y can be reversed by subtraction without changing common divisors. Thus u is coprime to the divisor, and multiplying by u preserves exactly the zero positions. For six the next hits are at 24, 36, 48 and so on.

**Find the divisors instead.** Which divisors of 144 appear for the first time at position 12? To avoid dividing the earlier 8, a divisor of 144 must contain 16 or 3 as a factor. To avoid dividing the earlier 3, it must contain 2 or 9. Pick one number from each row and take their least common multiple. The choices give 16, 144, 6 and 9. We can drop 144 from this list since it is already a multiple of 16. This leaves **6, 9 and 16**. Take all their multiples among the divisors of 144 and you recover all ten answers. The order in which `Basis` returns the three numbers is immaterial.

**Replace a large divisor by its first position.** The first multiple of 61 occurs at position 15. The first multiple of 421 occurs at position 21. For both of these distinct primes to divide the same term, the position must be a multiple of both 15 and 21. The earliest is 105. Both positions need the factor 3, and one copy suffices. Change the two positions to 3 and 5 and the first joint hit moves up to 15.

```text
Together 105 (Probes 105) [15,21] 1 0  ⇓ 1
Together 105 (Probes 105) [3,5] 1 0    ⇓ 0
```

`Together` turns each first position into a divisibility test and combines those tests. You can answer the question about 61 × 421 without writing down the 105th Fibonacci number. [Choose the primes yourself](https://tertiozhang.github.io/algebra-in-sk/#numbers/fibonacci-entry) · [From seven choices to arbitrary set covers](../../research/fibonacci_entry.md#a-covering-problem-inside-a-fibonacci-number)

## Can five numbers tell us all 28 sums?

Write a different number on each of four cards. Pick two cards at a time and record their sum. Use each pair once. Hide the cards and give a friend the sorted sums. Can your friend tell which numbers were on the cards?

Here is a symbol for the job. `[x l]` introduces two inputs. Commas, as in `[0,3,4,5]`, mark a list. `Cons` puts an item at the front, `Nil` is the empty list and `Fold` uses the same instruction on each item. All these names expand into S and K.

```text
Scan := [g w] w ([x l] Fold ([y u] Cons (Plus x y) u) (g g l) l) Nil
Deck := Scan Scan

Deck [0,3,4,5]  ⇓ [3,4,5,7,8,9]
Deck [1,2,3,6]  ⇓ [3,4,7,5,8,9]
```

In the first calculation 0 pairs with the next three numbers, giving 3, 4 and 5. Then 3 pairs with 4 and 5, giving 7 and 8. Finally 4 and 5 give 9. In the second result, swap 7 and 5 to get exactly the first result. Your friend cannot even tell whether one card carried a zero.

**Now use eight cards.** Give your friend one clue. Order the cards from smallest to largest. The first and last numbers add to the same total as the second and next to last, and so on for all four opposite pairs. Call this sum m. This arrangement is called **central symmetry**. Subtract the first four numbers from m and reverse their order to get the last four.

There are 7 + 6 + 5 + 4 + 3 + 2 + 1 = 28 pairs. Sort all 28 sums and read the 14th to get m. Call the first four p, q, r and t. A repeated value takes up a place each time it occurs.

`Gaps` calculates three distances. `ReadGaps` lists them. `First`, `Second` and `Third` try each as the distance between the first two cards. `Pick` checks the sizes with `Le` and halves a difference with `Div`. A nonzero remainder gives the empty list. `Mirror` completes a row by reflection. `N` adds one. `Sub` subtracts, stopping at zero.

```text
Gaps := [m p q r t f] f (Sub r q) (Sub t q) (Sub (Plus m p) (Plus r t))
ReadGaps := [m p q r t] Gaps m p q r t ([i j z] [i,j,z])
Mirror := [m p q u a] [a, Sub p a, Sub q a, Sub (Plus q u) a,
  Sub m (Sub (Plus q u) a), Sub m (Sub q a), Sub m (Sub p a), Sub m a]
Pick := [m p q b u v] Le (N u) v
  (Le b p (Div (Sub p b) 2 ([a h] h (K Nil) (Mirror m p q u a))) Nil) Nil
First  := [m p q r t] Gaps m p q r t ([i j z] Pick m p q i j z)
Second := [m p q r t] Gaps m p q r t ([i j z] Pick m p q j i z)
Third  := [m p q r t] Gaps m p q r t ([i j z] Pick m p q z i j)
```

Give the five readings 16, 5, 6, 7 and 9 to these symbols.

```text
ReadGaps 16 5 6 7 9  ⇓ [1,3,5]
First    16 5 6 7 9  ⇓ [2,3,4,7,9,12,13,14]
Second   16 5 6 7 9  ⇓ [1,4,5,6,10,11,12,15]
Third    16 5 6 7 9  ⇓ [0,5,6,7,9,10,11,16]
```

**Why does the first gap fix the start?** Two numbers add to 5. If the gap is 3, taking 3 away from the larger number makes them equal and leaves a total of 2. So the numbers were 1 and 4. The second sum 6 must come from the first and third cards, giving 5 on the third. The remaining distances 1 and 5 run from the third card to the fourth and fifth. These cards carry 6 and 10. Subtract 5, 4 and 1 from 16 to complete the row with 11, 12 and 15. That gives the `Second` result.

**Where do the three distances come from?** The second sum 6 uses cards one and three. Replace card one with card two, or replace card three with card four or five. Each change adds one gap. Every other unused pair beats at least two of these three sums. A pair starting with card one must go past card five. Any other pair must reach at least cards two and four.

The two smaller new sums are therefore 7 and 9, giving distances 7 − 6 = 1 and 9 − 6 = 3. Together the three new sums use card one twice and cards two through five once each. Their total is 5 + 6 + 16 = 27. The third new sum is 27 − 7 − 9 = 11, so the last distance is 11 − 6 = 5.

Apply `Deck` to each row and sort each output. All three give

```text
5, 6, 7, 9, 10, 11, 11, 12, 13, 14, 15, 15, 16, 16,
16, 16, 17, 17, 18, 19, 20, 21, 21, 22, 23, 25, 26, 27
```

The five readings recover every sum, yet even all the sums together cannot tell us which row was on the cards. We used the symmetry clue for eight cards.

**What if your friend gives no symmetry clue?** Compare sums 13 and 16. If they match, all four sums in those places and between them must match. Two pairs with the same sum cannot share a card, since that would force their other cards to carry the same number. Four pairs therefore use all eight cards. That gives us the symmetry clue. If the two readings differ, one can prove there is just one possible original set. [Why the worst case takes exactly six readings](../../research/pair_sums.md#exactly-six-readings-decide-uniqueness-without-a-symmetry-promise) · [Try different readings](https://tertiozhang.github.io/algebra-in-sk/#numbers/pair-sums) · [Why there is no fourth row](../../research/pair_sums.md#five-readings-and-three-gaps)

## Which two boxes make every sum once?

Take one card from each of two boxes and add the numbers. The possible sums must be 0, 1, 2, 3, 4 and 5, each exactly once. No other sum is allowed. What can go in the boxes?

**First name the programs for filling and reading boxes.** `Pair` gives two results to a reader. `K` takes the left one, `Right` the right one. `[a b]` introduces two inputs, while commas in `[2,3]` indicate a list. `Cons` adds an item at the front, `Nil` is the empty list and `Fold` works through a list from right to left. `N` adds one and `Div` passes the quotient and remainder to the next program. These names all expand into S and K.

```text
Empty   := [x h] h 0 0
Step    := [d f x h] Div x d ([q r] f q
              ([a b] h (Plus r (Times d b)) (Times d a)))
Split   := Fold Step Empty
Project := [l c x] Split l x c
Run     := [d v t] d ([f x] Cons x (f (N x))) (K t) v
Grow    := [d p] p ([a b] Pair
              (Fold ([x t] Run d (Times d x) t) Nil b)
              (Fold ([x t] Cons (Times d x) t) Nil a))
Single  := Cons 0 Nil
Boxes   := Fold Grow (Pair Single Single)
Right   := S K
```

Put 1 on the left to avoid counting a swap of the boxes twice. [The SK program Codes](../../research/sum_boxes.md#closed-sk-programs) generates all the rules, separating them with zeros.

```text
Codes 6              ⇓ [2,3,0,3,2,0,6,0]
Boxes [2,3] K        ⇓ [0,1]
Boxes [2,3] Right    ⇓ [0,2,4]
Boxes [2,3,2] K      ⇓ [0,1,6,7]
Boxes [2,3,2] Right  ⇓ [0,2,4]
Project [2,3,2] K 9      ⇓ 7
Project [2,3,2] Right 9  ⇓ 2
```

Read the first line as three choices, 2 × 3, 3 × 2 and 6 on its own. Take the first. Put 0 and 1 on the left and 0, 2 and 4 on the right. Use a different right card in each row. Each row gives two consecutive sums.

```text
0 + 0 = 0      1 + 0 = 1
0 + 2 = 2      1 + 2 = 3
0 + 4 = 4      1 + 4 = 5
```

**Why is 3 × 2 another rule?** Now 0, 1 and 2 go on the left, and 0 and 3 on the right. We still get all the sums from 0 to 5, this time three per row. The single factor 6 puts all six numbers on the left and only 0 on the right.

Extend 2 × 3 by another factor of 2. We now need 0 through 11. Add 6 to the original left cards 0 and 1, then put the new cards 6 and 7 in the left box alongside them. This makes a second copy of all six sums shifted up by six.

**Split 9 without opening either box.** In the first step of `Split`, divide 9 by 2 to get quotient 4 and remainder 1. The remaining rule 3 × 2 splits 4 as 1 + 3. Swap these parts, multiply each by 2 and put the original remainder back on the left. The left part is 1 + 2 × 3 = 7. The right part is 2 × 1 = 2.

**Give the programs themselves to another program.** Here are two rules for totals from 0 to 19. `Red` and `Green` take the left and right parts under the first rule. `Blue` and `Gold` do the same under the second. `B = S (K S) K` gives `B p q x →* p (q x)`. `Probe` tries both orders and returns both results. `Seek` compares with `Equal` starting at zero. It returns the first disagreement, or the upper limit if it finds none.

```text
Probe   := [p q x] [B p q x, B q p x]
Seek    := [p q n] n ([f x] Equal (B p q x) (B q p x) (f (N x)) x) (K n) 0
Red     := Project [2,2,5] K
Blue    := Project [5,2,2] K
Green   := Project [2,2,5] Right
Gold    := Project [5,2,2] Right
```

```text
Red 6               ⇓ 4
Green 6             ⇓ 2
Blue 6              ⇓ 1
Gold 6              ⇓ 5
Probe Red Blue 6    ⇓ [1,4]
Seek Red Blue 20    ⇓ 6
Probe Green Gold 6  ⇓ [0,0]
Seek Green Gold 20  ⇓ 20
```

The same 6 splits as 4 + 2 and as 1 + 5. Take the blue part 1 first. Its red part is still 1. Take the red part 4 first. Its blue part is still 4. So `Probe` returns [1,4]. The first total that tells the two orders apart is 6.

For green and gold the two orders both give 0 at 6. One example cannot establish agreement everywhere. The final 20 says every input from 0 through 19 has been checked. These two operators **commute**. There are four ways to pair a color from the first rule with one from the second. If any two pairs commute, the other two must commute too. [Change the rules](https://tertiozhang.github.io/algebra-in-sk/#numbers/sum-boxes) · [General proof](../../research/sum_boxes.md#why-two-commuting-pairs-force-all-four)

<!-- two-readings-start -->
<a id="two-readings"></a>
## Can two answers recover a whole rule?

Take one card from each of two boxes. The totals cover 0 through 23 exactly once, with no other sums. We know the left box contains 1. Someone hides the boxes but will answer “How much did the left box contribute to this total?” There are 20 possible rules.

Reuse `Project` from the last section. Give it a factor list and a selector. `K` picks the left part. `Pred` takes the predecessor. `Recover` takes two answers and returns a rule that we can apply to other totals. [Full SK definitions](../../research/two_readings.md#closed-sk-terms)

```text
P := Project [2,2,2,3] K
Q := Project [6,4] K

Learn := [nh] Recover (h (Pred (n 2))) (h (Pred (B 2 (n 2))))
B := S (K S) K
```

Here `3 2` is 2 to the third power, or 8. The expression `B 2 8` multiplies 2 by 8 to give 16. Subtract one from each to get the two totals to ask about, **7 and 15**.

```text
P 23 ⇒ 5              Q 23 ⇒ 5

P 7  ⇒ 5              Q 7  ⇒ 1
P 15 ⇒ 5              Q 15 ⇒ 3

Learn 3 P 11 ⇒ 1      Learn 3 Q 11 ⇒ 5
Recover 5 5 11 ⇒ 1    Recover 1 3 11 ⇒ 5
```

Look at the first line. Both rules give 5 at the last total, 23. That answer leaves us unsure. Ask about 7 and 15 instead. Feed the two answers to `Recover`. It predicts that 11 splits as **1 + 10** under the first rule and **5 + 6** under the second.

### What do the two answers tell us?

Follow the second pair of answers, 1 and 3.

1. Both answers are odd. Keep the remainder on division by 2. Dividing 11 by 2 gives a remainder of 1 and a quotient of 5. Halve the answers and round down to get 0 and 1.
2. One answer is odd and one is even. Now we group by 3. Add the answers. Their sum 1 leaves remainder 1 on division by 3, so keep this place too. Our previous quotient 5 leaves remainder 2 on division by 3. Since we halved once, this 2 counts double.
3. The sum of the answers divided by 3 has quotient zero. Nothing higher remains to keep. We get 1 + 2 × 2 = 5.

Why 7 and 15? Each is one below a power of two. When we group by 2 both leave 1. When we group by 3 we have 7 = 3 × 2 + 1 and 15 = 3 × 5 + 0. The quotients 2 and 5 share out the places 1, 2 and 4 perfectly. One takes 2 and the other takes 1 and 4.

Replace 24 by 48, 96 or 192. Ask about 15 and 31, 31 and 63, or 63 and 127, respectively. Keep doubling the size of the interval. Two questions always suffice, while no single choice of total guarantees success. We rely on the specified interval sizes and on every total having exactly one split.

[Change the hidden rule](https://tertiozhang.github.io/algebra-in-sk/#numbers/two-readings) · [Why one question falls short](../../research/two_readings.md#why-no-single-input-works)
<!-- two-readings-end -->

<a id="cyclic-boxes"></a>
## Can two repeating patterns lose every repeat?

Mark a clock from 0 to 71. At 72 you are back at 0. Take one card from each box and walk the two distances in turn.

- A holds 0, 8, 16, 18, 26, 34.
- The even cards of B are 0, 20, 24, 44, 48, 68.
- The odd cards of B are 1, 25, 31, 37, 61, 67.

Starting at 0, each destination has exactly one pair of cards. Can we recover the card from A just by looking at the destination?

Write a position as `e + 8x + 18y`, allowing full turns. Picture two sheets of paper, each with nine columns and four rows. Use e = 0 or 1 to pick the sheet, x from 0 to 8 to pick the column and y from 0 to 3 to pick the row. Opposite edges meet. Each card in B marks the start of a small rectangle. Move right zero, one or two cells and down zero or one cell. These six moves are exactly the cards of A.

Use `Xᵢ = [a b c d e f g h j]` followed by letter i to select a column and `Yᵢ = [a b c d]` followed by letter i to select a row. Count from zero, so `Y₁ = [a b c d] b`. On the even sheet `E = K` picks rule R. On the odd sheet `E = K I` picks rule C. Use our earlier `Add` for natural numbers. All brackets expand into S and K.

```text
I    = S K K
Comp = S (K S) K
Add  = Comp S (Comp Comp)
Swap = [v a b] v b a
Back = [v a b c] v c a b
Low3 = [X a b c] X a b c a b c a b c
Low2 = [Y a b] Y a b a b
R    = [X Y] Add (Y I I Back Back (Low3 X) 0 8 16) (Low2 Y 0 18)
C    = [X Y] Add (Low3 X 0 8 16) (X I I I I I I Swap Swap Swap (Low2 Y) 0 18)
F    = [E X Y] E R C X Y
```

`Low3` groups the columns in threes and `Low2` groups the rows in twos. On the even sheet the rectangles in the bottom two rows start one cell farther right. `Back` moves the reading back one place. On the odd sheet the rectangles in the last three columns start one cell lower. `Swap` exchanges the two readings.

Try destination 3. It lands in column 7, row 1 of the odd sheet.

```text
1 + 8×7 + 18×1 = 75 → 3
F (K I) X₇ Y₁
→* C X₇ Y₁
→* Add (Low3 X₇ 0 8 16) (Swap (Low2 Y₁) 0 18)
→* Add 8 0
```

Applied to f and x, the result gives eight layers of f. A contributes 8 and B contributes 67. The sum is 75, which wraps to 3. [Try another destination](https://tertiozhang.github.io/algebra-in-sk/#numbers/cyclic-boxes).

Now shift every even card of B by 24. After wrapping, the same six even numbers appear. A shift of 36 does the same for the odd cards. But +24 sends the odd card 25 to 49, outside B. And +36 sends the even card 0 to 36, also outside B.

Could another shift work? We could repeat any successful shift. The number of steps to return to the start divides 72. For a shift from 1 to 71 that count exceeds one, so it has a factor of 2 or 3. Half or a third of the steps would give a half turn or a third turn in some direction. Two backward third turns give one forward third turn. We ruled out both shifts above. **Each half repeats, yet together they have no repeat.**

[Why every position occurs once and how many choices of B work](../../research/cyclic_boxes.md)

<a id="lyndon"></a>
## Can a string of letters have a unique factorization?

Thread cards marked K and S onto a ring. Cutting at different places can give KKS, KSK or SKK. In dictionary order K comes before S. When one word starts with the whole of the other, the shorter word comes first. So KKS is the least of these three readings.

Use the terms K and S themselves as cards. `One` makes a one-card word and `Cat` joins two words. `Nil` is an empty list. `Cons` places a word at the left of a list.

```text
I          = S K K
Tag        = [a] a K I K I
One        = [a c] c a
Cat        = [u v c z] u c (v c z)
Nil        = K
Cons       = [h t n c] c h t

Tag K x y  →* K K I K I x y →* K x y   →* x
Tag S x y  →* S K I K I x y →* K I x y →* y
```

The last two lines show how `Tag` lets the card choose an answer. Here `KKS` stands for `Cat (One K) (Cat (One K) (One S))`. Writing the application `K K S` would immediately reduce to K, losing two cards.

A **Lyndon word** comes strictly before the reading from every other starting point. A single letter qualifies. So does KS. KSKS fails because half a turn gives KSKS again.

How do we find these words in a string? `LT u v` selects its first answer if u comes before v, and its second answer otherwise. [Expand the dictionary comparison into SK](../../research/lyndon.md#how-a-word-becomes-an-sk-operation).

```text
Loop = [g u r] r (Cons u Nil)
         ([v t] LT u v (g g (Cat u v) t) (Cons u (Cons v t)))
Push = Loop Loop
Act  = [w] w ([a] Push (One a))
```

`Push` places a block on the left. If it comes before its right neighbor, join them and compare again. Stop on a tie. `Act` pushes one letter at a time from right to left. Start with an empty list and try `Act SKKS Nil`.

```text
      S → S
     KS → KS
    KKS → KKS
   SKKS → S | KKS
```

At the last step S comes after KKS, so we keep the divider. **Every finite word splits in exactly one way into Lyndon words in nonincreasing order.** This resembles prime factorization of numbers, with the extra requirement that letters stay in their original order.

Can we save an operation? Try replacing a push of the whole block KK followed by a push of K with a single push of KKK. Both inputs below contain three K cards.

```text
                    Push K (Push KK r)    Push KKK r
r = K | K | K       KKK | K | K | K       KKK | K | K | K
r = KKK             KKKKKK                KKK | KKK
```

In the second row KK comes before KKK. They join into five cards and then take in the last K on the left. Pushing KKK directly meets an equal neighbor and stops. Both outputs contain six K cards. Their boundaries differ.

On the unique factorizations above, pushing v and then u can always be combined into a single push precisely when `u < v`. Allow any division into blocks and the condition becomes `uv < v`, where uv means concatenation. To decide the rule for all such lists, **try just one input consisting of the single block uv**. [Why one test suffices](../../research/lyndon.md#two-different-universal-tests).

One operator can decide both rules. Use K for lists that have already been factored and K I for arbitrary lists. Here U holds one K card and V holds two.

```text
Safe = [d u v] LT (d u (Cat u v)) v
U = One K
V = Cat U U

Safe K     U V x y  →* LT U V x y          →* x
Safe (K I) U V x y  →* LT (Cat U V) V x y  →* y
```

Let x mean “combine the operations” and y mean “keep both steps.” Changing one argument changes the answer.

[Change a divider](https://tertiozhang.github.io/algebra-in-sk/#numbers/lyndon)

<a id="shuffle-probe"></a>
## Can three odd-or-even answers count the blocks?

Keep the cards from the previous lesson. First name the operations. `B` composes functions, `Next` adds one and `Double` doubles a number. Use K for yes and K I for no. Give `Odd` a counting operation a and it becomes a new operation that only tells you whether the count is odd. We write q for such an operation.

```text
B       = S (K S) K
Next    = S B
Add     = B S (B B)
Double  = [n] B n 2
Not     = [b] b (K I) K
Odd     = [a r] a r Not (K I)
Digit   = [q g r] q r I Next (Double (g (Double r)))
Recover = [h q] h (Digit q) (K 0) 1
```

Mix two packets by taking the front card from either packet at each step. Keep each packet in order. With KS in each packet there are six ways to deal. Four give KKSS and two give KSKS. In dictionary order with K before S, KSKS comes last. Count only deals that make this greatest word. The answer is 2.

Hide the first packet w. Put r copies of KS together in a single second packet. `Probe KS w r` counts the winning deals. `Mult KS w` counts the whole KS blocks in the unique factorization of w. `Bin n r` counts ways to choose r places out of n. Read row n and column r of Pascal’s triangle, starting both at zero.

```text
Probe = [l w r] Bin (Add (Mult l w) r) r
```

Why does this work? The [shuffle theorem](../../research/shuffle_probe.md#the-leading-term) gives the greatest output by placing all Lyndon blocks in descending order, allowing ties. If the first packet had m copies of KS there are now m+r places for KS. Just choose which r of those places come from the second packet.

Ask only whether the count is odd. Suppose there are zero to seven KS factors in the first packet. Cover the second column and try to recover the number.

| Copies of KS in packet two | Winning deals | Answer | Action |
|---:|---:|---|---|
| 1 | 6 | Even | Keep 1 |
| 2 | 21 | Odd | Skip |
| 4 | 126 | Even | Keep 4 |

```text
q = Odd (Probe KS w)
Recover 3 q
→* Next (Double (I (Double (Next (Double 0)))))
```

Work from the inside. First get 1, double it and keep 2, then double and add one to get 5. Or simply add the two sizes you kept, 1 and 4. Reveal the first packet and there are indeed five KS blocks.

```text
S | KS | KS | KS | KS | KS | K
```

Why keep the even answers? Write m as a sum of distinct sizes from 1, 2 and 4. If it already uses 2, adding another 2 carries into the 4 place. Exactly this carry makes the number of ways to choose two places from m+2 even. The same reasoning works for 1 and 4. Beyond seven, three answers recover only the remainder on division by eight. Three yes-or-no answers can distinguish eight possibilities. Two can distinguish at most four.

Try KKS. It ends in KS, but its only factor is KKS. All three answers are odd and the decoder returns zero.

[Change the packet](https://tertiozhang.github.io/algebra-in-sk/#numbers/shuffle-probe) · [Why even the total number of copies is optimal](../../research/shuffle_probe.md#optimal-cost-even-with-adaptive-queries) · [SK definitions and checks](../../research/shuffle_probe.py)

<a id="coin-pairs"></a>
## Can neighboring totals have exactly four and six coin combinations?

**Make three moves.** Write `(a,b)` for `Pair a b`. Brackets eliminate
arguments as before. `L` and `R` are the same operators used for
[rational paths](../../research/rational_paths.md). `Copy` puts the right
number in both slots.

```text
I    = S K K                  0 = K I         1 = I
B    = S (K S) K              Plus = S B (B B)
Pair = [a b h] h a b
L    = [p] p ([a b] Pair a (Plus a b))
R    = [p] p ([a b] Pair (Plus a b) b)
Copy = [p] p ([a b] Pair b b)
Start = Pair 0 1
W     = [l r c z] l (r (c (l (r z))))
Counts = [w] w L R Copy Start
```

**Read digits as instructions.** Use L for 0, R for 1 and Copy for 2.
Working from the inside out, `W` runs the digits 1, 0, 2, 1, 0.

```text
Counts W
→* L (R (Copy (L (R Start))))
(0,1) ─1→ (1,1) ─0→ (1,2) ─2→ (2,2) ─1→ (4,2) ─0→ (4,6)
```

**What do the two answers count?** First use coins worth 1, 2, 4, 8, …
with at most two of each. Ignore order. Five has two combinations and six
has three.

```text
5 = 4 + 1 = 2 + 2 + 1
6 = 4 + 2 = 4 + 1 + 1 = 2 + 2 + 1 + 1
```

Write the larger total, six, in base two to get `110`. From `Start` run
R, R, L to obtain (2,3). L and R replace one entry with the sum. If a
number divides both new entries, subtraction shows it also divided both
old entries. We started with a one, so (4,6) is impossible.

Now use coins worth 1, 3, 9, 27, … with at most three of each. To make 3n
we need zero or three unit coins. Divide the remaining coin values by
three and we are making n or n−1. Add the two counts. For 3n+1 or 3n+2,
we need exactly one or two unit coins respectively. Both leave the same
task of making n. **This gives `Copy`.**

Read `10210` in base three to get 81 + 18 + 3 = 102. The pair (4,6)
means four ways to make 101 and six ways to make 102. Reducing the pair
to (2,3) would lose the very counts we asked for.

[Choose your counts](https://tertiozhang.github.io/algebra-in-sk/#numbers/coin-pairs) · [Why every positive pair occurs](../../research/coin_pairs.md)

<a id="coin-gaps"></a>
## Why jump from three coins to seven?

Make 60 using as many coins of values 6, 9 and 20 as you like. Three
20s work. Can we make the same amount with just one more coin?

**Give each pile a counter.** Here zero is `Z`. Wrap a counter in `C`
to add one, so `C³ a` means `C (C (C a))`. Brackets eliminate the
parameters to leave pure SK. The counts of 6s, 9s and 20s are a, b and c.

```text
Z := K                     C := [n z f] f n
T₀ := [n y z] y n          Tᵢ₊₁ := [n y z] n z ([u] Tᵢ u y z)

Next := [a b c f z]
  T₂ b ([v] f (C³ a) v c)
    (T₃ c ([w]
      T₈ a ([u] f u (C¹² b) w)
       (T₅ a ([u] f u (C¹⁰ b) w)
        (T₂ a ([u] f u (C⁸ b) w)
         (T₀ a ([u] f (C u) (C⁶ b) w) z)))) z)
```

`T₂ b y z` tries to take two 9s. If there are enough, it gives the
remaining count to `y`. Otherwise it selects `z`. For example,
`T₂ (C³ Z) y z →* T₁ (C² Z) y z →* T₀ (C Z) y z →* y (C Z)`.
The counter itself chooses which line to run.

**Feed the result straight into another step.** `Next` passes the new
counts to `f` or returns `z` if we already have the most coins possible.
Digits below stand for the counters above. The second line puts `Next`
itself in the place of `f`.

```text
Next 0 0 3 f z       →* f 1 6 0
Next 0 0 3 Next z f z →* f 4 4 0

(0,0,3) → (1,6,0) → (4,4,0) → (7,2,0) → (10,0,0)
   3          7         8         9         10
```

Why skip four, five and six? Both 6 and 9 split evenly into threes.
Replacing one or two 20s would require making 20 or 40, neither of which
splits evenly into threes. Replace all three. Even six 9s only make 54.
Seven coins work because 6 + 6 × 9 = 60. Now trading two 9s for three
6s adds exactly one coin each time.

**Try 108.** Eight 6s and three 20s make eleven coins. Replacing only
the three 20s as above would jump to fifteen. Trade the eight 6s with
them and we get twelve 9s directly. That is why we try the `T₈` line first.

[Step through the exchanges](https://tertiozhang.github.io/algebra-in-sk/#numbers/coin-gaps) · [Why exactly five direct exchanges?](../../research/coin_gaps.md) · [Code](../../research/coin_gaps.py)

<a id="distinct-product"></a>
## Which sum gives the largest product?

Write ten as a sum of different positive integers. We can use ten alone,
four plus six, or two plus three plus five. Multiplying the parts gives
10, 24 and 30. Could another sum do better?

**Build two symbols.** `Best` gives the parts. `Max` multiplies them.
With numbers as repetitions, composition `B` implements multiplication.
Write `[]` for `Nil` and `[3,2]` for `Cons 3 (Cons 2 Nil)`.
Brackets around argument names still mean bracket abstraction.

```text
I = S K K                 B = S (K S) K
1 = I                     Next = S B           2 = Next 1
Pair = [a b h] h a b      Tail = [p] p (S K)
Nil  = [c h] h            Cons = [a r c h] c a r
Drop = [t] t ([a b] b) Nil
F = [g f z t] t ([x r] f x (g g f z r)) z
Fold = F F
Rev = Fold ([x g t] g (Cons x t)) I

W = [g t y e] t ([a r] Pair (Rev t y)
                         (g g r (Cons (Next a) y) e))
                (Pair y e)
Walk = W W
Extra = [m t] Drop (Rev t (Cons (Next (Next m)) Nil))
R = [g m t] Walk t Nil (Pair (Extra m t)
                              (g g (Next m) (Cons (Next m) t)))
All  = Pair Nil (Pair (Cons 1 Nil) (R R 2 (Cons 2 Nil)))
Best = [n] n Tail All K
Max  = [n] Fold B 1 (Best n)
```

**Follow one calculation.** `Walk` has two lists. Move the first number on
the left to the front of the right list, adding one on the way. To see the
answer, `Rev` reverses the left list and attaches the right one. The
columns give the total, left list, right list, parts and product.

```text
 9     [4,3,2]     []           [2,3,4]      24
10     [3,2]       [5]          [2,3,5]      30
11     [2]         [4,5]        [2,4,5]      40
12     []          [3,4,5]      [3,4,5]      60
13     Extra 4 [4,3,2]          [3,4,6]      72
14     [5,4,3,2]   []           [2,3,4,5]   120
```

In `Best 10` the number ten itself performs ten `Tail` operations, starting
at entry zero. It reaches `[2,3,5]`. So `Max 10` gives `2 × 3 × 5 = 30`.
Which number from two through five is missing? The gap moves from five
to four, three and two. The next row starts at 14. That leaves 13.
`Extra` takes the original 2, 3, 4, removes 2 and adds 6 to make 13.

**How can we find second place?** Every losing sum has at least one of
[four improving moves](../../research/distinct_product.md#four-improving-moves).
Moving four and six closer would give two fives, which is forbidden.
Replacing both by two, three and five works.

An improvement from second place can only reach first place. So undoing
one move from the winner in every possible way must reveal all runners-up.
For ten, both `4 × 6` and `1 × 2 × 3 × 4` give 24.

[Try 22 and 500](https://tertiozhang.github.io/algebra-in-sk/#numbers/distinct-product) · [SK program](../../research/distinct_product.py) · [Why six candidates suffice](../../research/distinct_product.md#the-reverse-search)

<a id="decimal-tail"></a>
## Can a change of notation require more memory?

**The symbols.** Brackets eliminate arguments as before. `R1` through `R4`
select one of four positions. `M3` triples an index and takes its remainder
after division by five. In `Mul v u` the selector v chooses how to multiply
u. `Pack` hands two selectors and a tag to a reader. The tags `Z, O, G` mean
zero, one, and at least two. The digits in `Show` are output labels.

```text
R1 = [a b c d] a             R2 = [a b c d] b
R3 = [a b c d] c             R4 = [a b c d] d
M1 = S K K                   M2 = [u a b c d] u b d a c
M3 = [u a b c d] u c a d b   M4 = [u a b c d] u d c b a
Mul = [v u] v u (M2 u) (M3 u) (M4 u)

Z = [a b c] a      O = [a b c] b      G = [a b c] c
Pack = [u v t h] h u v t
Start = Pack R1 R1 Z
Read = [a b c d e u v t] t a a (u b c d e)
Show = [x] x (Read 1 6 2 8 4)

E0 = [x] x ([u v t] Pack (M1 (Mul v u)) (M1 v) (t Z G G))
E1 = [x] x ([u v t] Pack (M1 (Mul v u)) (M2 v) (t O G G))
E2 = [x] x ([u v t] Pack (M2 (Mul v u)) (M4 v) G)
E3 = [x] x ([u v t] Pack (M1 (Mul v u)) (M3 v) G)
E4 = [x] x ([u v t] Pack (M4 (Mul v u)) (M1 v) G)
```

**Base-five input, decimal answer.** Multiply the numbers from one through
the input. Cross off the zeros at the right and read the final digit.
Feed in `1` then `0`. Base-five `10` means five. Here `⇒` reports how the
three selectors act on their arguments. We use the short name for each action.

```text
E1 Start            ⇒ Pack R1 R2 O
E0 (E1 Start)       ⇒ Pack R2 R2 G
Show (E0 (E1 Start)) →* 2
```

Check directly. The product 1 × 2 × 3 × 4 × 5 is 120. Cross off the zero
and the last digit is two.

**Why groups of five?** Each contains one multiple of five. Removing a five
and a two removes one decimal zero. The other four factors multiply to a
remainder of four modulo five. To cancel the two, find a number that gives
four after doubling modulo five. It is two. Each group therefore contributes
one doubling. The second selector stores their combined effect. The first
stores the residue after removing the zeros. For inputs at least two an even
digit remains, so residues 1, 2, 3 and 4 point to 6, 2, 8 and 4 respectively.

**What if we read decimal digits directly?** Write 141 on one card and
891 on another. Both answers are four. Append six zeros to each and both
answers are six. In fact any common six-digit ending gives equal answers.
Now try seven zeros.

```text
1410000000  →  6
8910000000  →  2
```

The machine must remember which card it read. Otherwise the same seven
zeros would have to produce the same answer. Base five needs exactly 18
states. No fixed number suffices when reading arbitrarily long decimal
inputs directly from left to right. Converting to base five first works,
but that conversion also takes work.

[Try a suffix](https://tertiozhang.github.io/algebra-in-sk/#numbers/decimal-tail) · [How to distinguish any two prefixes](../../research/decimal_tail.md#a-constructive-separation-bound)

<a id="factorial-unit"></a>
## How long an instruction fits in three digits?

**Four numbers and five instructions.** Four selectors stand for the nonzero
remainders on division by five. `R3` always chooses the third argument.
Write `(1,4)` for `Pair R1 R4`. Eliminating the bracketed parameters
turns every definition below into pure SK.

```text
I    = S K K
Pair = [u v h] h u v
R1   = [a b c d] a             R2 = [a b c d] b
R3   = [a b c d] c             R4 = [a b c d] d
M2   = [u a b c d] u b d a c
M4   = [u a b c d] u d c b a

D0   = [t] t ([u v] Pair (I v)  (I u))
D1   = [t] t ([u v] Pair (I v)  (M4 u))
D2   = [t] t ([u v] Pair (M2 v) (M2 u))
D3   = D1
D4   = [t] t ([u v] Pair (M4 v) (M4 u))
```

`M2` doubles the index and `M4` multiplies it by four, taking the remainder
on division by five. Three times two is six, leaving one. The first two
lines show multiplication by rearranging arguments. Then try reversing
two instructions.

```text
M2 R3 a b c d  →* R3 b d a c  →* a
M4 R1 a b c d  →* R1 d c b a  →* d

(1,1) ──D1──▶ (1,4) ──D2──▶ (3,2)
(1,1) ──D2──▶ (2,2) ──D1──▶ (2,3)
```

**What did the first slot compute?** Read the input in base five. Five
ones make a bundle. The digits `12` mean one bundle and two loose ones,
or seven. Multiply the numbers from one through seven to make `7!`.
Divide out every factor of five. What remainder do we get on division by five?

```text
7! = 5040
5040 ÷ 5 = 1008
1008 = 5 × 201 + 3
```

The first slot gives three. This is the first digit we meet when we write
`7!` in base five and skip all zeros from the right. With `21`, or eleven,
the answer is two.

**What is the second slot for?** It answers the question we would ask
after appending a zero. The empty string and `1` both give one now, but
their second slots are one and four. Reading zero exchanges the slots,
exposing the difference. A zero at the start of a block can matter.

Why does this work? Appending digit r turns n into 5n+r. Group one
through 5n into bundles of five. Remove one five from each final member
and those members become one through n, bringing us back to the earlier
problem. The other four members multiply to a remainder of four in every
bundle, which reverses the sign. The r leftover factors contribute `r!`.
These facts give the five instructions. [Full derivation](../../research/factorial_unit.md)

**Try a longer block.** In `31420`, the first two instructions reverse
both signs. `D4` reverses them back and swaps the slots. `D2` swaps and
doubles, then `D0` swaps again. The whole block acts exactly like `D2`,
whatever the starting pair. Even though the number changes, any later
digits will still give the same first answer.

[Repeat a block four times](https://tertiozhang.github.io/algebra-in-sk/#numbers/factorial-unit) · [All 16 actions found by the search](../../research/factorial_unit.md#the-base-five-sk-implementation)

<a id="hook-layers"></a>
## Why are there only two ways to deal two cards from each packet?

**The symbols.** A dot `.` is a gap and `B` is a bead. Both are selectors.
The bead has the same SK expression as zero. Brackets eliminate arguments to
leave only S and K. `Next` adds one, `Plus` adds, `Times` multiplies, `Sub`
subtracts down to zero and `Div a b K` takes the whole quotient.

```text
I    = S K K                 0 = K I          1 = I
.    = K                     B = K I
Nil  = [c z] z               Cons = [a r c z] c a r
Tail = [w] w 0 Nil
R    = [g d w] w ([a r] a I Next (g g d (d Tail w))) 0
Ray  = R R
U    = [g d w] w ([a r] a (Plus (Ray d (d Tail w))) I (g g d r)) 0
H    = U U
Gap  = [d w] Sub (Div (H 1 w) d K) (H d w)
A    = [p w g d] Plus (Gap d w) (g (Times p d))
Exp  = [p j w] j (A p w) (K 0) p
```

`..BB` abbreviates `Cons . (Cons . (Cons B (Cons B Nil)))`. `Tail` drops
one symbol. `d Tail` skips d symbols. `Ray` checks every dth position and
adds one for each bead. `H` starts a walk one jump ahead of each gap and
adds up those counts.

`Gap d w` divides the total size `H 1 w` by d, keeps the whole quotient
and subtracts `H d w`. `Exp p j w` adds j such differences. It starts at p
and multiplies the jump by p each time. For example, `Exp 2 2 w` uses jumps
of two and four. For the full answer, continue until the next jump would
exceed the number of squares.

**Try it.** With jumps of two, the first gap sees the first bead and the
second gap sees the second. With jumps of four, both walks leave the word
at once.

```text
H 1 ..BB       ⇒ₙ 4
H 2 ..BB       ⇒ₙ 2
H 4 ..BB       ⇒ₙ 0
Gap 2 ..BB     ⇒ₙ 0      (2 − 2)
Gap 4 ..BB     ⇒ₙ 1      (1 − 0)
Exp 2 2 ..BB   ⇒ₙ 1      (0 + 1)
```

**Where are the cards?** Start with two on the left and two on the right.
Draw one at a time. Never take more from the right than you have already
taken from the left. Only LLRR and LRLR work. The count, two, can be
divided by two exactly once. That is the final 1.

Draw a row for each packet. A square's **hook length** counts the square
itself plus all squares to its right in the row and below it in the column.
Starting at position zero, put a bead at each first-column hook length.

```text
2 + 2          3 + 1
3 2            4 2 1
2 1            1
..BB           .B..B
```

Each gap paired with a later bead gives one hook length, their distance.
`H d` counts lengths divisible by d. The classical hook formula multiplies
the numbers from one to the total number of cards and divides by the
product of the hook lengths. To count factors of two, count even numbers
above and below the fraction bar, then count multiples of four. Four
contains two factors of two, so it must be counted twice. With more cards
continue to eight, sixteen and beyond.

With three cards on the left and one on the right, three deals work.
Both diagrams have two even hooks. Only the second has a hook of length
four, cancelling the remaining factor of two. **Counting only the even
hooks misses the difference between an odd and an even answer.**

[Change the diagram and prime](https://tertiozhang.github.io/algebra-in-sk/#numbers/hook-layers) · [Derivation](../../research/hook_layers.md) · [SK replay](../../research/hook_layers.py)

## Does every way of splitting end with the same number of boxes?

Last time the sums filled an interval. Now leave out 2, 12 and 13 from the numbers 0 through 14. Each remaining total must still occur exactly once. There are two ways to finish the job.

**First, name the programs.** In this lesson `B` stands for one box. `Head` takes the first item of a list. `Tail` drops it. `Pick` uses the remainder from `Div` to decide how many times to apply `Tail`, then reads the first item left. Getting the first item of the original list takes zero steps.

```text
Right  := S K
Head   := [l] l K 0
Tail   := [l] l Right Nil
Pick   := [d l x] Head (Div x d Right Tail l)
A      := Pick 4 [0,1,6,3]
B      := [x] Sub x (A x)
C      := Pick 3 [0,1,5]
D      := Pick 6 [0,0,3,3,3,0]
Low    := Pick 6 [0,1,8,3,4,5]
E      := [x] Sub x (Low x)
Read   := [x] [A x,B x,C x,D x,E x]
```

```text
Read 4    ⇓ [0,4,1,3,0]
Read 8    ⇓ [0,8,5,3,0]
Read 14   ⇓ [6,8,5,3,6]
```

Each line splits the same number twice. Add the first two outputs, or add the last three, and you get the input back. For example, 14 divided by 4 leaves 2. Move two places along [0,1,6,3] to find 6. The other box gives 14 − 6 = 8. The second rule gives 5 + 3 + 6. Trying all twelve totals reveals the contents of every box.

| Two boxes | Three boxes |
| --- | --- |
| A holds 0, 1, 3, 6 | C holds 0, 1, 5 |
| B holds 0, 4, 8 | D holds 0, 3 |
| | E holds 0, 6 |

**Can we split the first pair into three boxes too?** Ignore boxes holding only 0. The number of ways to choose one card from each of two boxes is the product of their sizes. A box with two or three cards cannot split. The only possible split of A has two cards in each box. Both boxes must contain 0, so the two other cards must add to the largest total. Yet 1 + 3 ≠ 6. Even A cannot split.

Both procedures have finished, with different numbers of boxes. [Why at least twelve totals are needed](../../research/box_lengths.md#why-no-smaller-set-works)

## Where does alternating rounding stop?

`Down d x` divides x by d, drops the remainder and multiplies the quotient by d. `Rem` keeps just the remainder. Here `B` again names composition. `Round` rounds down to a multiple of 4 and then to a multiple of 3. `Reverse` switches the order.

```text
B       := S (K S) K
Times   := B
Right   := S K
Down    := [d x] Times d (Div x d K)
Rem     := [d x] Div x d Right
Round   := B (Down 3) (Down 4)
Reverse := B (Down 4) (Down 3)

Round 11    ⇓ 6
Round 6     ⇓ 3
Round 3     ⇓ 0
Reverse 11  ⇓ 8
Reverse 8   ⇓ 4
Reverse 4   ⇓ 0
Down 12 11  ⇓ 0
```

Starting at 11, one route visits 6 and 3. The other visits 8 and 4. Why do both end at 0? Each move can only keep or lower the number. A number left alone by both rules must be a multiple of both 3 and 4. The only one up to 11 is 0. Starting at 23, neither rule can go below 12 because 12 already works for both. The process stops at 12.

Keep remainders instead and start at 3. Dividing by 3 first leaves 0, while dividing by 2 first leaves 1. Both results stay fixed. [Why rounding down needs at most three rounds here](../../research/alternating_rounds.md#the-exact-number-of-rounds)

## Why does 97 need another square?

Lay out eight cards marked 1, 4, 9, 16, 25, 36, 49 and 64. Each number is a square. For example, 4 times 4 is written 4². You may take each card at most once. Can you make 97?

First try 197. The cards add up to 204. To take 197, you would have to leave 7. The only cards smaller than 7 are 1 and 4. Together they make just 5, so 197 is impossible. **Sometimes it helps to look at what you leave behind.**

### Labels that do the calculation

The names in this lesson are local. Use any two answers in place of `yes` and `no`. `K` chooses the first and `U` the second.

```text
U      := S K
Plain  := S S (K (K K))
Twin   := S S U
Gap    := K (K U)
Meet   := [p q] p q U
```

- Give `Gap` to a number that remains impossible however many larger square cards we add. Examples include 7 and 128.
- Give `Twin` to 97 and 107. Each is possible with enough cards, yet we cannot split the first eight cards into these two totals.
- Give `Plain` to everything else, including 0. Taking no cards makes 0.

`Meet` applies the first label directly to the second. A `Gap` on either side selects `no`. Two `Twin` labels also select `no`. Every other pair selects `yes`. This rule assumes that the two numbers add up to the value of the whole row of cards, starting at 1² and skipping none.

### A number picks its own label

Here is how to get the list of gaps. Start with just 0. For each new card keep all the old totals and add a copy of each total increased by the value of the card. After 11², look for missing totals from 0 to 128. The next square, 12², is already larger than 128, so none of these gaps can ever be filled.

```text
2, 3, 6, 7, 8, 11, 12, 15, 18, 19, 22, 23, 24, 27, 28, 31, 32, 33,
43, 44, 47, 48, 60, 67, 72, 76, 92, 96, 108, 112, 128
```

Call the sequence of labels from 0 through 128 followed by copies of `Plain` the stream `Marks`. Start with `Loop Loop`, which supplies `Plain` forever. Count down from 128 to 0, using `Pair` to put the current label in front of the stream each time. `Tail` drops one label. In `Tag n` the number n itself repeats this action n times. Then `K` reads the first remaining label.

```text
Pair   := [a b h] h a b
Tail   := [t] t U
Loop   := [g h] h Plain (g g)
Tag    := [n] n Tail Marks K
Fits   := [x d] Meet (Tag x) (Tag d)

Fits 97 107 yes no   →* no
Fits 97 188 yes no   →* yes
```

With eight cards, taking 97 means leaving 204 − 97 = 107. Let the two labels interact. The S and K rules give the second answer.

```text
Twin Twin U yes no   →* Twin U U yes no   →* U yes no   →* no
```

**Can we check that by hand?** Divide the numbers on the cards by 4. Every even card divides exactly. Each of the odd cards 1, 9, 25 and 49 leaves a remainder of 1. So does 97. With only four odd cards we must take exactly one. Depending on which one we take, we still need 96, 88, 72 or 48.

Group the even cards into two pairs. With 4 and 16 we can make 0, 4, 16 or 20. With 36 and 64 we can make 0, 36, 64 or 100. Adding one number from each list never gives any of the four amounts we need. Making 107 would leave 97, so that is impossible too.

Add the 9² card, worth 81. The total is now 285, so taking 97 means leaving 188. The left label stays the same. The right one becomes `Plain`.

```text
Twin Plain U yes no  →* Plain U U yes no  →* K yes no   →* yes
```

Take 81 and 16. Together they make 97. Can you check that the other seven cards total 188?

**Could we use just two labels?** Hold the target fixed in each row and vary the amount to leave behind.

| Target | Impossible if we leave | Possible if we leave |
| --- | --- | --- |
| 278 | 7 | 107 |
| 197 | 7 | 188 |
| 97 | 107 | 188 |

In the first row 7 and 107 must have different labels. Otherwise the program would see exactly the same pair of labels but have to choose different answers. The last two rows tell us that 188 needs a label different from both. If all the program sees is one label from each side, three is exactly enough.

[Change the cards](https://tertiozhang.github.io/algebra-in-sk/#numbers/distinct-squares) · [Proof for every row length](../../research/distinct_squares.md#the-rule)

## Can three consecutive numbers multiply to 12?

Start with 1 × 2 × 3 = 6. Shift one place to the right and we get 2 × 3 × 4 = 24. Every later product is larger. No three consecutive positive integers multiply to 12. Could a program tell from remainders alone?

Call the middle number c. The product is (c − 1)c(c + 1) = c³ − c. Try dividing by 5. We need only five cases because replacing the factors by their remainders leaves the final remainder unchanged.

| Remainder of c | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| Remainder of the product | 0 | 0 | 1 | 4 | 0 |

The target 12 leaves 2, which never occurs. That one table rules out every possible center. Yet if we divide by 12, 12², 12³ and so on, **every power admits a matching remainder**. We can write one SK expression that keeps supplying such matches.

### Make a stream

Use `S K K` for `1` and `K 1` for `0`. `B` composes two actions. Applied to two Church numbers it also multiplies them. A stream hands its first number and the rest of the stream to a selector. `K` takes the first number and `U` takes the rest.

```text
B      := S (K S) K
Plus   := B S (B B)
U      := S K
Tail   := [t] t U
At     := [n t] n Tail t K
Zeros  := [g h] h 0 (g g)
Unit   := [h] h 1 (Zeros Zeros)
Pad    := [t h] h 0 t
Zip    := [g a b h] h (Plus (a K) (b K)) (g g (a U) (b U))
Add    := Zip Zip
```

`Unit` gives 1, 0, 0, … . `Pad` puts a zero in front. `Add` adds entries in matching positions. `At` counts positions from 0. Now add three lines.

```text
Grow   := [g f] Add f (Pad (3 (g g) f))
Tree   := Grow Grow
Coeff  := [d n] At n (d Tree Unit)
```

Give `Grow` to itself. Substituting into the definition gives

```text
Tree f  →*  Add f (Pad (Tree (Tree (Tree f))))
```

How can a calculation finish when `Tree` reappears three times? `Pad` supplies a zero first. To read the first entry we need only the first entry of f. To read the second, each of the three nested calls on the right needs to supply only its first entry. Every layer takes the question one position closer to the beginning.

```text
Coeff 1 0   ⇓ 1
Coeff 1 1   ⇓ 1
Coeff 1 2   ⇓ 3
Coeff 1 3   ⇓ 12
Coeff 1 4   ⇓ 55
Coeff 1 5   ⇓ 273
Coeff 3 2   ⇓ 12
```

These numbers count trees. Draw one point. Stop there or draw three branches from it, ordered left, middle and right. Make the same choice at each new point. `Coeff 1 2` counts trees with two branching points. The first must be at the root. The second can be on the left, in the middle or on the right. That gives three trees.

`Coeff 3 2` asks for three trees in a row with two branching points altogether. If both are in the same tree, there are three choices of tree and three choices of shape, giving 9. If they are in separate trees, choose the tree with no branches, giving 3. The total is 12. Join these three trees under a new root to get one tree with three branching points. This explains why `Coeff 1 3` also gives 12.

### Use the stream to find a matching remainder

`Eval m r` reads just the first r entries. Working back from the end, multiply the result so far by m and add the current entry. `Wit n r` sets m to n² and multiplies the final result by n.

```text
Horner := [m h t] Plus (t K) (B (h (t U)) m)
Eval   := [m r] r (Horner m) (K 0)
Wit    := [n r] B (Eval (B n n) r (Tree Unit)) n

Wit 6 2    ⇓ 222
Wit 12 1   ⇓ 12
Wit 12 2   ⇓ 1740
```

The first two entries are both 1. So `Wit 12 2` gives 12 × (1 + 12²) = 1,740. Call this number W. Subtract W from 12⁵ to get the center 247,092. Why does that work?

For remainders modulo 12⁵ we can use −W as the center. The product becomes W − W³. Substitute W = 12 + 12³.

```text
W − W³ = 12 − 3 × 12⁵ − 3 × 12⁷ − 12⁹
```

The last three terms are multiples of 12⁵, leaving 12. To make the next test work modulo 12⁷, add 3 × 12⁵ to W to cancel the first unwanted term. That 3 is precisely the number of tree shapes we counted.

Reading r entries suffices for division by 12 raised to the power 2r + 1. Every requested precision takes only finitely many steps. The center may change with the question. There is still no single triple of consecutive positive integers with product 12.

[Try 30 in place of 12](https://tertiozhang.github.io/algebra-in-sk/#numbers/product-windows) · [Proof and other lengths](../../research/product_windows.md)

### How many successful tests are enough?

Keep the target N. Divide by N in the first test, N² in the second and N³ in the third. Each time we ask whether some product gives the same remainder as N. For three consecutive factors we found a match for every test. What changes if we use six consecutive positive factors?

| Target | Test 1 | Test 2 | Test 3 | Test 4 |
| --- | --- | --- | --- | --- |
| 1,440 | Match | Ruled out | Ruled out | Ruled out |
| 11,520 | Match | Match | Ruled out | Ruled out |
| 50,400 | Match | Match | Match | Ruled out |

Take the middle row. Multiply the six numbers from 41,312 through 41,317. Divide by 11,520² and the remainder is exactly 11,520. Divide by 11,520³ instead and no product of six consecutive positive integers can give that remainder.

We can arrange for the first rejection to come on the tenth test, the hundredth, or as late as we like. So no fixed number of successful tests can tell us that all later ones will work. [Why six factors allow any delay](../../research/product_windows.md#six-factors-can-postpone-rejection-for-arbitrarily-long)

## How many layers can we undo at once?

Give `Unit` to the previous lesson’s `Tree`. The opening numbers 1, 0, 0 become 1, 1, 3. If someone hands us just the output, how can we recover the input?

First name a few operations. `Pair` holds two streams together. `K` picks the first and `U` picks the second. At each position read the first number minus the second. `Empty` gives an endless stream of zeros.

```text
Pair  := [a b h] h a b
Empty := Zeros Zeros
Cut   := [t] Pad (2 Tree t)
Lift  := [h a b] Pair (Add a (h b)) (Add b (h a))
Back  := [h p] p (Lift h)
Undo  := Back Cut
```

Call the output `Tree f` by the short name `g`. In the defining equation for `Tree`, the three nested calls on the right become two calls on `g`.

```text
g = Add f (Pad (Tree (Tree g)))
  = Add f (Cut g)
```

To get `f` back, subtract `Cut g` from `g`. Try it on 1, 1, 3. Two more applications of `Tree` give 1, 3, 12 at the start. `Pad` puts a zero in front, giving 0, 1, 3. Subtract these entries and we are back at 1, 0, 0.

### Why keep both numbers?

Represent 2 minus 5 by the pair (2, 5). The pair (3, 6) gives the same difference. We can check this using only addition. Cross over and compare 2 + 6 with 3 + 5. For two streams, do that at each position.

`Back` takes a rule `h` for how much to subtract. Given two streams `a` and `b`, we want

```text
(a − b) − (h a − h b) = (a + h b) − (b + h a)
```

That explains the crossed additions inside `Lift`. The rule must let us handle a sum by handling the two parts separately and adding the results. `Cut` has this property. We can feed the new pair of natural number streams straight back to `Undo`.

```text
Seed  := Pair (5 Tree Unit) Empty
Slow  := 5 Undo Seed

At 1 (5 Tree Unit)  ⇓ 5
At 2 (5 Tree Unit)  ⇓ 25
At 2 (Slow K)       ⇓ 35
At 2 (Slow U)       ⇓ 35
```

`Seed` pairs the output of five layers with zeros. `Slow` undoes one layer five times. At position 2, counting from 0, the two readings mean 35 − 35 = 0.

### Combining five steps

Now allow just one subtraction per position. The amount must come from **earlier entries of the output**. Take some copies of the number one place back, some copies of the number two places back, and so on. Fix a nonnegative whole number of copies for each distance and use it everywhere.

Five layers give 1, 5, 25 at the start. To clear the 5, we need five copies of the entry one place back. When we reach 25, five copies of 5 are enough. Take zero copies of the entry two places back. How can we be sure this will keep working forever?

`Hfive` gives the whole rule. In `Make Tree Pad`, read `t` as `Tree` and `y` as `Pad`. The first part takes five copies of the input shifted one place. The other three parts apply four, five and six layers of `Tree` respectively. Shift each result three places and add one, three and one copies of them. These parts first contribute at position 3.

```text
Make := [t y f] Add
          (Add (Add (5 (Add (y f)) Empty) (3 y (4 t f)))
               (3 (Add (3 y (5 t f))) Empty))
          (3 y (6 t f))
Hfive := Make Tree Pad
Once  := Back Hfive Seed

At 2 (Once K)       ⇓ 25
At 2 (Once U)       ⇓ 25
At 1 (6 Tree Unit)  ⇓ 6
At 2 (6 Tree Unit)  ⇓ 33
```

Position 2 now reads 25 − 25. That is the same number as 35 − 35. We have counted subtraction stages. How many S and K reductions each route takes is a separate question.

Try six layers. The output starts with 1, 6, 33. The first weight has to be 6. At the next position we have already taken 6 × 6 = 36, overshooting 33 by 3. We would need **−3 copies** of the entry two places back. No choice of later weights can fix that. We can still undo five layers, then one.

[Switch between five and six layers](https://tertiozhang.github.io/algebra-in-sk/#numbers/forest-inverse) · [Why the five-layer formula works at every position](../../research/forest_inverse.md)

## How do you multiply two pairs of triangles?

Build a triangle from dots. Put one dot in the first row, two in the second and three in the third. Three rows hold six dots. The **triangular numbers** begin with 0, 1, 3, 6, 10, 15, 21 and 28. Zero rows give the empty triangle.

`Pair a b` holds two numbers. Pass it `K` to read the first or `0` to read the second. Here `0 = K I` and `1 = I`. We will use pairs twice. First keep the row count and the running dot count together. Later keep the row counts of two different triangles together.

```text
I     := S K K
B     := S (K S) K
Next  := S B
Plus  := B S (B B)
Pair  := [a b h] h a b
Swap  := [p] p ([a b] Pair b a)
Step  := [p] p ([a b] Pair (Next a) (Plus (Plus a I) b))
Tri   := [n] n Step (Pair 0 0) 0
Total := [p] p ([a b] Plus (Tri a) (Tri b))

Tri 0            ⇓ 0
Tri 3            ⇓ 6
Tri 5            ⇓ 15
Total (Pair 1 5) ⇓ 16
Total (Pair 3 4) ⇓ 16
```

`Step` increases the row count by one and adds the new row to the dots. `Tri 3` takes three steps and reads the second number.

```text
(0, 0) → (1, 1) → (2, 3) → (3, 6)
```

For `Total` both numbers in the input are row counts. `Pair 1 5` gives 1 + 15 dots. `Pair 3 4` gives 6 + 10. Both make 16. Can one operation produce both arrangements?

### Take one from each stack

We need to compare two numbers. `K` is an empty stack and `Push` adds one item. Give `Push p` two choices and it hands the remaining stack `p` to the second choice. `Read` counts the stack.

```text
Push   := [p z c] c p
Count  := [g p] p 0 (B Next (g g))
Read   := Count Count
Cancel := [g x y h l] y (h (Read x))
            ([q] x (l (Read q)) ([p] g g p q h l))
Gap    := [m n] Cancel Cancel (m Push K) (n Push K)

Gap 5 3 I (K 9) ⇓ 2
Gap 3 5 (K 9) I ⇓ 1
```

`Gap m n h l` takes one item from each stack at a time. If the right stack empties first, or they empty together, give the count left on the left to `h`. If the left stack empties first, take one extra item from the right and give its remaining count to `l`. For a difference of two, one direction gives 2 and the other gives 1. In each test the unused choice would return 9.

Why take the extra item? We will work with odd numbers. Encode 2 as 2 × 2 + 1 = 5. Encode −2 as 2 × (−2) + 1 = −3. Turn −3 into 3 and decode it. The result is 1.

### Two ways to make 16 with the same rule

Write p ⋄ q for `Times p q`. In this section ⋄ is a multiplication of pairs of row counts. `B a b` still multiplies ordinary natural numbers.

```text
Fit   := [r t u v] Gap r u
           ([i] Gap t v (Pair i) ([j] Pair j i))
           ([j] Gap t v ([i] Pair i j) I)
Place := [a b c d w e f] Fit (Plus (Plus (Plus a c) e) w)
                              (Plus (Plus (Plus b d) f) w) f e
Join  := [a b c d] Place a b c d (Plus (B a d) (B b c)) (B a c) (B b d)
Times := [p q] p ([a b] q (Join a b))
A     := Pair 1 0
D     := Pair 2 0

Times A D K           ⇓ 1
Times A D 0           ⇓ 5
Times A (Swap D) K    ⇓ 3
Times A (Swap D) 0    ⇓ 4
Total (Times A D)     ⇓ 16
Total (Times A (Swap D)) ⇓ 16
```

Try it by hand. Call the left pair (a, b) and the right pair (c, d). `Join` computes w = ad + bc, e = ac and f = bd. `Place` and `Fit` together form two differences.

```text
r = a + c + e + w − f
t = b + d + f + w − e
```

Keep (r, t) if both entries are at least zero. If t is negative, return (−t−1, r). If r is negative, return (t, −r−1). They add up to a + b + c + d + 2w, so they cannot both be negative.

| Left | Right | Differences | Output rows | Dots |
| --- | --- | --- | --- | --- |
| (1, 0) | (2, 0) | (5, −2) | (1, 5) | 1 + 15 |
| (1, 0) | (0, 2) | (3, 4) | (3, 4) | 6 + 10 |

Switching the right side from 3 + 0 to 0 + 3 changed the sizes of both piles. Why did their total stay the same?

Call the two input totals m and n. Multiply each by 4 and add 1. Multiply these two new numbers together. Finally subtract 1 and divide by 4. This gives the output total for every pair of inputs.

```text
1 → 5     3 → 13
5 × 13 = 65
(65 − 1) ÷ 4 = 16
```

If all we want is the total, we can forget the order from the start. Predicting the split takes more information. Flipping the right pair preserves the split up to order exactly when at least one input has two equal parts.

### Why do eight choices give just four results?

One dot has two ordered arrangements, `A` and `Swap A`. Multiply three copies, flipping each independently. This suggests 2 × 2 × 2 = 8 choices. But we can reorder and regroup the factors without changing their product. All that matters is how many copies we took of each. `Pick p j l` multiplies by `p` j times and by `Swap p` another l times. It starts at (0, 0), which leaves every pair unchanged under ⋄.

```text
Pick := [p j l] j (Times p) (l (Times (Swap p)) (Pair 0 0))

Pick A 0 3 K ⇓ 6
Pick A 0 3 0 ⇓ 4
Pick A 1 2 K ⇓ 2
Pick A 1 2 0 ⇓ 7
Pick A 2 1 K ⇓ 7
Pick A 2 1 0 ⇓ 2
Pick A 3 0 K ⇓ 4
Pick A 3 0 0 ⇓ 6
```

The total is (5 × 5 × 5 − 1) ÷ 4 = 31. The four pairs give 21 + 10, 3 + 28, 28 + 3 and 10 + 21. [Why these are all the ordered splits](../../research/triangular_pairs.md#generating-all-ordered-pairs)

### How many triangles do we need?

When counting the triangles needed for a positive number, ignore empty ones. First check whether the number itself is triangular. If it is not, factor 4n + 1 into primes. Look at each prime that leaves remainder 3 on division by 4. Two triangles suffice exactly when each such prime occurs an even number of times. If even one occurs an odd number of times, we need three triangles. A classical theorem says that three always suffice.

- For 16 we get 65 = 5 × 13. Both primes leave remainder 1. We already saw two ways to split the dots.
- For 12 we get 49 = 7 × 7. The prime 7 leaves remainder 3 but occurs twice. We get 12 = 6 + 6.
- For 5 we get 21 = 3 × 7. Count each prime separately. Each occurs once. We need three triangles, as in 5 = 3 + 1 + 1.

[Flip the right pair and watch the dots](https://tertiozhang.github.io/algebra-in-sk/#numbers/triangular-pairs) · [Proof and implementation](../../research/triangular_pairs.md)

### Can we always put the larger pile first?

If we only want to remember the two sizes, it is tempting to put the larger pile first after each product. `Sort` does this. More rows mean more dots, so comparing row counts is enough.

```text
Sort   := [p] p ([a b] Gap a b (K (Pair a b)) (K (Pair b a)))
BySize := [p q] Sort (Times p q)

BySize (BySize A A) D K ⇓ 11
BySize (BySize A A) D 0 ⇓ 5
BySize A (BySize A D) K ⇓ 12
BySize A (BySize A D) 0 ⇓ 2
Times (Times A A) D K   ⇓ 8
Times (Times A A) D 0   ⇓ 9
Times A (Times A D) K   ⇓ 8
Times A (Times A D) 0   ⇓ 9
```

Multiply A, A and D. When we sort each time, doing the first two first gives rows (11, 5). Doing the last two first gives (12, 2). In dots these are 66 + 15 and 78 + 3. The total is 81 both ways, but the split changes. This operation fails the associative law.

Keep the original order and both groupings give (8, 9), or 36 + 45. Sorting discarded information needed by the next multiplication.

### Another way to choose an order

We can use the history of the product. A belongs to the prime 5 and D to the prime 13. Call A and D the front sides and `Swap A` and `Swap D` the backs. For each prime count how often each side occurs. Start at the smallest prime and stop at the first unequal counts. More fronts mean keep the pair. More backs mean flip the entire pair. We could also start at the largest prime, as long as we always use the same convention.

```text
Decide := [j l v] Gap j l ([u] u (K I) v) (K Swap)
First  := Decide 1 0 (Decide 0 1 I)
Last   := Decide 0 1 (Decide 1 0 I)
W      := Times A (Swap D)

Times A (First W) K ⇓ 11
Times A (First W) 0 ⇓ 5
Times A (Last W) K  ⇓ 12
Times A (Last W) 0  ⇓ 2
```

`W` uses one front A and one back D. `First` checks 5 first and returns the action `I`. `Last` checks 13 first and returns `Swap`. When the counts agree, `Decide` hands the decision to the next action. Here we supplied the counts directly. The program can also collect them from a record of the factors.

Either convention makes the grouping irrelevant. When we join two multiplication records, the counts add. Later differences cannot reverse the first imbalance. Here we multiplied A by W, which already contains a flipped D. The two consistent conventions give different splits of 81. [Why this restores associativity and what it costs](../../research/triangular_pairs.md#choosing-an-order-that-survives-multiplication)

### How can keeping less require more starting points?

Use just four starting points, A, D and their flips. Now check prime 5 before 13 and keep the chosen member of each pair of flips. Write E for `Swap D`. Form the following objects with the original ⋄.

| Product | Rows | Dots |
| --- | --- | --- |
| A | (1, 0) | 1 |
| A ⋄ E | (3, 4) | 16 |
| A ⋄ E ⋄ E | (1, 20) | 211 |
| A ⋄ E ⋄ E ⋄ E | (64, 36) | 2,746 |

We keep every row of the table. The first prime to check is 5 and it occurs just once, front side up. But we keep no nonempty product made entirely of copies of E. With no 5 to consider, we reach 13 and all its copies show the back.

Try to make a row of the table from two kept objects, neither of them the identity (0, 0). By unique prime factorization, the single A must belong to one side. That leaves just copies of E on the other side. We discarded exactly that object.

Every row therefore requires its own starting point. We can use as many copies of E as we like, so we need infinitely many starting points. [This remains true for every choice of representatives](../../research/triangular_pairs.md#the-cost-of-a-closed-choice) provided we keep one member of each flip class and products of kept objects under the original ⋄ are still kept.

## Can we multiply a square and a cube without factoring again?

Write a positive integer as a product of primes. If each prime present occurs at least twice, we can write the number as a square times a cube. For instance, 72 = 2 × 2 × 2 × 3 × 3 = 3² × 2³.

Read `Pair a b` as a² × b³. Require each prime in b to occur at most once. Reuse [DivMod for quotient and remainder](#how-many-full-bags) and [Euclid for the greatest common divisor](#which-totals-can-we-reach). `B` multiplies two natural numbers. `K` selects the first entry and `0` the second.

```text
B      := S (K S) K
Pair   := [a b h] h a b
First  := [d u v] d
Gcd    := [m n] Euclid m n First First
Put    := [a b c d g] Pair (B a (B c (B g (B g g))))
                          (B (DivMod b g K) (DivMod d g K))
Times  := [p q] p ([a b] q ([c d] Put a b c d (Gcd b d)))
X      := Pair 3 2
Y      := Pair 1 6

Gcd 2 6         ⇓ 2
DivMod 6 2 K    ⇓ 3
Times X Y K     ⇓ 24
Times X Y 0     ⇓ 3
```

`X` represents 72 and `Y` represents 216 = 1² × 6³. The two answers 24 and 3 stand for 24² × 3³ = 15,552.

### Why not multiply matching entries?

That would give (3, 12). The value is right, but 12 = 2 × 2 × 3. The second entry contains two copies of 2, breaking our rule.

Expand `Times X Y` to see how the program moves those two copies.

```text
Times (Pair 3 2) (Pair 1 6)
→* Put 3 2 1 6 (Gcd 2 6)
```

The bases of the cubes, 2 and 6, each contain a 2. Together the cubes supply six copies of 2. Split these into two groups of three and we have the square of 8. Multiply the first entry by this extra 8. In the second entry, remove a 2 from each side.

```text
3 × 1 × 2 × 2 × 2 = 24
(2 ÷ 2) × (6 ÷ 2) = 3
```

In general let g be the part shared by b and d, their greatest common divisor. `Put` uses the identity g³ × g³ = (g³)². Even when g contains several different primes we can move them all at once.

```text
Z := Pair 1 2

Times Z Z K    ⇓ 8
Times Z Z 0    ⇓ 1
```

`Z` represents 8. Multiplying two copies gives (8, 1). All of 64 goes into the square. Without our rule, (1, 4) could also stand for 64.

### Why is there just one allowed pair?

Look at one prime. An even number of copies can go entirely into the square in groups of two. An odd number of copies must be at least three, since we started with at least two. Set aside three for the cube and pair up the rest.

In reverse, a prime can occur in the base of the cube once or not at all. It contributes either 3 or 0 copies. Whether the original count was odd or even determines which. The amount left for the square is then fixed.

The two entries may share primes. For instance, 32 = 2² × 2³. Requiring coprime entries would lose this number.

### What if the minimum is four?

Suppose each prime present occurs at least four times. Start making groups of four. The possible remainders are 0, 1, 2 and 3. With two left over, borrow one complete group of four and put six together.

| Copies left | Where they go |
| --- | --- |
| 0 | Everything goes into slot 0 in groups of four |
| 1 | Set aside five for slot 1 and group the rest in fours |
| 2 | Set aside six for slot 2 and group the rest in fours |
| 3 | Set aside seven for slot 3 and group the rest in fours |

Now (a, b, c, d) stands for a⁴ × b⁵ × c⁶ × d⁷. Across slots 1, 2 and 3, each prime may occur at most once. Slot 0 is unrestricted.

Pairing each of the three extra slots on the left with each of the three on the right would take nine greatest common divisor tests. Can one test answer several questions at once?

Write `{1,2}` for a test that multiplies slots 1 and 2 on each side and takes the greatest common divisor of the two products. The program found five tests.

```text
{1}   {3}   {1,2}   {1,3}   {2,3}
```

There is no separate test of slot 2. Take (1, 1, 2, 1) for both inputs. Each stands for 2⁶. The five answers in order are 1, 1, 2, 1 and 2. The two groups that see the prime are {1,2} and {2,3}. Their only common slot is 2. Each side contributes six copies of 2, giving twelve copies in all. These make three groups of four. Put 2³ = 8 in slot 0 and 1 everywhere else.

```text
(1, 1, 2, 1) × (1, 1, 2, 1) → (8, 1, 1, 1)
2⁶ × 2⁶ = 8⁴ = 4,096
```

The same five answers can handle many primes at once, using only multiplication and exact division without factoring again. Fix each test's subsets in advance and allow only multiplication and exact division afterwards. Under these rules four questions cannot suffice.

| Minimum copies per prime | Individual tests | Fewest grouped tests |
| --- | --- | --- |
| 2 | 1 | 1 |
| 3 | 4 | 3 |
| 4 | 9 | 5 |
| 5 | 16 | 9 |

We are counting distinct questions. If an answer is needed several times, reducing the fully expanded SK expression may compute it several times. [Try the five tests](https://tertiozhang.github.io/algebra-in-sk/#numbers/full-products) · [Formulas and lower bounds](../../research/full_products.md)

### Using all five answers together

Let the two inputs be (1, 2, 3, 5) and (1, 2, 5, 3). Ask the same five questions.

| Name | Slots | Numbers compared | Greatest common divisor |
| --- | --- | --- | --- |
| P | 1 | 2 and 2 | 2 |
| Q | 3 | 5 and 3 | 1 |
| R | 1, 2 | 6 and 10 | 2 |
| V | 1, 3 | 10 and 6 | 2 |
| U | 2, 3 | 15 and 15 | 15 |

These letters are local names for the five answers. First multiply matching entries, giving 1, 4, 15 and 15. These are the starting numbers on the four lines below.

```text
Slot 0    1 × R × V³ × U² ÷ (P³ × Q³) = 450
Slot 1    4 × U ÷ (R × V)              = 15
Slot 2   15 × P² × Q² ÷ (R × U)       = 2
Slot 3   15 × R ÷ (V × U)              = 1
```

For example, slot 1 gives 4 × 15 ÷ (2 × 2) = 15. The result is (450, 15, 2, 1). These formulas work for any two valid four-slot inputs. Change the starting number on each line to the corresponding product of matching entries.

### Why does grouping save a question?

Use three slots to see the trick. Set aside slot 0. Call the remaining two entries u and v on the left, x and y on the right. Testing all pairs takes four greatest common divisors. Start with just three.

```text
P = Gcd u x
Q = Gcd v y
R = Gcd (B u v) (B x y)
```

R contains every shared prime. Because the two entries on each side are coprime, each shared prime belongs to just one of the four pairings. Divide P and Q out of R. What remains comes from the two cross pairings. Either way a group of four meets a group of five. All nine copies go to the same place, so it is enough to know the cross pairings together.

Compare a familiar calculation.

```text
(u + v) × (x + y) − ux − vy = uy + vx
```

Combine first and remove the two known pieces to recover the two cross terms at once. For groups of primes we combine by multiplying and remove by exact division. This idea extends to more slots. [Three questions translated into a multiplication formula](../../research/full_products.md#a-complete-translation-with-three-slots)

## Can we keep just the smallest multiple?

Keep the rule from the previous lesson. Each prime that occurs must occur at least twice. The number 1 qualifies because it has no prime factors. Now insist that **the quotient must follow the same rule**. Dividing 8 by 4 leaves a single 2. Under this rule 8 no longer counts as a multiple of 4.

Start with powers of 2. Write 4, 8 and 16 as 2², 2³ and 2⁴. The small raised number is the **exponent**. It counts the copies of 2. Dividing by 4 takes away two copies. We can have none left, or at least two. Exactly one is forbidden. So a multiple of 4 can have exponent 2 or any exponent from 4 onward.

### Two numbers for an entire row

Read `Pair a b` as “allow a and every number from b onward.” With `Start t e` we take away e copies and require either zero or at least t copies to remain. X, Y and Z record the requirements imposed by 4, 8 and 16. We feed the program their exponents.

```text
B     := S (K S) K
Add   := B S (B B)
Pair  := [a b h] h a b
Start := [t e] Pair e (Add e t)
X     := Start 2 2
Y     := Start 2 3
Z     := Start 2 4

X K ⇓ 2
X 0 ⇓ 4
Y K ⇓ 3
Y 0 ⇓ 5
```

Why do `K` and `0` read the two entries? Give each of them in turn to the pair.

```text
Pair a b K →* K a b → a
Pair a b 0 →* 0 a b = K 1 a b → 1 b →* b
```

Here `1 = I = S K K`. The symbol `⇓` means that we count the actions using the number reader from this chapter. A tick marks an allowed exponent.

| Requirement | 2 | 3 | 4 | 5 | 6 | 7 | 8 onward |
| --- | --- | --- | --- | --- | --- | --- | --- |
| X, divisible by 4 | ✓ | | ✓ | ✓ | ✓ | ✓ | ✓ |
| Y, divisible by 8 | | ✓ | | ✓ | ✓ | ✓ | ✓ |
| Both | | | | ✓ | ✓ | ✓ | ✓ |

Use the [comparison that can choose a computation](#a-comparison-can-choose-a-computation). The last three arguments of `Cmp` stand for less, equal and greater. To test whether a row contains x, `Has a b x` chooses its first argument for yes and its second for no.

```text
T    := S (K (S 1)) K
D    := K 0
V    := S (S S) (K (S K))
Cmp  := [x y l e g] x T (S V (K (K (K l)))) (y T D) (K e) g
Max  := [x y] Cmp x y y x x
Has  := [a b x] Cmp x a 0 K (Cmp x b 0 K K)

X Has 3 1 0 ⇓ 0
X Has 5 1 0 ⇓ 1
Y Has 5 1 0 ⇓ 1
```

### Combining two rows

Call the larger of the two first entries m. Call the larger starting point of the two continuous runs n. Anything below m fails at least one test. Anything above m has passed both isolated starting points and must belong to both runs, so it has to reach n. **Only one question remains. Can we keep m itself?**

```text
Keep := [a b c d m n] Pair (Has a b m (Has c d m m n) n) n
Meet := [p q] p ([a b] q ([c d] Keep a b c d (Max a c) (Max b d)))
Pick := [p i] p ([a b] Cmp a b a (Add a i) a)

Meet X Y K      ⇓ 5
Meet X Y 0      ⇓ 5
Pick (Meet X Y) 0 ⇓ 5
Pick (Meet X Y) 1 ⇓ 6
```

Here m = 3 and n = 5. Since `Has 2 4 3` chooses its second argument, `Keep` replaces 3 with 5. Both entries now read 5, so every exponent from 5 onward works. Return to the original numbers. We have 2⁵ = 32 and 2⁶ = 64.

| Common multiple | Divided by 4 | Divided by 8 |
| --- | --- | --- |
| 32 | 8 | 4 |
| 64 | 16 | 8 |

32 is smaller than 64, but 64 ÷ 32 = 2 breaks the rule. Neither number has a smaller common multiple that divides it under our rule. This is what **minimal** means. Every power from 2⁷ onward is divisible by 32. Any extra prime factors can be removed without changing the requirements on the copies of 2. So there are exactly two minimal common multiples. A **least common multiple** would have to divide every common multiple. Here there is none.

`Pick` reads a minimal exponent by position, starting at 0. If the entries agree, take the first t consecutive exponents. They differ by at most t−1, so no two distinct powers in that list divide one another. The first power divides all later powers beyond the list. If the entries differ, use only position 0.

### Why can the parentheses change the answer?

Now require divisibility by 16 too. Pass the previous result directly to `Meet`.

```text
L := Meet (Meet X Y) Z
R := Meet X (Meet Y Z)

L K ⇓ 6
L 0 ⇓ 6
R K ⇓ 6
R 0 ⇓ 6
Pick L 0 ⇓ 6
Pick R 1 ⇓ 7
```

Both orders keep the entire row starting at 6. The minimal common multiples are 64 and 128. Now try keeping just the numerically smallest answer at each step and using it as the next input.

```text
Tiny := [p q] Start 2 (Meet p q K)

Tiny (Tiny X Y) Z K ⇓ 7
Tiny X (Tiny Y Z) K ⇓ 6
```

Pairing 4 with 8 first leaves only 32. The first common multiple of 32 and 16 is 128. Pairing 8 with 16 first gives 64, which is already divisible by 4. **Keeping a single number can discard an answer we will need later.** With the entire row, regrouping the inputs to `Meet` gives the same result. This is the associative law.

[Try base 6](https://tertiozhang.github.io/algebra-in-sk/#numbers/full-multiples). The primes 2 and 3 now have separate rows. Each can take exponent 6 or 7. Which four numbers do you get? Two appear by changing the parentheses. Which two combinations supply the other answers?

[General proof and program](../../research/full_multiples.md) · [中文](../zh/natural-numbers.md#只保留最小的公倍数会怎样)

## Which neighbors can we build from three primes?

Use 2, 3 and 5 as often as you like. You can also leave any of them out. If you use none, the product is 1. We can make 8 = 2 × 2 × 2 and 9 = 3 × 3, so (8, 9) works. Can we build larger pairs out of pairs we already have? How will we know we found the last one?

### Write a pair as a computation

Let `Pₙ` be a recipe for (n, n + 1). The subscript helps us find it. Each recipe takes five inputs. The operation `m` combines ingredients, `u` gives the result for no ingredients, and `x y z` stand for the three primes. Here are the five starting pairs the program found.

```text
B     := S (K S) K
Add   := B S (B B)
Pair  := [a b h] h a b
Value := [p] p B 1 2 3 5

P₁ := [m u x y z] Pair u x
P₂ := [m u x y z] Pair x y
P₄ := [m u x y z] Pair (m x x) z
P₅ := [m u x y z] Pair z (m x y)
P₉ := [m u x y z] Pair (m y y) (m x z)

Value P₉ K ⇓ 9
Value P₉ 0 ⇓ 10
```

`B` multiplies Church numbers and `Add` adds them. In `Value P₉`, replace m with B and x, y, z with 2, 3, 5. We get `Pair (B 3 3) (B 2 5)`. Pass `K` to the pair to get the left result and `0` to get the right one. The mark `⇓` means we count the actions to read the number.

### Use two answers as the next inputs

Only join pairs that meet in the middle. Multiply the outer numbers for the left result and the two middle numbers for the right result. `Bridge` works on pairs. `Fuse` takes two recipes and returns a new recipe.

```text
Bridge := [m p q] p ([a b] q ([c d] Pair (m a d) (m b c)))
Fuse   := [p q m u x y z] Bridge m (p m u x y z) (q m u x y z)

P₃  := Fuse P₁ P₂
P₈  := Fuse P₂ P₃
P₁₅ := Fuse P₃ P₄
P₂₄ := Fuse P₄ P₅
P₈₀ := Fuse P₈ P₉

Value P₃ K  ⇓ 3
Value P₃ 0  ⇓ 4
Value P₈ K  ⇓ 8
Value P₈ 0  ⇓ 9
Value P₈₀ K ⇓ 80
Value P₈₀ 0 ⇓ 81
```

In the last join we take 8 and 10 once each on the left, and 9 twice on the right.

```text
Value P₈₀
→* Bridge B (P₈ B 1 2 3 5) (P₉ B 1 2 3 5)

8 × 10 = 80
9 ×  9 = 81
```

Why do the products always differ by one? Make a square with nine rows of nine beans. Remove the last row. Add one of its beans to each of the eight remaining rows. Exactly one bean is left over. The same argument works with any side length t.

$$
(t-1)(t+1)=t^2-1.
$$

Before joining two pairs, check that the two middle numbers match. Use the [comparison from earlier](#a-comparison-can-choose-a-computation). The final `1 0` reads a match as 1 and a mismatch as 0. The second attempt below must be rejected.

```text
T     := S (K (S 1)) K
D     := K 0
V     := S (S S) (K (S K))
Eq    := [x y] x T (S V (K (K (K 0)))) (y T D) (K K) 0
Check := [p q] Eq (Value p 0) (Value q K)

Check P₈ P₉ 1 0 ⇓ 1
Check P₈ P₅ 1 0 ⇓ 0
```

### Three questions for the same expression

We already answered the first question. The two numbers are 80 and 81. Now ask how many copies of each prime they contain. To count twos, record a 1 for each 2 and a 0 for every other prime. When two products combine, their counts add. Each pair of lines counts one prime. The last `K` or `0` selects the side to read.

```text
P₈₀ Add 0 1 0 0 K ⇓ 4
P₈₀ Add 0 1 0 0 0 ⇓ 0
P₈₀ Add 0 0 1 0 K ⇓ 0
P₈₀ Add 0 0 1 0 0 ⇓ 4
P₈₀ Add 0 0 0 1 K ⇓ 1
P₈₀ Add 0 0 0 1 0 ⇓ 0
```

So 80 = 2⁴ × 5 and 81 = 3⁴. We never had to divide 80 or 81.

For the third question, remove a prime. Does the recipe still work? Let `K` mean allowed and `0` mean forbidden. The operation `And` requires both inputs to be allowed. Replace x, y and z with three switches.

```text
And   := [a b] a b 0
Allow := [p x y z] p And K x y z And

Allow P₈₀ K K K 1 0 ⇓ 1
Allow P₈₀ K K 0 1 0 ⇓ 0
Allow P₈  K K 0 1 0 ⇓ 1
```

Switch off 5 and (80, 81) disappears while (8, 9) remains. We changed the operation and ingredients supplied to `P₈₀`. Its definition stayed exactly the same.

### Let the program count the answers

For each allowed pair, `Emit` hands its two numbers and the rest of the result to f. `Then` combines two reports. `Empty` returns the initial result r. Here f is `Count`, which adds one per pair.

```text
N      := S B
Count  := [a b r] N r
Empty  := [x y z f r] r
Emit   := [p x y z f r] Allow p x y z (Value p f r) r
Then   := [p q x y z f r] p x y z f (q x y z f r)
Report := Then (Emit P₁)  (Then (Emit P₂)  (Then (Emit P₃)
         (Then (Emit P₄)  (Then (Emit P₅)  (Then (Emit P₈)
         (Then (Emit P₉)  (Then (Emit P₁₅) (Then (Emit P₂₄)
         (Then (Emit P₈₀) Empty)))))))))

Report K K K Count 0 ⇓ 10
Report K K 0 Count 0 ⇓ 4
Report K 0 K Count 0 ⇓ 2
Report 0 K K Count 0 ⇓ 0
```

[Try the three switches](https://tertiozhang.github.io/algebra-in-sk/#numbers/smooth-pairs). The page supplies a different action for f to list the pairs.

### Why exactly five starting pairs?

We can reverse the join whenever the larger number is a square. Take (80, 81). Since 81 = 9², all the primes in 9 are allowed. Both 8 and 10 divide 80. So (8, 9) and (9, 10) work too. Each step gives smaller pairs. Stop when the larger number is no longer a square. We need every such starting pair because the right side of a join is always a square.

How can we find all starting pairs? Neighbors cannot share a prime factor. It would have to divide their difference, 1. With just three primes available, at least one side uses a single prime repeated one or more times. For (1, 2) use the 2 on the right.

The [proof of the exponent bounds](../../research/smooth_pairs.md#why-there-are-only-eight-seed-tests) reduces infinitely many possibilities to eight tests. The table lists the possible values on the side made from a single prime. Supply the neighbor, remove duplicates and set aside pairs with a square on the right.

| Prime | Possible value on the right | Possible value on the left |
| --- | --- | --- |
| 2 | 2 | 2, 4 |
| 3 | 3 | 3, 9 |
| 5 | 5 | 5 |

The five starting pairs remain. Making all possible joins gives ten pairs in total, ending at (80, 81). Allow 7 as well and (14, 15) becomes a new starting pair. Here 14 = 2 × 7 and 15 = 3 × 5. Each side needs two primes, so the reasoning behind this table has reached its limit.

### Could a different join work?

Take a row of consecutive integers. Choose fixed positions for two products, with repetitions allowed. The product on the right must exceed the one on the left by one for every positive starting value. Could a longer row or more factors give a new rule?

Slide the entire row until a position used on the left becomes 0. The left product is now 0, so the right product must be 1. Every integer factor on the right has to be 1 or −1. **Every position on the right must sit next to the position we just turned into zero.** Sliding a position on the right to 0 gives a product of −1 on the left and the same distance rule.

Why can we slide past zero? Subtract the left product and then 1 from the right product. This gives a polynomial in the starting value that vanishes on the positive integers. Take differences between consecutive values. Each round cancels the highest power until only a constant remains. That constant is zero. Going back one level at a time, the values agree with their neighbors and are zero at positive inputs, so they are zero at every integer.

Draw a few dots in a row. The distance rule allows at most three positions in all. With three, one side must use the center t and the other must use both t−1 and t+1. The two products have to contain the same number of factors. Otherwise the highest power cannot cancel when we expand them.

- With two positions, slide them to 1 and 2. Using each just once is the only way to get a difference of one.
- With three positions, set the center to 1. This makes the center product the larger one. Set it to −1 to see that the center must occur an even number of times. Now compare centers 2 and −2. The center products agree. The two ends swap which one has absolute value 3, so they must occur equally often. If each occurs h times, the equation at center 2 becomes 4ʰ − 3ʰ = 1. Only h = 1 works. Each subsequent difference is four times the previous one plus 3ʰ.

This leaves exactly one new rule besides copying an adjacent pair. The argument assumes fixed positions. Changing them in response to the input would be a different problem.

[How the program rules out long products before searching](../../research/smooth_pairs.md#the-only-new-universal-product-rule) · [中文](../zh/natural-numbers.md#只用-235-能拼出哪些相邻的数)

## Which selections multiply to a square?

Write 6, 10, 14, 15, 21 and 35 on six cards. Take at least one card, using each at most once. How can we make the product of the numbers we take equal to some whole number times itself?

First make a switch. Recall `I = S K K`, `0 = K I` and `1 = I`. Use K for “take” and 0 for “skip”. Give the switch 1 and 0 to read its answer. As before, the brackets tell us how to remove the variables and leave a term made entirely of S and K.

```text
Xor := [a b] a (b 0 K) b

Xor 0 0 1 0  ⇓ 0
Xor 0 K 1 0  ⇓ 1
Xor K 0 1 0  ⇓ 1
Xor K K 1 0  ⇓ 0
```

K selects the first option and 0 the second. So `Xor K b` reverses the choice b, while `Xor 0 b` leaves it alone. Flip twice and we are back where we started.

### Decide on just three cards

Call the choices for 15, 21 and 35 x, y and z. Make hands all six choices to a reader h. We can plug in First, then Second, and so on.

```text
Make   := [x y z h] h (Xor x y) (Xor x z) (Xor y z) x y z
First  := [a b c d e f] a
Second := [a b c d e f] b
Third  := [a b c d e f] c
Fourth := [a b c d e f] d
Fifth  := [a b c d e f] e
Sixth  := [a b c d e f] f
```

Why should two later cards decide the first one? Only 6, 15 and 21 contain a factor of 3, once each. In a square the threes must come in pairs. If we take just one of 15 and 21, we must take 6. If we take both or neither, we must skip 6. That is exactly `Xor x y`.

Likewise, 5 decides whether we take 10, and 7 decides whether we take 14. What about 2? Each of x, y and z occurs twice among the first three switches. Each change flips two of those cards, so the number of even cards taken stays even. The twos pair up as well.

Take 15 and 21 but skip 35.

```text
Make K K 0 First  1 0  ⇓ 0
Make K K 0 Second 1 0  ⇓ 1
Make K K 0 Third  1 0  ⇓ 1
Make K K 0 Fourth 1 0  ⇓ 1
Make K K 0 Fifth  1 0  ⇓ 1
Make K K 0 Sixth  1 0  ⇓ 0
```

The readers pick out 10, 14, 15 and 21. Bring matching factors together and we get

**10 × 14 × 15 × 21 = (2 × 3 × 5 × 7)² = 210².**

Each of the last three cards gives us two choices. The first three are then forced. We can tell any two different selections apart just by looking at the last three cards. Of the eight possibilities, discard the one that takes nothing. That leaves exactly seven.

### What operation remains after one choice?

Try three larger numbers. Look for factors shared by two cards at a time.

| Card | Factors |
| --- | --- |
| 210 | 6 × 35 |
| 858 | 6 × 143 |
| 5005 | 35 × 143 |

No two of 6, 35 and 143 have a common factor greater than 1. None is a square. If any of these blocks occurs just once, it has an unpaired prime factor that no other block can supply. Taking any card forces us to take the other two. Together they give (6 × 35 × 143)², or 30030².

This time give Three our choices one at a time and ask whether they work. Fork lets x choose which operation, u or v, will handle the remaining choices.

```text
Fork  := [u v x] x v u
Last  := Fork 0 K
Both  := Fork (K 0) Last
Three := Fork (K (K 0)) Both

Three K K K 1 0  ⇓ 1
Three 0 K K 1 0  ⇓ 0
Three K 0 K 1 0  ⇓ 0
Three K K 0 1 0  ⇓ 0
```

Give it only the first choice. What do we get back?

```text
Three K  →*  K Both (K (K 0))  →*  Both
Three 0  →*  0 Both (K (K 0))  →*  K (K 0)
```

Take 210 and the result is another question, Both. Will we take both remaining cards? Skip 210 and the result is `K (K 0)`. It waits for two more choices before returning 0. A bare 0 would treat those two choices as the alternatives it should choose between.

### Use the pairs to find the square root

Every two copies of 6 put one copy of 6 into the square root. Let completing a pair trigger an operation f.

```text
B     := S (K S) K
N     := S B
Pair  := [a b h] h a b
Step  := [f p] p ([b x] Pair (b 0 K) (b (f x) x))
Push  := [f b] b (Step f) (S K K)
Twice := [f x] Push f K (Push f K (Pair 0 x))

Twice N 0 K 1 0    ⇓ 0
Twice N 0 0        ⇓ 1
Twice (B 6) 1 0    ⇓ 6
Twice (B 35) 1 0   ⇓ 35
Twice (B 143) 1 0  ⇓ 143
```

`Pair b x` stores a flag b for an unmatched factor and a running result x. Push does nothing for a skipped card and runs Step for a chosen card. The first step changes 0 to K. The second changes K back to 0 and replaces x by `f x`.

Twice simulates two successive appearances of one factor. Read the first slot with K to see that nothing is left unpaired. Read the second with 0. If we supplied the successor N, we count one pair. If we supplied multiplication by 6, written `B 6`, we get 6 starting from 1. Use the corresponding multiplications for the other two blocks. Multiplying the three results gives 30030.

### How can one fewer answer require more memory?

Deal the cards in two groups, **6, 10, 15 ｜ 77, 91, 143**. Each group must be taken in full or skipped in full. The groups share no prime factors. At the divider we can drop any start that took just one or two cards.

If taking nothing is allowed, taking the whole first group and skipping it both allow the same two endings. We need only one state. Now require at least one card. If we skipped the first group, we must take the second. If we took the first, either ending works. We now need two states.

**We can forget the difference between two histories when every possible ending gets the same answer from both.** In the [interactive example](https://tertiozhang.github.io/algebra-in-sk/#numbers/square-subsets), try the second list, click the bar after the third card and toggle the empty selection. The [general argument](../../research/square_subsets.md) explains how changing the reading order can make a much bigger difference.

<!-- cube-products-start -->
<a id="cube-products"></a>
## Why do the counts of cube products jump from eight to ten?

A cube is a number multiplied by itself three times, as in `12³ = 12 × 12 × 12 = 1728`. Take each card at most once. How many selections give a cube when we multiply their numbers? Count the empty selection too. Its product is 1.

```text
2   16   54   8   27
```

### Turn a card into a move

Break each number into prime factors. Pack identical factors in threes. The product is a cube when nothing is left over. For these cards we only need to watch 2 and 3. Give each a dial with three positions for zero, one or two leftovers.

```text
I := S K K         B := S (K S) K         N := S B
0 := K I           1 := I                 Add := B S (B B)
Home := [a b c] a
Turn := [u a b c] u b c a
X := [f x y] f (Turn x) y
Y := [f x y] f x (Turn y)
Move a b := B (a X) (b Y)
Start := [x y] x (y 1 0 0) 0 0
Either := [v f x y] Add (f x y) (v f x y)
```

`Home` selects the first position. `Turn` advances a dial once. Three turns take us home. `X` turns the first dial and `Y` the second. `Move a b` acts on a reader by turning the two dials a and b times. `Start` gives 1 only with both dials at home.

```text
Turn Home a b c              →* b
Turn (Turn Home) a b c       →* c
Turn (Turn (Turn Home)) a b c →* a

U := Move 1 0        V := Move 0 0
U Start Home Home         ⇓ 0
U (U Start) Home Home     ⇓ 0
U (U (U Start)) Home Home ⇓ 1
```

Why do the first three cards share `U`? The numbers 2, 16 and 54 are `2 × 1³`, `2 × 2³` and `2 × 3³`. Each leaves one factor of 2. Take all three and `2 × 16 × 54 = 12³`. Both 8 and 27 are already cubes. Their move `V` leaves the dials still.

### Count with the same move

`Either U` adds the counts for skipping and taking a card. `F` uses it three times. For the first three cards, only taking none or all works. Now give it two more cards.

```text
F := Either U (Either U (Either U Start))
F Home Home                       ⇓ 2
Either V (Either V F) Home Home   ⇓ 8
Either V (Either U F) Home Home   ⇓ 10
Either U (Either U F) Home Home   ⇓ 11
```

| Cards | Choices | Count |
|---|---|---:|
| 2, 16, 54, 8, 27 | Take all or none of the first three. Choose the last two freely. | 2 × 2 × 2 = 8 |
| 2, 16, 54, 128, 8 | Take none or any three of the first four. Choose 8 freely. | 5 × 2 = 10 |
| 2, 16, 54, 128, 250 | Take none or any three of the five. | 1 + 10 = 11 |

Three switches generate every answer in the first row. `K` takes a card, `K I` skips it and `h` receives the five decisions. Here we take 2, 16, 54 and 27.

```text
Pick := [u v w h] h u u u v w
Pick K (K I) K h →* h K K K (K I) K
```

### Did we miss a hand with nine choices?

No hand of five cards with exactly one independent dial has nine choices. Each card stays still, steps forward once or steps back once. Two steps forward do the same as one step back.

A card that stays still pairs every selection with another one, making the count even. If all cards move, reversing both directions leaves the test unchanged. So it suffices to try zero, one or two backward cards.

| Backward cards available | Take none of them | Take one | Take two | Total |
|---:|---:|---:|---:|---:|
| 0 | 11 | 0 | 0 | 11 |
| 1 | 5 | 5 | 0 | 10 |
| 2 | 2 | 6 | 3 | 11 |

For example, in the last row we can take one of two backward cards and one of three forward cards in six ways.

With more dials there is a general rule. If we have at least twice as many cards as independent dials, subtract twice the dial count from the card count. Start at 1 and double once for each card left. This gives a lower bound. Five cards and one dial leave three doublings, giving 8. **The count either meets the lower bound or exceeds it by at least a quarter**. At the bound, the cards that ever get picked fall into disjoint groups of odd size. A single switch controls each group.

[Pick cards](https://tertiozhang.github.io/algebra-in-sk/#numbers/cube-products) · [General proof and scope](../../research/cube_products.md)
<!-- cube-products-end -->

## How many cards can we keep without one dividing another?

Write 1 through 8 on eight cards. Can we take both 3 and 6? No, because 6 = 3 × 2. Whenever the larger number is a whole multiple of the smaller one, we cannot take both cards. How many can we take?

Start with each odd number and keep doubling. This puts every card in one of four chains.

| First chain | Second chain | Third chain | Fourth chain |
| --- | --- | --- | --- |
| 1 → 2 → 4 → 8 | 3 → 6 | 5 | 7 |

We can take at most one card from each chain. Take the last card of each and we have 8, 6, 5 and 7. They are all greater than 4, so doubling even the smallest takes us past 8. All four can stay. With cards 1 through 2n we have n odd numbers and the same argument gives a maximum of n cards.

### Three moves we can request

Now try to find all the ways to take four cards. Moving one place to the left along a chain halves the number. Give the moves three fixed slots.

| Slot | Swap | What has to happen first? |
| --- | --- | --- |
| a | 8 to 4 | Ready at the start |
| b | 6 to 3 | Ready at the start |
| c | 4 to 2 | Both a and b must be done |

We must do a before we have a 4 to give up. Why do we need b as well? While 6 is still there, 2 cannot come in. We can never swap 2 for 1 because 1 divides every other card.

Use `K` for yes and `0 = K (S K K)` for no. `Start` records that none of the moves is done yet. `All` requests all three and `Only` requests just the last one. Removing the brackets by the earlier rules leaves only S, K and application.

```text
Start := [h] h 0 0 0
All   := [h] h K K K
Only  := [h] h 0 0 K

Step := [q p h] p ([a b c] q ([x y z]
         h (a K x) (b K y) (c K (b (a z 0) 0))))
Run  := [r q] r (Step q) Start
Read := [p h] p ([a b c] h (c 2 (a 4 8)) (b 3 6) 5 7)
```

`Step q p` takes a request q and an old record p and returns a new record. The old flags are a, b, c and the requests are x, y, z. Look at `a K x`. If a is already done, keep K. Otherwise follow x. In the last slot, `b (a z 0) 0` listens to z only if both earlier moves were done **before the round started**. No move has to rely on another move in the same round.

In `Run r q` the number r decides how many times to apply `Step q`. Then `Read` hands one card per chain to a reader h.

```text
First  := [a b c d] a
Second := [a b c d] b
Third  := [a b c d] c
Fourth := [a b c d] d

Read (Run 0 All) First  ⇓ 8
Read (Run 0 All) Second ⇓ 6
Read (Run 1 All) First  ⇓ 4
Read (Run 1 All) Second ⇓ 3
Read (Run 2 All) First  ⇓ 2
Read (Run 2 All) Second ⇓ 3
Read (Run 2 All) Third  ⇓ 5
Read (Run 2 All) Fourth ⇓ 7
Read (Run 2 Only) First ⇓ 8
```

We can swap two cards in the first round. Only in the second round can we take 2. The last line asks just for the swap from 4 to 2. After two rounds we still hold 8. Including all the places where we can stop, we have exactly five selections.

| Completed moves | Cards in chain order |
| --- | --- |
| None | 8, 6, 5, 7 |
| a | 4, 6, 5, 7 |
| b | 8, 3, 5, 7 |
| a and b | 4, 3, 5, 7 |
| a, b and c | 2, 3, 5, 7 |

### Why can two extra cards save a round?

Add 9 and 10. The fifth chain contains only 9, so we must take it. That rules out 3, forcing us to take 6. In turn 6 rules out 2. The two remaining moves, 8 to 4 and 10 to 5, can happen in one round.

For a larger deck, how many rounds will the hardest selection need? Write the number of cards we can keep, n, in base three. Every three units make one in the next place. Moving left from the last digit, the places count ones, threes, nines and so on.

| Deck size | Cards kept, n | n in base three | Worst case in rounds |
| ---: | ---: | ---: | ---: |
| 8 | 4 | 11 | 2 |
| 10 | 5 | 12 | 1 |
| 26 | 13 | 111 | 3 |
| 28 | 14 | 112 | 2 |
| 36 | 18 | 200 | 3 |

Count the digits. Subtract one if the word starts with one or more ones immediately followed by a two. Otherwise keep the count. The [general proof](../../research/primitive_moves.md#the-exact-round-count) follows the moves that have to happen in sequence.

Let the digits themselves act as operations. Each of `D₀`, `D₁` and `D₂` puts its own digit on the left of a word. `End` is the empty word and N adds one.

```text
N    := S (S (K S) K)
End  := [h] h 0 0 0
D₀   := [p h] p ([l t r] h (N l) 0 (N l))
D₁   := [p h] p ([l t r] h (N l) t (t l (N l)))
D₂   := [p h] p ([l t r] h (N l) K (N l))
Span := [p] p ([l t r] r)

Span (D₁ (D₁ End))      ⇓ 2
Span (D₁ (D₂ End))      ⇓ 1
Span (D₁ (D₁ (D₁ End))) ⇓ 3
Span (D₁ (D₁ (D₂ End))) ⇓ 2
Span (D₂ (D₀ (D₀ End))) ⇓ 3

Read (Run (Span (D₁ (D₁ End))) All) First ⇓ 2
```

Each digit receives three items l, t and r. The length so far is l. The flag t says whether the first digit after skipping all leading ones is a two. If there is no such digit the flag says no. The last item r holds the round count. When we put a one on the left, `t l (N l)` chooses the old length or the new length. Use `Span` to read the last item once the word is complete, with no leading zeros.

In the last line, the round count calculated from “11” goes straight into the eight-card `Run`. One operation returns the number that runs another. [Swap the cards or try a larger n](https://tertiozhang.github.io/algebra-in-sk/#numbers/primitive-moves)

## Can two small hands make one large hand?

Keep the smaller card and double the larger one. On a tie, keep one copy and double the other.

```text
I      := S K K
0      := K I
1      := I
B      := S (K S) K
N      := S B
2      := N 1
Double := B 2
T      := S (K (S I)) K
Le a b := a T 0 (b T (K 0))
Lift   := [a b h] Le a b (K (h a (Double b))) (h b (Double a))

Lift 6 3 h  →* h 3 (Double 6)
Lift 3 6 h  →* h 3 (Double 6)
```

Expand `Le a b` inside `Lift` before removing the brackets. `Le a b` asks whether a is at most b. The answer 1 makes `1 (K p) q` return p. The answer 0 makes `0 (K p) q` return q. In both examples h receives numbers that read as 3 and 12.

### Turn a card into an action

Write `Nil` for an empty column and `Cons x t` for x followed by column t. Expand `Cons 6 Nil g z` to get `g 6 z`. Use `Step` for g and `End` for z. The column becomes a program waiting for a card.

```text
Nil    := 0
Cons   := [x t g z] g x (t g z)
End    := [x] Cons x Nil
Step   := [y g x] Lift x y ([u v] Cons u (g v))
Push   := [x t] t Step End x
Read   := [d f x a t] d (a f x) t

Push 3 (Cons 6 Nil)
  ≡ Step 6 End 3
  ≡ Lift 3 6 ([u v] Cons u (End v))
  ≡ Cons 3 (End (Double 6))
```

Here `≡` means that both expressions reduce to the same tree. A step-by-step run may leave some brackets in place until later. The last line keeps 3 in this spot and sends twice 6 into the empty column that follows. To read `t ⇓ [3,12]`, reduce `t (Read cell f x) nil` all the way. At each `cell`, count how many times f wraps around x. Stop at `nil`.

```text
Push 3 (Push 6 Nil)           ⇓ [3,12]
Push 6 (Push 3 Nil)           ⇓ [3,12]
Push 5 (Push 5 Nil)           ⇓ [5,10]
Push 4 (Push 8 (Push 2 Nil))  ⇓ [2,8,32]
```

The last example first produces 2 and 16. Inserting 4 keeps 2 and passes 8 to meet 16. Keep 8 and put 32 into the empty column. In `Push 4`, a number has become part of an operation on a whole column.

### Put the cards back in the deck

Choose cards from 1 to 16. This time you can keep 3 and 6 together, but adding 12 makes a forbidden chain. The 3 divides 6 and the 6 divides 12. Avoid every such triple. Take any two of the five four-card hands in the previous section. Line up their cards by the odd number at the start of each doubling column.

| Starting card | 1 | 3 | 5 | 7 |
| --- | --- | --- | --- | --- |
| First hand | 4 | 6 | 5 | 7 |
| Second hand | 8 | 3 | 5 | 7 |
| Two pushes in each column | 4, 16 | 3, 12 | 5, 10 | 7, 14 |

Keep 9, 11, 13 and 15 as well. Each has a column of its own. That gives 12 cards, the most possible with two in each long column and one in each short one. We still need to check chains across columns. Here 3 divides 9, 12 and 15, but none of these can lead to another card. No other selected card starts a chain of three either.

Halve the second card in each long column. Reading across gives two hands, now 4, 3, 5, 7 and 8, 6, 5, 7. **We remember the two inputs in each column. We forget which cards arrived together.** The 25 ordered inputs produce exactly the 14 ways to keep 12 cards.

[Swap hands and recover the ordered pair](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-layers) · [Proof for arbitrary decks](../../research/divisor_layers.md)

## Which numbers have exactly eight coprime partners?

Write the numbers from 1 to 15. Cross out multiples of 3, then multiples of 5. What remains?

```text
1  2  4  7  8  11  13  14
```

Each of these numbers has only one positive factor in common with 15, namely 1. Two such numbers are **coprime**. Write φ(n) for the number of partners coprime to n among 1 through n. This is Euler’s totient. We just found φ(15) = 8. Given only 8, how can we recover 15 and every other answer?

### Give the symbols a job

Prepare four cells for answers with counts 1, 2, 4 and 8. Start with the number 1. It is coprime to itself, so it belongs in the first cell. Process the primes 2, 3 and 5 in turn. Each row reads only the previous row.

Use 0 = K I, 1 = I, 2 = N 1 and so on. Here `N` takes one more step, `Add` adds and `B` multiplies two iteration counts. Brackets name the inputs in order. Each definition expands to S and K.

```text
I   := S K K
B   := S (K S) K
N   := S B
Add := B S (B B)

Two := [a m x f h] f ([b c d e] h
           (a b (m x b))
           (a (a c (m x c)) (m (m x x) b))
           (a (a (a d (m x d)) (m (m x x) c))
              (m (m x (m x x)) b))
           (a (a (a (a e (m x e)) (m (m x x) d))
                 (m (m x (m x x)) c))
              (m (m x (m x (m x x))) b)))
Three := [a m x f h] f ([b c d e] h
           b (a c (m x b)) (a d (m x c)) (a e (m x d)))
Five  := [a m x f h] f ([b c d e] h
           b c (a d (m x b)) (a e (m x c)))

Grid := [a m z u x y w]
           Five a m w (Three a m y (Two a m x ([h] h u z z z)))
Last := [b c d e] e
```

Start with the shortest update, `Five`. The letters b, c, d and e stand for the four old cells. The last cell becomes `a e (m x c)`. Keep e and also combine the contents of the second cell c with the label x for 5. Use a to merge alternatives and m to combine labels. Why the second cell? Since φ(5) = 4, the earlier number must contribute 8 ÷ 4 = 2.

### Fill the cells by hand

For a prime q, only q itself is crossed out among 1 through q. That leaves q−1. Up to q² we cross out one in every q, leaving q(q−1). Each extra factor of q multiplies that count by q.

When two coprime numbers multiply, their counts multiply too. For 3 and 5, put each number from 1 through 15 in a grid. Its remainder on division by 3 gives the row, and its remainder on division by 5 gives the column. Two distinct numbers in one cell would differ by a multiple of both 3 and 5, at least 15. So every cell gets exactly one number. Cross out the row and column for remainder zero. This leaves 2 × 4 cells. The same reasoning works for any coprime pair.

Every prime factor q contributes a factor q−1 to the count, so q−1 must divide 8. Add 1 to each of 1, 2, 4 and 8. We get 2, 3, 5 and 9. Only the first three are prime.

| Primes allowed so far | φ = 1 | φ = 2 | φ = 4 | φ = 8 |
| --- | --- | --- | --- | --- |
| None | 1 | — | — | — |
| 2 | 1, 2 | 4 | 8 | 16 |
| 2, 3 | 1, 2 | 3, 4, 6 | 8, 12 | 16, 24 |
| 2, 3, 5 | 1, 2 | 3, 4, 6 | 5, 8, 10, 12 | 15, 16, 20, 24, 30 |

Look at the first cell. Since 2 contributes a factor of 1, keep both 1 and 2. At the last step, multiply 3, 4 and 6 from the second cell of the previous row by 5. We gain 15, 20 and 30. Together with 16 and 24, these give all the answers.

### Change the labels to change the question

The first four inputs to `Grid` say how to merge alternatives, how to combine labels, what goes in an empty cell and what starts the first cell. The next three label 2, 3 and 5 in order. The final input `Last` reads just the last cell.

```text
Grid Add B 0 1  1 1 1  Last ⇓ 5
Grid Add B 0 1  2 3 5  Last ⇓ 105

Grid Add B 0 1  1 1 0  Last ⇓ 2
Grid Add B 0 1  2 3 0  Last ⇓ 40
```

With every prime labelled 1, each answer contributes 1, giving a count of 5. With each prime labelled by itself, the answers add up to 105. Change the label for 5 to zero and every multiple of 5 contributes zero. This leaves 16 and 24, with sum 40.

Replace `Last` with three other readers. Can you check each sum against the first three cells of the final row?

```text
Grid Add B 0 1  2 3 5  ([b c d e] b) ⇓ 3
Grid Add B 0 1  2 3 5  ([b c d e] c) ⇓ 13
Grid Add B 0 1  2 3 5  ([b c d e] d) ⇓ 35
```

### Hand over the answers one at a time

Wrap each number in a list of one item. `Union` joins two lists. `Cross B` takes one item from each side and hands the reader the product for every possible pair.

```text
Empty  := [h z] z
Single := [x h z] h x z
Union  := [u v h z] u h (v h z)
Cross  := [m u v h z] u ([x r] v ([y w] h (m x y) w) r) z

All := Grid Union (Cross B) Empty (Single 1)
            (Single 2) (Single 3) (Single 5) Last

All ([v r] N r)     0 ⇓ 5
All ([v r] Add v r) 0 ⇓ 105
```

The list `All` can itself take part in a calculation. It supplies an item v and the result r of processing the rest. The first reader adds one to r. The second adds v to r. Again we get 5 and 105. This time both readers receive the entire list.

**Try it.** Change the target to 14. To supply a factor of 7, could a prime q have q−1 equal to 7 or 14? Could a second copy of 7 help? That would also bring in 7−1 = 6, which does not divide 14. Ruling out both sources proves that the empty list is complete.

[Choose the allowed primes](https://tertiozhang.github.io/algebra-in-sk/#numbers/inverse-totients) · [Generate the terms](../../research/inverse_totients.py) · [A larger example](../../research/inverse_totients.md)

## Why can a longer perimeter give fewer triangles?

Take three sticks of positive whole-number lengths. Their sum is the **perimeter**. Rearranging the same sticks gives the same triangle, so list the lengths from shortest to longest as (a, b, c). The two shorter lengths must add up to more than the longest. Equality would leave all three sticks on a straight line.

### Three moves that replace trial and error

Start all three lengths at zero. Call this `Origin`. Brackets name the inputs in order. The triple hands its three numbers to a reader h. The reader can choose one number or pass all three to the next move. Here `N` adds one, `Add` adds two numbers and `B` multiplies iteration counts. We write 0 for K I, 1 for I, 2 for N 1 and so on.

```text
I      := S K K
B      := S (K S) K
N      := S B
Add    := B S (B B)
Origin := [h] h 0 0 0

R := [t h] t ([x y z] h x (N y) (N z))
D := [t h] t ([x y z] h (N x) (N y) (N (N z)))
E := [t h] t ([x y z] h (N x) (N y) (N z))

E (D (R Origin)) ([x y z] x) ⇓ 2
E (D (R Origin)) ([x y z] y) ⇓ 3
E (D (R Origin)) ([x y z] z) ⇓ 4
```

Read the last three lines from the inside out. R adds one to the last two lengths. D adds 1, 1 and 2 respectively. E adds one to every length.

```text
(0, 0, 0) → R → (0, 1, 1) → D → (1, 2, 3) → E → (2, 3, 4)
```

The first two steps prepare the lengths. The last one makes a triangle. **Do R any number of times, then D any number of times, then E at least once.** Why does this generate every triangle exactly once? We can read the number of each move straight from the result.

| Move | Perimeter gained | How many times? | For (2, 3, 4) |
| --- | --- | --- | --- |
| R | 2 | Middle minus shortest, b − a | 1 |
| D | 4 | Longest minus middle, c − b | 1 |
| E | 3 | How much the shorter two exceed the longest, a + b − c | 1 |

Each move increases just its own count by one. The third count must be positive for the sticks to close up. Now we only have to build the perimeter out of 2s, 4s and 3s.

### Let the perimeter run the calculation

Set out three rows. The first admits only R, a jump of 2. The second also admits D, a jump of 4. The last requires at least one E, a jump of 3. Keep 2 + 4 + 3 = 9 cells in all.

```text
Start := [z u h] h u z z z z z z z z
Take  := [x y b c f g i j l] i
Step  := [a r d e t h] t ([x y b c f g i j l]
            ([v] h y (r x) c f g v j l (e (a v i)))
            (a x (d b)))
Run   := [n a r d e z u] n (Step a r d e) (Start z u) Take
Count := [n] Run n Add I I I 0 1
Stop  := K 0

Count 9  ⇓ 3
Count 10 ⇓ 2
Count 11 ⇓ 4
Run 9  Add Stop I I 0 1 ⇓ 1
Run 11 Add I Stop I 0 1 ⇓ 2
```

Read the inputs inside `Step` in three groups, `x y`, `b c f g` and `i j l`. Each step shifts each row one cell to the left and fills its right end.

- Append `r x` to the first row by applying R to its old first cell.
- Append `v = a x (d b)` to the second. Either we used no D or we just added the final D. The operation a merges the alternatives.
- Append `e (a v i)` to the third. Give v its first E, or give i another E.

The first row begins at perimeter 0. The four empty cells in the second row initially stand for perimeters −4 through −1. The third starts with three empty cells for 0, 1 and 2. After n steps, `Take` reads the answer for n from that third row. To count solutions, use I for each move. Extending each solution leaves the number of solutions unchanged. Replace one move with `Stop` and every solution using that move contributes zero.

### Line up the answers for 9, 10 and 11

| Perimeter 9 | Perimeter 10 | Perimeter 11 |
| --- | --- | --- |
| (1, 4, 4) | (2, 4, 4) | (2, 4, 5) |
| (2, 3, 4) | (3, 3, 4) | (3, 3, 5) |
| (3, 3, 3) ends here | | |
| | | (1, 5, 5) starts here |
| | | (3, 4, 4) starts here |

From the middle column go left by shortening the shortest stick by one. Go right by lengthening the longest by one. Both moves decrease a + b − c by one. This quantity is the perimeter minus twice the longest side, so it starts out positive and even. We have at least two units to spare.

The unmatched triangles on the left have equal shorter sides. They used no R. Those on the right have equal longer sides. They used no D. That is why the two calls with `Stop` return 1 and 2.

### Ask the same table for the sides

```text
Empty  := [h z] z
Single := [x h z] h x z
Union  := [u v h z] u h (v h z)
Lift   := [p f h z] f ([x r] h (p x) r) z

Triangles := [n] Run n Union (Lift R) (Lift D) (Lift E)
                     Empty (Single Origin)

Triangles 9 ([v r] N r) 0 ⇓ 3
Triangles 9 ([v r] Add (v ([x y z] x)) r) 0 ⇓ 6
```

`Empty` is an empty list. `Single` wraps one item in a list and `Union` joins two lists. `Lift R` turns a move on one triple into a move on every triple in a list. What do the last two readers do? One counts three triples. The other adds their shortest sides to get 1 + 2 + 3 = 6.

### Can we predict the next count from odd and even alone?

For a starting perimeter of at least 3, two consecutive exact counts tell us where we started. For example, 3 followed by 2 pins down perimeter 9. Now replace every even count by 0 and every odd count by 1.

| Starting perimeter | First seven | Eighth | Ninth |
| --- | --- | --- | --- |
| 19 | 0 0 0 0 0 0 0 | 0 | 1 |
| 20 | 0 0 0 0 0 0 0 | 1 | 0 |

After seven readings, we still cannot tell these cases apart. With eight readings we can predict the ninth. Here `Rem` takes the remainder after division. The first input t is one less than the divisor. Supply the eight readings from oldest to newest.

```text
W    := S (S I (K K)) I
Fill := S (S (K S) (S B (K N))) (K W)
Rem  := [n m] m Fill (K (n (S I (K (m K I K))) (m K I K))) 0

Predict := [t x y z b c d e f]
    Rem (N (Add b (Add c (Add c (Add d (B t (Add x (Add y f)))))))) (N t)

Predict 1  0 0 0 0 0 0 0 0 ⇓ 1
Predict 1  0 0 0 0 0 0 0 1 ⇓ 0
Predict 2  0 0 0 1 0 1 1 2 ⇓ 1
```

Try the first line by hand. Write 1 and add readings 4, 5, 5 and 6, using the fifth twice. Subtract readings 1, 2 and 8, then take the remainder. The SK term replaces subtraction with adding t copies, which changes the result by a whole multiple of the divisor. All the readings in the first line are zero, so 1 remains. In the next line the final 1 cancels it.

This works for every integer divisor greater than 1. Why eight? Our moves of lengths 2, 4 and 3 use nine cells between them. A constant 1 in the prediction rule lets us work with just eight earlier readings. The seven-reading ambiguity also returns for every divisor. See the [proof](../../research/triangle_paths.md) for both claims.

[Walk along the triangles](https://tertiozhang.github.io/algebra-in-sk/#numbers/triangle-paths) · [Run the experiment](../../research/triangle_paths.py) · [中文记录](../../研究日志.md#triangle-paths)

## Can a triangle fit the grid when no side can lie flat?

Take three sticks of lengths 5, 29 and 30. Can all three corners land on intersections of a square grid with unit spacing? We will first make operations that move us across the paper.

### Keep four natural numbers for a point

Starting at the origin, count steps east, north, west and south in that order. Opposite steps cancel. `Quad a b c d` arrives at (a − c, b − d). The coordinates say how far right and how far up we went. A negative number means the opposite direction.

As before, use 0 = K I, 1 = I, 2 = N 1 and so on. A adds two counts and B multiplies them. Brackets name the inputs in order.

```text
I      := S K K
B      := S (K S) K
N      := S B
A      := B S (B B)
Quad   := [a b c d h] h a b c d
East   := [a b c d] a
North  := [a b c d] b
West   := [a b c d] c
South  := [a b c d] d
Turn   := [u h] u ([a b c d] h d a b c)
Mirror := [u h] u ([a b c d] h a d c b)
Zero   := Quad 0 0 0 0
One    := Quad 1 0 0 0

Turn One North ⇓ 1
Turn (Turn One) West ⇓ 1
Mirror (Turn One) South ⇓ 1
```

`Turn` rotates the route a quarter turn to the left. A step east becomes a step north. `Mirror` exchanges north and south.

### Let a point act on another point

To add points, join their routes. For multiplication, let the first point direct the second. For every east step of the first route, travel the second route once. For every north step, travel a copy turned left. For west and south, turn the copy twice and three times respectively. Add all the results. The first line of sums inside `Mul` collects the contributions heading east.

```text
Plus := [u v h] u ([a b c d] v ([p q r x] h
    (A a p) (A b q) (A c r) (A d x)))

Mul := [u v h] u ([a b c d] v ([p q r x] h
    (A (B a p) (A (B b x) (A (B c r) (B d q))))
    (A (B a q) (A (B b p) (A (B c x) (B d r))))
    (A (B a r) (A (B b q) (A (B c p) (B d x))))
    (A (B a x) (A (B b r) (A (B c q) (B d p))))))

Mul (Turn One) (Quad 3 4 0 0) North ⇓ 3
Mul (Turn One) (Quad 3 4 0 0) West  ⇓ 4

RoundTrip := Plus One (Turn (Turn One))

RoundTrip East ⇓ 1
RoundTrip West ⇓ 1
Zero East      ⇓ 0
```

Putting the point (0,1) in the first slot of `Mul` has the effect of `Turn`. It sends (3,4) to (−4,3). In general (a,b) acts on (x,y) by producing (ax − by, ay + bx). Integer pairs with these two operations are called **Gaussian integers**.

`RoundTrip` goes east and then west. It ends at the same point as `Zero`, yet the two give different east counts. In geometry we compare the endpoint. The coordinate formulas show that replacing a route by any other route to the same point preserves the endpoints of both sums and products.

### Recover a triangle in four steps

The three sticks enclose area 72. Check it using half the perimeter, 32. We have 32 × (32 − 5) × (32 − 29) × (32 − 30) = 72². Area is half the base times the height. The three possible heights are 144 ÷ 5, 144 ÷ 29 and 144 ÷ 30. None is an integer, but a horizontal base would require a whole number of vertical steps. We need a tilted triangle.

Fix one vertex O at the origin. Call the other two U and V, with lengths OU, OV and UV equal to 5, 29 and 30. We already have two pieces of information.

- The squared length OU² is 25.
- Reflect U across the horizontal axis, then multiply by V. The first coordinate of the result is (25 + 29² − 30²) ÷ 2 = −17. The second is twice the area, 144. We take the smaller turn from U to V to be counterclockwise.

Divide (25,0) by (−17,144) with remainder. As in ordinary long division, continue with the divisor and remainder. Round both coordinates of the quotient to nearby integers. Check each row by multiplying the divisor by the quotient and adding the remainder.

| Dividend | Divisor | Quotient | Remainder |
| --- | --- | --- | --- |
| (25,0) | (−17,144) | (0,0) | (25,0) |
| (−17,144) | (25,0) | (−1,6) | (8,−6) |
| (25,0) | (8,−6) | (2,2) | (−3,−4) |
| (8,−6) | (−3,−4) | (0,2) | (0,0) |

Keep just the quotients and read them from the bottom up. The last nonzero remainder is a common factor. Divide it out and we can start at `Seed` with (1,0) and (0,0). Each `Back` replaces a pair of points (u,v) by (quotient × u + v, u).

```text
Pair  := [a b h] h a b
Left  := [u v] u
Right := [u v] v
Seed  := Pair One Zero
Back  := [q t h] t ([u v] h (Plus (Mul q u) v) u)
Place := [w t h] t ([u v] h (Mul w u) (Mul w v))

First  := Back (Quad 0 2 0 0) Seed
Second := Back (Quad 2 2 0 0) First
Third  := Back (Quad 0 6 1 0) Second
Frame  := Back Zero Third

Frame Left  East  ⇓ 1
Frame Left  North ⇓ 4
Frame Left  West  ⇓ 4
Frame Left  South ⇓ 0
Frame Right East  ⇓ 4
Frame Right North ⇓ 8
Frame Right West  ⇓ 25
Frame Right South ⇓ 28
```

U lands at (1 − 4, 4 − 0) = (−3,4). V lands at (4 − 25, 8 − 28) = (−21,−20). Both are grid points.

### Check the first calculation with a second one

Copy the eight counts exactly as read, before cancelling anything. `Square` multiplies a reflected point by the original to obtain (x² + y², 0). `Check` hands four results to its reader. The first three are the squared lengths OU², OV² and UV². The fourth is the reflected U times V. The first direction after `Data` selects one of those results. The final direction reads a counter inside it.

```text
Square := [u] Mul (Mirror u) u
Check  := [t h] t ([u v] h
    (Square u) (Square v)
    (Square (Plus u (Turn (Turn v)))) (Mul (Mirror u) v))
Data := Pair (Quad 1 4 4 0) (Quad 4 8 25 28)

Check Data East  East  ⇓ 33
Check Data East  West  ⇓ 8
Check Data North East  ⇓ 1489
Check Data North West  ⇓ 648
Check Data West  East  ⇓ 1828
Check Data West  West  ⇓ 928
Check Data South North ⇓ 220
Check Data South South ⇓ 76
```

| Measurement | After cancellation |
| --- | --- |
| OU² | 33 − 8 = 25 = 5² |
| OV² | 1489 − 648 = 841 = 29² |
| UV² | 1828 − 928 = 900 = 30² |
| Twice the area | 220 − 76 = 144 |

### Does it still fit when enlarged?

Multiply all three **squared lengths** by 5. Multiplying both points by (1,2) does the job because 1² + 2² = 5. Multiplication by (2,1) also works. Try reading the new horizontal coordinate of U.

```text
Place (Quad 1 2 0 0) Frame Left East ⇓ 1
Place (Quad 1 2 0 0) Frame Left West ⇓ 12
Place (Quad 2 1 0 0) Frame Left East ⇓ 2
Place (Quad 2 1 0 0) Frame Left West ⇓ 12
```

The first gives 1 − 12 = −11, the second 2 − 12 = −10. These are different placements. We keep the vertex labels and the orientation fixed, counting rotations of the whole grid by multiples of a quarter turn as the same placement.

What if the multiplier is 3? The only squares smaller than 3 are 0 and 1. No two of them add up to 3. Here that rules out every placement. In general, **if the three squared lengths are integers and the area is rational, a placement exists exactly when the greatest common divisor of those squared lengths is a sum of two integer squares.** The [proof](../../research/heron_grid.md) explains why this accounts for every placement.

[Try the grid](https://tertiozhang.github.io/algebra-in-sk/#numbers/heron-grid) · [Run the calculation](../../research/heron_grid.py) · [中文记录](../../研究日志.md#heron-grid)

## Can one operation draw a line and find an intersection?

Draw a clock with seven ticks numbered 0 through 6. After 6 comes 0 again. Put a star at 0, 1 and 3. Those three stars will define seven lines.

### Does a point lie on a line?

A number takes an action and a starting value, then repeats the action that many times. As before, `[a b] ...` abbreviates a recipe for removing the letters and leaving only S and K. The operation `N` adds one.

```text
I    := S K K
B    := S (K S) K
N    := S B
Yes  := K
No   := K I
Head := [a b c d e f g] a
Turn := [u h] u ([a b c d e f g] h b c d e f g a)
Mask := [h] h Yes Yes No Yes No No No
On   := [x i] x Turn (i Turn Mask) Head
```

`Mask` hands seven entries to a reader h. A star is `Yes` and a blank is `No`. The reader `Head` takes the first entry. Each `Turn` moves the first entry to the end.

| Expression | Seven entries from left to right |
| --- | --- |
| `Mask` | ★ ★ · ★ · · · |
| `5 Turn Mask` | · · ★ ★ · ★ · |
| `2 Turn (5 Turn Mask)` | ★ ★ · ★ · · · |

**Is point 2 on line 5?** In `On 2 5` we turn five times, then twice more. That makes one full lap. The first entry is a star, so the answer is `Yes`. Point 5 also lies on this line. Five plus five takes us one lap and three ticks forward, to another star. Here a line is a set of points. The clock gives us their labels.

### Look for a number in both rows

List the lines through point 2. The rule above gives 1, 5 and 6. For point 5 it gives 2, 3 and 5. Only **5** occurs in both rows. That is the line through both points.

Wrap each label so that an answer can go straight into the next calculation. The expression `Tag 2` means a list containing just 2.

```text
Tag    := [x h z] h x z
Take   := [x y h r i] On x i (On y i (h i) I) I (r (N i))
Common := [x y h z] 7 (Take x y h) (K z) 0
Cross  := [a b h z] a ([x u] b ([y w] Common x y h w) u) z
```

Try every label i from 0 through 6. When both `On` tests pick the left choice, `Take` uses h to put i in front of the remaining answers. If either picks the right choice, `I` passes those answers through unchanged. The expression `r (N i)` continues at the next label. After seven tests, `K z` supplies the empty tail z. The operation `Cross` opens the two lists and gives each pair of labels to `Common`. Start with a single item in each list.

Read `⇓` as “gives this list.” Each row starts from the expression on its left.

```text
Cross (Tag 2) (Tag 5) ⇓ [5]
Cross (Tag 2) (Tag 6) ⇓ [1]
Cross (Tag 5) (Tag 1) ⇓ [2]

Cross (Cross (Tag 2) (Tag 5)) (Cross (Tag 2) (Tag 6)) ⇓ [2]
```

The first line joins points 2 and 5. The second joins 2 and 6. **Give the line numbers to the very same expression and it recovers point 2.** The reason is as simple as addition. Point plus line and line plus point land on the same tick. In the last row, the two inner calls pass their results directly to the outer one.

### What if we draw the same line twice?

```text
Cross (Tag 0) (Tag 1) ⇓ [0]
Cross (Tag 0) (Tag 3) ⇓ [0]
Cross (Tag 0) (Tag 0) ⇓ [0, 1, 3]

Cross (Cross (Tag 0) (Tag 1)) (Cross (Tag 0) (Tag 3)) ⇓ [0, 1, 3]
```

All three points, 0, 1 and 3, lie on line 0. Two copies of that line share all three points. Keeping only the first answer would hide this fact.

**Why mark 0, 1 and 3?** Count only forward steps. From 0 to 1 takes one, 1 to 3 takes two and 0 to 3 takes three. Exchange the start and end of each trip and the counts become six, five and four. Every nonzero distance occurs exactly once. Given two different points, count the steps from the first to the second. Find the unique pair of stars that far apart in that direction. Slide both points forward together until they match those stars. The number of steps you slid is the unique line label.

[Try it on the dial](https://tertiozhang.github.io/algebra-in-sk/#numbers/cyclic-plane) · [Run the experiment](../../research/cyclic_plane.py) · [Why seven such stars cannot fit on 43 ticks](../../research/cyclic_plane.md)

## Can seven totals reveal seven piles?

Use the seven points and seven lines from the last section. Put a pile of stones at each point. A pile may be empty. You cannot see the piles, but each line tells you the sum of the three piles on it. Can you put every stone back in the right place?

### Do the same thing twice

`A` adds two numbers, `Tri` adds three, and `Vec` hands seven numbers together to a reader h. Put the piles in order from point 0 to point 6. Line 0 passes through points 0, 1 and 3, so the first entry is `Tri a b d`.

```text
I     := S K K
B     := S (K S) K
A     := B S (B B)
Tri   := [a b c] A a (A b c)
Vec   := [a b c d e f g h] h a b c d e f g
Sweep := [u h] u ([a b c d e f g] h
    (Tri a b d) (Tri a c g) (Tri b f g) (Tri a e f)
    (Tri d e g) (Tri c d f) (Tri b c e))

One   := Vec 1 0 0 0 0 0 0
Three := Vec 0 0 1 1 1 0 0

Sweep One           ⇓ [1, 1, 0, 1, 0, 0, 0]
Sweep Three         ⇓ [1, 1, 0, 1, 2, 2, 2]
Sweep (Sweep Three) ⇓ [3, 3, 5, 5, 5, 3, 3]
```

Check the first result by hand. With a single stone at point 0, only lines 0, 1 and 3 report a stone. Now put one stone at each of points 2, 3 and 4 instead. The last three lines each report two stones.

**Why apply `Sweep` again?** Look at position 2 on the second pass. It adds the readings of the three lines through point 2. Each stone at point 2 has now been counted three times. Every other point shares exactly one line with point 2, so every other stone has been counted once. This works at every point.

> Each number on the second pass equals the total number of stones plus twice the size of its own pile.

### How many stones are there?

Add the seven readings from the first pass. Each stone lies on three lines, so we counted it three times. For `Three` the readings add up to 9, so there are 3 stones. Position 2 on the second pass gives 5. Subtract 3 to get 2, then halve it. There is one stone at point 2.

Recall `P` from [stepping back](#why-remember-anything-to-step-back) and `DivMod` from [packing bags](#how-many-full-bags). The expression `b P a` takes b steps back from a. A final `K` selects the quotient. With genuine line totals, each subtraction has enough to take away and each division comes out exactly.

```text
Sum    := [u] u ([a b c d e f g] Tri (Tri a b c) (Tri d e f) g)
Total  := [u] DivMod (Sum u) 3 K
Half   := [a b] DivMod (b P a) 2 K
Remove := [t u h] u ([a b c d e f g] h
    (Half a t) (Half b t) (Half c t) (Half d t)
    (Half e t) (Half f t) (Half g t))
Exact  := [z] Remove (Total z) (Sweep z)

Exact (Sweep Three) ⇓ [0, 0, 1, 1, 1, 0, 0]
```

### What disappears when we keep only odd and even?

Replace each total by the [remainder after grouping](#eight-beans-in-groups-of-three). In groups of two, an even number gives 0 and an odd number gives 1.

```text
Mod := [m u h] u ([a b c d e f g] h
    (Rem a m) (Rem b m) (Rem c m) (Rem d m)
    (Rem e m) (Rem f m) (Rem g m))

Mod 2 (Sweep One)   ⇓ [1, 1, 0, 1, 0, 0, 0]
Mod 2 (Sweep Three) ⇓ [1, 1, 0, 1, 0, 0, 0]
```

**One stone and three stones give exactly the same answers.** Four positions changed between these two layouts. The unchanged points 1, 5 and 6 form a line. Nothing on that line changed. Every other line has exactly two changed positions, so its sum stays odd or stays even.

### Still only seven questions

Ask about points 0, 1 and 2 directly. Then ask for lines 0, 1, 6 and 5. Keep using remainders.

```text
Mix := [u h] u ([a b c d e f g] h a b c
    (Tri a b d) (Tri a c g) (Tri b c e) (Tri c d f))

Mod 2 (Mix One)   ⇓ [1, 0, 0, 1, 1, 0, 0]
Mod 2 (Mix Three) ⇓ [0, 0, 1, 1, 1, 0, 0]
```

Recover point 3 from the second row. Line 0 reports 1. Points 0 and 1 are empty, so point 3 has one stone. Now line 5, which contains points 2, 3 and 5, has only one unknown pile left. The same order works with any group size m of at least two, provided each pile has between 0 and m−1 stones.

| Read line | Known points | Recover |
| --- | --- | --- |
| 0 | 0 and 1 | Point 3 |
| 1 | 0 and 2 | Point 6 |
| 6 | 1 and 2 | Point 4 |
| 5 | 2 and 3 | Point 5 |

With remainders you may have to take 1 away from 0. For groups of three, one step back from 0 lands on 2. Going back one step is the same as going forward two. For group size m, subtracting a number has the same effect as adding it m−1 times. The operation `Diff` does the addition. At the end, `Mod` takes the remainders. Here `B` multiplies two numbers.

Below, a through g receive the three point readings followed by the four line readings. Point 5 depends on point 3. Substituting the expression for point 3 gives g + a + b − c − d.

```text
Diff    := [m x y] A x (B (P m) y)
Lift    := [m u h] u ([a b c d e f g] h a b c
    (Diff m d (A a b))
    (Diff m f (A b c))
    (Diff m (Tri a b g) (A c d))
    (Diff m e (A a c)))
Restore := [m u] Mod m (Lift m u)

Restore 2 (Mod 2 (Mix One))   ⇓ [1, 0, 0, 0, 0, 0, 0]
Restore 2 (Mod 2 (Mix Three)) ⇓ [0, 0, 1, 1, 1, 0, 0]

More := Vec 2 1 0 2 1 2 1

Mod 3 (Mix More)             ⇓ [2, 1, 0, 2, 0, 2, 1]
Restore 3 (Mod 3 (Mix More)) ⇓ [2, 1, 0, 2, 1, 2, 1]
```

**Could we get away with changing only two questions?** Draw the line through the two points you ask about. At each point off that line, switch 0 to 1 or 1 to 0. Both point readings stay the same. So does the parity of every line. Even keeping all seven line readings would leave the layouts indistinguishable. A plan that works for every group size therefore needs at least three direct point readings.

[Change a pile](https://tertiozhang.github.io/algebra-in-sk/#numbers/line-sums) · [Run the experiment](../../research/line_sums.py) · [Find all the working plans](../../research/line_sums.md)

<a id="gap-sums"></a>

## When can you swap two cards for two others?

```text
I := S K K       B := S (K S) K
1 := I           N := S B          2 := N 1     3 := N 2    …
A := B S (B B)   m + n := A m n

A z (A y x) f u  →*  z f (y f (x f u))
A (A z y) x f u  →*  z f (y f (x f u))
```

Start at `u`. Do the action `f` first `x` times, then `y` times, then `z` times. You can group either two neighboring runs together. This is **associativity of addition**. Let's use it in a card game.

Lay out a row of cards. Pick each card at most once. The positions of any two picks must differ by 11 or by at least 13. On each new card write the smallest positive number you cannot yet make.

No two of the first 11 cards can go together, so they read 1 through 11. Card 12 reads 12. Now cards 1 and 12 can go together, making 13. So card 13 reads **14**.

| Position | 2 | 14 | 15 | 26 | 27 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Number on card | 2 | 15 | 17 | 106 | 121 |

Cards 26 and 15 are 11 places apart. Cards 27 and 2 are 25 places apart. Both pairs are legal.

```text
106 + 17  =  106 + (15 + 2)  =  123
121 +  2  =  (106 + 15) + 2  =  123
```

Substitute `z = 106`, `y = 15` and `x = 2` in the SK expressions. Each takes 632 steps and applies `f` 123 times. **The expansion only checks the value.** Picking cards 26, 14 and 2 together would break the rule because a distance of 12 is forbidden!

[Switch pairs](https://tertiozhang.github.io/algebra-in-sk/#numbers/gap-sums) · [Replay](../../research/gap_sums.py) · [How common are repeats?](../../research/gap_sums.md)

<a id="gap-limits"></a>

## Can small swaps reach every representation?

```text
I := S K K       B := S (K S) K
1 := I           N := S B          2 := N 1     3 := N 2    …
A := B S (B B)   m + n := A m n

A b (A (A m p) q) f u   →*   b f (m f (p f (q f u)))
A (A b m) (A p q) f u   →*   b f (m f (p f (q f u)))
```

The previous example grouped three runs of an action. Here we group four runs in two ways. Each takes 39 steps to reach the same expression. This lets us collect the extra amounts from two separate calculations.

Try a new rule. The distance between any two picks must be 6 or at least 9. Keep writing the smallest positive number you cannot make. The row starts with 1, 2, 3, 4, 5, 6, 7, 9. Why skip 8? Cards 1 and 7 already make it.

Can the first 23 cards make 219? The largest pick can be at most card 23, the next at most card 17, then 11 and 5. Card 23 reads 148. The other three give 48 + 14 + 5, or 67.

```text
219 = 148 + ((67 + 3) + 1)
    = (148 + 67) + (3 + 1)
    = 215 + 4
```

Adding 3 to 67 gives the value 70 on card 19. Adding 1 more gives the sum 32 + 39 on cards 15 and 16. Substituting the four numbers above takes 1,122 steps per side to read 219. Regrouping shows that even the best selection falls short by 4. The proof carries earlier differences forward in this way.

**Return to distances of 11 or at least 13.** Here are all the legal ways to make one particular number.

| Positions | Values |
| --- | --- |
| 48, 59, 70 | 2823 + 15031 + 79239 = 97093 |
| 6, 19, 35, 51, 71 | 6 + 35 + 397 + 4473 + 92182 = 97093 |

If a swap may bring in at most two cards, the first row is stuck. The two rows share no cards, and there is no third row to go through. For any fixed allowance, examples farther along the row eventually defeat it. This restriction requires a legal card selection of the same value after every move. Intermediate SK expressions have more freedom.

[Recurrence proof](../../research/gap_recurrences.md) · [Why small swaps fail](../../research/gap_triples.md) · [Checks](../../research/gap_obstructions.py)

<a id="gap-memory"></a>

## What must you remember halfway through?

```text
I := S K K      B := S (K S) K
1 := I          N := S B        2 := N 1     3 := N 2    …
A := B S (B B)  m + n := A m n

A 8 (A 288 9589) f x  →*  8 f (288 f (9589 f x))
```

The last line applies `f` a total of 9885 times. Use the same cards as before. Positions must differ by 11 or at least 13. Cards 56, 33 and 8 read 9589, 288 and 8. Picking those cards gives the calculation above.

Read from high positions to low ones. Stop just after position 9. The target is always 9885. How should you finish each row?

| Positions already picked | Sum so far | Pick 8 | Pick 5 | Stop |
| --- | ---: | ---: | ---: | ---: |
| 56, 33 | 9877 | **9885** | 9882 | 9877 |
| 55, 44, 24 | 9880 | 9888 | **9885** | 9880 |
| 56, 32, 21 | 9885 | 9893 | 9890 | **9885** |

All nine combinations are legal. Suppose a machine remembers exactly the same thing after the first two beginnings. Give it the same ending, “pick 8”. It must give the same answer both times. Yet the first sum is right and the second is 3 too large. Any two rows have this problem.

The machine must distinguish at least three situations. Remembering “8 left, 5 left, 0 left” suffices for these three rows. Read the columns instead and you get the same obstacle when starting at the low end.

What happens as the row grows? For these weights, a machine that reads once from end to end and must always answer correctly needs a number of bits growing linearly with the row length in the worst case. We can still use the same short SK expression for addition. **A fixed program can need more and more memory as it runs.**

[The memory proof](../../research/gap_memory.md) · [Replay all nine combinations](../../research/gap_memory.py)

<a id="sk-choices"></a>

## Let two SK terms decide which cards go together

```text
I := S K K                  D := K (S K)
Skip := S (S I (K K)) (K (S K))
Take := S I (K D)

Skip x  →*  x K (S K)
Take x  →*  x D
```

Start with `S K` and `K`. At each position apply `Skip` to both terms or `Take` to both. Reduce each side until no more steps are possible. Keep going while the two results differ. Reject the selection as soon as they coincide.

Try taking the first two cards.

```text
Take (Take (S K))  →*  S K D D  →  K D (D D)  →  D
Take (Take K)      →*  K D D    →  D
```

Both sides become `D`. The same future instructions cannot separate identical terms. Skipping any number of cards before these two picks changes nothing because `Skip` fixes both starting terms.

**What if you take a card and then skip one?** With these terms the two sides will stay distinct whatever you do afterwards. Only the first two picks must be apart. The search also found a different pair of instructions that bans neighbors everywhere.

Both rules start with 1. Each new card carries the smallest positive number still missing from the earlier sums. Both rows read 1, 2, 3, 5, 8, 13, …

| Make 9 | No neighbors anywhere | Only the first two picks must be apart |
| --- | --- | --- |
| Cards 1 and 5, giving 1 + 8 | Yes | Yes |
| Cards 1, 3 and 4, giving 1 + 3 + 5 | No | Yes |

In the second column of answers, removing card 1 makes the choice illegal. Why? Cards 3 and 4 are now the first two picks.

**Why does the next card still read 13?** Without 8 the first four cards total only 11. With 8 you still need 5. Taking 5 directly makes the first two picks neighbors. Taking 2 + 3 does the same. The original choices cover 0 through 12, and the extra choices still cannot fill 13.

[Pick cards](https://tertiozhang.github.io/algebra-in-sk/#numbers/sk-choices) · [Proof for every length](../../research/sk_choices.md) · [Search](../../research/sk_choices.py)

<a id="choice-depth"></a>

## Can an extra pick save a selection?

```text
Left := K K          Right := K S
Skip x := K (x K)    Take x := x S (S K)
H := S K (S K)       J := S (S K)

Take (Take Left)   →* H
Take (Take Right)  →* J

H x y  →*  x y
J x y  →*  x y
```

This is rule 8. After two picks the parentheses on the two sides differ. Yet given any two inputs, both sides apply `x` to `y`.

If we compare the written forms, we may take the first two cards together. They make 1 + 2, so card 3 reads 4. If we compare what the terms do, they already agree. The second pick fails, so card 3 reads 3. Continuing gives 1, 2, 4, 7, 10, … under the first test and 1, 2, 3, 5, 8, … under the second. The starting terms and both instructions stayed fixed.

### Keep every existing pick

Return to the five rules with identical Fibonacci weights. Write 0 for Skip and 1 for Take. The word `0011` picks only cards 3 and 4. You may change zeros to ones and replay from the start. **Here the goal is legality. The sum may change.**

| Required picks | Rule A | Rules B, C, D | Rule E |
| --- | --- | ---: | ---: |
| `0011` | Impossible | Add 1 | Add 1 |
| `00110011` | Impossible | Add 1 | Add 2 |
| `001100110011` | Impossible | Add 1 | Add 3 |

Rule A always bans neighbors. Rule B only requires the first two picks to be apart, so adding card 1 suffices. Under E we can change `0011` to `1011`. Its four steps return to the starting state. The next block needs another extra pick. To rule out a different repair saving work later, we track every state a repair could reach.

Press **Try 0011 × 3**, change the rule, then press **Apply minimum repair** for one cheapest completion. **Compare rule 8** shows the two calculations at the start of this lesson.

[Try it](https://tertiozhang.github.io/algebra-in-sk/#numbers/sk-choices) · [Proofs and three Boolean tests](../../research/choice_depth.md)

<a id="choice-maps"></a>

## How many operations can hide behind one row of numbers?

```text
E_j = [x_0 … x_last] x_j
U_d = [z] z E_{d(0)} … E_{d(last)}
U_d E_j →* E_{d(j)}
```

Read 0 as skip and 1 as pick. In this hand-built rule, E selects an argument. Brackets expand by SK abstraction. Each state names a row and d is the skip or pick column. U uses the current row to select the next state. A second term stays at the rejection row. Stop when both terms agree.

Pick once and skip once to enter position 0. Here is what each complete instruction does on three positions.

| Instruction | From 0 | From 1 | From 2 |
|---|---|---|---|
| `0` rotate | 1 | 2 | 0 |
| `10` swap | 1 | 0 | 2 |
| `110` merge | 1 | 1 | 2 |
| `111` filter | reject | 1 | 2 |

Rotate once and filter. Only the path from 2 fails, since it just moved to 0. Later choices can reveal where we started. Now try the merge. Positions 0 and 1 both move to 1. No common continuation can tell them apart again.

These blocks generate all 27 maps on three positions, or 64 when individual starts may be rejected. The cards still read 1, 2, 3, 5, 8, … . Every selection without adjacent picks survives and the first two picks cannot be adjacent. Together these conditions fix the smallest missing positive sum at every step.

[Full SK definitions and proof for any number of positions](../../research/choice_maps.md)
