# Which questions survive doubling?

[Interactive questions](https://tertiozhang.github.io/algebra-in-sk/#numbers/questions) · [Beginner example](../book/en/natural-numbers.md#what-changes-if-we-switch-off-eight) · [Code](square_questions.py) · [中文推导](../研究日志.md#L3503)

For each n = c·4ᵏ, choose the solution of x² + y² = n with 0 ≤ x ≤ y and the smallest x. Ask whether y modulo m belongs to a fixed set A. A miss answers No. We count different questions across **all bases**, even when they agree at one base. For example, the questions A = {0,4,8} and A = {0,4} modulo 12 agree for every k at base 9 and differ infinitely often at base 50.

## Turn the search for questions into equalities

Let P be the membership function of A and D(z) = 2z modulo m. The [bijection](square_quarter.md) doubles both coordinates at every step and preserves their order. If the base solution has larger coordinate y, the answer at k is P(Dᵏ(y)). Conversely every residue z occurs. Choose c = z², whose selected pair is (0,z). This last step makes the conditions below necessary even when restricted to actual solutions. Two encodings of the same n give the same answer.

For d ≥ 0 and p ≥ 1, the answers repeat with period dividing p from step d for every base exactly when

```text
P(t) = P(Dᵖ(t))   for every t in the image of Dᵈ.
```

Necessity follows by comparing d and d+p at every starting residue. Sufficiency follows because the image is closed under D. Merge the two endpoints of each required equality. If b components remain, each component may independently choose Yes or No. This gives exactly 2ᵇ questions, including the two constant membership functions. The number of merges attempted is m/gcd(m,2ᵈ). No candidate subsets need to be built. The small exhaustive check compares an independent procedure that follows the sequence of entire questions P, P∘D, P∘D², … until it repeats.

For m = 2ᵃq with q odd, there are m/gcd(m,2ᵈ) residues in the image. By step a only multiples of 2ᵃ remain and doubling permutes them as it permutes residues modulo q. Let the lengths of the cycles there be L₁, …, Lᵤ. Each cycle splits into gcd(Lᵢ,p) cycles under Dᵖ. Each transient vertex in the image eventually joins exactly one of these cycles, while each vertex outside the image remains free. Hence

```text
b = m − m/gcd(m,2ᵈ) + Σᵢ gcd(Lᵢ,p).
```

This is a direct counting argument. For background on the underlying maps see [Qureshi and Panario on multiplication in cyclic groups](https://doi.org/10.1137/140993338). We make no historical priority claim.

For m = 12 the cycles are (0) and (4,8). The numbers for period dividing one and two are cumulative.

| From step d | Image | Period divides 1 | Period divides 2 |
|---:|---|---:|---:|
| 0 | all twelve | 4 | 8 |
| 1 | all six even residues | 256 | 512 |
| 2 | 0, 4, 8 | 2,048 | 4,096 |

Taking differences gives 4 questions independent of k, 252 that first settle by step one, 1,792 that first settle by step two, and 2,048 that never settle on some base. For the last class P(4) ≠ P(8). Base 1 alone witnesses every failure of eventual constancy. Base 50 works as well. In the [unary exponent interface](square_guard.md) **any** fixed decision program correct for all inputs therefore needs at least 5(k−1)+2 contractions for each k ≥ 1 at that base. At base 9, the path 3 → 6 → 0 → 0 gives a bounded observation for every question. The lower bound does not apply to that slice.

For m = 60 the odd part 15 has cycles of lengths 1, 2, 4, 4, 4. With p = 1 the method counts 2⁵, 2³⁵ and 2⁵⁰ questions at d = 0, 1 and 2, respectively, among 2⁶⁰ possibilities. Only the counting method is general in m here. The executable compiler below targets 12.

## Compile a question to a pure SK observer

The compiler receives A **before** it receives either c or k. It builds twelve entries. Entry r uses just four bits

```text
a = P(r)    b = P(2r)    c′ = P(4r)    d′ = P(8r)    (mod 12).
```

The complete answer sequence is a, b, c′, d′, c′, d′, … since 16r and 4r have the same remainder. The bits are Boolean selectors K and K I. We use the [bracket compiler](diophantine_squares.md) with these abbreviations.

```text
Send t = S I (K t)        Send t h →* h t
Node = [anh] h a n        Cell a b = Node a (Send b)
Seed = [b] b K            Move = [gb] b ([an] n g)
```

Seed reads the first label. Move g (Cell a b) reduces to g b. Move g (Node a (K b)) reduces to b, discarding g even if it would diverge. For a constant word the reader is K a. Otherwise it is `[v] v Move Seed row`, where the first applicable case gives row.

```text
c′ ≠ d′                    L = [t] Cell c′ (Cell d′ (t t))
                           row = Cell a (Cell b (L L))
b ≠ c′ and c′ = d′         row = Cell a (Node b (K c′))
a ≠ b and b = c′ = d′      row = Node a (K b)
```

Each requested move consumes one cell. L L unfolds to the same two labels followed by itself, and every finite request terminates under leftmost outermost reduction. A flat tail needs at most two successor layers, independent of the remaining exponent. Stabilization at step two means equal *answers* from k = 2 onward. The syntax U(2) = N I can still cost a different number of steps from N (N □).

To select an entry, write Wᵣ(t) for r nested applications of K around t, and Rᵣ for entry r.

```text
slot = W₁₁(I)                       Index = [y] y (Send slot) slot
Table = [h] h W₁₁(R₁₁) W₁₀(R₁₀) … W₀(R₀)
Ask = [tjp] p ([uv] j u ([xy] t (Index y) v) (K I))
Ask Table (Search XY) (Pair c k) yes no
```

The [remainder selector](number_remainder.py) visits W₁₁(I), W₁₀(I), …, I and starts again. Applied to the table options it skips the leading 11−r entries, then Wᵣ(Rᵣ) discards the final r. Thus the SK term itself chooses the reader and applies it to k. A miss drops the whole table. No expanded y·2ᵏ is needed.

## Reproduction and limits

Run `python3 -B research/square_questions.py` and `node research/check_symbols.js`. Python cross-checks the graph count for every m from 1 to 12, d from 0 to 3 and p from 1 to 5. It replays all 16 readers through k = 12, checks flat tails with a hole and a divergent probe, tests 288 selector cases and 112 complete queries plus redundant inputs. The browser tests cover all 4,096 classifications and 84 full SK reductions. Exhaustion of 250,000 contractions means unknown. The argument for general k comes from the cell equations and the finite cycle.

At base 50 the two questions below differ only at remainder 8. Counts include base search, selection and reading the Boolean marker. They exclude compiling a fixed question, constructing the input, and the separate explanatory tiles.

| A | k = 4 | k = 5 | k = 24 |
|---|---:|---:|---:|
| {0,4,8} | Yes · 14,921 | Yes · 14,921 | Yes · 14,921 |
| {0,4} | Yes · 15,049 | No · 15,101 | Yes · 16,189 |

The family, solution order, compiler and proof were chosen by hand. The program derives the equivalence classes and builds the readers. There is no claim of shortest SK terms or a bound uniform in the base c.
