# Which inputs does Euclid's lemma actually need?

[Try the two inputs](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-witness) · [Programs and checks](prime_witness.py) · [Checked product proof](prime_euclid.md) · [Lesson](../book/en/primes.md#proof-input)

A numerical witness that a prime p divides a product xy is the quotient d. Assume throughout that **p is prime, x, y and d are positive integers and $xy=pd$**. Return either a left tag and $x/p$ as an integer, or a right tag and $y/p$ as an integer. If both are available either answer is correct.

**Among the four original fields, the only minimal sufficient sets are $\{x,d\}$ and $\{y,d\}$.** This is about supplying whole fields under the stated promise. It does not charge bits or rule out other representations.

## Reading a fraction

Use only d and x. Since $d/x=y/p$, there are two cases.

* If x divides d, return right with $d/x$. Every prime p is compatible, with $y=p(d/x)$.
* Otherwise let $g=\gcd(x,d)$ and reduce $d/x$ to $a/b$ with $b>1$. Then $ap=by$. Since a and b are coprime, b divides p. To see this without assuming the prime product law, multiply a Bézout identity $ua+vb=1$ by p to get $p=b(uy+vp)$. Thus $b=p$, $a=y$, and $g=x/p$. Return left with g.

There is also a complete description of **partial inputs**. A composite reduced denominator makes the promise impossible. A prime denominator determines the missing pair uniquely. Denominator one permits infinitely many completions. This validity test is separate from executing the witness program. Given only d and x the program assumes a valid completion.

Exchange x and y to get the second sufficient set. Here is the lower bound. Each row supplies the same two visible fields but forces incompatible tagged answers. Each single field belongs to some failing pair.

| Visible | First $(p,x,y,d)$ | Second $(p,x,y,d)$ | Required answers |
|---|---|---|---|
| p, x | (2,1,2,1) | (2,1,4,2) | right 1 / right 2 |
| p, y | (2,2,1,1) | (2,4,1,2) | left 1 / left 2 |
| p, d | (2,1,2,1) | (2,2,1,1) | right 1 / left 1 |
| x, y | (2,2,3,3) | (3,2,3,2) | left 1 / right 1 |

In particular, saying that divisibility evidence is the quotient does not by itself give a working implementation of the erased product law. Even with the prime supplied, the quotient alone cannot select the correct branch. The proof can be valid at its stated type while a proposed data representation lacks information.

## Three SK programs

1. **Run the proof with arithmetic inputs.** The [extended algorithm](euclid.md) applied to p and x gives g and either $g=pu-xv$ or $g=xv-pu$. Each sign handler provides the seven arguments of the checked proof. In particular its gcd callback uses the same subtraction on evidence, replacing p by y and x by d. This gives $gy/p$ because $xy=pd$. The two divisibility witnesses for g use exact divisions by g and repeat the seed with subtraction. For $g=p$ take the left handler, otherwise $g=1$ and take the right. A signed word records positive and negative units. Subtraction exchanges the signs of the second word. The output reader counts the positives before applying all predecessors. The final quotient is nonnegative. These concrete adapters are ordinary SK programs, justified here outside the proof checker.
2. **Read the fraction.** Divide d by x. Return the quotient on the right for zero remainder. Otherwise send x and the remainder to the existing extended algorithm and return only the gcd on the left.
3. **Keep only the divisions.** At the first division, an exact division should send its quotient to the right. After a nonzero remainder t, the same loop must instead return the final divisor to the left. Change only its last handler.

```text
I = S K K
Loop = [h l a b r]
  Div a b ([q t] t (K (h h l b t (K (l t)))) (r q))
Run = [d x l r] S I I Loop l d x r
```

Here `Div` is [Church division](number_division.py). `S I I Loop` reduces to `Loop Loop`. A positive Church t iterates the constant function at least once, selecting recursion. Each recursion preserves the gcd and strictly decreases the divisor. When t is zero, `r q` returns the requested quotient or the last divisor. We generated the 24 permutations of the four loop arguments and kept the shortest term under the displayed abstraction method. No global minimality claim is made.

## Measurements

`python3 -B research/prime_witness.py --full` runs all 536 valid triples of primes $p\le13$ and $1\le x,y\le16$. Each program has to produce a tag and a readable unary quotient. Two reducers must agree on normal form and contraction count.

| Program | Closed program leaves | Total S/K contractions | Maximum | Left answers |
|---|---:|---:|---:|---:|
| Proof with numerical adapters | 4,592 | 52,317,466 | 2,415,751 | 320 |
| Fraction with extended gcd | 1,135 | 689,433 | 3,781 | 216 |
| Division loop | 289 | 674,637 | 3,689 | 216 |

Leaves count inlined S and K before supplying the numerals and display handlers. The step count includes reading the result. The ratio of total counts between the first and third is about 77.5. This compares these encodings on this data, including the first program's cost of signed arithmetic. It is not a wall-clock ratio. The third program takes fewer steps than the first on all 536 inputs, and fewer than the second on just 216. On the 104 inputs with both factors divisible by p, the first program chooses left and the others choose right. Equal correctness can coexist with different answers.

For $p=7,x=3,y=14,d=6$ all three find right 2. The counts are 43,796, 371 and 412. Swap the factors and all three give left 2, in 5,472, 1,926 and 1,771 contractions. The second and third algorithms are hand-derived using the arithmetic interpretation. They were not obtained by reducing the first proof to normal form.
