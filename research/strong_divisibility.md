# Can four terms certify strong divisibility?

Take arbitrary **positive integers** `a,b,c,d`. Set `X₁=c`, `X₂=d` and `Xₙ₊₂=a Xₙ₊₁+b Xₙ`. Fix any one stride `k ≥ 2`. The following are equivalent.

1. For every pair of positive indices, `gcd(Xₘ,Xₙ) = X_gcd(m,n)`.
2. Both `gcd(X₂ₖ,X₃ₖ) = Xₖ` and `gcd(X₂ₖ,X₄ₖ) = X₂ₖ` hold.
3. `d = ac` and `gcd(a,b) = 1`.

Thus the **same** two tests work on terms 2, 4, 6, 8 or on terms 3, 6, 9, 12, and so on. Only one of these windows is needed. Positivity, the fixed recurrence and the placement of the four terms are hypotheses.

[Try the tests](https://tertiozhang.github.io/algebra-in-sk/#numbers/strong) · [SK definitions and examples](../book/en/natural-numbers.md#can-four-terms-certify-a-whole-sequence) · [Search and checks](strong_divisibility.py)

The classification of second-order strong divisibility sequences is classical. See [Horák and Skula (1985), Theorem 4.1 and Corollary 4.2](https://www.fq.math.ca/Scanned/23-2/horak.pdf#page=7) for the wider integer case. We give a self-contained argument for positive inputs, including the sampled tests and their search bounds. We make no claim of priority.

## Why sampling works

The first condition immediately implies the second. To go back from two observations to the parameters, let `U₀=0`, `U₁=1` and use the same recurrence as for `X`. One step from the latest and previous terms is multiplication by the matrix `M`. Induction gives

```text
M   = [ a  b ]        M^k = [ U(k+1)   b U(k)   ]
      [ 1  0 ]              [ U(k)     b U(k−1) ]

T = trace(M^k) = U(k+1) + b U(k−1)
D = det(M^k)   = (−b)^k.
```

Let `Yᵣ=Xᵣₖ` for positive `r`. Every two-by-two matrix `H` satisfies `H² − trace(H) H + det(H) I = 0`, as direct multiplication shows. Applying this to `M^k` gives

```text
Y₃ = T Y₂ − D Y₁
Y₄ = T Y₃ − D Y₂.
```

The first test says `Y₂ = t Y₁` for a positive integer `t`, and `Y₃ = s Y₁` with `gcd(t,s)=1`. Since `s=Tt−D`, also `gcd(t,D)=1`. The second test says `Y₂` divides `Y₄`. Thus `t` divides `Ts`, hence `t` divides `T`.

**The crucial inequality excludes every proper divisor.** The top row of the matrix gives

```text
t = X(2k)/X(k) = U(k+1) + b U(k) X(k−1)/X(k) > U(k+1) > T/2.
```

Here `k ≥ 2` guarantees a positive `X(k−1)`, and `U(k+1) = a U(k)+b U(k−1) > b U(k−1)`. Thus `t=T`. As `T ≡ a^k (mod b)`, coprimality with `D` forces `gcd(a,b)=1`.

To recover the seeds, temporarily extend the sequence backwards over the rationals by setting `X₀=(d−ac)/b`. The same matrix identity at the preceding step gives

```text
X(2k) − T X(k) = −D X₀ = (−b)^(k−1) (d−ac).
```

The left side vanishes. Since `b` is positive, `d=ac`. The rational extension occurs only in this proof.

## Why the parameters suffice

With `d=ac` we have `Xₙ=c Uₙ`. Modulo `b`, `Uₙ ≡ a^(n−1)` for `n ≥ 1`, so every positive-index term is coprime to `b`. Adjacent terms are coprime by descending through the recurrence to `U₁=1`. For `i,j ≥ 1` the same matrix formula yields

```text
U(i+j) = U(i+1) U(j) + b U(i) U(j−1)
gcd(U(i), U(i+j)) = gcd(U(i), U(j)).
```

We can subtract the smaller index from the larger until they agree. This is Euclid’s algorithm on the indices. Multiplying both values by `c` multiplies their GCD by `c`, proving the full law for `X`.

## How early can the tests stop?

Count only fixed tests of the form `gcd(Xᵢ,Xⱼ)=X_gcd(i,j)` with `1 ≤ i < j ≤ N`, accepting exactly when they all pass. No direct inspection of the four parameters is allowed in this comparison.

| Largest allowed index N | Fewest tests | Reason |
| --- | --- | --- |
| 2 through 5 | Impossible | Even all the tests miss the same counterexample. |
| 6 or 7 | 3 | Use (1,2), (3,4), (3,6). No pair suffices. |
| 8 | 2 | Use (4,6), (4,8). No single test suffices. |

For `a=2,b=c=d=1`, the sequence starts `1,1,3,7,17,41`. Every pair through 5 passes, but 3 does not divide 41. This explains the failure of stride 1 as well.

**Three early tests.** The test at (1,2) allows division of the sequence by `c`. Write the normalized terms as `1,t,s,r,…` with `s=at+b`, `r=as+bt`. The test at (3,4) gives `gcd(s,r)=1`, hence `gcd(s,bt)=1`. In particular `gcd(a,b)=gcd(a,s)=1`. The sixth normalized term is `(a²+b)r+ab s`. By (3,6), `s` divides it, so `s` divides `a²+b`. Subtracting `s=at+b` and cancelling `a` gives `s | a−t`. Positivity gives `s>|a−t|`, forcing `a=t`.

**Lower bounds by finite counterexamples.** There are 21 nontrivial pairs of indices through 7 and exactly 210 ways to pick two of them. The search starts with all 210 proposals. Every invalid recurrence rules out all proposals whose two equalities it satisfies. The script prints 13 parameter tuples that together exclude all 210. The same procedure with single tests through 8 leaves none. These negative conclusions extend to unbounded parameters because each rejected proposal already has a concrete counterexample. We do not infer a general lower bound at larger indices.

**Survival is weaker than proof.** With parameters from 1 to 12, nine two-test proposals through 8 survive. Dividing both seeds by their GCD preserves every equality, so the search skips redundant scales. One survivor uses (4,5) and (4,8). For `(a,b,c,d)=(2,28,8,1)` the first eight terms are

```text
8, 1, 226, 480, 7288, 28016, 260096, 1304640.
```

The two proposed GCDs are 8 and 480 as required, yet `gcd(480,28016)=16` instead of 1. We certify the chosen tests by the proof above and do not classify all the other survivors.

## What happens inside SK?

`At` iterates a transformation of a two-input function, with the index minus one as the iteration count. `Check` implements the parameter criterion using the existing SK Euclidean algorithm. `Guard` takes the recurrence and two indices. With a valid family it computes one term at the GCD of those indices. With an invalid family it returns the fallback even when both indices are open variables. This rules out using the shortcut as a general identity. It does not declare a particular pair unequal.

The recurrence family and SK terms were designed by hand. Python searches test pairs. The browser uses exact integer arithmetic for the four cards and both GCD comparisons. Its family decision and guarded result run the generated SK terms.

Run `python3 -B research/strong_divisibility.py` and `node research/check_symbols.js`. The host checks 145,152 windows, covering all four parameters from 1 to 12 and strides 2 through 8. It checks every pair through 32 for 303 valid parameter tuples. Two reducers check 256 SK decisions, 20 direct term values, 24 guarded requests and three open rejections. Each observation allows 500,000 reductions. Exhaustion counts as unknown. The browser tests cover six example sequences, five strides and four index pairs.
