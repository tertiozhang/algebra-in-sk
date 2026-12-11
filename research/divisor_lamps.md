# Reversing a divisibility switchboard

Number N lamps from 1 and start with all of them dark. Button d flips every multiple of d. A board x records which buttons were pressed an odd number of times. Write Zx for the resulting board. Another pass uses the lit positions of Zx as buttons on a fresh dark board of the same size. These conventions also define an action on infinite boards, since each positive integer has finitely many divisors.

## Reading the presses backward

Write ⊕ for addition modulo two. Then (Zx)(n) = ⊕_{d|n} x(d). The coefficient of x(n) is one, so scanning n from 1 upward recovers a unique input from every output. Once the smaller presses have been cleared, the lamp at n reveals whether button n must be pressed. Only its *later* multiples need to be updated before continuing the scan.

There is also a direct local inverse. For each squarefree divisor s of n, read the light at n/s and take the parity of those readings. Here squarefree includes 1. To see why, track the contribution of a single original x(d) where d divides n. It occurs once for each squarefree divisor of n/d. If n/d has j distinct prime factors, there are 2ʲ such choices. Only j = 0 leaves an odd count. For example the recovered press at 12 reads lamps 12, 6, 4 and 2, corresponding to 1, 2, 3 and 6. This is ordinary Möbius inversion on divisors, reduced modulo two. [Rota, *On the Foundations of Combinatorial Theory I*, divisibility order example](https://webhomes.maths.ed.ac.uk/`v1ranick/papers/rota1.pdf)

One SK sweep implements both directions. A board is a finite Scott list of on/off selectors. For button i = w+1, `Pulse w` copies w entries of the suffix, flips the next one, and repeats. It stops at the end of the list, including in the middle of a block. `Sweep` keeps the current entry b and selects the pulse p if b is on, the identity otherwise. Let f process the remaining positions. Forward execution uses p(f(tail)), adding the current press's contribution to the already processed suffix. Inversion uses f(p(tail)), clearing that contribution first. Every pulse is its own inverse. Since the first bit is preserved, induction on the remaining length proves the two complete sweeps are mutually inverse. The [textbook](../book/en/natural-numbers.md#can-the-lamps-tell-you-which-buttons-were-pressed) gives the definitions by bracket abstraction.

## Two sweeps, then four, then eight

For q a power of two,

```text
(Zᵠx)(n) = XOR of x(n/tᵠ) over all t ≥ 1 such that tᵠ divides n.
```

At q = 1 this is the definition. Apply the q-pass formula twice. Each contribution is indexed by an ordered pair (a,b) with (ab)ᵠ dividing n. Swapping distinct a,b gives two copies of the same input, which cancel. Exactly the diagonal pairs survive. They contribute x(n/a^(2q)) and prove the formula for 2q. For a single press at 1, two passes light the squares, four light the fourth powers and eight light the eighth powers.

**Exact period of one board.** If the first lit position is d, its least positive return time is the smallest power of two q for which d·2ᵠ > N. The zero board has period 1, also on N = 0.

The t = 1 term in the formula always copies the original board. Any other lit contribution requires n ≥ d·2ᵠ. At equality, t = 2 contributes x(d) and every larger t would have to read below d, so the change there cannot cancel. Hence Zᵠx = x exactly when the inequality holds. Some power of two always returns a finite board. Its least period divides any return time by division with remainder, so its least period must itself be a power of two. This last step rules out possible intervening non-power return times. Starting from lamp 1, increasing the board from 15 to 16 doubles the period from 4 to 8. The next doubling is from 255 to 256.

There are exactly 2^(N−floor(N/2ᵠ)) boards fixed after q passes for q a power of two: precisely the first floor(N/2ᵠ) bits must be dark. Subtracting the corresponding count at q/2 gives the number with least period q for q ≥ 2. Dividing that difference by q gives the number of cycles of that length.

**Infinite board.** Every finite prefix returns after a power of two, because its lamps only depend on smaller or equal labels. If an infinite board contains a first lit lamp d, increasing the observed prefix makes its least period unbounded. A global period would be a return time for every prefix and hence a multiple of every one of these periods. Thus on the infinite board only the all-dark row is periodic. The same SK sweep accepts a productive infinite Scott list. To obtain one output cell it reads the current input cell. Producing k further cells can require only k further input cells: a pulse copies or flips one cell at a time, and the recursive sweep is asked for at most k cells. This prefix induction applies also to the inverse and to any finite composition. In particular, truncating to N entries commutes with either sweep. The finite term `Clip n = n Copy (K Nil)` reads the requested prefix of an infinite result.

## Verification and provenance

`python3 -B research/divisor_lamps.py` checks all 2,047 boards of lengths 0 to 10. Direct divisor sums and the squarefree inverse are used on the host, and each board is iterated to its first return. Both the power formula and the fixed-board counts are checked. Eight additional examples straddle the thresholds 16d and 256d for first lit position d = 1 or 3. Two SK reducers agree on 83 finite observations, including recovery directly from an unevaluated forward result and five finite windows of a closed infinite board after 0, 1, 2, 4 or 8 passes. The peak is 37,520 reductions with a budget of 500,000 per observation.

The rule, the factor-pair argument and the SK construction were supplied explicitly. The exhaustive checks enumerate boards, without synthesizing SK terms. Input positions are natural numbers and the selectors record independent lamp states. The period is displayed from the theorem; each forward or inverse board on the page comes from executing the exported SK term. [Source](divisor_lamps.py) · [Interactive board](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-lamps)
