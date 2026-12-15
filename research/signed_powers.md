# One shortest sum needs less information than all of them

[Try the sums](https://tertiozhang.github.io/algebra-in-sk/#numbers/signed-powers) · [Book](../book/en/natural-numbers.md#signed-powers) · [SK construction and tests](signed_powers.py)

Use each power of two with nonnegative exponent, including 2⁰ = 1, at most once, with either
sign. A representation is a finite set of signed summands. Order and
leading zeros do not distinguish answers. Its weight is the number of
summands. We minimize this number, independent of the length of the SK
code and the number of contractions.

For an odd number the remainder modulo 4 suffices to pick a sign for 1
that leads to a minimum. **No fixed number of low digits can always tell
whether both signs lead to minima.** For each k ≥ 2 exactly two odd
residues modulo 2ᵏ leave that question open. The same three comparisons
that explain this difference can generate all winners.

## One comparison for two neighbours

Let w(n) be minimum weight and A(n) the set of minimizers. Parity forces

```text
w(0) = 0, w(1) = 1
w(2n)   = w(n)
w(2n+1) = 1 + min(w(n), w(n+1)).
```

For even targets halve all summands. For odd targets remove +1 or −1
and halve the rest. These operations are reversible and the two odd
branches are disjoint. At target 1 we know +1 alone wins, so the
recurrence never requires a recursive call to itself.

Compare w(n) with w(n+1). Use L for left cheaper, T for a tie and R for
right cheaper. Start with (0,1) in state L. If the weights differ by at
most one, the formulas give the following table and preserve that bound.
Every pair is reached from (0,1) by doubling the index and optionally
adding one, so induction proves the bound and table for every n.

| Current | Keep for 2n+1 | Pair starting at 2n | Pair starting at 2n+1 |
|---|---|---|---|
| L | +1 from n | L | T |
| T | both | L | R |
| R | −1 from n+1 | T | R |

For example, for n = 5 the pair has weights (2,2). The one winner for 5
and the two for 6 give three for 11. For n = 13 the weights are (3,2).
Only the winner for 14 survives, giving 27 = 32 − 4 − 1.

## Exactly two unresolved odd residues

Call the two update instructions U (double) and V (double and add one).
After U only L or T is possible. After V only T or R is possible.
Hence 4a+1 always allows +1 and 4a+3 always allows −1. Recursing after
choosing that sign gives a shortest sum whose occupied positions are
nonadjacent, since the next target is even unless we have finished.

Now ask whether **both** signs work for 2n+1. This means that the pair
starting at n is tied. Knowing 2n+1 modulo 2ᵏ fixes the last k−1
instructions of n, including leading U instructions if needed.
The entering comparison can be any of L, T, R, realized by prefixes
2, 1, 3 respectively. Two consecutive U instructions force L, two
consecutive V instructions force R. Every later comparison is then fixed.

Conversely, on an alternating suffix, the possible states after the first
instruction are {L,T} or {T,R}. The next, opposite instruction swaps these
sets. Both sets contain one tie and one strict comparison. The two
alternating words of length k−1 therefore give exactly the two ambiguous
residues. At k = 4 these are 5 and 11 modulo 16. For example 11 and 27
both leave 11, but only 11 admits both signs. This concerns **low** digits.
The table still permits a left-to-right scan with three comparison states.
The two output families carried alongside the comparison can grow.

## A halving test for both signs

There is an arithmetic way to locate the last unresolved suffix. For an
odd target x, of the two numbers 3x−1 and 3x+1 take the multiple of four.
Halve it until it is odd. **Both signs of 1 occur in shortest sums
exactly when the number h of halvings is odd.**

To prove this, write x = 2n+1. Of the two alternating suffixes of n
of length k−1, one ends in 1. The associated residue of x in [0,2ᵏ) is

```text
r = 1 + 2(1 + 4 + … + 4^(floor(k/2)−1)),   3r = 1 + 2·4^floor(k/2).
```

Complementing that suffix gives 2ᵏ−r. Since 3 is invertible modulo
2ᵏ, these are precisely the solutions of 3x ≡ ±1 modulo 2ᵏ. Therefore
h is the largest k for which the last k−1 instructions of n alternate.

Allow leading U instructions, since U leaves the initial comparison L
unchanged. Just before that maximal alternating suffix, the preceding
instruction must equal its first instruction. This repetition forces L
for UU or R for VV. Each of the remaining h−2 switches moves a strict
comparison to T or moves T to a strict comparison. The final state is T
exactly when h−2 is odd. In particular, 3·11−1 = 32 halves five times,
whereas 3·27−1 = 80 halves four times.

## Closed SK program

Application associates left. Brackets are eliminated by the project's
[abstraction routine](clock_bit.py). It uses I = S K K, K for constants,
S for splitting an application, and the shortcut [x] f x = f for x absent
from f, used under application. The definitions below are local.

```text
L := [xyz] x       T := [xyz] y       R := [xyz] z
Turn := [xy] y x
Empty := [zuv] z
U := [wzuv] u (w z u v)
V := [wzuv] v (w z u v)

Seed := [eph] h L e (p e)
Pick := [cxyj] c x (j x y) y
M := Pick c (p a) (m b) j                 (inline inside E and O)
E := [dpmjcabh] h (c L L T) (d a) M
O := [dpmjcabh] h (c T R R) M (d b)
Read := [wedpmj] w (Seed e p) (Turn (E d p m j)) (Turn (O d p m j)) T
```

The host supplies a numeral w built from Empty, U, V. With ordinary
doubling and successor it evaluates to the input number. With the
arguments supplied by Read it builds a state `[h] h c a b` instead.
Here c selects a column entry and a,b hold the two answers. Turn applies
the current state to its update. The final T takes the left answer.

* For a tree use free labels e,d,p,m,j for empty, double, double and
  add one, double and subtract one, and disjoint union. These are
  observations of a closed program. Each operation on a family acts on
  every member. The host expands the resulting tree into written sums.
* For a count use `Read w I I I I Add`. The empty sum has one realization,
  each unary action preserves counts, and a tie adds them.
* For a weight use `Read w Zero I Next Next K`. Only p and m charge a
  term. At a tie both costs are equal, so K can keep the first.
* To ask whether both signs of 1 win, inspect only the root. Set
  `No := K I` and `Skip := K No`. Then
  `Both := [w] Read w No Skip Skip Skip (K (K K))` returns K at a
  root join and No otherwise. This also handles even targets, including
  zero. The separate arithmetic test above runs in the host.

Here Zero = K I, B = S (K S) K, Next = S B, Add = B S (B B).
The table proves correctness for every finite instruction word by
induction. The choice among complete branches happens within SK.
The number of comparison states does not bound SK reduction time.

## Why Fibonacci counts are attainable and maximal

This is a reconstruction of a known result. See
[Tůma and Vábek, Theorem 4.1, pages 295–296](https://cmuc.karlin.mff.cuni.cz/pdf/cmuc1503/tumava.pdf#page=9)
for the weight bound and equality cases. A different bound in terms
of the size of the integer appears in
[Grabner and Heuberger, Theorem 1](https://www.math.tugraz.at/~cheub/publications/countminimal.pdf#page=2).
We derive the weight bound directly from the neighbour table.

Write F₀ = 0, F₁ = 1 and add the last two entries to get the next.
If the minimum weight is h, the number of winners is at most Fₕ₊₁.
Prove this for both members of a pair, with the extra invariant that
in a tie of weight h the smaller count is at most Fₕ. The initial
pair has counts (1,1) at weights (0,1).

* A strict pair of weights h and h+1 copies the cheaper count into
  the middle. Its weight becomes h+1. Any resulting tie therefore has
  one count at most Fₕ₊₁, as required for a tie of weight h+1.
* A tied pair of weight h contributes both counts. Their sum is at
  most Fₕ + Fₕ₊₁ = Fₕ₊₂. The middle has weight h+1 and both new pairs
  are strict. The outer counts never change.

For sharpness, start at n = 1 with a tied pair of weight one and counts
(A,B) = (1,1). Starting from any tie, U then V gives another tie at
4n+1 with counts (A,A+B). V then U gives a tie at 4n+2 with counts
(A+B,B). Both raise the weight by one. Keep the larger of the two old
counts next to the sum. Hence consecutive Fibonacci numbers occur at
every weight. The larger new count is on an even number, which we can
halve without changing its count or weight. Witnesses for weights one
through seven are 1, 3, 11, 45, 179, 717 and 2867. Zero has one empty sum.

## Reproduction and scope

Run `python3 -B research/signed_powers.py` and `node research/check_symbols.js`.
The construction and proof are hand-derived. The program checks the
transitions on free inputs, and compares all four readings for 0–255
against all 3⁹ signed choices through 256. This bound suffices because
after eight halvings a nonnegative residual from 0–255 is at most one,
whose shortest expansion is known. The separate ordinary-value reading
is checked for 0–31. The browser test also checks all suffixes of length
2–6 with four possible prefixes and the larger witnesses. Each SK reading
has a 500000-step budget. An exhausted budget leaves the result unknown.
The finite tests do not establish the general theorems or priority.
