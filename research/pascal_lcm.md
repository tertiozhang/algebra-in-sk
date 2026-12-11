# Prime powers across one Pascal row

Let row n consist of all binomial coefficients C(n,k), with columns k from 0 to n and n ≥ 0. Its least common multiple L(n) must take the largest exponent of each prime p from somewhere in the row. Row 8 reads **1, 8, 28, 56, 70, 56, 28, 8, 1**. The middle entry is the largest, yet it contains only one factor of two. Columns 1, 3, 5 and 7 each supply three. The row LCM is 280 = 2³ × 5 × 7. No individual entry equals it.

## How many borrows can occur?

Set m = n+1, let a be the exponent of p in m, and choose e such that $p^e \le m < p^{e+1}$. For $q=p^j$, subtracting k from n borrows across the boundary q exactly when $k\bmod q>n\bmod q$. Each such boundary adds one to the exponent of p in C(n,k). Indeed the contribution from multiples of q in the three factorials is

$$\lfloor n/q\rfloor-\lfloor k/q\rfloor-\lfloor(n-k)/q\rfloor.$$

It is either zero or one, with the stated residue test. Summing over j proves the carry formula. For j ≤ a, the remainder of n is q−1, so borrowing there is impossible. For j > e the boundary lies beyond the row. At the remaining e−a boundaries the test is $k\bmod q\ge m\bmod q$. [Kummer's original paper](https://doi.org/10.1515/crll.1852.44.93)

## Every column attaining the maximum

Write $m=m_e p^e+\cdots+m_1p+m_0$ with $m_e>0$. Write k to the same width, allowing leading zeros. All e−a possible borrows occur exactly for the following digit choices:

$$0\le k_e<m_e,\qquad m_i\le k_i<p\quad(0\le i<e).$$

If $k_i<m_i$ for a lower digit, the bottom i+1 digits of k are smaller than those of m even if every digit below i is maximal. That boundary cannot borrow. The trailing zeros of m automatically satisfy the lower bound. Conversely, meeting every lower bound makes every required suffix comparison succeed. These choices already give a low block at least $m\bmod p^e$. To keep $k<m$, the top digit must therefore be strictly below $m_e$. This condition also suffices. Each interval has positive width, so the upper bound e−a is attained. The argument includes e=a, when every column attains exponent zero.

The number of maximizing columns is $m_e\prod_{i<e}(p-m_i)$. Their first index is $r=m\bmod p^e$ and their last is $m_e p^e-1=n-r$. To select rank j in increasing order, divide it by the width $p-m_0$. The remainder selects the units digit above its lower bound. Pass the quotient to the next digit, repeating until the top. An out-of-range top rank signals exhaustion. This selects one column without generating the preceding ones.

There is an equivalent reading in another part of Pascal's triangle. For $0\le k<m_e p^e$, a column k of row n attains the maximum exactly when $p\nmid\binom{k}{r}$, taking $\binom{k}{r}=0$ for k<r. Over the field modulo p, $(1+X)^k=\prod_i(1+X^{p^i})^{k_i}$. The coefficient of $X^r$ is the product of the digitwise binomial coefficients because every digit choice is below p. It is nonzero exactly when every digit of r fits under the corresponding digit of k. The lower digits of r are precisely the lower digits of m. For n=8 and p=2 the test becomes “k is odd below eight”, since r=1 and $\binom{k}{1}=k$.

## Recovering the whole integer

The highest power of p occurring in 1 through m is $p^e$. Dividing their LCM by m removes exactly a copies of p. Since this holds for every prime,

$$L(n)=\frac{\operatorname{lcm}(1,2,\ldots,n+1)}{n+1}.$$

This is Farhi's row LCM identity. His carry argument supplies a maximizing column; above we describe the complete set and implement selection by rank. Binary and ternary digit examples are choices of prime for a single divisibility question. The integer L(n) can be represented by the function sending *each* prime to its exponent. [Farhi, *An identity involving the least common multiple of binomial coefficients and its application*](https://arxiv.org/abs/0906.2295)

## Closed SK terms

The inputs n, p and j are Church numerals. Use a prime p ≥ 2 for a valuation query. `Box` divides n+1 by p inside SK and hands digits to two caller-supplied operations. A top digit calls t, and a lower digit calls l with its value and the remaining computation. The quotient decreases at every descent. The selectors K and 0 carry Boolean states.

```text
Walk := [gpmtl] Div m p ([qd] IsZero q (t d) (l d (g g p q t l)))
Box := [pn] Walk Walk p (N n)
Advance := [dfb] (d (K K) b) (N (f K)) (f 0)
Row := [np] Box p n (K (K 0)) Advance 0
Width := [pdt] B (Sub p d) t
Count := [pn] Box p n 1 (Width p)
Top := [djyz] Le (N j) d (y j) z
Low := [pdhjyz] Div j (Sub p d) ([qr] h q ([u] y (Plus (B p u) (Plus d r))) z)
Pick := [pn] Box p n Top (Low p)
FoldPrimes := [nhyz] n ([fd] Prime d (h d (y d) (f (N d))) (f (N d))) (K z) 2
Factors := [n] FoldPrimes n (Row n) Cons Nil
Scale := [dt] B t d
Value := [n] FoldPrimes n (Row n) Scale 1
```

`Advance` counts a lower column boundary from the first nonzero digit onwards. The top contributes zero. `Row n` is an operation waiting for a prime. `Count` multiplies the widths of the intervals. `Pick p n j y z` calls y with the physical column label, or returns z on exhaustion. The rank starts at zero. Passing the successor N for y and 0 for z encodes success as k+1 and exhaustion as 0, including when k=0.

`FoldPrimes` tries the candidates 2 through n+1 with the existing primality term. At each prime d it applies the action y(d) exactly h(d) times. Thus the same exponent profile can return repeated factors using `Cons`, or a single Church numeral using multiplication. Row zero has an empty factor list and value one. In an initial numeric reading we first constructed each prime power and multiplied it by the remaining product. Its row-eight observation exhausted the 500,000-step budget. Applying each factor directly with `Scale` gave 280 in 16,082 steps. Both represent the same product; a budget exhaustion alone leaves a reading unknown.

## Reproduce the checks

Run `python3 -B research/pascal_lcm.py`. For rows 0 through 127 and every prime through 127, direct integer binomial coefficients check 255,936 valuations across 3,968 row/prime profiles. The digit intervals, their counts and the surviving column entries agree with all exact maximizers. The reconstructed integer agrees both with the direct LCM and with Farhi's formula. Two SK reducers check 82 profile and rank readings (including 58 selections and exhaustion tests), 14 full factorizations up to row 20, and 10 full numeral readings through row 9. Their respective maximum step counts are 5,142, 84,830 and 16,503, with 500,000 steps available per observation.

The prime-power theorem and digit representation were selected and derived by hand. Ordinary SK reduction finds the digits, positions and prime exponents from numeral inputs. The proof applies to arbitrary finite rows. In the interactive atlas the factors, extremal exponents, counts and selected indices come from SK. The browser generates the displayed row by the binomial recurrence and multiplies the returned factors for its decimal label. `node research/check_symbols.js` independently checks every prime and row offered there, including the first exhausted rank. [Source](pascal_lcm.py) · [Beginner example](../book/en/natural-numbers.md#where-do-the-prime-factors-of-a-pascal-row-come-from) · [Choose a row and a prime](https://tertiozhang.github.io/algebra-in-sk/#numbers/pascal-lcm)
