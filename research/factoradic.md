# A factorial word as an action on arguments

[Try three readings](https://tertiozhang.github.io/algebra-in-sk/#numbers/factoradic) · [Code](factoradic.py) · [Beginner lesson](../book/en/natural-numbers.md#factoradic)

A fixed closed SK expression `Open` has the following property. Given **any finite ordered list of distinct positive integers**, there are arbitrarily large m for which `Open m` puts those argument positions first, in that order. Only the Church numeral m changes. The construction gives a sufficient m directly. It can be very large.

## One finite word

We reproduce standard factorial unranking, as in [Lexicographic Unranking of Combinations Revisited, section 2.1](https://www.mdpi.com/1999-4893/14/3/97). Labels start at 1 and ranks at 0. Write m digits low place first, omitting the forced zero at 0!. Digit dᵢ is between 0 and i inclusive. Its weight is i!. Repeated division by 2, 3, …, m+1 gives the digits as successive remainders. Substitution yields

```text
a = d₁ + 2(d₂ + 3(… + m(dₘ + (m+1)q)…))
  = Σ dᵢ i! + (m+1)! q.
```

Each remainder is forced. The largest sum is Σ i·i! = (m+1)! − 1 by telescoping. Thus at fixed width we get a bijection with the ranks 0 through (m+1)! − 1. A larger input wraps modulo (m+1)!. For arbitrary natural numbers omit high zeros to obtain uniqueness, taking the empty word for zero.

Use [Div](number_division.py) with a receiver for quotient and remainder, [Church successor N, addition A and multiplication B](natural_numbers.py), [Swap and Slide](permutation_sign.md) and [bracket abstraction](clock_bit.py).

```text
Step   := [h t a r] Div a r ([q d] h d (t q (N r)))
Digits := [m a h z] m (Step h) (K (K z)) a 2
Layer  := [d t r] A d (B r (t (N r)))
Value  := [w] w Layer (K 0) 2

Draw    := [d] d ([p] B (B p) Swap) I
Select  := [d p] B (Draw d) (B p)
Restore := [d p] B (B p) (Slide d)
Build   := [f w] w ([d t p] t (f d p)) I I
Deal    := Build Select
Undo    := Build Restore
```

A word w acts by `w h z = h d₁ (h d₂ (… (h dₘ z)))`. With the arithmetic reader the next radix r multiplies the rest. With Build the continuation t receives the router built so far. Thus larger places wrap the action of lower ones. No host digit extraction is needed between Digits and Deal.

In router composition `B p q`, p presents the rearranged arguments to q. With one fewer argument `B p` keeps the first card fixed and applies p to the tail. Each step of Draw pulls from one slot deeper in the tail and swaps the result into the first slot. Its inverse Slide moves the first item past d others. Select draws a card and runs the old router on the rest. Restore reverses these two actions. Induction from I proves the two-sided inverse law on arbitrary arguments, at arity m+1. Compare the induced position maps, not the syntax of the terms.

With i+1 cards left, skipping dᵢ bypasses exactly dᵢ blocks of i! completions in dictionary order. This proves the rank formula also counts earlier rows. For instance `Digits 3 17` reads as (1,2,2). Deal gives positions (3,4,2,1) and Undo gives (4,3,1,2).

## Which limit is being observed?

At stop m feed the router the labels 1 through m+1. Consider the label at each fixed **output** position as m grows. A pointwise limit here means eventual constancy at each position. One may equivalently leave all later positions unchanged at each finite stage.

```text
Loop   := [a g u] u a (g g)
Repeat := [a] (Loop a) (Loop a)
Prefix := [m l h z] m ([t q] q ([d r] h d (t r))) (K z) l
```

For `Repeat 1` the finite outputs are (2,3,…,m+1,1). Card 1 keeps moving. The pointwise limit sends i to i+1 and misses 1. The inverse rows start with m+1 and have no pointwise limit. Each finite composition is still the identity. This classical cycle example also appears in [Cameron on infinite permutation groups](https://webspace.maths.qmul.ac.uk/p.j.cameron/preprints/stand.pdf#page=7).

**Full sequence criterion.** For any legal digit stream, a pointwise limit along all stops exists exactly when the digits eventually equal a fixed c. Necessity follows from the first label dₘ+1. Conversely, for each fixed r the final r digits are eventually all c, so the first r draws give c+1 through c+r. The only bijective full limit is the identity. No execution must reach an infinite normal form.

## A single stream with every possible subsequential limit

```text
Cell   := [d t u] u d t
Range  := [b f z] b ([t d] f d (t (N d))) (K z) 0
Base   := [h] h I
Extend := [b t h] t ([w] Range b ([d] h (B w (Cell d))))
Stages := [g b] b (Extend b) Base I (g g (N b))
U      := Stages Stages 1
Open   := [m] Deal (Prefix m U)
```

Cell prepends a digit to a stream. Range folds the digits 0 to b−1 in increasing order. A finite block w acts on a tail, so `B w (Cell d)` appends d to the block. Base folds the single empty block. Each Extend replaces every block by its b one-digit extensions in order. After b iterations, folding with I concatenates **all** length-b blocks over 0,…,b−1 in dictionary order. Stages produces these finite stages successively, starting at b=1. Every finite prefix takes finitely many stages. The first digit position in stage b is at least b, hence all digits are legal.

<a id="address"></a>
### How to choose a stop

For distinct positive targets x₁,…,xᵣ let eᵢ be xᵢ−1 minus the number of earlier targets smaller than xᵢ. This counts exactly the free labels before xᵢ at draw i. Choose any b at least the largest target (so b ≥ r). In stage b use the block ending in eᵣ,…,e₁ with zeros on the left. Its zero-based index and its final digit position are

```text
index = Σ eᵢ b^(i−1)
m     = Σ_{j=1}^{b−1} j^(j+1) + b (index + 1).
```

Now m+1 ≥ b and the high-to-low skips of Open m start with the required eᵢ. For (3,1,2) the skips are (2,0,0). Block 002 ends at 18, block 0002 ends at 102. Every larger stage supplies another occurrence. Repetitions in a target are impossible because the finite rows are permutations.

**Consequence.** Along subsequences of stops of this one stream the possible pointwise limits are exactly the injections of positive integers into themselves. Necessity holds because a collision at two fixed positions would already have to occur in a finite permutation. For sufficiency take successively longer initial segments of an injection and use strictly increasing stages in the formula. This is a mathematical choice of observation times. An arbitrary noncomputable injection need not have a computable schedule. The finite term by itself does not encode a chosen infinite map.

## Evidence and limits

The operators, enumeration order, proofs and address formula were designed by hand. These are reconstructions and deductions without a claim of priority. The host computes the address. SK constructs the stream prefix and rearranges arguments. The formula avoids a search over stopping points but still requires a potentially expensive prefix when executed this way. The leaf counts exclude the input, output observer and observation schedule.

Run `python3 -B research/factoradic.py`. The two reducers check all 873 permutations of sizes 1–6 against lexicographic enumeration, with fresh arguments and both compositions. They also replay all 153 conversions through size 5 directly from Church ranks, the wrap at 41, 12 rotations, 102 generated digits, complete rows at stops 0–90, all 15 nonempty targets without replacement from 1,2,3 and the repeated target at 102. The argument for arbitrary lengths is separate from these finite checks.
