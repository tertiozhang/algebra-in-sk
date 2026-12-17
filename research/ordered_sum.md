# One query identifies an ordered operation on the natural numbers

Keep the usual order and multiplication on the nonnegative integers. Let ⊕
be associative with two-sided identity 0, nondecreasing in each argument, and
satisfy `(ka) ⊕ (kb) = k(a ⊕ b)` for all natural numbers k, a, b.

**Exactly two operations qualify.** They are ordinary addition and maximum.
Both satisfy the four conditions directly. Commutativity follows. If either
argument must strictly preserve order, only addition remains. We drop the
inverse requirement of the [previous problem](recover_sum.md). Keeping it
would be impossible since a ⊕ b ≥ a for every b.

## A discrete proof

Write c = 1 ⊕ 1. Monotonicity and the identity give a ⊕ b ≥ max(a,b),
and scaling gives a ⊕ a = ca. If c = 1, putting d = max(a,b) gives
a ⊕ b ≤ d ⊕ d = d. This proves the maximum case.

Suppose c ≥ 2. Set f(n) = n ⊕ 1 and g(n) = f(n) − n. Let u₀ = 0 and
uₙ₊₁ = f(uₙ). Regrouping copies of 1 gives u₂ₙ = c uₙ. In particular
u at indices 1, 2, 4, 8, … has values 1, c, c², c³, … .
If f(t) = t, then t ⊕ uₙ = t for every n by associativity, contradicting
t ⊕ uₙ ≥ uₙ. Thus **g(n) ≥ 1 everywhere**.

Pick r with 2ʳ > c. Among the r steps from uᵣ to u₂ᵣ, at least one step
grows by a factor below 2. Otherwise u₂ᵣ ≥ 2ʳ uᵣ > c uᵣ. So f(m) < 2m
for some positive m.

The key comparison uses only scaling and order in the second argument.

```text
n f(n+1) = n(n+1) ⊕ n ≤ n(n+1) ⊕ (n+1) = (n+1) f(n).
```

Thus f(n)/n is nonincreasing for n ≥ 1. For every n ≥ m,
f(n+1) − f(n) ≤ f(n)/n < 2. **Integer outputs** make the difference
at most 1. Hence g is nonincreasing from m onward. Now combine two
steps at cm into one scaled step.

```text
f(f(cm)) = (cm ⊕ 1) ⊕ 1 = cm ⊕ c = c f(m)
c g(m)   = g(cm) + g(f(cm)) ≤ 2 g(m).
```

Since g(m) > 0, this forces c = 2. Then u₂ = 2 and u₄ = 4, so the
strictly increasing sequence must have u₃ = f(2) = 3. Reapply the comparison
with m = 2. For n ≥ 2, 1 ≤ g(n) ≤ g(2) = 1. Also f(0) = 1 and f(1) = 2.
Consequently uₙ = n, and regrouping gives a ⊕ b = a ⊕ u_b = f iterated b
times on a, which is a + b.

The integer step matters. On nonnegative reals, √(a²+b²) has all four
properties and is strictly increasing in each input. Squaring the result
makes associativity immediate. For related real-domain classification results,
see Gardner and Kiderlen, [Operations Between Functions, Section 3, Proposition 3.2](https://intlpress.com/api/bgcloud-front/resource/pdf/volume/1805784095928049665-1805784095928049665-a095a777ee57ad5c8688ebae5bc8ca45.pdf)
(their account of Pearson's continuous case). The proof here needs no
extension to the reals. No priority claim is intended.

## From a numeral to a selector

Assume F realizes the promised operation on Church numerals. A result of
value n must act on fresh symbols h, z by reducing to h applied n times to z.
Substitution then allows K, K in those positions. We use the project's
canonical inputs, including I for 1. The comparison is by action on the
two symbols, without requiring the same syntax for the numeral or for F.

```text
I         = S K K
Decode F  = F I I K K K I
Rebuild F = Decode F Add Max

c = 1    ⇒    c K K K I  →*  K K K I      →  K I
c = 2    ⇒    c K K K I  →*  K (K K) K I  →  K K I  →  K
```

K I chooses the second alternative and K the first. One oracle query
identifies the entire binary operation under the promises. Zero queries
cannot distinguish two admissible answers in this black-box model. This
counts questions, not contractions or elapsed time. A plain SK evaluator
can repeat work if the caller duplicates an unevaluated expression.

**Rejected control.** H(a,b) = max(a,b,2 min(a,b)) scales, is monotone
and commutative, and has identity 0. Every diagonal value matches addition.
Yet H(H(1,1),2) = 4 and H(1,H(1,2)) = 2. The selector would predict 3 for
H(1,2), whose true value is 2. A recognizer must have independent grounds
for its assumptions before it can replace F. There is no automatic rewrite
of arbitrary operators here.

## Change the order and the same selector can fail

Replace ordinary order by divisibility in the monotonicity condition.
Here a divides b if b = ka for some natural k, including 0. Every a
divides 0. Monotonicity and the two identity laws now imply that a ⊕ b
divides both a ⊕ 0 = a and 0 ⊕ b = b. In particular 1 ⊕ 1 divides 1,
so it is 1. Scaling gives d ⊕ d = d. Every common divisor d of a and b
therefore divides a ⊕ b by monotonicity. This characterizes gcd,
including gcd(0,0) = 0. Conversely gcd satisfies the conditions. For
uniqueness we did not even need associativity.

Maximum and gcd both answer 1 to the original question. If either order
is allowed, a **different single query**, 1 ⊕ 2, distinguishes addition,
maximum and gcd by the outputs 3, 2 and 1. The SK selector above is
deliberately restricted to ordinary order. To replay both probes using
the existing [Euclidean operator](strong_divisibility.py), run this from
the repository root.

```sh
PYTHONPATH=research python3 -B - <<'PY'
from math import gcd
from strong_divisibility import GCD
from ordered_sum import I, PLUS, MAXIMUM, app, numeral, read
for x in range(9):
    for y in range(9):
        assert read(app(GCD, numeral(x), numeral(y))) == gcd(x, y)
for op in (PLUS, MAXIMUM, GCD):
    print([read(app(op, I, numeral(n))) for n in (1, 2)])
PY
```

## Reproduction

Run `python3 -B research/ordered_sum.py`. The terms were built by hand
with bracket abstraction. The host proof gives the classification. The
two SK reducers check the selector on symbolic branches, each direct and
rebuilt result for inputs 0 through 8, and both bracketings of the rejected
control. Addition, maximum and maximum with reversed arguments agree on
all 81 pairs each. H disagrees with its reconstruction on 56 pairs.
The [interactive example](https://tertiozhang.github.io/algebra-in-sk/#numbers/ordered-sum)
also reduces the terms for the comparisons separately from identification.
