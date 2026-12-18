# The unique shortest empty / payload interface

[Program](minimal_option.py) · [Application to alternating erasers](alternating_zeros.md)

Minimize the total number of S and K leaves in three **separate, closed, ordered application trees** J, E, D. The requirements are open SK conversion laws on fresh f and x.

```text
J E f = E                  J (D x) f = f x
```

No sharing, extra primitives, restriction to normal forms, or equality only on selected tests. Under this measure the minimum is **12**, attained by just one syntactic triple.

```text
J = S S K                         3
E = S K                           2
D = S (K (S (S (K K)))) K         7
```

The trick is that `J t f →* t f t`. The slot receives the proposed action first and itself second. `E f E →* E`, while `D x f →* K (f x)` ignores that second argument. Normal order from the two original left sides takes 5 and 9 contractions. In particular, no extra identity combinator is needed as a dummy input.

## Discovery is different from certification

```sh
python3 -B research/minimal_option.py --discover
python3 -B research/minimal_option.py
```

The first command also replays discovery. Start three shared holes and split a demanded hole into S, K or an application. Count a block of h holes and m remaining leaves by the ordered binary forest count `2^m h binom(2m−h,m)/(2m−h)`, summed over permitted m (one completion with no holes). The total through 12 leaves is 200,548,440. With local limit 24, 813,751 splits exclude 200,371,677 assignments and leave one solution plus **176,762 unknowns** across 34,042 stopped blocks. A stopped rank or timeout gives no disproof.

The default command checks the separate lower bounds below. It does not rely on the first pass's prunings. It includes every raw tree at each tested size. We use confluence and normal-order standardization, in particular that a term reducing to a normal form reaches it in normal order. Background on [combinators](https://plato.stanford.edu/entries/logic-combinatory/) and [lambda reduction](https://www.cs.columbia.edu/~aho/cs3261/Lectures/L24-Lambda_Calculus_II.html).

## At least five leaves for J and E together

Evaluate `J p f` at the head, with p fresh. Until p becomes the head, substitution for p cannot affect those head steps. This computation must reach p.

* An infinite sequence would persist for `p = D x` and prevent normal order reaching `f x`.
* An unsaturated S or K could never expose f under that substitution.
* A head f would persist also for `p = E`, impossible since E is closed.

Some argument at the p head must still contain f. Otherwise substitution of `D x` cannot restore it. These tests and the empty law on **all 548** pairs of combined size at most five leave just `J = S S K` and `E = S K`. All required head tests and normalizations here finish.

## At least seven leaves for D, independently of J

Translate K and S to `λa b.a` and `λa b c.a c (b c)`. A common SK reduct implies β-convertibility. Thus it suffices to rule out conversion in this translation. Start exposing `D x`. Under leading lambdas use fresh formal parameters. In SK, an unsaturated primitive translates to an expression with a lambda after the supplied arguments are consumed. Applying to a fresh name and restoring that binder describes this very lambda body, without an η assumption.

There are two useful obstructions.

1. **Bare head.** If the result is `λa₁…aₖ.x`, the reader has to reach the slot as proved above. Supplying too few arguments leaves a lambda. Supplying enough leaves x at the head, possibly applied. Neither can reach `f x`.
2. **Protected occurrences.** Suppose every free x is inside an application headed by x with at least one argument, possibly in one of its arguments. Absence of x also qualifies. β-reduction preserves this property. An application headed by free x cannot be opened by reduction. Steps within its arguments preserve the enclosing application. Steps outside may move, copy or erase the protected subtree but cannot extract a bare x. Use capture-avoiding substitution throughout. Inserting such a term into the closed reader with f still preserves the property. The β-normal form `f x` violates it.

For the second test we can stop at an applied x without normalizing its arguments. At a different neutral head inspect its arguments recursively under the fresh binders. A bare x in a child makes the test inconclusive. Only the first test at the outermost level excludes a bare head. There are 3,238 trees through six leaves. Each is excluded, with the classification independently reproduced by a lazy evaluator of the lambda translation.

## Ties at seven leaves

Of 16,896 trees, 14,234 are protected, 2,647 have bare head, ten are candidates and five hit an inspection bound. Retain **all fifteen** remaining trees. Against the only minimal J and E, thirteen finish by direct normalization, with exactly one success. The other two are excluded by the following derivation, not a step limit.

```text
P = S J                L = J P                O = S (S S) S J
```

For any r reducing at the head to P, put `r′ = K r t`, which also reduces at the head to P. Normal order with any additional tail gives

```text
J r t →* r t r′ →* P t r′ → J r′ (t r′)
```

This repeats forever. Thus `L x` cannot expose a head. Also `O →* S P (J P)`, so

```text
O x →* P x (L x) → J (L x) (x (L x)) →* (L x) (x (L x)) (K (L x) (x (L x)))
```

The same infinite prefix is forced. For D equal to L or O, `J (D x) f` demands exactly such a head. This settles the two remaining cases, completing the finite proof of uniqueness at the global minimum.

## Shorter can cost more

Insert the triples into the same two moves, keeping the same bracket abstraction and full normal-order counting. The [template reader applying its slot to K](alternating_zeros.md) is the control.

| Interface | U, V leaves | U after U | V after V | U on left | V on right |
|---|---:|---:|---:|---:|---:|
| Template | 58, 67 | 51 | 66 | 68 | 76 |
| Minimum | 53, 62 | 76 | 100 | 60 | 69 |

The minimum saves steps on a successful transfer and costs more on repeated erasure. This comparison counts open terms with free maps and payload. It proves no minimum for either assembled move, elapsed time or shared code.
