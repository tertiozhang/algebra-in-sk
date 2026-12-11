# Counting twos before adding reciprocals

[Try six rows](https://tertiozhang.github.io/algebra-in-sk/#numbers/harmonic) · [First examples](../book/en/natural-numbers.md#can-we-count-twos-before-adding-fractions) · [Reproduce](harmonic.py)

Write `v` for the exponent of 2 in a nonzero rational number, counting numerator factors positively and denominator factors negatively. Set `v(0) = +∞` for differences. A unit here means an odd integer divided by an odd integer. Adding a term of strictly larger valuation leaves the smaller valuation unchanged. To see this, factor out the smaller power of 2 and put the remaining terms over a common odd denominator. Exactly one numerator is odd.

## Prediction

Let `a,d,n,e` be positive integers. Sum `1/(a+jd)^e` over `0 ≤ j < n`. Take `b = min(v(a),v(d))` and write `A = a/2^b`, `D = d/2^b`, `x_j = A+jD`. The original sum has valuation **the following score minus eb**.

| Normalized row | Score |
| --- | --- |
| Odd step D | −e times the largest v(x_j) |
| Even step D, even exponent | v(n) |
| Even step D, odd exponent | v(n) + v(c), where c = A + (n−1)D/2 |

For example, 2, 6, 10, 14 normalize to 1, 3, 5, 7. For exponent 1 the answer is `2 + 2 − 1 = 3`, as in 88/105. A negative answer proves nonintegrality. A nonnegative answer leaves open the role of every odd prime.

## Why the odd step has one winner

At length one, use the valuation of the single entry. Otherwise both parities occur. Only an even entry can win. Keep every even entry and halve it, restoring the same odd step on a shorter row. If `D = 2h−1` and `A = 2q+r`, the new first entry is `q+rh` and the new length is `floor((n+1−r)/2)`. Induction gives a unique maximum and each pass adds one to it. The corresponding reciprocal power is the unique term of smallest valuation. Even arbitrary odd integer weights preserve this conclusion.

For consecutive denominators and length at least two the maximum is positive, so the sum cannot be integral. This argument also works for an odd step greater than one.

## A lemma on halves

Suppose every `u_j` is a unit and `v(u_(j+t)−u_j) ≥ 2+v(t)` for every available pair at distance `t>0`. A sum of N successive terms then has valuation `v(N)`.

For odd N this follows by parity. For `N = 2m` double the first half and add the differences between corresponding entries of the two halves. Inductively the doubled sum has valuation `1+v(m)`. Each correction has valuation at least `2+v(m)`, so the count is exact. The spare factor matters. The two units 1 and 3 satisfy the weaker bound `1+v(t)` but their sum has valuation 2.

## One rule covers a family of functions

Now D is even and A odd. For integer polynomials P and Q with **P(1) and Q(1) odd**, consider

```text
f(x) = x^r P(x²) / Q(x²),     r = 0 or 1.
```

For these odd inputs all values are units. The sum of f over the row has valuation **v(n) + r v(c)**. This covers positive and negative powers of the same parity. For instance, `1/x³ = x/(x²)²`. It also covers `x(x²+2)/(2x²+1)`. Only this one observation of the sum is shared.

**Even form, r = 0.** The difference of the squares at distance t is `tD(x_(j+t)+x_j)`, divisible by `2^(2+v(t))`. Polynomials preserve this divisibility of differences. So do their ratios when both denominators are odd, by cross multiplication. Apply the lemma.

**Odd form, r = 1.** For odd n both n and c are odd and parity suffices. For even n pair the entries `x = c−u` and `y = c+u` from the inside out, where `u_j = (D/2)(2j+1)` for `0 ≤ j < n/2`. After putting the pair over the odd denominator `Q(x²)Q(y²)`, each pair of monomials in its numerator has the form

```text
x^(2i+1) y^(2k) + y^(2i+1) x^(2k)
  = (xy)^m (x^l + y^l),    m = min(2i+1,2k),    l = |2i+1−2k|.
```

Here l is odd. Dividing by `x+y = 2c` leaves an odd integer, since the alternating sum for `(x^l+y^l)/(x+y)` has an odd number of odd terms. It is also an integer polynomial in `u²` for fixed c. Indeed, `xy = c²−u²` and the binomial expansion of `(c−u)^l+(c+u)^l` leaves only even powers of u, each with a factor of 2c. The denominator is an integer polynomial in `u²` by symmetry.

After dividing the whole pair by 2c its numerator is odd, since modulo 2 the coefficients sum to `P(1)Q(1)`. Thus the resulting units are rational functions of `u_j²` with integer coefficients and odd denominators. Now

```text
u_(j+t)² − u_j² = D² t (2j+t+1).
```

The lemma gives `v(n/2)` for their sum. Restore 2c to get `v(n)+v(c)`.

The form of the function matters. Adding 2 to each reciprocal keeps every value a unit, but on 1 and 3 it changes the sum from 4/3 to 16/3. The count jumps from 2 to 4. The sufficient conditions above do not classify every function that works.

## What the machine checks

The [SK definitions](../book/en/natural-numbers.md#can-we-count-twos-before-adding-fractions) are compiled by bracket abstraction. On positive Church numerals `V` counts exact halvings. `Peak A h n` returns the unique maximum for step `2h−1`. `Row A h n e` returns the score for odd A and step `2h`. Equality of numerical results means equality of the iteration counts observed with two fresh symbols. Normalization, branch selection and the signed scaling are external. The number of selection rounds is logarithmic in the row length, independent of the cost of each Church operation.

Run `python3 -B research/harmonic.py` from the repository root. Exact fractions check all `1 ≤ a,n ≤ 16`, `1 ≤ d ≤ 12`, `1 ≤ e ≤ 6`. On odd rows, compare ordinary powers too, then test both values of r for `P(z)=z+2`, `Q(z)=2z+1`. Two SK reducers independently replay 328 readings with a limit of 500,000 steps each. Exceeding the limit leaves the result unknown. These checks exercise the implementation. The arguments above establish the mathematical formulas.

## Context

[Keith Conrad's notes, Theorem 2](https://kconrad.math.uconn.edu/blurbs/gradnumthy/padicharmonicsum.pdf#page=2) present Kürschák's consecutive-interval result. [Will Sawin's argument](https://mathoverflow.net/questions/244430/2-adic-valuation-of-odd-harmonic-sums/244501#244501) treats the first n odd denominators with exponent 1, where `c=n` gives `2v(n)`. [Feng, Hong, Jiang and Yin](https://arxiv.org/abs/1807.11385) study nonintegrality for powers of terms of arithmetic progressions. Here we compute the contribution of one prime and give a common proof for a family of functions. We make no priority claim.
