# A remainder predicts a distant factorial digit

[Try the reader](https://tertiozhang.github.io/algebra-in-sk/#numbers/factorial-fraction) · [Program](factorial_fraction.py) · [First lesson](../book/en/natural-numbers.md#factorial-fraction)

Let q be a positive integer, 0 ≤ a < q an integer, and c either 0 or 1. Read

```text
x = (a + c(e−2))/q = Σ dₙ/(n+1)!    (n ≥ 1, 0 ≤ dₙ ≤ n).
```

The digits come from ordinary long division with changing radices. We give an exact test for jumping by q places. If hₙ is the remainder **entering** column n, then

```text
dₙ₊q = dₙ + hₙ    if and only if    q divides (a−2c)n!.
```

The same factorial divisibility test tells us both when a rational expansion stops and when a predictable pattern starts for the irrational case. The digits themselves need not repeat.

## What the SK word means

A stream of ones has value 1/2! + 1/3! + … = e−2, by the exponential series. The first m digits of any legal stream give a lower bound, and the remaining error is at most 1/(m+1)! since n/(n+1)! = 1/n! − 1/(n+1)!. We use the terminating version at ambiguous endpoints. For example, 1/2 is either a 1 followed by zeros or a 0 followed by maximal digits 2,3,4,…. This is classical Cantor series arithmetic. See [Diao on repetitions in mixed bases](https://people.ohio.edu/diao/papers/Irrationality.pdf#page=1).

Use [Prefix, Repeat, Value and Deal](factoradic.md), [Div with a quotient and remainder receiver](number_division.py), [Church successor N, addition A and multiplication B](natural_numbers.py) and [SK abstraction](clock_bit.py).

```text
Cut    := [q x r u] Div (A (B r u) x) q
Turn   := [q h x t r u] Cut q x r u ([d v] h d (t (N r) v))
Split  := [q a w h z] w (Turn q h) (K (K z)) 2 a
Stream := [m c] Prefix m (Repeat c)
Word   := [q a c m] Split q a (Stream m c)
```

At column n put r = n+1, u = hₙ. Start with h₁ = a and divide

```text
(n+1) hₙ + c = q dₙ + hₙ₊₁,     0 ≤ hₙ₊₁ < q.
```

The quotient is in 0,…,n. Turn emits the quotient and passes the new remainder to the rest of the word. Divide the equation by (n+1)! and sum. The remainder terms cancel except for a at the start and −hₘ₊₁/(m+1)! at the end. The latter tends to zero. This proves the real-number interpretation without evaluating a real number in the reducer.

`Word 12 11 0 3` and `Word 4 3 1 3` both emit 1,2,2. Either word gives 17 under Value and passes arguments 3,4,2,1 to a receiver under Deal. Their source values are 11/12 and (e+1)/4. A fourth digit separates them, 0 versus 1. Agreement under these finite observations does not equate their sources.

<a id="jump"></a>
## Why the starting point is exact

Let Eₙ = Σ n!/j! for j from 0 to n inclusive. Then E₁ = 2 and Eₙ₊₁ = (n+1)Eₙ+1. Induction gives

```text
hₙ ≡ (a−2c)n! + c Eₙ   (mod q).
```

**Period of the reference sequence.** Write Eₙ as the sum of the products of the first j factors of n, n−1, …, 1, including the empty product. Replacing n by n+q leaves each of these n+1 products unchanged modulo q. Each extra product contains q consecutive integers if its length is at least q. For shorter extra products its length is greater than n, so it includes the factor (n+q)−n = q. Hence Eₙ₊q ≡ Eₙ. Also q divides (n+q)!. It follows that hₙ₊q = hₙ exactly when q divides (a−2c)n!.

**No accidental one-step success.** At column n+q, using hₙ instead of hₙ₊q predicts dₙ+hₙ. At this radix, increasing the incoming remainder by one adds n+q+1 to the dividend, more than q. Distinct remainders give distinct quotients. Thus agreement of the digit test forces agreement of the remainders. Once the divisibility test holds, it persists and

```text
d(n + jq) = dₙ + j hₙ     for every integer j ≥ 0.
```

**How early?** Put b = q/gcd(q,a−2c). The first safe n is the least positive T with b dividing T!. For b = 1 use T = 1. Otherwise take the maximum of the first factorial indices for the exact prime powers of b, using the [existing inverse valuation algorithm](factorial_zeros.md). With c = 0 this b is the reduced denominator and hₙ vanishes exactly from T on. The shortest finite expansion uses T−1 digits. Any expansion ending after m digits has denominator dividing (m+1)!, proving minimality independently.

**How short a stride?** For c = 1 the least eventual period of h is q. If r is any eventual period, subtract the two updates a distance r apart. Then q divides r hₙ for all late n. At any sufficiently large multiple n of q, hₙ ≡ 1 modulo q, forcing q to divide r. In fact q is also the smallest stride along which all late digit sequences are arithmetic progressions. If stride r works, dₙ/n converges along each residue class modulo r. Since dₙ/n − hₙ/q tends to zero, the finite set of possible remainders must stabilize in each class. This makes r an eventual period of h. The jump formula proves sufficiency for q.

## Executing a jump

```text
Pass := [q c t r u] Cut q c r u ([d v] t (N r) v)
Jump := [q c j r u] Cut q c r u ([d v] A d (B j u))
At   := [q a c i j] i (Pass q c) (Jump q c j) 2 a
```

The host chooses n and j with target n+jq, using n in [T,T+q−1] after onset and a direct read before it. At receives i=n−1 and j. It traverses i columns and computes the last digit and correction in SK. Raw At expects the caller to check the condition for a nonzero jump. The Python entry `digit` and the browser do this. The browser finds T by multiplying successive residues modulo q.

For (e−2)/12, T = 3. Starting at 2 would predict digit 14 as 0+1=1. Its actual value is 6. Starting at 3 works, with d₃=1 and h₃=4. Digit 51 is 1+4×4=17, and digit 12003 is 1+1000×4=4001. The last example uses 39,973 SK contractions. At digit 51, direct evaluation takes 180,279 and the jump takes 2,125. These counts exclude planning and include reading a Church numeral. Output size still matters.

## Evidence

The operators and proof were designed by hand. No priority claim is intended. Run `python3 -B research/factorial_fraction.py`. The host checks 357,760 column pairs for all q through 64, all a and both c, taking the first 2q positions for each source. For q through 12 the dual SK reducers check 156 twelve-digit words, their scaled prefix floors from an independent factorial sum, and a jump for each source. They also replay the two readings of 1,2,2 and the early-jump counterexample. The general claims follow from the proof above.
