# Exactly which hints restore addition to a K tower?

[Run the example](https://tertiozhang.github.io/algebra-in-sk/#numbers/tower-hints) · [Source](tower_hints.py) · [Previous obstruction](tower_numbers.md)

Wrapping I in n copies of K gives a natural number with an easy successor and predecessor but no uniform addition. Suppose we keep the tower and attach one more natural number. How much must that hint tell us?

**It suffices, and is necessary, to compute an upper bound for the height from the hint alone.** The bound can be very loose. Even the ability to double these numbers already forces such a bound.

## The exact interface

Use ordinary SK conversion, without η, reflection on syntax or a size oracle. Here `K^n t` denotes n nested K wrappers. With `B = S (K S) K`, put

```text
I       = S K K
N       = S B
V₀      = K I
Vₘ₊₁    = N Vₘ
Tₙ      = K^n I
Pair    = [x y h] h x y
Dₙ      = Pair Tₙ V_{c(n)}
```

V is a fixed choice of Church numeral tree, including `V₁ = N V₀`. Equality of hints is ordinary convertibility to this fixed representative. Allowing auxiliary data inside numerals that merely behave alike on two test arguments could change the problem. A hint function c is any total computable function on the natural numbers. We require correctness on the indicated carrier, with no promise about malformed pairs.

The following are equivalent.

1. There is a partial computable function b defined at every used hint j, with `n ≤ b(c(n))` for all n.
2. One closed SK operation reads Dₙ as a Church count, giving `fⁿ z` on fresh markers f and z.
3. One closed SK operation adds Dₙ and Dₘ to produce Dₙ₊ₘ.
4. One closed SK operation sends Dₙ to D₂ₙ.

The classification concerns existence. It does not decide whether an arbitrary program has any of these properties. No bound is imposed on program size, memory or running time. The decoder can be specialized to the hint function.

## How a bound becomes a reader

For a bound b prepare b+1 arguments, indexed from zero. To produce `aⁿ z`, argument i is `K^(b−i) (aⁱ z)`. Apply Tₙ to them. When n ≤ b, n wrappers discard the first n arguments. I passes through the next one, whose b−n wrappers discard the rest. This is an equality on arbitrary a and z.

The number of arguments can be built inside SK, without generating a new program for each bound. The following short names use [bracket abstraction](clock_bit.py).

```text
Seed           = Pair I ([i t] t i)
Extend a w f   = Pair (B K w) ([i t] f (a i) (t (K (w i))))
Step a v       = v (Extend a)
Select a z b t = b (Step a) Seed ([w f] f z t)
Read           = Select N V₀
```

After j steps the first field wraps its input j times. The other field, on i and t, applies t to the j+1 prepared arguments starting with payload i. Extend prepends the new first argument, then calls the previous field starting at a i. This proves the invariant by induction. Read returns the actual Vₙ. At n = b+1 it returns I because every supplied argument is discarded. The bound is a precondition.

For (1) ⇒ (2), use b on the second field, and Select on the first. For (2) ⇒ (3), apply the reader to N and V₀, perform Church addition and re-encode the sum. Iterating K on I produces the tower. Compute the new hint from the sum and use its Church iterator on N and V₀ to obtain the specified syntax up to SK conversion. These existence steps use ordinary [representability of computable functions](https://www.cis.upenn.edu/~cis5110/Kleene-lambda-definability-1936.pdf) and [combinatory abstraction](https://plato.stanford.edu/entries/logic-combinatory/). Equivalently, one can compile a register machine using Church data, zero tests and explicit recursion. The programs below implement a concrete instance. Addition immediately gives (4).

## Why even doubling forces a bound

Suppose Double works. For a given j simulate

```text
Double (Pair x Vⱼ) K
```

with x fresh. The final K projects the tower. Count outer K layers r by head reduction, entering the sole argument of each rigid K. For a used j the computation must reach either an unsaturated S at a base I, or a first demand for x. Infinite head reduction or infinitely many forced K layers would persist for a valid substitution. That would contradict the finite normal form T₂ₙ by [normal-order normalization](https://ir.cwi.nl/pub/5468/5468D.pdf#page=23).

* At the base every valid substitution must have `2n = r`, so r suffices.
* At x suppose there are k arguments. For n ≥ k substitution of Tₙ discards them all and leaves exactly r+n−k layers. Thus `2n = r+n−k` and n = r−k. All remaining possibilities have n < k. In either case `max(r,k)` is a valid bound.

The simulation needs only j and the fixed program. It may diverge for unused j, as allowed. This proves (4) ⇒ (1). The argument already works for a doubling program that returns just the plain tower.

**Sharp first demand.** Suppose j names at least two heights and we ask for an answer in the open form `aⁿ z`. Evaluate the decoder on `Pair x Vⱼ` and these two fresh markers. Follow the chain of output a's until x is demanded. It must be demanded, since otherwise the same completed marker chain would serve both heights. For k supplied arguments and n ≥ k, the resulting suffix is a tower, never a marker chain. Consequently k is strictly larger than every height in this class. Select with the largest height as bound attains k = maximum + 1. This is a count of arguments at first demand, not of all reductions or peak memory. Under our total computable c, the maximum on used hints is available by checking through the bound.

## A hint from divisibility

Take `c(n) = φ(n+1)`. Euler's totient φ(m) counts the numbers from 1 through m coprime to m. The shift keeps zero in the domain. For example 4, 7, 9 and 11 share hint 4. The hint alone does not distinguish them.

The [classical bound](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1329.pdf#page=6) `m ≤ 2φ(m)²` has a short proof. In the product for `m / φ(m)²` each prime power pᵉ contributes `p^(2−e)/(p−1)²`. This is at most one for odd p and at most two for p = 2. The empty product handles m = 1. Thus b(j) = 2j² is safe. The display deliberately uses this loose bound, so hint 4 prepares 33 positions. The [inverse totient calculation](inverse_totients.md) gives the sharp maximum height 11 for this particular hint. Twelve positions would suffice.

```text
Bound u   = B Two (B u u)
Restore p = Read (Bound (p V₀)) (p K)
Take m g i = Visible m i N I (g (N i))
Phi m      = m (Take m) (K V₀) I
Encode n   = Pair (n K I) (Phi (N n))
Add p q    = Encode (Plus (Restore p) (Restore q))
```

Here Two is N I, Plus is `B S (B B)` and [Visible](visible_patches.py) is the coprimality test using the existing Euclidean program. Bound is an iterator of length 2u², sufficient for Select. Phi counts by wrapping the continuation in N exactly on coprime indices. On the displayed inputs 7 and 11, Add produces the full code of 18, with new hint φ(19) = 18. The term uses neither the inverse table nor a host integer between steps.

## Boundaries and a counterexample

* A fixed modulus, the number of divisors of n+1, and the set of prime factors of n+1 each fail. They have infinite classes, witnessed respectively by arithmetic progressions, primes and powers of two.
* Any unbounded nondecreasing total computable hint works, however slowly it grows. Scan until its value exceeds the given hint. The cost may be enormous.
* **At most two heights per hint is still insufficient.** Set c(2i) = 2i. For odd input 2j+1 decode j as a pair (i,t) using a computable bijection. If program i on blank input halts for the first time at step t, return 2i. Otherwise return 2j+1. This hint is computable by a bounded simulation. Every even hint has one or two preimages, and every odd hint has at most one. A bound at every even hint would let us search the bounded interval for an odd preimage, deciding [the halting problem](https://plato.stanford.edu/entries/recursive-functions/). Thus finite ambiguity alone is insufficient.
* Adding a nonconstant **finite-range** hint can even break saturated predecessor. If a label occurs infinitely often, the predecessor's output label must be constant on that class. Otherwise apply the predecessor, project its label and read with free markers. The first demand for the unknown tower with k arguments fails on all heights at least k, exactly as above. Thus the preceding label of each recurrent label is determined and recurrent. Starting at any occurrence and walking back shows the label at height zero is recurrent. Its preceding label is itself by saturation. Walking back from arbitrarily late occurrences of it proves all labels equal. For parity alone, predicting the previous parity at an even height would already distinguish zero from every positive even height.

## What was checked

```sh
python3 -B research/tower_hints.py
```

The code checks all 561 height/bound pairs through bound 32, the 33 first overshoots, 33 symbolic argument counts, inverse totient classes through hint 12, encoding and recovery through height 31, and 51 full additions. In this implementation the answer 7+11 takes 7,179 ordinary contractions to read on two markers and 190,275 to return the entire canonical pair. The latter includes recomputing its totient. The browser exercises all 16 ordered pairs in the four-height example.

The question, interface, reader and proof were chosen by hand. SK performs the arithmetic. Python supplies the independent finite controls and the proof of necessity is external. The starting obstruction is [Nour's Theorem 2](https://arxiv.org/pdf/0905.0755#page=4). We make no priority claim for the hint criterion.
