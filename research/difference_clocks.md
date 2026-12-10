# The least polynomial degree of a repeating light

[Play the clock](https://tertiozhang.github.io/algebra-in-sk/#numbers/differences) · [SK definitions](../book/en/natural-numbers.md#how-can-a-row-of-additions-make-a-light-blink) · [Reproduce the experiments](difference_clocks.py) · [中文证明](../研究日志.md#L7949)

Fix a nonconstant repeating sequence w of zeros and ones, starting at index zero. Let q be its **least** period. For m ≥ 2, seek a rational polynomial P that takes integer values at all nonnegative integers and satisfies P(n) ≡ w(n) modulo m for every n ≥ 0. We minimize the degree of P. The output symbols are the residues 0 and 1 themselves. This is a restriction on the representation of a clock, with no restriction on clocks implemented by other SK programs.

## The answer

A solution exists exactly when q = pˢ and m = pᵃ for the same prime p, with s,a ≥ 1. In that case set h = q/p and u = q − h. Write one lap as p rows of h entries. Count the ones in each column and reduce these h counts modulo p. Call the resulting cyclic row H. Let t be the index of its last nonzero forward difference row modulo p, with H at index zero.

**The least degree is a·u + t.** All t from 0 through h − 1 occur. One can design a pattern at any requested degree without searching among the $2^q$ possible words.

| One lap | Column counts before reduction | Degree mod 2 | Degree mod 4 |
|---|---|---:|---:|
| `00001111` | 1, 1, 1, 1 | 4 | 8 |
| `00011011` | 1, 0, 1, 2 | 5 | 9 |
| `00010111` | 0, 1, 1, 2 | 6 | 10 |
| `00000001` | 0, 0, 0, 1 | 7 | 11 |

The first three patterns all have four lights on. The last two of those three even have the same multiset of column counts. Order matters.

## From a polynomial to a finite row of additions

Write E for the shift by one and Δ = E − I. The k-th forward difference of a sequence at zero is cₖ = (Δᵏw)(0). Expanding Eⁿ = (I + Δ)ⁿ gives, over integers or any residue ring,

```text
w(n) = Σₖ₌₀ⁿ C(n,k) cₖ.
```

Here C(n,k) counts k-element subsets and is the value of the polynomial x(x−1)…(x−k+1)/k!, with C(x,0) = 1. Each difference reduces the degree of a nonconstant rational polynomial by one. Hence for a degree bound d, integer values at 0 through d suffice to give integer c₀ through c_d and prove integrality at all natural numbers. Without a degree bound one can add C(x,d+1)/2 and change the next answer by a half while preserving the samples.

Modulo m the least degree is precisely the index D of the last nonzero **whole** difference row, when one exists. Necessity follows by differencing any proposed polynomial. For sufficiency, choose integer representatives of c₀ through c_D and use the finite sum above. The last nonzero row is constant since its difference is zero, so its first entry is nonzero. One zero first entry alone cannot stop the procedure. The cyclic row has only $m^q$ possible states, so an exact nonzero repetition proves impossibility.

In the [SK implementation](difference_clocks.py), `Ring` (named `DIFF` in Python) combines neighbors on a circle by subtraction modulo m. `Take` collects a specified number of first entries. During replay the state is the column of differences at the current position. `Clock` adds each entry to its old right neighbor modulo m with zero beyond the end, implementing E = I + Δ. The underlying `Sweep` accepts the binary operation and the boundary value as arguments. The same SK term works in both directions. `Tick` uses ordinary natural addition, giving e.g. the handshake counts from [0,0,1]. Signed differences outside modular arithmetic can be stored as [pairs of counts](surjections.py).

## Why the prime must match

For any prime p dividing m, reduce a putative solution modulo p. Choose pᵇ greater than its degree. In characteristic p the intermediate binomial terms vanish, giving

```text
E^(pᵇ) = I + Δ^(pᵇ).
```

The last term kills the polynomial, so pᵇ is a period. The two output symbols remain distinct modulo p. Thus the original least period q divides pᵇ. Since q > 1 this forces a unique prime for both q and m. For instance modulo 6 the pattern 01 has difference rows (0,1), (1,5), (4,2), (4,2), … . Changing the lit symbol to 3 changes the problem and allows the linear solution 3n.

## Reading the degree modulo p from a shorter row

Now suppose q = pˢ. Modulo p we have Δʰ = Eʰ − I. Since (X − 1)^(p−1) = 1 + X + … + X^(p−1) over the field of p elements,

```text
Δᵘ w = (Eʰ − I)^(p−1) w = Σⱼ₌₀ᵖ⁻¹ E^(jh) w.
```

This is H repeated p times. If every column were constant then h would be a period. Some column therefore contains between 1 and p − 1 ones, so H is nonzero. As Δʰ annihilates H modulo p, its last nonzero row has index 0 ≤ t < h. The degree modulo p is exactly r = u + t.

## Why each additional power of p costs exactly u degrees

All differences in this paragraph act on the original integer sequence. Periodicity gives the recurrence for n ≥ q

```text
Δⁿ w = −Σⱼ₌₁^(q−1) C(q,j) Δ^(n−q+j) w.
```

A summand spends v = s − vₚ(j) factors of p and lowers the index by q − j. Indeed j C(q,j) = q C(q−1,j−1), and every coefficient of (1+X)^(q−1) is nonzero modulo p, by dividing $1+X^q$ by 1 + X. Each drop is at most v·u. With v = 1 the smallest possible j is h. With v ≥ 2 the drop is strictly below q ≤ 2u. Equality occurs only for j = h.

Expand until indices fall below q, discarding paths spending at least a factors. Put D = r + (a−1)u. Starting at n ≥ D, a surviving path cannot stop with cost less than a−1, since its remaining index would be at least r + u ≥ q. At cost a−1 the remaining index is at least r. Every index above r gives a row divisible by p and hence vanishes after multiplication. At n = D exactly one path lands on r, using j = h at every step. It contributes

```text
(−C(q,h))^(a−1) Δʳ w
```

which is nonzero modulo pᵃ. For n > D there is no such path. This proves the exact lift, including a = 1 where the path is empty.

## Designing a signal of specified degree

For 0 ≤ t < h choose the count in column i to be the representative of C(i,t) modulo p in 0 through p−1. Fill that many entries from the top with ones, the rest with zeros. This row of counts has period dividing h modulo p by the same shift identity, and its t-th difference is the constant 1 by Pascal's formula. Column t has exactly one light, excluding period h and hence every proper divisor of q. The signal attains degree a·u + t.

The minimum occurs precisely when every column has the same number k of lights, 1 ≤ k < p. With the start fixed, there are $\sum_{k=1}^{p-1}\binom{p}{k}^h$ such words. At p = 2 the full count at excess t is 2^(h+t). Indeed modulo 2 the top coefficient at r = h+t must be 1 and the r earlier coefficients are independent. The resulting sequence has period dividing q and cannot have period h because Δʰ does not kill it. The lift preserves these classes.

## Scope and checks

The binomial basis is classical, see [Chabert's survey](https://www.lamfa.u-picardie.fr/chabert/graz.survey.pdf#page=3). For related degree bounds and periodic Boolean functions see [Sun et al., §§2–3](https://pw384.github.io/assets/papers/degm.pdf#page=6) and for the wider functional-degree setting see [Clark and Schauz](https://arxiv.org/abs/2201.02763). We give the cyclic-row argument and synthesis rule for this representation without claiming historical priority.

Run `python3 -B research/difference_clocks.py`. It exhausts binary words of exact periods 2, 3, 4, 5, 7, 8 and 9 at three precisions each (2760 cases). It checks 273 direct constructions for periods 64, 81, 125 and 49. The program independently differences the full row, checks the degree predicted from the shorter counts and verifies the replay for the small words. The 160 SK observations use two reducers and compare lists of Church values in order. For larger examples Python supplies the next row as fresh input after checking each SK result. The composed extractor is also checked on the short examples. The browser uses the same split and verifies a full lap. The general proofs are mathematical arguments outside the SK evaluator.
