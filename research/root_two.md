# A finite SK name for √2

The [previous experiment](rational_paths.md) interprets a positive rational as a program. We now search for a nonempty program that would fix √2, then run it **only on rational inputs**. The search uses exact symbolic arithmetic in Python. All interval endpoints are calculated by the two SK rules.

## What was searched

We chose the target and the two moves L(x) = x/(1+x), R(x) = x+1. For background on periodic paths from quadratic irrational roots see [Lionel Ponton, Proposition 3](https://arxiv.org/pdf/1709.00473#page=6). Here the search follows forced parents.

Put t = √2. It is irrational. If a/b in lowest terms had square 2, then a would be even by a² = 2b². Substituting a = 2k makes b even as well, a contradiction.

A positive output above 1 forces a final R with parent x−1. An output below 1 forces a final L with parent x/(1−x). Starting with the desired output and undoing one move at a time gives

```text
output     undo     parent
t           R       t − 1
t − 1       L       t/2
t/2         L       t + 1
t + 1       R       t
```

Use t² = 2 and 1 < t < 2 to check each line. None of the three intermediate values is t. Reading the removed letters backwards gives RLLR. Every positive-length return must end with this block. Removing it leaves another return, so all returning words are powers of RLLR. This proves minimality in the L,R alphabet. Shortest unrestricted SK syntax is a different question.

The [program](root_two.py) carries a ratio of two expressions r+s·t with integer coefficients. To compare them it subtracts, comparing squares only after checking signs. To detect a return it checks whether the numerator equals t times the denominator, coefficient by coefficient. Its budget is 16 inverse moves. It stops after four. The search never reads a decimal approximation.

## From a rational to an operator

```text
Pair := [abh] h a b
One  := Pair 1 1
L    := [x] x ([ab] Pair a (A a b))
R    := [x] x ([ab] Pair (A a b) b)

Jump := B R (B L (B L R))
High := R (L One)
Root := [n] Pair (n Jump One) (n Jump High)
```

A is addition and B is composition. The [bracket compiler](clock_bit.py) produces closed SK terms. Jump is the program for 7/5, since RLLR takes 1/1 there. On the right of the [path product](rational_paths.md), 7/5 thus acts by

```text
a/b  →R  (a+b)/b  →L  (a+b)/(a+2b)
     →L  (a+b)/(2a+3b)  →R  (3a+4b)/(2a+3b)

Root 1 h  →* h (Jump One) (Jump High)
          ⇒  h (7/5) (17/12)
```

For example, (3/2) ⋄ (7/5) = 17/12. Reversing the factors gives 19/12, even higher than the starting upper bound 3/2. This failure to tighten the interval leads to a second limit below.

## What the number means

At round n, Root gives a lower pair (a,b) and an upper pair (c,d) to a reader. We identify rational endpoints by cross multiplication. A valid interval name supplies nested rational bounds with a known width tending to zero. Two such names represent the same real when their unique enclosed points coincide, equivalently when their intervals overlap at every common index. This is a mathematical criterion, with no general decision procedure assumed.

Write J(x) = (3x+4)/(2x+3). The matrix has determinant 1. Direct expansion gives

```text
(3a + 4b)² − 2(2a + 3b)² = a² − 2b²
J(x) − x = 2(2 − x²)/(2x + 3)
```

Thus a²−2b² stays −1 and c²−2d² stays +1. Both denominators are positive. The lower endpoint rises strictly and the upper falls strictly, with √2 between them. Applying the same determinant-one matrix to both columns preserves bc−ad = 1. Consequently the width is exactly 1/(bd). Both fractions stay at least 1, so each denominator increases by a factor of at least five. The width is at most 1/(2·25ⁿ).

This is an effective precision guarantee. To obtain error below 1/M for a positive integer M, choose n with 2·25ⁿ ≥ M and take either endpoint. Only finitely many operations are needed for each fixed n. No endpoint equals √2.

There is also a sharp bound on the *denominator* of any p/q strictly inside. Both bp−aq and cq−dp are positive integers. Expanding proves

```text
q = d(bp−aq) + b(cq−dp) ≥ b+d.
```

The mediant (a+c)/(b+d) makes both integers 1, so it attains the minimum. This is the [Farey neighbor property](https://arxiv.org/pdf/2001.00086#page=27). At round two the width is 1/2030 and the first possible denominator is 99, attained by 140/99.

## Reordering the same instructions changes the limit

```text
First := [n] n Jump High
Last  := [n] R (L (n Jump One))

First 1 ⇒ 17/12      Last 1 ⇒ 19/12
First 2 ⇒ 99/70      Last 2 ⇒ 111/70
First 3 ⇒ 577/408    Last 3 ⇒ 647/408
```

Let T(a,b) = (a+2b,a+b). Then T² is Jump on pairs, and T(1,1) = (3,2). Thus T commutes with Jump. If Jump repeated n times takes (1,1) to (a,b), the first order gives T(a,b). Executing LR last gives (2a+b,a+b). Their fractions sum to

```text
(a+2b)/(a+b) + (2a+b)/(a+b) = 3.
```

The first sequence tends to √2, so the second tends to 3−√2, with exactly the same absolute error at every round. All words in each comparison have the same letter counts. The position of the extra LR determines the limit.

## Reproduce

Run `python3 -B research/root_two.py`. The independent matrix check scans all 8,191 words through length 12. Sixteen SK inputs compare Jump with the interpreter for 7/5. Two reducers replay rounds 0 through 3, stopping as unknown after 500,000 contractions per observation. Direct integer checks cover all denominators through the minimum in each interval. A separate recurrence checks 64 rounds with integer arithmetic. Run `node research/check_symbols.js` to verify the browser terms including both orders at rounds 0 through 3.

The target, representation, seeds, search strategy and proof are human choices. The inverse search determines the word. The finite experiments test implementations, and the identities prove the all-round statements. This exercise reproduces classical mathematics without claiming a new theorem.

[Interactive demonstration](https://tertiozhang.github.io/algebra-in-sk/#numbers/root-two) · [Beginner lesson](../book/en/natural-numbers.md#read-the-square-root-of-two-from-a-finite-program)
