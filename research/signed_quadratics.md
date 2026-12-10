# Taking differences before or after adjoining √2

[Lesson](../book/en/natural-numbers.md#what-changes-when-we-allow-subtraction) · [Live calculations](https://tertiozhang.github.io/algebra-in-sk/#numbers/signed) · [SK definitions and checks](signed_quadratics.py)

Write t = √2. In ℕ[t], the equality

```text
7(1+t) = (3+t)(1+2t)
```

gives two distinct factorizations into irreducibles. See [Gotti, Graia, Han and Liang, Proposition 3.3, Case 1](https://arxiv.org/pdf/2607.22669#page=6) and the [previous experiment](quadratic_primes.md). What happens to both sides if we make subtraction possible?

## Differences and equality

Take a pair of natural counts (a,b). Its value is a−b. Define (a,b) ≡ (c,d) iff a+d = b+c. Equal values give precisely this relation. The following operations descend to the equivalence classes because their values are respectively the sum, negative and product of the input values.

```text
(a,b) + (c,d) = (a+c,b+d)
−(a,b)        = (b,a)
(a,b) × (c,d) = (ac+bd,ad+bc)
```

The zero class includes (n,n) for all n and excludes (1,0). Every integer occurs. To choose a unique representative, `Trim` applies the predecessor b times to a and a times to b, stopping at zero in either direction. This gives (max(a−b,0),max(b−a,0)). The construction is the cancellative case of the [ring of differences, §3.1](https://pure.tue.nl/ws/portalfiles/portal/341648276/Thesis_BTW_Matt_Verhoeven.pdf#page=17).

## One term takes three different multiplications as arguments

`Mix w a m` accepts addition a, multiplication m and a map w acting on the product of the two second coordinates. It sends (x,y),(u,v) to

```text
(a (m x u) (w (m y v)), a (m x v) (m y u)).
```

The same term can take the result of an earlier application of itself as its multiplication argument.

| SK term | Meaning of an input pair | Effect of w |
| --- | --- | --- |
| `ZMul = Mix I A B` | two natural counts with opposite signs | two negatives give a positive |
| `First = Mix Twice Add ZMul` | two signed coefficients of 1,t | t² doubles the product |
| `Other = Mix I Add Act` | two elements of ℕ[t] with opposite signs | two negatives give a positive |

Here `A,B` add and multiply naturals, `Add` adds two counts componentwise, `Twice p = Add p p`, and `Act` is [multiplication in ℕ[t]](quadratic_actions.py).

**Claim.** For every input built from four natural counts, both paths below give identical observed counts even before `Clean` removes cancelling pairs.

```text
First p q
Flip (Other (Flip p) (Flip q))
```

Indeed `Flip` rearranges ((a,b),(c,d)) into ((a,c),(b,d)). These represent (a−b)+(c−d)t and (a+ct)−(b+dt). The inverse rearrangement is the same term. To see why multiplication commutes with it, expand into the sixteen products of one count from each input. A product goes into the positive column exactly when the signs agree. It goes into the t row exactly when just one contribution carries t. Two copies of t double the contribution in the ordinary row. These decisions are independent, so either order puts every contribution in the same place with the same weight. Addition is entrywise and also commutes with this rearrangement.

Equality of values in ℤ[t] means equality of both signed coefficients by irrationality of t. It is preserved by addition and multiplication by the formulas above. The raw-count claim compares the same inputs across routes. Padding an input with a cancelling pair can change those counts. Neither claim asserts identity of SK syntax.

**A wrong shortcut.** `Clean` applies `Trim` separately to the two inner pairs in the signs-first layout. `Flip` turns the representation of 1+t into ((1,1),(0,0)). Calling `Clean` on this layout erases the entire number. The correct operation in the second layout is `Flip ∘ Clean ∘ Flip`.

## The factors of seven

Put U = 1+t, V = t−1, X = 3+t and Y = 1+2t. Then

```text
UV = 1,    YV = 3−t,    X(YV) = 7.
```

So U becomes a unit, Y is a unit times 3−t, and 7 itself splits. In fact **every irreducible factorization of 7 or 7U in ℤ[t] has exactly the factors 3+t and 3−t up to order and units**.

Evaluate t at −3 modulo 7. This preserves multiplication because (−3)² ≡ 2 modulo 7. The map onto the field of residues mod 7 has kernel precisely the multiples of 3+t. One inclusion follows by evaluation. For the converse, write a+bt = (a−3b)+b(3+t). If the first summand is divisible by 7 then both summands are divisible by 3+t, since 7 = (3+t)(3−t). Thus 3+t is a nonunit, and whenever it divides a product the image of at least one factor must vanish. This proves primality. Evaluation at 3 proves the same for 3−t. They are not associates since the first evaluation sends 3−t to 6.

In any irreducible factorization of 7U, the prime 3+t divides one irreducible, which is therefore its associate. Cancel in the real numbers. What remains is a unit times the prime 3−t, hence a single irreducible up to a unit. The identical argument works for 7. This needs no unique factorization theorem for the whole ring.

The [interval step](root_two.py) multiplies a coefficient pair by 3+2t = U². Apply it to both halves of a difference, then multiply by V² = 3−2t. This restores the starting value. This inverse acts on signed coefficients and need not preserve the original domain of nonnegative pairs.

## Checks and limits

Run `python3 -B research/signed_quadratics.py` and `node research/check_symbols.js`. The SK terms and examples were chosen by hand and compiled by bracket abstraction. Two reducers check every pair of integer inputs with each count from 0 through 3, all 256 products with four counts per input drawn from {0,1}, the wrong cancellation, five displayed products, a nested product and five forward/backward steps. Each observation has a 500,000-step limit. Exhaustion leaves the result unknown. The browser replay checks each displayed product with and without an extra cancelling pair. The proofs above cover arbitrary natural counts and the factorizations of these two elements. We make no novelty claim.
