# Prime factors of prefix-constrained shuffles

[Experiment](hook_layers.py) · [Interactive example](https://tertiozhang.github.io/algebra-in-sk/#numbers/hook-layers) · [Chinese lesson](../book/zh/natural-numbers.md#hook-layers) · [English lesson](../book/en/natural-numbers.md#hook-layers)

## What is counted?

Take packets of sizes λ₁ ≥ … ≥ λₘ > 0, totalling n. Record only the packet
chosen on each draw. At every prefix require the draw counts to remain
weakly decreasing. Each packet is consumed in order. The empty shape has one
history. No lexicographic maximum is imposed here.

Fill the next square in row i with time t whenever draw t chooses packet i.
Each row increases. The prefix condition says precisely that the square
immediately above has already been filled, whenever it exists. Reading in
time order inverts this construction. Thus the count f is the number of
standard Young tableaux. We use the Frame–Robinson–Thrall hook formula
[proved here by Greene, Nijenhuis and Wilf, Theorem 1](https://sites.math.washington.edu/~billey/classes/561.fall.2021/past.articles/greene.nijenhuis.wilf.pdf#page=1).

    f = n! / ∏ h(cell)

A hook length h counts the cell, its row strictly to the right, and its
column strictly below. The program also counts paths independently by
removing each possible last square and adding the smaller counts.

## A nonnegative contribution at each scale

Use [first-column beads](core_hooks.md) at positions bᵢ = λᵢ + m − i
(one-based rows, zero-based positions). All other positions are gaps.
For column j of height cⱼ the corresponding gap is yⱼ = j − 1 + m − cⱼ.
Indeed bᵢ > yⱼ exactly when the cell (i,j) exists, and then bᵢ − yⱼ
is its hook length. Otherwise bᵢ < yⱼ. These distinct gaps and beads
exhaust positions 0 through b₁.

For positive d let H(d) count gap-before-bead pairs at positive distances
divisible by d. H(1) = n. In each residue class modulo d read the symbols
as a separate word. Each adjacent exchange `.B → B.` there reduces H(d)
by one. It moves a bead left by d, reducing H(1) by d, since each
intermediate symbol loses exactly one pair with the endpoints and the
endpoints lose their own pair. Packing all words leaves H(d) = 0 and
size n − d H(d) ≥ 0. Consequently

    G(d) = floor(n/d) − H(d) ≥ 0.
    v_p(f) = G(p) + G(p²) + …     for every prime p.

For the second equality count one contribution from each multiple of each
power of p in the numerator and subtract the corresponding hooks. Powers
larger than n contribute zero. In particular, p does not divide f exactly
when *every* layer vanishes. For (2,2) and (3,1) both H(2) = 2, but H(4)
is 0 and 1 respectively. The first layer alone misses the distinction.

## Removing a large hook preserves the entire exponent

Let D = pᵏ with k ≥ 1 and D ≤ n < 2D. At most one hook can have length
divisible by D. If absent, G(D) = 1 forces p to divide f. Otherwise the
pair has distance exactly D. Exchange these two symbols, giving size n−D.
For each d = pʲ with 1 ≤ j ≤ k the move lies in one residue word modulo d
and crosses D/d positions there. Thus H(d) and floor(n/d) **both** fall by
D/d. Every G(d) is preserved, and higher powers exceed both sizes.
The exponent is unchanged even when it is positive.

Each smaller shape of size n−D has exactly D such parents. Pad the boundary
with beads on the left (zero rows) and gaps on the right, using a fixed row
capacity of at least n. Each residue word is packed since the size is below D.
Choosing capacity n+D gives every word at least one bead. Move
its final bead one place right within that word. Each choice adds D squares.
The unique reverse move distinguishes the D parents. Thus the exponent
histogram **on the shapes with a D-hook** repeats the smaller histogram D
times. Missing hooks may contribute additional shapes at positive exponents.

For p=2, iterating gives the classical count of odd shapes as the product
of the distinct powers of two in the binary expansion of n, with the empty
product equal to 1. See [Ayyer, Prasad and Spallone, Lemma 1](https://www.mat.univie.ac.at/~slc/wpapers/s75prasad.pdf#page=2).
For n=13, 56 of the 101 shapes have an 8-hook. Exactly 32 shapes have odd
counts, since 13 = 8 + 4 + 1. The columns show how many diagrams have
the indicated exponent of two in their shuffle count.

| Family | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| All 5 squares | 4 | 1 | 2 | 0 | 0 |
| 13 squares with an 8-hook | 32 | 8 | 16 | 0 | 0 |
| All 13 squares | 32 | 16 | 22 | 20 | 11 |

For prime powers n = pᵏ the shapes with
p not dividing f are exactly the n single hooks, since the largest hook
must cover the entire diagram. No originality claim is made.

## SK interface and checks

The input is a finite Scott list of selectors, gap K and bead K I.
`Ray d w` reads positions 0,d,2d,… in w. `H d w` walks the whole word,
adding `Ray d (d Tail w)` at each gap. Both recursions stop on the empty
list for d > 0. `Exp p j w` applies a continuation transformer j times,
starting at d=p and multiplying d by p at each step. Supply j with pʲ⁺¹ > n
for the full exponent. A smaller depth computes a partial sum. The floor
division and truncated subtraction in `Gap` are exact for these inputs by
the inequality above. See the [expanded definitions](hook_layers.py).
The operator never receives hooks, the shuffle count or its factorization.

The host chooses the boundary, prime and depth. Bracket abstraction compiles
the hand-written operators. Two SK reducers check the entire normal form
against the same unary readout fⁿ x. No operator search or learned rules.
The general proof above uses ordinary mathematics and the cited hook theorem.

Run `python3 -B research/hook_layers.py`. Independent checks cover all
4,508 shapes of sizes 0 through 22, eight primes through 19 and 5,003
top-hook moves in the specified size ranges. The SK replay has 460
observations on all shapes through size 7 and three larger examples, using
primes 2, 3, 5. Largest observation 30,777 contractions, none unknown.
The browser evaluates H and Exp in SK and renders the diagram in JavaScript.
