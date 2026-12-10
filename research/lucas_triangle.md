# When does a positive second-order recurrence give an integer triangle?

**Status.** This is a proposed proof for a restricted case of [Shapiro, *Divisibility Properties for Integer Sequences*, Open Questions 29(1), p. 18](https://math.colgate.edu/~integers/x57/x57.pdf#page=18). That question allows integer recurrence coefficients of either sign. We treat only positive seeds and the plus recurrence with both coefficients positive. We have not established priority or obtained independent peer review. The [preprint](https://arxiv.org/pdf/2302.02243#page=21) numbers the question differently.

[Try a fraction in row 12](https://tertiozhang.github.io/algebra-in-sk/#numbers/lucas-triangle) · [Beginner lesson and SK definitions](../book/en/natural-numbers.md#will-every-entry-be-an-integer) · [Reproduction](lucas_triangle.py)

## Statement

Fix positive integers `a,b,c,d`. Let

```text
X₁ = c,    X₂ = d,    X(i+2) = a X(i+1) + b X(i).
F(0) = 1,  F(n) = X₁ ⋯ Xₙ.
T(m,n) = F(m+n) / (F(m) F(n))      (m,n ≥ 0).
```

Cell `(m,n)` lies in row `m+n`, column `m`. Call a sequence *binomid* when every cell is integral. The following conditions are equivalent.

1. Every cell is integral.
2. Every central cell `T(j,j)`, for `j ≥ 1`, is integral.
3. Either `d = ac` or `d² = c(ad+bc)`.

Both families also satisfy `Xᵢ | Xⱼ` whenever `i | j`. Strong divisibility is a stricter requirement. For example `a=b=2, c=1, d=2` gives `1,2,6,16,…`. The triangle is integral although `gcd(2,6) ≠ 1`.

The implication from 1 to 2 is immediate. We prove sufficiency first, then show how to find a prime left in the denominator when both parameter identities fail.

## Two constructions without factorial division

**Lucas family.** Set `U₀=0`, `U₁=1` with the same recurrence. When `d=ac`, `Xᵢ=c Uᵢ` for positive indices and all factors of `c` cancel. For `m,n ≥ 1`, induction on `m` gives

```text
U(m+n) = U(n+1) U(m) + b U(m−1) U(n).
```

Multiplying by `F(m+n−1)/(F(m) F(n))` for the normalized sequence gives

```text
T(m,n) = U(n+1) T(m−1,n) + b U(m−1) T(m,n−1).
```

Both edges are 1. This proves integrality by induction on the row without a coprimality condition. This recurrence is [Sagan and Savage, Proposition 2.2](https://arxiv.org/pdf/0911.3159#page=4), specialized to positive integers. The addition formula also shows by induction that `Uᵢ` divides `U(hi)` for every positive `h`. Scaling both terms by `c` preserves divisibility.

**Geometric family.** When `d²=c(ad+bc)`, the positive rational `r=d/c` satisfies `r²=ar+b`. In lowest terms its denominator divides the square of its numerator, so it is an integer. Induction gives `Xᵢ=c r^(i−1)`. Thus `T(m,n)=r^(mn)`, and divisibility follows immediately. The two cases are disjoint since `b,c` are positive.

## A prime that spoils a central cell

Suppose `δ=d−ac ≠ 0`. Take any prime `p` dividing some term and not dividing `bδ`. Let `j` be its first positive index of occurrence. We claim that **the only multiple of p among the first 2j terms is Xⱼ**.

Work modulo `p`. Put `X₀=δ/b` in this field. The state `(Xᵢ,Xᵢ₊₁)` advances by the invertible map `(x,y) ↦ (y,bx+ay)`. The initial state is nonzero, so no state vanishes. If another zero of the first coordinate occurs at `j+h` with `1 ≤ h ≤ j`, both states at `j` and `j+h` are nonzero points on the same line `x=0`. They are scalar multiples. Apply the inverse map `h` times. The states at `j−h` and `j` must be scalar multiples too. This would give an earlier positive zero or a zero at index 0, both impossible.

Consequently `T(j,j) = (X(j+1) ⋯ X(2j))/(X₁ ⋯ Xⱼ)` retains a factor `p` in its denominator. In particular, if every central cell is integral then **all prime factors of all terms belong to the finite set of primes dividing `bδ`**.

## Why finitely many primes force the geometric family here

We give the argument in full to account for common factors of `a,b` and for the geometric exception. Put

```text
g = gcd(a²,b),     A = (a²+2b)/g,     Q = (b/g)²,
Zᵢ = X(2i+2)/gⁱ     for i ≥ 0.
```

The even subsequence satisfies `X(n+4)=(a²+2b)X(n+2)−b² X(n)` by substitution. Thus `Z(i+2)=A Z(i+1)−Q Z(i)`. The first two values are integers since `X₄=(a²+b)d+abc` is divisible by `g`. All later values are integers by recurrence. Also `gcd(A,Q)=1` because `a²/g` and `b/g` are coprime. For `n ≥ 2`, `X(n+2)>(a²+b)X(n) ≥ 2g X(n)`, hence `Z(i+1)>2Zᵢ`. Dividing out `gⁱ` introduces no new prime.

Assume the geometric identity fails. Define `Hᵢ=Zᵢ Z(i+2)−Z(i+1)²`. Direct calculation gives

```text
g² H₀ = −b a² (c(ad+bc)−d²) ≠ 0,
Hᵢ = Qⁱ H₀.
```

For each prime `p | Q`, let `e=vₚ(Q)>0` and `wᵢ=vₚ(Zᵢ)`. If ever `w(i+1) ≤ wᵢ`, the two summands defining `Z(i+2)` have valuations `w(i+1)` and `wᵢ+e`. Their difference has the smaller valuation. The valuations therefore stay constant from `i+1` on. Otherwise they increase strictly at every step. Rearranging to `Q Zᵢ = A Z(i+1)−Z(i+2)` then gives `w(i+1)=wᵢ+e`. This would force

```text
vₚ(Hᵢ) ≥ 2w₀ + (2i+2)e,
vₚ(Hᵢ) = vₚ(H₀) + i e,
```

a contradiction for large `i`. Thus all primes dividing `Q` have eventually constant valuations.

Now suppose only finitely many primes divide the `Zᵢ`. Pick a common index `r` after the preceding valuations have stabilized. For each remaining prime `p` in this finite set, the pair update for `Z` is invertible modulo `p^(vₚ(Zᵣ)+1)` because `p` does not divide `Q`. It permutes a finite set. Take a common positive multiple `L` of the return times of the pair at `r` for all these moduli, using 1 if there are none. Every such prime has exactly the same valuation at `r+L` as at `r`. The primes dividing `Q` do too. Unique factorization of positive integers gives `Z(r+L)=Zᵣ`, contradicting strict growth.

This proves that if neither parameter identity holds, infinitely many primes occur, so a prime outside `bδ` exists. The central-cell argument now proves 2 implies 3. This proof uses growth and positivity in essential places. No classification of signed recurrences follows here.

## The first fraction can occur as late as prescribed

For any integer `j ≥ 1` we can arrange that every row before `2j` is integral and the only fractional cell in row `2j` is its center. Pick a prime `p > 2^(2j)` and put

```text
Yᵢ = (p+1) 2^(i−1) − (−1)^(i+j) 2^(j−1),
R  = Y₁ ⋯ Y(j−1),         Xᵢ = R^(i−1) Yᵢ.
```

The `Yᵢ` are positive and satisfy `Y(i+2)=Y(i+1)+2Yᵢ` since 2 and −1 are the characteristic roots. Thus `X` has positive integer coefficients `R,2R²` and seeds `Y₁,R Y₂`. Through index `2j`, only `Yⱼ` is divisible by `p`. Indeed after reduction modulo `p` the signed difference of powers of two has absolute value below `p` and is zero only at `j`. In particular `p` does not divide `R`.

Scaling changes each cell by `T_X(m,n)=R^(mn) T_Y(m,n)`. If the smaller index is below `j`, cancellation of the longer factorial leaves a denominator dividing `R`. For positive `m,n` the scaling absorbs it, and the edges are 1. At `(j,j)` exactly one factor of `p` remains in the denominator. This covers every earlier row and all other cells of row `2j`.

So no fixed finite inspection of cell integrality can decide the property on this family. The two tests on the four parameters can. This differs from the preceding [strong divisibility problem](strong_divisibility.md), where four sampled terms suffice.

## Reproduction and scope

Run `python3 -B research/lucas_triangle.py` and `node research/check_symbols.js`. The Python audit checks all 10,000 parameter tuples from 1 through 10. It finds 270 Lucas and 24 geometric cases and verifies their triangles through row 32. For each of the other 9,706 cases it checks a denominator witness outside `bδ`. The first central failure in this box occurs no later than row 12. A separate construction checks prescribed first failures at every even row from 2 through 20.

The terms are hand-built. `Test` compares the two parameter identities in SK. `Cell` uses the addition rule or raises the exact seed ratio to an integer power. For any invalid family it returns the fallback without inspecting the location. The browser uses exact host fractions for counterexamples, including the many integral cells of failed families. Two SK reducers check 256 classifications, three open terms and 57 positive-family cells under a 500,000-step limit per observation. Exhaustion means unknown. The finite audits check the derivation independently. The unbounded claims rely on the proof above. The [research log](../研究日志.md#L7220) also shows how to read a longer unary output incrementally.
