# A positive fraction as a program for two actions

The [Calkin–Wilf tree](https://www2.math.upenn.edu/~wilf/website/recounting.pdf) visits each positive rational once. The two transformations also generate a free monoid, as discussed by [Nathanson, pp. 3–4](https://arxiv.org/pdf/1406.2054). Here we implement the inverse traversal as a higher-order SK term. It accepts two actions and a starting value. No list of letters needs to pass through a host language.

## Terms and equality

Use the [numerals and arithmetic of the book](../book/en/natural-numbers.md), with successor N, addition A, predecessor P and three-way choice C. B g h z reduces to g (h z). [Bracket abstraction](clock_bit.py) compiles the definitions into closed terms. L and R are local names.

```text
Pair := [abh] h a b
One  := Pair 1 1
L    := [x] x ([ab] Pair a (A a b))
R    := [x] x ([ab] Pair (A a b) b)
```

Read a pair by giving it a handler that observes its two numerals. Restrict both entries to positive naturals. Pairs (a,b) and (c,d) represent the same rational exactly when ad = bc. The handler can distinguish (4,6) and (2,3), so equality of the raw pairs would give the wrong test here.

The moves send (a,b) to (a,a+b) and (a+b,b) respectively. Both commute with scaling by a positive integer. Any two equivalent pairs can be scaled to the very same pair by multiplying the first by d and the second by b. Hence both moves respect rational equality.

## Recover a program without enumerating paths

```text
Back := [glrab] C a b
            (B l (g g l r a (a P b)))
            I
            (B r (g g l r (b P a) b))
Path := [xlr] x (Back Back l r)
Run  := [x] Path x L R
Join := [xy] B (Run y) (Run x) One
```

A last L forces a smaller numerator and a last R forces a larger one. In the first case the unique parent is (a,b−a), in the second (a−b,b). Iterating P on the larger entry performs exactly the indicated subtraction. Equality ends the path. Each subtraction leaves positive entries and strictly decreases their sum. Zero would break this argument, since subtracting zero would make no progress.

Scaling changes neither the comparisons nor the sequence of parent choices. Each step preserves the greatest common divisor, so the terminal equal pair is (gcd(a,b),gcd(a,b)). Reversing the steps from (1,1) produces precisely the reduced pair. Every nonempty path ends away from 1 and has a uniquely recoverable last move. This proves existence and uniqueness for all positive rationals.

Use normal order so C discards the other branches before recursion. Let w(x) list the moves in execution order. Induction on the decreasing sum proves that `Path x l r z` acts on z by w(x). The base gives I. If the last letter is L, `B l (Back Back l r a (a P b)) z` applies l to the parent's answer. R works the same way. This is a reduction to the indicated nested applications. Arbitrary actions may themselves diverge.

```text
X := Pair 4 6
Path X l r z   →* l (r z)
Path X L R One ⇒ 2/3
Path X R L One ⇒ 3/2
Path X N N 0   ⇒ 2
```

With inert probes l, r and z the nesting records every letter, innermost first. Swapping the two entries of a pair fixes One and interchanges L with R, which proves the reciprocal reading. Taking both actions to be N counts letters. An arbitrary choice of actions can forget distinctions, as the length reading does.

## Composition and two copies of addition

Write x ⋄ y for Join x y. The program executes x first, then y, so the outer function in B is **Run y**. By uniqueness,

```text
w(x ⋄ y)         = w(x) w(y)
Run (x ⋄ y) z    ≃ Run y (Run x z)
Run x One        ≃ x
```

Here ≃ compares positive rational results. Equal inputs have identical words, hence Join respects both arguments' equivalence classes. Evaluating at One recovers the original rational from its action. For any two chosen actions, Path interprets concatenation by performing the first program followed by the second.

Concatenation is associative and its identity is the empty word. Unique spelling by L and R makes the positive rationals under ⋄ a free monoid on 1/2 and 2/1. The operation is noncommutative. Taking reciprocals swaps letters **without reversing their order**. It preserves ⋄, but gives no inverse under ⋄ except at One, since path lengths add.

```text
Join (Pair 1 2) (Pair 2 1)  ⇒ LR  ⇒ 3/2
Join (Pair 2 1) (Pair 1 2)  ⇒ RL  ⇒ 2/3

Up   := [n] Pair (N n) 1
Down := [n] Pair 1 (N n)
Join (Up 2)   (Up 3)        ⇒ RRRRR ⇒ 6/1 ⇒ Up 5
Join (Down 2) (Down 3)      ⇒ LLLLL ⇒ 1/6 ⇒ Down 5
```

By induction R repeated n times gives (n+1,1) and L repeated n times gives (1,n+1). Each assignment is injective, sends zero to One and sends addition to Join. These two copies of the additive naturals meet only at One. They generate the whole monoid together.

## Reproduce

Run `python3 -B research/rational_paths.py` from the repository root. The [experiment](rational_paths.py) checks 36 input pairs with entries 1 to 6, all 31 paths of length at most four, nine direct Join-to-Path readings, both groupings of 27 triples over the root and its children, and two longer ordered examples. Two reduction implementations agree at every step, with a budget of 500,000 contractions per observation. Exhaustion means unknown. A separate integer calculation checks the endpoints. Run `node research/check_symbols.js` for the browser terms, including all 64 picker pairs and 32 sums across the two embeddings for inputs 0 through 3.

These are hand-designed terms and finite implementation checks. The general statements follow from the arguments above. No claim about equality of arbitrary SK terms is needed.

[Try the paths](https://tertiozhang.github.io/algebra-in-sk/#numbers/rationals) · [First lesson on fractions](../book/en/natural-numbers.md#run-a-fraction-as-a-program)
