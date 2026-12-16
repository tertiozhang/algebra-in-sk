# How much of a factorial instruction must be remembered?

[SK program](factorial_unit.py) · [Interactive base-five blocks](https://tertiozhang.github.io/algebra-in-sk/#numbers/factorial-unit) · [中文](../book/zh/natural-numbers.md#factorial-unit) · [English](../book/en/natural-numbers.md#factorial-unit)

We study the **last nonzero base-p digit of n!**, where p is an odd prime.
Write U(n) for the residue of n! after dividing out every factor of p.
The factorial and the input n can both be much larger than the controller.

## Two answers form the state

Read digits most significant first. Leading zeros are allowed. With n the
prefix read so far and 0 ≤ r < p, the next number is pn+r. The multiples of
p in its factorial contribute U(n) once stripped. In the other factors,
each full block contributes (p−1)! ≡ −1 by [inverse pairing](wilson.md).
The tail contributes r!. Hence

    U(pn+r) = (−1)ⁿ r! U(n)  mod p.

This is the one-digit specialization of the factorial recurrence in
[B. Sobolewski, Lemma 4 and Proposition 1](https://arxiv.org/pdf/1809.06947#page=8).
Automaticity is known. Here we derive the controller and its block actions
directly, without making a priority claim.

Keep the answers to two questions, now and after one zero,

    (u,v) = (U(n), U(pn)) = (U(n), (−1)ⁿ U(n)).
    Dᵣ(u,v) = (r! v, (−1)ʳ r! u)  mod p.

The second line follows because pn+r and n+r have the same parity. Start
at (1,1) and read the first slot at the end. For p=5 the prefixes 0 and 1
both give 1, but appending 0 gives 1 and 4. Keeping only the present answer
loses information. In fact two digits of different parity anticommute:
reversing their order multiplies both outputs by −1. Equal parities commute.
This follows by substituting the two updates. Later digits preserve a common
sign, so this swap law holds inside longer blocks too.

## Minimal states and all actions for odd primes

Let S exchange the slots and J negate the second one. Products below are
function compositions, rightmost first. D₀ = S, D₁ = JS, Dᵣ = r! Jʳ S.
Consequently J and each scalar r! are generated. As these are permutations
of a finite set, positive powers supply inverses. Ratios of consecutive
factorials generate every nonzero scalar. Every block acts as

    (u,v) ↦ (a u, ±a v)   or   (u,v) ↦ (a v, ±a u)

with a nonzero modulo p. These forms are closed under composition. All
occur by the generators just found. Evaluation at (1,1) recovers both
coefficients. Evaluation at (1,−1) distinguishes a swap from no swap.

* All **2(p−1) states** (u,±u) occur from (1,1). Distinct states differ
  at the first slot now or after a zero. This proves minimality for a
  deterministic left-to-right machine reporting U on every finite digit
  string. The empty input represents 0.
* There are **4(p−1) interchangeable-block classes**. Contexts may contain
  arbitrary earlier and later digits. If two actions differ, an earlier
  prefix reaches a distinguishing state and at most one final zero exposes
  the difference. A prefix of 0 or 1 already suffices for these actions.
* The least common period for repeating arbitrary blocks is **lcm(4,p−1)**.
  Diagonal actions have order dividing p−1. A swapped action squares to
  ±a² times the identity, so the stated even exponent kills its sign and
  scalar. D₁ has order four. The common period of all nonzero scalars is
  p−1 by Fermat's theorem and the root bound for xᵐ−1 over a field.

For p=5 every block repeated four times restores *any* reachable pair.
This is a statement about these observations. A block that acts as identity
can change the represented integer, the value of its factorial and the
number of trailing zeros. For p=7 four repetitions need not work, since
the block 02 scales both slots by 2 and 2⁴ ≡ 2 modulo 7.

## The base-five SK implementation

Each nonzero residue i selects the ith of four arguments. Define
Mₐ u x₁ x₂ x₃ x₄ = u xₐ x₂ₐ x₃ₐ x₄ₐ, with indices modulo five.
M₁ may use I. These operators multiply a selector's index by a.
With `Pair u v h →* h u v` the digit operators are bracket abstractions

    Dᵣ = [t] t ([u v] Pair (Mₐ v) (Mᵦ u))
    (a,b) = (1,1), (1,4), (2,2), (1,4), (4,4)  for r = 0,…,4.

The coefficients and representation are supplied by hand. The program
composes digits with B, in reading order, and applies a Church four to
the resulting operator to repeat it. The display receives the pair marker
and four free labels as arguments. All exported combinators are closed.

**Search.** Start with the empty block. Apply a candidate to a pair of
free selectors x and y and read both slots on four distinct labels. The
normal form shows whether the heads exchange places and the argument
permutation at each head. By the forms proved above this is a complete
signature for these operators. Equality survives extension on either side.
Expand each new signature once in digit order, breadth first. No length
cutoff is needed. The first visit is shortest by digit count, with ties
broken lexicographically. The empty block ε and a single zero differ.

| Coefficients (a,b) | (a u, b v) | (a v, b u) |
|---|---|---|
| 1,1 | ε | 0 |
| 1,4 | 01 | 1 |
| 2,2 | 02 | 2 |
| 4,4 | 04 | 4 |
| 4,1 | 10 | 010 |
| 3,2 | 12 | 012 |
| 2,3 | 21 | 021 |
| 3,3 | 24 | 024 |

Thus three digits are sometimes necessary and always sufficient **for
base five**. For example, 31420 acts exactly like 2. For a stand-alone
input, leading zeroes can be ignored, but inside a block they may matter.
The table minimizes input digits, not SK leaves or wall time. It is
neither an equality of arbitrary SK terms nor a rule for decimal digits.

## Replay

Run `python3 -B research/factorial_unit.py`. For each of the seven odd
primes through 19, multiply stripped factors independently for n from 0
through 4096 and check the state. Enumerate the finite permutations and
verify the common period. For base five, check all 80 symbolic extensions
and the fourth powers of all 16 representatives. Two SK reductions agree
on 906 concrete readouts, including every n < 625 and all eight starting
states for each representative and its fourth power. Maximum 1,467
contractions per concrete readout, no unknowns. The browser builds its
lookup by replaying the representatives on free selectors and checks
blocks using the same two SK rules.
