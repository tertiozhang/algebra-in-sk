# Prime lab · How much can a number forget?

[中文](../zh/primes.md) · [Book](README.md) · [Natural numbers](natural-numbers.md)

**Two arrows.** `A →* B` means that S and K steps take A to the very term B. `A ⇒ₙ 3` gives a numerical reading. For fresh f and x we have `A f x →* f (f (f x))`. Many different expressions can give this reading.

Take two cards. Write 5 and 24 on the backs. To fill the front, multiply the number by its successor and write each prime factor once.

| Back | Product | Front |
|---:|---|---|
| 5 | $5\times6=2\times3\times5$ | 2, 3, 5 |
| 24 | $24\times25=2^3\times3\times5^2$ | 2, 3, 5 |

Which card hides a prime? One question distinguishes these two cards. **Does 5 occur an odd or an even number of times?**

Here 5 plays three roles. It is a number on the back, an entry on the front, and an instruction to inspect a particular position. Follow those roles through four experiments.

## 1 · Change the information you keep

[One light per prime](natural-numbers.md#prime-colors) · [Change a rule](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-colors)

Give each prime a light. Every light can have its own rule, using only its local count. For numbers from 1 through 1,088 some choice of rules separates all primes from all nonprimes. Add one more number to the range and every choice has a collision.

[Three states per prime](natural-numbers.md#prime-streams) · [Run the two readers](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-streams)

Now distinguish absence, an odd count and a positive even count. We can recover the original number, however large. The [proof](../../research/prime_decode.md) uses a classical lemma of Størmer.

## 2 · Let the expression ask

[Seven possible backs](natural-numbers.md#prime-questions) · [Answer three questions](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-questions)

The front reads 2, 3, 5, 7. Answer odd, even, odd. When did the program ask about 7? Start again and answer even first. Which question comes next? Here a fixed list needs four questions, while choosing as we go takes only three. What changes if we only want to know whether the back is prime?

## 3 · Distinguishing a pair and recognizing a prime

[Five questions or 78,498?](natural-numbers.md#prime-branches) · [Find the first miss](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-branches)

Each index k now generates two cards. The goal is for the answers within each pair to differ. Try 6, 42 and 5,334. Asking about 2 handles every odd index. What happens if we forbid this question? The two backs can both be composite.

[Primes with composite partners](natural-numbers.md#prime-partners) · [Complete list](../../research/prime_partners.md)

Return to recognizing primes. Given the entire front, seven fixed parity questions suffice to decide if the back is a prime through one million. The hidden number may exceed one million. Why can't we drop the question about 65,537?

## 4 · Turn primes into actions

[32 states](natural-numbers.md#prime-memory) · [Multiply in SK](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-memory)

Return to the five questions in the pair experiment. We want to know when they all miss. Give the index as a stream of prime factors. Click ×337, ×5 and ×3. The product changes each time. The switches need not. Why can we identify 1 with 5 here, and why must we distinguish them as soon as we allow addition?

Now count every 2 or 3, stopping after two hits. The numbers 2 and 3 give the same count. What happens if you add one to each? [From 3 states to 36](natural-numbers.md#prime-successor)

Finally compare two programs. Both exchange $K$ and $S\,K$.

```text
A = S S (K (K K))
T = S A S
U = S A (K (S K))
```

T saves two symbols. Nest it 20 times and read the result in leftmost outermost order. It costs **11,133 extra contractions**. [Derive both step counts](../../research/prime_flip_cost.md)

<a id="four-positions"></a>

## 5 · Four positions for a prime and its partner

```text
I  = S K K
H₀ = I
H₁ = K H₀
H₂ = K H₁
H₃ = K H₂

Stay x = I x
One  x = x H₃
Two  x = x H₃ H₃

H₃ H₃ → H₂
H₂ H₃ → H₁
H₁ H₃ → H₀
H₀ H₃ →* H₃
```

Start with H₃ and label the four positions 0, 1, 2, 3 in the order shown. Now pick a number n and factor n(n + 1). Use Two for each 2, Stay for each 11 and One for every other prime. [Try it here](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-checksum).

* For 5, the factors of 30 are 2, 3, 5. Move 2 + 1 + 1 places. Return to 0.
* For 80, the factors of 6,480 are four 2s, four 3s and a 5. Move 8 + 4 + 1 places. Stop at 1.

These two lists have exactly the same prime names. The wheel tells them apart. Keep **both** the list of distinct names and the position. Look for a prime in the reference table with this same combination. This suffices to decide whether n is a prime up to two million, even when n itself is larger. The wheel alone cannot do that.

Try the counterexample. The longer list adds 38 copies of 2 and one each of 17, 241, 433 and 38,737. That makes 80 extra steps, exactly 20 full turns. [Why three states cannot work, and how we found the limit of this rule](../../research/prime_checksum.md)

<a id="executable-proof"></a>

## 6 · When the proof is an SK term

```text
I = S K K
F = S I (K I)
E = S (K (S F)) (S (K K) F)
F g   →* g I
E q n →* n I (q I)
```

If a prime divides a cube, must it divide the original number? For example, 5 divides both 1,000 and 10. The answer stays yes for every prime, every base and every positive power. Here is how E proves it.

The input q is a theorem we take as given. A prime dividing a product divides at least one factor. Give q a plan for the left factor, a plan for the right factor and evidence of divisibility for the product. The input n tells us how to build the power by starting at a and multiplying by a repeatedly. A cube takes two steps because we start at a.

```text
N₃ z f →* f (f z)
E q N₃ d →* q I (q I I) d
I N₃ d u →* u (u d)
```

On the second line d is evidence that the prime divides the cube. Write the cube as a × (a × a). The outer q handles two cases.

* If the prime divides the left a, return that evidence unchanged with I.
* If it divides the right a × a, give that evidence to q I I. Whichever factor works, it is already a.

Each time we multiply by a, we wrap the old proof h in q I h. The instructions n for building the power already tell us how many times to do that.

For the converse, d on the last line is evidence of divisibility for a. The proof u says multiplication by a preserves divisibility. For a cube, use u twice. For any positive power we can simply reuse n. Even the primality assumption disappears. This is why the reverse proof can be as short as I.

How do we know E proves this claim? A [checker](../../research/sk_evidence.py) verifies the types for S, K and application and checks where we may say “for every”. The [derivation](../../research/prime_proof.md) spells out the statement it checks. We assume q here. Without type information the same string of S and K can have many interpretations.

### Use a proof as the next input

Return to 5 and 80. The two products are 30 and 6,480. Replace 2, 3, 5 throughout their factorizations by any positive integers a, b, c. Do `a b c` and `a⁴ b⁴ c` still have the same prime divisors? Here adjacent letters denote ordinary multiplication.

If a prime divides the first product, apply q until we know a factor it divides. Suppose that factor is b. Raise it to the fourth power and multiply in the remaining factors. Conversely, if we find divisibility of b⁴ inside the second product, use E to recover divisibility of b.

The [proof generator](../../research/prime_transport.md) builds SK terms for both directions. Now erase c from the second product. Set a and b to 3 and c to 2. Which direction breaks?

<a id="proof-input"></a>

### Can the proof give us a quotient?

The proof q sends evidence to the left or to the right. Ask it for a particular number.

$$3 × 14 = 7 × 6$$

Since 7 is prime, it divides at least one of 3 and 14. Which one, and what is the quotient? Knowing only the prime 7 and the quotient 6 of the whole product cannot tell us which side to choose. Swapping 3 and 14 leaves both numbers unchanged.

Instead give me the left factor 3 and the quotient 6. Divide both sides of the equation by 3 and by 7.

$$\frac{14}{7}=\frac{6}{3}=2$$

The right factor must be divisible by the prime, with quotient 2. I can answer even if you hide the prime.

What if you give me 14 on the left and the same 6? Reduce $6/14$ to $3/7$. The denominator is greater than one. It must divide the hidden prime, so it is that prime. The 2 we cancelled is exactly the quotient on the left.

```text
xy = pd        p prime and x, y, d positive integers
Run d x L R →* R (d ÷ x)       if x divides d
Run d x L R →* L (gcd(x,d))   otherwise
```

L and R receive the left and right answers. The gcd is the largest positive divisor two numbers share. The rule assumes the equation and primality. Replace the prime with 4 in $2×2=4×1$ and neither factor is divisible by 4.

We can now hand the [SK proof of q](../../research/prime_euclid.md) to E. The proof tracks what follows from what. Computing a quotient also requires choosing which data to supply. [Three SK programs and the missing-input examples](../../research/prime_witness.md) show how reducing a fraction saves two inputs.

Try [giving SK two numbers to calculate a quotient](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-witness). With 3 and 6 you can change the hidden prime. With 14 and 6 it must be 7. With 8 and 6 the reduced denominator is 4, so no prime fits.

<a id="endless-proof"></a>

### Feeding an endless iterator to a finite proof

Return to E. Write `Q a l r d = Run d a l r`. Here d is the quotient of the whole product by the prime. Q sends the answer to the left handler l or the right handler r. Give E a concrete problem.

$$4×4×4=2×32$$

We know the quotient of the cube of 4 by 2 is 32. Find the quotient of 4 by 2. Give E our Q and the proof $N_3$ of how to build a cube. Here ⇝ shows the number read at each stage. The program passes SK terms throughout.

```text
E (Q 4) N₃ 32
⇝ Q 4 I (Q 4 I I) 32
⇝ Q 4 I I 8
⇝ 2
```

Each time the right handler takes over, the quotient changes, from 32 to 8 and then to 2. We have used both steps supplied by $N_3$.

What if we hide the number of factors? Give E an expression M that can supply another step indefinitely.

```text
W    = S I I
B(f) = S (K f) W
M    = K ([f] W (B(f)))
M z f →* B(f) B(f) →* f (B(f) B(f))
```

Here `[f]` turns an expression using f into an SK operator accepting f. In `E (Q 4) M 32` the quotient still goes from 32 to 8 and then to 2. This time we can ask again. Since 4 does not divide 2, Q picks the left handler and returns the greatest common divisor of 4 and 2, namely 2. The next step on the right is never needed.

**Both give 2 for different reasons.** $N_3$ proves how to build the cube. M keeps offering steps without saying how many factors there are. To justify termination we use another fact. Each right branch divides a positive integer by 4, making it strictly smaller.

[Full argument and code](../../research/prime_iterator.md) explain why this works on every promised input and how to tell when there is no possible prime and exponent.

<a id="one-prime"></a>

## 7 · Why only three pairs in this class?

Choose a prime card, say 11. Its front comes from 11 × 12. For another card to have the same front, one of its two consecutive numbers must be a multiple of 11. Try 3 × 11 = 33 and its neighbor 32.

Every prime in 32 is absent from 33. So it must come from 12. Multiply 12 by 3 and subtract 32 to get 4. Any prime dividing both 12 and 32 divides 4. Before factoring 32, we already know it must be a power of 2.

Replace 11 by a prime p and 3 by a multiplier k. The neighbor is kp + s with s equal to 1 or −1. The subtraction eliminates p.

```text
k(p + 1) − (kp + s) = k − s
```

Suppose 2 ≤ k < p and k − s has only one distinct prime factor. There are exactly three matching pairs. Try writing out the fronts of these cards.

| Prime | Consecutive numbers | Multiplier k | k − s |
|---:|---|---:|---:|
| 5 | 9 and 10 | 2 | 3 |
| 5 | 15 and 16 | 3 | 2 |
| 11 | 32 and 33 | 3 | 4 |

One distinct prime can occur several times, as in 4 = 2 × 2. The [proof](../../research/prime_reverse.md) also explains why Mersenne primes arise if we drop the primality requirement on the starting number.

---

**Before comparing results**, check which information is already available and which work the program can skip. The general proofs are mathematical arguments outside SK. The programs search, check finite ranges and execute SK terms. Supplying factorizations has a separate cost whenever an experiment starts with a list of factors.

<a id="alternatives"></a>

## 8 · What can a question reveal?

Write `D(x)` for “the chosen number divides x”. Choose 2 and then 6. Look for a rule about arbitrary positive integers that distinguishes the two choices.

```text
D(x × x)  ⇒  D(x)
```

Both pass. If 6 divides the square, then 2 and 3 divide the square separately. Both must divide x. Try two alternative conclusions.

```text
D(x × y)  ⇒  D(x) or D(y)
```

This holds for 2. For 6, multiply 2 and 3 to disprove it.

Now compare 6 and 30. Both fail the last rule. Try three alternatives.

```text
D(x × y × z)  ⇒  D(x × y) or D(x × z) or D(y × z)
```

For 6, mark a position containing 2 and one containing 3. These could be the same position. Some pair of positions covers both marks. For 30, take 2, 3 and 5. No pair works.

[The SK proof](../../research/prime_three.md) receives three ways to handle an answer and evidence about the whole product. It passes new evidence to one of the handlers.

**Could two alternatives distinguish 6 from 30?** Allow any number of premises requiring products of variables to be divisible. With at most two alternative conclusions of that form, no product length suffices. Each failed conclusion needs just one missing prime. At most two primes can witness two failures, so we can reproduce a counterexample for 30 using the two primes of 6. In the opposite direction, include a factor 5 in every variable. We are comparing rules for every substitution. A test using the constant 6 is outside the language.

[The general proof](../../research/prime_clauses.md) also covers repeated prime factors.

<a id="prime-colors"></a>

## 9 · Coloring a pentagon with primes

Put a positive integer at each corner of a pentagon. Each neighboring pair multiplies to a multiple of 6. Can every square fail to be a multiple of 6?

If so, each corner must lack a factor 2 or 3. Color it red if it lacks 2 and blue if it lacks 3. Choose either if both are missing. Neighbors cannot have the same color since their product would lack the same prime. Try alternating two colors around the pentagon. The final edge makes it impossible.

Change 6 to 30. Now we have three colors, one for each missing prime. Put these numbers around the pentagon.

```text
15   10   15   10   6
```

Remember to check the last 6 against the first 15. Every edge product is a multiple of 30, yet none of the squares is.

Every integer greater than one gives us a palette. Each distinct prime contributes one color. For instance 12 still has only two colors even though it contains 2 twice. Try coloring the squares by the prime whose required power is missing. Why must neighbors differ? [General proof and SK execution](../../research/prime_graph.md)

<a id="power-support"></a>

## 10 · Replace a number by a list of primes

```text
I = S K K
F = K I
Divides = [n m] Rem m n (K F) K
Extra = [b] Open (Next b) (K (Equal I)) F
Included = [b n m] Divides n m K (Equal n Two (Extra b) F)
```

The brackets turn the expression that follows into an SK operator accepting those inputs. K means yes and F means no. Rem gives a remainder, Next adds one and Equal tests equality. Here I and Two represent 1 and 2. Open removes all factors of 2 and passes the removed power of two and the remaining odd part to the next operation. Extra checks whether that odd part is 1. [See the expanded SK expression](https://tertiozhang.github.io/algebra-in-sk/#numbers/power-support) in the interactive panel.

Give each positive integer n a card. Multiply n copies of 2, subtract one and write each prime factor just once.

| n | Result | Card |
|---|---|---|
| 1 | 1 | empty |
| 2 | 3 | 3 |
| 3 | 7 | 7 |
| 4 | 15 | 3, 5 |
| 6 | 63 | 3, 7 |
| 12 | 4,095 | 3, 5, 7, 13 |

**Read divisibility from the lists.** Every prime on card 6 occurs on card 12, so 6 divides 12. Card 6 contains 3 but card 3 lacks 3, so 6 does not divide 3. Watch the two roles played by 3 here. One is a card number, the other an entry.

```text
Included 2 6 12  ⇒  K
Included 2 6 3   ⇒  F
Included 3 2 1   ⇒  K
```

The arrows give the results of the calculations. In the last line we changed the base to 3. Now the cards come from $3^2-1=8$ and $3^1-1=2$. Both list only 2, although 2 does not divide 1. Extra catches this exception.

Back in base two, do cards 6 and 4 together list the same primes as cards 3 and 4 together? First replace card 6 by cards 2 and 3. Card 4 already includes everything on card 2 because 2 divides 4. Both sides therefore give 3, 5 and 7. We can make the comparison without computing $2^6-1$. [General rule, merging lists and the partner problem](../../research/power_support.md)

<a id="partner-formulas"></a>

## 11 · Which formulas keep working?

Here are two products of neighbors.

$$
41\times42=41\times2\times3\times7,\qquad
287\times288=7\times41\times2^5\times3^2.
$$

The lists of primes agree if we ignore repeats. How could we make another pair? Start with a number k. Here k is 7.

```text
Make = [n] P (B n (P n))
Make 7 f x →* f⁴¹ x
B 7 (Make 7) f x →* f²⁸⁷ x
```

Using our [natural numbers](natural-numbers.md), P takes one step back and B multiplies. The superscript counts applications of f to the input x. The letter n holds the multiplier k. Expand the brackets to run the expression with S and K. In ordinary symbols $x=k(k-1)-1$. Look for an extra factor when we take the next number on each side.

$$
x+1=k(k-1),\qquad kx+1=(k-1)^2(k+1).
$$

The extra $k+1$ must introduce no new primes. It differs from k by 1 and from $k-1$ by 2. It cannot share a prime with x either, since that prime would divide both kx and kx+1. Only 2 is possible. Conversely, when $k+1$ is a power of two, $k-1$ is even, so the lists agree.

**Try it.** At k = 5, which new prime does $k+1=6$ bring in? Try 15 next.

Can another fixed formula succeed infinitely often? Take k as the only input, allow rational constants and finitely many additions, subtractions, multiplications and divisions, and require $x>k\ge2$. When we compare $x,x+1$ with $kx,kx+1$, this is the only rational function that works infinitely often. Different ways of writing the same function count once. When the second pair is $kx,kx-1$, the answer becomes $x=k(k+1)-1$. Both allow composite x.

One part of the [full argument](../../research/prime_polynomials.md) runs as an SK proof. Give it the location of a prime and evidence that the lists agree. It chooses the direction of the implication to use and shows which fixed constant the prime must divide. The final finiteness step uses an external theorem in number theory.

<a id="prime-rotations"></a>

## 12 · Two small wheels replace large factorizations

Take 15 and 80. Include the next number after each one.

| Start | The two numbers | Primes used |
|---|---|---|
| 15 | $15=3\times5$, $16=2^4$ | 2, 3, 5 |
| 80 | $80=2^4\times5$, $81=3^4$ | 2, 3, 5 |

These come from [a known pair of formulas](https://ryzfsu.github.io/papers/equal-radicals-consecutive-products.pdf#page=6). Set t to 7 to get the table.

$$
x=(t^2-4)/3,\qquad y=(t^3-3t-2)/4.
$$

Choose an integer t starting at 7. We need both divisions to give whole numbers, then both lists of primes to agree. Try two wheels. On each, start at position 0, take t steps and wrap around after the last slot.

```text
Yes = K
No = S K
Four = [t] t J₄ q₀ No Yes Yes Yes
Nine = [t] t J₉ q₀ No Yes Yes No No No No Yes Yes
Match = [t] Nine t (Four t) No
```

Here q₀ picks the first input, q₁ the second, and so on. Each selector expects as many inputs as there are slots on its wheel. For example $J_4=[i]\,i\,q_1\,q_2\,q_3\,q_0$. So $J_4\,q_3$ returns to $q_0$. The numeral t itself repeats the turns. The answer can choose what to do next.

**Why just 4 and 9?** The two products are

$$
\frac{(t^2-4)(t^2-1)}{9},\qquad
\frac{(t^2-4)(t^2-1)^2}{16}.
$$

When x and y are integers, both products are even because each multiplies two neighbors. Apart from 2 and 3, every prime comes from the same two factors. The question left is whether removing two copies of 3 on the left leaves another 3. At t = 13 the starts are 55 and 539. Only the right list contains 3. Try 13 steps on both wheels. Which one says no?

[Try the wheels](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-rotations) · [Cost of the two ways to turn](../../research/prime_rotations.md) · [How the formulas were found](../../research/prime_formula_search.md) · [Why frequent matches eventually give composites](../../research/prime_formula_search.md#a-fork-between-prime-entries-and-frequent-hits)

<a id="prime-rigidity"></a>

## 13 · How many partners can a prime have?

Lay two cards on a table. On the back of each card write two consecutive numbers. On the front list all the primes used by either number, each just once.

| Back | Break it down | Front |
|---|---|---|
| 41, 42 | $41,\ 2\times3\times7$ | 2, 3, 7, 41 |
| 287, 288 | $7\times41,\ 2^5\times3^2$ | 2, 3, 7, 41 |

Where did 287 come from? Pick 7 and call it k. Multiply by its neighbor 6 and subtract 1. That gives 41. Call it p. Now $kp=287$. The next number, $kp+1$, happens to be $6\times6\times8$. The only prime in 8 is 2, already present in 6. The fronts agree.

Replace 7 by a different number. Which steps still work? Write the calculation with letters.

$$
p=k(k-1)-1,\qquad kp+1=(k-1)(k-1)(k+1).
$$

The second equation always works. The last step depends on the primes in $k+1$. Try 9. We still get a prime, $p=71$, but 10 brings in a new prime, 5. Now the fronts disagree.

Here is another recipe. Write 17 and 18 on one card. Write $17^2-1$ and $17^2$ on the other. Can you explain the match using $17^2-1=16\times18$?

Suppose we fix two different nonconstant polynomials with rational coefficients and positive leading coefficients. Give them the same positive integer and use the outputs as card starts whenever both are positive integers. If the fronts agree and one of the four entries is prime, all but finitely many such hits follow [three recipes](../../research/prime_rigidity.md). Any degrees are allowed, but the formulas must stay fixed. How often the recipes really yield primes remains open.

Can different recipes hit the same prime? They give 5 three partners, 9, 15 and 24. Above 5 the three recipes together give at most one partner. The last two both need $p+1=a(a+1)$. One asks for $a-1$ to be a power of two, the other for $a+2$. The only powers of two differing by 3 are 1 and 4, giving $p=5$. If the first recipe asks for $p-1$ to be a power of two, look at $p-1=(a-1)(a+2)$. That is the same puzzle again. And $p+1=a(a+1)$ has an odd factor greater than 1.

So three different fixed polynomials can produce only finitely many triples of cards with the same front, distinct backs and any prime entry. That restriction applies to fixed formulas. For example, 11 also has a partner 242 that none of these recipes can produce.

<a id="formal-equality"></a>

## 14 · How can SK check a line of a proof?

Can SK check the words “always works” above? Start with a shorter equation.

$$
(k-1)(k+1)=k^2-1.
$$

Subtract the right side and break the result into signed pieces.

```text
+k²    +k    −k    −1    −k²    +1
```

Count each kind of piece. There is one positive and one negative $k^2$. The same goes for k and for 1. Everything cancels. We never chose a value for k.

We already know how to write numbers and addition in SK. Now use a number to say how often k occurs. Use zero for 1, one for k and two for $k^2$. To multiply two pieces, add their counts. Make a whole list of pieces into an operator that carries out instructions one at a time.

```text
Single = [u p n z] p u z
Negate = [a p n] a n p
Add    = [a b p n z] a p n (b p n z)
```

Run p on a positive piece and n on a negative one. Use z for the empty list. To negate, swap the instructions. Give p the instruction “add one when you see k” and n the instruction “leave the count alone”. That counts the positive copies of k. Swap the instructions and count again. Compare the two numbers to see whether all the k pieces cancel.

Try $k^2=k$. Both zero and one pass a numerical test. But the positive $k^2$ has no negative partner, so the equation cannot hold for every number. Try $kp+1$ from lesson 13 next, replacing p with its definition. Can you pair up all the pieces?

[Full SK definitions](../../research/sk_polynomial.md) · [Finding the next line from three equations](../../research/prime_elimination.md) · [Which steps still need an external proof?](../../research/prime_rigidity.md#which-parts-run-as-sk-proofs)

<a id="proof-pairs"></a>

## 15 · Give a proof to another operator

[Try making a proof](https://tertiozhang.github.io/algebra-in-sk/#numbers/proof-pairs). Take the difference of squares from lesson 14. Line up the positive and negative pieces separately. Number positions starting at 0.

| Positive piece | Remaining negative pieces | Position to take |
|---|---|---:|
| $+k^2$ | $-k,-1,-k^2$ | 2 |
| $+k$ | $-k,-1$ | 0 |
| $+1$ | $-1$ | 0 |

Give someone the last column and they can check your work. Once you take $-k^2$ in the first step, you cannot use it again. Both lines must be empty at the end.

Remember how a number can say how many times to repeat an action? Make a new operator out of these three numbers.

```text
End     = [f z] z
Prepend = [h t f z] f h (t f z)
Proof   = Prepend Two (Prepend Zero (Prepend Zero End))
Proof f z →* f Two (f Zero (f Zero z))
```

**The proof is itself a program.** Give it an instruction to display each position and you can read 2, 0, 0. Give it an instruction to take a piece and compare it and you can check the equation. The checker needs the original equation too. The same positions might pick out different pieces in another problem.

Choose “Two ways to pair”. Try 0, 1, 1, 0 and then 0, 2, 1, 0. In the second step there are two identical copies of $-xy$ to choose from. One conclusion can have two different proofs.

What if we remove both copies of $xy$ from the right side? Choose “Find the missing term”. The program hands back $xy$. The checker only needs to confirm the counts of 2 and 0 for that one piece to disprove the identity. A bad pairing tells us much less. Trying to cancel $+k^2$ with $-k$ cannot disprove the difference of squares.

[The matching operators](../../research/sk_matching.md) · [Evidence for a negative answer](../../research/sk_verdict.md)

<a id="common-proof"></a>

## 16 · One proof for two problems

The last lesson gave us a list of positions. Now try to use the same list twice.

| Problem | Left | Right |
|---|---|---|
| First | $x+y+x$ | $x+x+y$ |
| Second | $y+x+x$ | $x+y+x$ |

What must the first choice give us? The first column on the left reads x, y from top to bottom. Only the middle column on the right reads x, y. Take position 1. Cross it out. There are two columns left. The second column on the left reads y, x, so take position 1 again. Only position 0 remains. **The shared proof is 1, 1, 0.**

Why could solving them separately miss this? The first problem has two copies of x. Taking the first x works for that problem, but the second problem would get x when it needs y.

Turn the two problems into one. Start each column at 1. Multiply by a for a y at the top and by b for a y at the bottom. This gives

$$
b+a+1=1+b+a.
$$

Give this problem to the SK program from the previous lesson. It produces 1, 1, 0. Try changing the second problem to $x+y+x=x+y+x$. Both equations hold separately. Can a single list still work?

<a id="rotate-proof"></a>

## 17 · A proof that need never see the letters

Move the first x of a sum to the end. Here is one example.

$$
y+x+y+x=x+y+x+y.
$$

Pair up the left side in order. On the right leave the first x alone and always take the second piece. Whether it is x or y, we get the next piece we need. Finally take the first x. The list here is 1, 1, 1, 0.

For 1,025 pieces we could simply say “take position 1 a total of 1,024 times, then take 0”. Write D for the number 1,024 and I and Z for one and zero.

```text
Proof = [f z] D (f I) (f Z z)
```

Why does one line suffice? D repeats the action `f I` a total of 1,024 times. With a display instruction we can read back the entire list. With a checking instruction the program really carries out 1,025 pairings.

Another strategy also succeeds. Take the first matching piece each time. For x take 0, for y take 1. This second list remembers every letter you wrote. You could give the first proof to someone who chose all their letters differently, as long as they moved the initial x to the end.

Can we write 1,024 more briefly? It is $2^{10}$. For ten we could start at one and take nine successor steps. Or we could compute $3^2$ and take one successor step. With our numerals `Two Three` applies “repeat three times” twice, giving nine. So `Next (Two Three)` gives ten. Apply this ten to Two and we get 1,024.

We tried both spellings on the same eleven problems. The whole proof shrank from 80 occurrences of S or K to 58, yet checking it took 4,752 more steps. Which would you prefer to save, writing or calculation?

[How far apart can the lengths be?](../../research/sk_proof_rotation.md) · [Finding a common pairing from eleven equations](../../research/sk_shared_proof.md) · [Changing the code for zero](../../research/sk_proof_cost.md) · [Compiling proofs](../../research/sk_proof_compile.md)

<a id="multiple-questions"></a>

## 18 · Can we skip the question about 30?

Write one positive integer on each card. Repeated cards are allowed. Put a hand face down. You name a number d and I tell you how many cards are multiples of d. Call my answer $M(d)$. In the hand 6, 10, 15, two cards are multiples of 2, so $M(2)=2$.

Use our earlier numbers to write a few instructions. P steps back once and stops at zero. Compare selects the next three arguments in the order less, equal, greater.

```text
Sub   = [x y] y P x
Max   = [x y] Compare x y y x x
Guess = [a u w] Sub w (Sub a u)
```

Give Guess three numbers. Let a count the even cards, u the multiples of 6 and w the multiples of 10. Every multiple of 6 is even. Only $a-u$ even cards can avoid 6. Fit as many of the w cards as possible in those places. Each card left over is a multiple of both 6 and 10, hence of 30.

Suppose all three cards are even, two are multiples of 6 and two are multiples of 10.

```text
Guess Three Two Two →* Sub Two (Sub Three Two) →* Sub Two One →* One
```

At least one card is a multiple of 30. Could there be two? Repeat the argument from the viewpoints of 3 and 5 and take the largest estimate.

```text
a = M(2)     b = M(3)     c = M(5)
u = M(6)     v = M(15)    w = M(10)
Low = Max (Guess a u w) (Max (Guess b v u) (Guess c w v))
```

**With at most three cards, this lower bound is the exact answer.** Try 6, 10, 30. Then try 6, 10, 15. In the second hand each pair of primes occurs together once. If one card were responsible for all three pairs, we would still need one more occurrence each of 2, 3 and 5. No two of those could share a card. Two places would not suffice.

Why stop at three? Ask the same six questions about these two hands.

| Cards | 2 | 3 | 5 | 6 | 15 | 10 | 30 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1, 6, 10, 15 | 2 | 2 | 2 | 1 | 1 | 1 | 0 |
| 2, 3, 5, 30 | 2 | 2 | 2 | 1 | 1 | 1 | 1 |

Only the last column distinguishes these hands, even if we allow questions beyond the table. To raise the count for 30 by one without changing the six answers, we must lose one card of each pair-only kind, represented by 6, 10 and 15. We must also lose a card containing none of the three primes. That requires at least four cards.

Make your own puzzle. Start from 12 and try dividing out one 2, one 3, both or neither. Put an even number of divisions on one side and an odd number on the other. We get 12, 2 against 6, 4. Only the question about 12 can distinguish them. Why not remove both copies of 2 at once? That would give 12, 1 against 3, 4. Asking about 6 would give the game away.

[Try the hands](https://tertiozhang.github.io/algebra-in-sk/#numbers/multiple-questions) · [Which questions are essential for any hand size?](../../research/multiple_questions.md)

<a id="gcd-sums"></a>
## 19 · Which sums hit exactly 6?

Pick a number between 1 and 5. If its greatest common divisor with 6 must be 1, you can pick 1 or 5. If it must be 2, you can pick 2 or 4. Now give each of six positions one such instruction. How many ways can you reach exactly 6?

First build a counter. A prefix like `[t]` waits for a value to put in the place of `t`. These expressions [expand to S and K](../../research/clock_bit.py). Write `Next 1` as `2`, apply `Next` again for `3`, and so on.

```text
I = S K K             B = S (K S) K
0 = K I               1 = I
Next = S B            Plus = B S (B B)

Right = S K           Tail = [t] t Right
Pad = [t h] h 0 t     At = [n t] n Tail t K
Z = [g h] h 0 (g g)   Unit = [h] h 1 (Z Z)
J = [g a b h] h (Plus (a K) (b K)) (g g (a Right) (b Right))
Add = J J

Nil = [c h] h         Cons = [x t c h] c x t
A = [g f l x t] f x (g g f l t)
F = [g f l t] t (A g f l) l
Fold = F F
ShiftAdd = [r x t] Add (x Pad r) t
Pick = [a r] Fold (ShiftAdd r) (Z Z) a
```

Picture a row of cells starting at zero. Cell number 5 tells us how many ways we can make 5. Before we pick anything, there is one way to reach zero. Just take nothing. This gives `Unit`. Its first cell holds 1, and `Z Z` supplies all the zeros we will ever need. `At` uses a number to walk along the row, then takes the first entry at that point.

`Pad` puts a zero at the front, shifting the row one cell to the right. So `5 Pad` shifts by five places. `Add` adds matching cells. Write `Cons 1 (Cons 5 Nil)` as `[1,5]`. The comma tells us this is a list. `Fold` reads the list so that each allowed choice adds one shifted copy.

```text
Pick [1,5] Unit
→* Add (1 Pad Unit) (Add (5 Pad Unit) (Z Z))

Unit              1 0 0 0 0 0 0 …
1 Pad Unit        0 1 0 0 0 0 0 …
5 Pad Unit        0 0 0 0 0 1 0 …
Pick [1,5] Unit   0 1 0 0 0 1 0 …
```

Make another pick. `At 6 (Pick [1,5] (Pick [1,5] Unit))` gives 2. Cell 5 moves one step and cell 1 moves five steps. Both land on cell 6. Picking 5 then 1 and picking 1 then 5 count separately.

Back to six positions. On the left the first four picks must have greatest common divisor 2 with 6 and the last two must have greatest common divisor 1. On the right all six must have greatest common divisor 1.

```text
U = Pick [2,4]        V = Pick [1,5]
L = V (V (U (U (U (U Unit)))))
R = V (V (V (V (V (V Unit)))))

At 6 L f x →* x
At 6 R f x →* f x
```

Count the copies of `f` in the answers. We get zero and one. On the left even the smallest choices add up to 10. On the right we can use six ones. Now read cells 12, 18, 24 and 30 as well.

| Cell | 6 | 12 | 18 | 24 | 30 |
|---|---:|---:|---:|---:|---:|
| L | 0 | 4 | 14 | 4 | 0 |
| R | 1 | 0 | 20 | 0 | 1 |

On the right start with six ones. Every swap of a 1 for a 5 adds four. To reach 18 we need exactly three swaps. There are 20 ways to choose those positions. On the left start at 10. To reach 12 we can change any one of the four twos into a four. To reach 18, change all four twos, both ones, or two twos and one one. That gives `1 + 1 + 6 × 2 = 14` ways. Replacing each pick by 6 minus that pick exchanges the two ends of the row.

Both rows give 22 ways to make a multiple of 6. Now multiply the five cells by `16, 4, 0, 4, 16`, in that order. The left gives `4 × 4 + 4 × 4 = 32`. The right gives `16 + 16 = 32`. Both summaries miss the difference in the first cell.

**Try it.** For four positions, give the three cells weights `4, 0, 4`. Why does dividing the weighted total by 8 recover the first cell? Think about what happens to the first and last cells when you replace each pick by 6 minus that pick.

**One more example without listing the choices.** Change the target to 30 and write down the required greatest common divisors.

| Requirements | Smallest total | Ways to hit 30 |
|---|---:|---:|
| 1, 1, 1, 5, 15, 15 | 38 | 0 |
| 1, 1, 3, 5, 5, 15 | 30 | 1 |

Why can we just add the requirements? If a position asks for a greatest common divisor of 5, the pick must be a multiple of 5, and 5 itself works. The same reasoning applies to every position. In the second row every pick must be as small as possible. If we read cells 30, 60, 90, 120 and 150, the two summaries again agree across rows, this time at 72 and 144. From those two numbers alone we can lose even the answer to the yes-or-no question.

[Switch between three and six positions](https://tertiozhang.github.io/algebra-in-sk/#numbers/gcd-sums) · [Why every length from six on admits such a pair](../../research/gcd_sums.md)

<a id="product-stride"></a>
## 20 · Why might we need three products?

Split 14 into two positive whole numbers. They must have no common factor greater than 1. Multiply them. Which products can you get? What do the differences between them have in common?

Meet two symbols. `Step` gives the greatest common divisor of all the differences. `Need` tells us how few products we can pick and still get that same answer. Both read only the sum. We reuse the SK definition of `Euclid` from [the lesson on reachable totals](natural-numbers.md#which-totals-can-we-reach). `Next` makes 2 from 1, then 3 from 2, and so on. `B` multiplies two numbers. `Eq x y a b` chooses `a` when the numbers match and `b` otherwise.

```text
I = S K K                  B = S (K S) K
0 = K I                    1 = I
Next = S B                 T = S (K (S I)) K
V = S (S S) (K (S K))
Eq = [x y] x T (S V (K (K (K 0)))) (y T (K 0)) (K K) 0
First = [d u v] d
G = [x y] Euclid x y First First

Step = [m] Eq m 2 0 (Eq m 3 0 (Eq m 4 0 (Eq m 6 0
           (Eq m 10 12 (G (B 2 m) 24)))))
Size = [d m] Eq d 0 1 (Eq d 4 3 (Eq d 12 2 (Eq (G m 15) 15 3 2)))
Need = [m] Size (Step m) m
```

Here `⇒` shows intermediate results in ordinary arithmetic. The program itself uses only the two S and K rules.

```text
Step 14 ⇒ G 28 24 ⇒ G 24 4 ⇒ G 4 0 ⇒ 4
Need 14 ⇒ Size 4 14 ⇒ 3

Step 30 ⇒ G 60 24 ⇒ 12
Need 30 ⇒ Size 12 30 ⇒ 2
```

Check the first question by hand. Swapping the two numbers counts only once.

| Two numbers | Product | How much above the smallest product? |
|---|---:|---:|
| 1 and 13 | 13 | 0 |
| 3 and 11 | 33 | 20 |
| 5 and 9 | 45 | 32 |

The greatest common divisor of 20 and 32 is 4. Pick just two products and their difference can be 20, 32 or 12. None is 4. **Mark a line every four units starting at 13. All the products land on marks, but no two land on neighboring marks.** We need all three products to read off the step of 4.

Why compare only with the smallest product? The difference between the last two products is also `32 − 20`. Anything that divides 32 and 20 divides that difference too.

Now try 30. Both numbers must be odd. Start with 15 beans on each side and move two at a time from one side to the other. Write `r` for the number moved. The product becomes `(15 − r)(15 + r) = 225 − r²`. Moving two beans or four beans works. The products `13 × 17 = 221` and `11 × 19 = 209` differ by exactly 12. Every allowed `r` is even and indivisible by 3. Its square is a multiple of 4 and leaves remainder 1 when divided by 3. So the difference of any two such squares is divisible by both 4 and 3. Two products suffice to prove the answer is 12.

**What if the greatest common divisor of the two numbers is 2?** Take a total of 28. Divide both numbers and the total by 2 to return to the first problem. Scaling back multiplies each product by 2 twice. Every difference grows fourfold. The step becomes 16 and we still need three products.

**Try it.** List the products for a sum of 10. Why does `Step` include `Eq m 10 12`? What would `G 20 24` give on its own?

[Pick your own products](https://tertiozhang.github.io/algebra-in-sk/#numbers/product-stride) · [Proof for all sums and the inverse problem](../../research/product_stride.md)

<a id="counting-cells"></a>
## 21 · Can a loop save two cells?

Write down a row of numbers. At every step, read the old row and write a new one. Each cell may copy another cell or add several numbers together. It can use the same number many times. The rule stays fixed and all cells update together.

Here are two programs. `[a b]` waits for two inputs. Write `Next 1` as `2`, apply `Next` once more for `3`, and so on. `Add` adds. `B` multiplies two numerals. The reader `h` picks out a cell. Both `First6` and `First8` pick the first.

```text
I = S K K           B = S (K S) K
0 = K I             1 = I
Next = S B          Add = B S (B B)

First8 = [a b c d e f g j] a
Chain = [h a b c d e f g j] h b c d (Add d e) (Add e f) (Add f g) (Add g j) j
Run8 = [n h] n Chain h 1 0 1 0 1 14 20 8

First6 = [a b c d e f] a
Loop = [h a b c d e f] h b (Add a (B (4 2) c)) (Add c d) (Add d e) (Add e f) f
Run6 = [n h] n Loop h 1 0 0 0 0 1
```

There is only a space between the numbers in `4 2`. Applying 4 directly to 2 gives 2 to the fourth power, or 16. The `n` in `Run6` also has a job. Give it 5 and it repeats `Loop` five times. Try just one step.

```text
Run6 1 First6
→* Loop First6 1 0 0 0 0 1
→* First6 0 (Add 1 (B (4 2) 0)) (Add 0 0) (Add 0 0) (Add 0 1) 1
→* 0
```

Read every cell to get this table. The separate number on the left is the step. The six numbers on the right are the cells.

```text
0    1  0  0  0  0  1
1    0  1  0  0  1  1
2    1  0  0  1  2  1
3    0  1  1  3  3  1
4    1 16  4  6  4  1
5   16 65 10 10  5  1
```

The first two cells seem to be trading places. At step 3 the third cell reaches 1 for the first time. On the next step the second cell gets the 0 from the first cell plus 16 copies of that 1, making 16. One step later, 16 moves into the first cell.

The eight-cell program has no such loop. Its first three cells copy their right neighbors. The last stays fixed. Each cell in between adds its right neighbor to itself. Yet the first cells of the two programs always agree.

| Step | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| First cell in both programs | 1 | 0 | 1 | 0 | 1 | 16 | 65 | 176 | 385 |

**Where did division go?** Look at the third cell in the six-cell program. Picking three objects out of five in order gives `5 × 4 × 3` arrangements. Each group appears in six orders, leaving ten groups. The third cell reads 10. It only adds its neighbor. When a new object arrives, we keep every old triple. Each old pair and the newcomer form one new triple. This counts the same groups without dividing by six.

**Why should the programs keep agreeing?** Subtract each output from the next to get a row of differences. In the long program, the change in cell four is the old value of cell five. Keep moving right and the fourth differences of cell four are all 8, the value of the last cell. The first cell copies cell four with a delay of three steps. The first three outputs fit the same pattern. In the short program, the first cell gains exactly 16 times the current third cell over two steps. The [derivation](../../research/counting_cells.md#a-two-cell-loop-saves-arbitrarily-many-cells) connects these two rules.

Under the rules above we need at least six cells. Forbid feedback between distinct cells and we need eight. A cell can hold an arbitrarily large whole number. Fewer cells do not guarantee faster SK reduction.

[Run both programs](https://tertiozhang.github.io/algebra-in-sk/#numbers/counting-cells) · [Source](../../research/counting_cells.py)

<a id="necklace-layers"></a>
## 22 · Counting necklaces that never repeat early

Make a ring of black and white beads. Two rings count as the same if a turn makes them match. Do not flip them over. Set aside any ring that matches itself before a full turn. We call the remaining rings **full-period necklaces**.

How many times can we divide the number of remaining necklaces by 2 with no remainder? Can we skip counting the necklaces? Start with two symbols. `Order p x` counts how many times we can divide the black bead count `x` by the prime `p` without a remainder. `Layer p e x` uses that small answer to count factors of `p` in the number of necklaces. The ring has `e` copies of `p` multiplied together for its length. Use both colors. For this lesson take `p` from 2, 3, 5 and 7.

Reuse [DivMod from packing bags](natural-numbers.md#how-many-full-bags) and [Eq from stop 20](#product-stride). `P` steps back one and stays at zero if already there. Names in square brackets receive inputs in order.

```text
I = S K K
B = S (K S) K
0 = K I
1 = I
Next = S B
2 = Next 1
3 = Next 2
Add = B S (B B)
T = S (K (S I)) K
H = S (K T) (T Next)
P = [n] n H (K 0) I
Loop = [g p x] DivMod x p ([q r] r (K 0) (Next (g g p q)))
Order = Loop Loop
Weight = [p e t] t (K (Eq p 2 (Eq t 1 0 (P (P (Add e t)))) (Eq p 3 (P (Add e t)) (Add e t)))) 0
Layer = [p e x] Weight p e (Order p x)
```

`DivMod` passes the quotient `q` and remainder `r` to the action in brackets. Look at `r (K 0) y`. With remainder zero we do nothing to `y`. With a positive remainder we apply `K 0` at least once and get zero. Only an exact division earns a layer and asks us to try again with the quotient.

```text
Order 2 4  ⇒ Next (Order 2 2) ⇒ Next (Next (Order 2 1)) ⇒ 2

Layer 2 3 2  ⇒ Weight 2 3 1 ⇒ 0
Layer 2 3 4  ⇒ Weight 2 3 2 ⇒ 3
Layer 3 2 3  ⇒ Weight 3 2 1 ⇒ 2
Layer 5 2 5  ⇒ Weight 5 2 1 ⇒ 3
```

Here ⇒ means reading the result as a number. Check the first two `Layer` lines. Both rings have 8 beads. Why does the answer jump from 0 to 3?

* **Two black beads.** Take the shorter route from one to the other. It takes 1, 2, 3 or 4 steps. At 4 they are opposite, so a half turn makes the ring match itself. Set that one aside. We have 3 necklaces left. We cannot divide by 2 even once.
* **Four black beads.** Mark a starting point. There are 70 ways to choose 4 of the 8 positions. If the halves match, just choose 2 of the first 4 positions, giving 6 ways. On an eight-bead ring every early repeat also matches at half a turn. That leaves 64 choices. Erase the mark and every 8 choices become one necklace. We get 8 necklaces, divisible by 2 three times.

The same count with 3 black beads out of 9 gives (84 − 3) ÷ 9 = 9 necklaces. With 5 out of 25 we get (53,130 − 5) ÷ 25 = 2,125 necklaces, or 5 × 5 × 5 × 17.

`Layer` uses only the prime and how often it divides the ring length and the black bead count. Some larger primes need an extra check. At 16,843, whenever the prime divides the black bead count, the answer is one more than `Layer` predicts. See the [proof and correction](../../research/necklace_layers.md).

[Change the black bead count](https://tertiozhang.github.io/algebra-in-sk/#numbers/necklace-layers) · [Source](../../research/necklace_layers.py)

<a id="necklace-roots"></a>
## 23 · Ten black beads and one more factor of five

Keep the rules from the last stop. Fix 10 black beads and make the total length `10 × m` for a whole number `m` greater than 1. We want the count of full-period necklaces to be divisible by 5 exactly five times. How many white beads should we add?

Start with two SK operators. `Match` counts equal digits until the first difference. `Depth` adds the three match counts to a starting value `e`. Here we start with two guaranteed factors. Reuse `B`, `Next`, `Add` and `Eq` from [the last stop](#necklace-layers).

```text
End = K
Cons = [a t z c] c a t
Loop = [g u v y z] u z ([a t] v z ([b r] Eq a b (g g t r (B y Next) z) (y 0)))
Match = Loop Loop
Depth = [e u v w m y z] Match m u ([a] Match m v ([b] Match m w ([c] y (Add e (Add a (Add b c)))) z) z) z
```

`Cons 4 t` puts 4 in front of a row `t`. `End` means we have run out of supplied digits. Write `(4,2)` for `Cons 4 (Cons 2 End)`. The last two inputs tell `Match` what to do next. `I` hands back a number, while `?` means we need more digits. Each time two digits match, `B y Next` arranges to add one to the eventual answer before passing it to `y`.

**Try m = 14.** Pack groups of five. We have two full bags and four left over. Write the leftover 4 first, then the bag count 2. We have no bigger groups so we write zeros. In each row the leftmost digit counts single items. Each place to the right is worth five times as much.

```text
m       4 2 0 0
0       0 0 0 0
1       1 0 0 0
R       4 2 0 4
```

Compare the top row with each of the three below it. Stop at the first difference. The rows for 0 and 1 stop immediately. The R row gives three matches. The zero in third place counts too.

```text
Match (4,2,0,0) (4,2,0,4) I ?   ⇒ 3
Match (4,2,0)   (4,2,0)   I ?   ⇒ ?
Depth 2 (0,0,0,0) (1,0,0,0) (4,2,0,4) (4,2,0,0) I ?   ⇒ 5
```

So **130 white beads** work. With 140 beads in total there are 4,097,564,087,500 full-period necklaces. Five divisions by 5 leave 1,311,220,508. Another division would leave a remainder.

**Where does R come from?** Some rows repeat a block twice, some repeat a block five times. Subtract both groups and add back the overlap once. This gives a formula in `m`. Remove the two guaranteed factors of 5 and the factors `m` and `m−1`. For the remaining part to contain another factor of 5, the first digit must be 4. To gain one more, the next digit must be 2. Then comes 0. Each step gives just one choice. For example, start with 4. The [formula Q in the proof](../../research/necklace_roots.md#a-short-independent-proof-for-ten-black-beads) gives 320,409,810. Divide by 5 to get 64,081,962. Dividing again by 5 leaves remainder 2. That is our next digit, so we now have 4 + 2 × 5 = 14. The host calculates a prefix of R once. Every ring in this ten-black-bead family can use the same reference.

For exactly two extra factors, copy the first two digits and deliberately change the third to 1. This gives `m = 4 + 2 × 5 + 1 × 25 = 39`. With 390 beads, the count has exactly four factors of 5. For more factors, copy more digits before changing one.

[Compare digits](https://tertiozhang.github.io/algebra-in-sk/#numbers/necklace-roots) · [Code](../../research/necklace_roots.py)

<a id="transfer-library"></a>
## 24 · Can three true claims share one proof?

Suppose a prime divides a. To show it divides `b × (a × a)`, point to either a. We can make that choice into an executable proof.

`Keep` hands back the evidence unchanged. `Left` proves divisibility of a product through its left factor, `Right` through its right factor. `Split` starts with evidence about a product and prepares a plan for each possible factor. Here are the definitions in S and K. Expand each subscript 3 down to 0. On a first reading, feel free to skip to the three calculations below.

```text
I = S K K
B = S (K S) K
J f = S (K K) f
H₀ f = f
Hₙ₊₁ f = K (Hₙ f)
U₀ f g = f g
Uₙ₊₁ f g = Uₙ (Uₙ (Hₙ S) f) g
C g f = U₃ (U₃ (H₃ B) g) f

Keep = H₃ I
Left f = C (K (J I)) f
Right f = C (K (K I)) f
Split f g = U₃ (U₃ (J (J I)) f) g
```

Each proof receives four inputs in order. The [prime product rule](#executable-proof) is `q`. The inputs `l` and `r` turn evidence for a left or right factor into evidence for the whole product. The last input `d` is the starting evidence. The helper `U₃` passes the first three inputs to both operators and applies the first result to the second.

```text
Left Keep          q l r d  →* l d
Right (Left Keep)  q l r d  →* r (l d)
Right (Right Keep) q l r d  →* r (r d)
```

Read the middle line from the inside out. First `l` uses the left a in `a × a`. Then `r` places this product on the right of the outer multiplication. So `r (l d)` points to the middle position.

**Now ask for the same position every time.** Let a and b stand for any positive integers. The letters A, B and C below label three problems.

```text
A     b × (a × a)
B     a × (b × a)
C     a × (a × b)
```

A and B share the last position. A and C share the middle one. B and C share the first. With all three rows, every column contains a b. Each claim holds, yet no single choice of position proves all three. You can make this puzzle with as many positions as you like by putting one b in a different position in each row.

**Which proof is worth keeping?** Start from a prime dividing `a × a` and show it divides `a × (a × (a × b))`. Abbreviate the four actions as `I,L,R,Q`. The instruction I here expands to `Keep`.

```text
LQII    = Left (Split Keep Keep)
QLIRLI  = Split (Left Keep) (Right (Left Keep))
```

The first proof uses the first target a whichever source factor is offered. The second chooses the first or second a according to the source. It also proves the more general step from `a × b` to `a × (b × c)`. Substitute a for b and the original b for c to recover our example.

At two bits per instruction the first proof takes 8 bits. Suppose we have a dictionary of eight proofs which includes the second. Its reference takes 6 bits. Add a bit to say which format to read and the two prices are 9 and 7 bits. The dictionary costs another 92 bits once per collection. Whether it pays for itself depends on the other problems. Expanded into SK the two programs have 79 and 149 leaves. **The shorter message can carry a longer program.**

[Pick a group of claims](https://tertiozhang.github.io/algebra-in-sk/#numbers/transfer-library) · [Proof and held-out results](../../research/transfer_library.md) · [Code](../../research/transfer_library.py)

<a id="prime-bridge"></a>
## 25 · Can a proof compute the quotient?

Build an operator that counts dots in a triangle. Brackets translate the body into S and K. Replace 0 and 1 in a subscript by `Zero` and `I`. Each line expands using earlier names.

```text
I        = S K K
B        = S (K S) K
Zero     = K I
Next     = S B
Add      = B S (B B)
Tick     = [h a b c] h (Add a b) (Add b c) c
First    = [a b c] a
Runᵢⱼₖ   = [n h] n Tick h i j k
Cᵢⱼₖ     = [n] Runᵢⱼₖ n First
T        = C₀₁₁
OnePlusT = C₁₁₁
```

`Tick` updates three cells together. The first adds the second, the second adds the third, and the third stays put. After x ticks, `First` reads the first cell.

```text
x          0        1        2        3        4
(a,b,c)   (0,1,1)  (1,2,1)  (3,3,1)  (6,4,1)  (10,5,1)
T(x)       0        1        3        6       10
```

The first cell adds 1, then 2, then 3, then 4, and so on. Make a copy of the triangle, turn it upside down and fit the two together. There are x rows of x+1 dots each. So `T x` counts $x(x+1)/2$ dots. Starting at 1, `OnePlusT x` gives one more. The cells only add.

**Now try a divisibility problem.** Suppose a prime p divides both F and H below. Does it divide x? Substitute the triangle count.

```text
F = x(x² + x + 1)      H = x(x² + x + 3)
F = x(2T + 1)          H = x(2T + 3)
(1 + T)F − TH = F − T(H − F) = x(2T + 1) − 2Tx = x
```

T is always an integer. Both multiples are divisible by p, and so is their difference. This argument works for any positive common divisor.

We can **run the proof**. Represent the fact that p divides F by the quotient A, so $pA=F$. Use B′ for the other quotient. Apply actions l and r to the two pieces of evidence, then combine them with h.

```text
Mix = [l r h u v] (I h) (l u) (r v)
Mix l r h u v →* h (l u) (r v)
```

Here l makes 1+T copies, r makes T copies, and h subtracts. Attach the reader to get [the full Bridge](../../research/prime_bridge.md#the-sk-program). The mark on B′ keeps it distinct from the combinator B.

```text
x = 4      T = 10      F = 84      H = 92      p = 2
A = F/p = 42           B′ = H/p = 46
(1 + T)A − TB′ = 11 × 42 − 10 × 46 = 2
Bridge 4 42 46 f z →* f (f z)
```

The two applications of f tell us that the quotient is 2. Cover up p. The last line still has every input it needs. Multiply the result by p to check it.

**Sometimes we need a detour.** If p divides $2x^2$, why does p divide $x(x+1)$? Take x = 2. The number 8 divides neither 6 nor 36, but it divides 216. The following identity gives us a quotient for the cube.

```text
G = x(x + 1)       G³ = 2x² × T(x) × (x + 1)²
x = 2, p = 2       4 × 3 × 9 = 108 = 6³/p
BridgeCube 2 4 4 f z →* f (f (f z))
```

There is only one premise, so give both slots the same evidence, 4. The program uses the [earlier power proof](#endless-proof) to go from 108 to 3. This step needs a prime. The divisor 8 would fail.

[Try other inputs](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-bridge) · [Finding the least power](../../research/prime_bridge.md) · [Code](../../research/prime_bridge.py)

<a id="prime-affine"></a>
## 26 · Can we use the same instruction card twice?

Make three cards. Supply a starting point z and an action f. Each card tells us how often to apply f.

```text
I       = S K K
B       = S (K S) K
N₁      = K
Nₘ₊₁    = S (K (S I)) Nₘ
N₁ z f  →* z
N₂ z f  →* f z
N₃ z f  →* f (f z)
```

The labels start at 1. To build the first power we already have the number. A square takes one extra multiplication and a cube takes two. Card m asks for m−1 extra actions.

**Now let two natural numbers x and y vary independently.** A prime p divides both F and H. Does it divide G? Multiply F by y and H by x. Both products contain 8xy. Subtract to make x disappear.

```text
F = 8x + c       H = 8y        G = 2y
yF − xH = 8xy + cy − 8xy = cy

c = 2       yF − xH       = 2y   = G
c = 4     y(yF − xH)      = 4y²  = G²
c = 8    y²(yF − xH)      = 8y³  = G³
```

All three lines imply that p divides G. A prime dividing a product divides at least one factor. In the second line both factors are G. In the third all three are G.

**Why do we need a square in the second line?** Try x = 0 and y = 1. F is 4, H is 8 and G is 2. Adding and subtracting integer multiples of 4 and 8 can only give multiples of 4. We cannot make 2, but we can make its square. Similarly the third line only gives multiples of 8 at this input. We are comparing the least powers obtainable by combining integer multiples.

**Put the card into a program.** Let a and d be the quotients of F and H by p. Reuse the [signed marks](#prime-bridge) and the [power descent program](#endless-proof). `B y a` multiplies two numbers represented as counts. `Cross` computes ya−xd. Here b is 2.

```text
Cross  = [x y a d] Cancel (Minus (Word (B y a)) (Word (B x d)))
Bridge = [h b x y a d] E (Q (B b y)) h (h (Cross x y a d) (B y))
```

For the second line put the same card `h = N₂` in both places. Start on the inside.

```text
x = 1     y = 3     c = 4     p = 3
a = (8 × 1 + 4)/3 = 4      d = (8 × 3)/3 = 8

Cross 1 3 4 8 f z       →* f (f (f (f z)))
N₂ 4 (B 3) f z          →* f (f (f (f (f (f (f (f (f (f (f (f z)))))))))))
E (Q (B 2 3)) N₂ 12 f z →* f (f z)
Bridge N₂ 2 1 3 4 8 f z →* f (f z)
```

1. `Cross` gives 3×4−1×8, which is 4.
2. The inner `N₂` multiplies 4 by 3 once to get 12. This is the square of 6 divided by 3.
3. The outer `N₂` tells E that there is one multiplication to handle. Using primality, the program goes from the square's quotient 12 to the original number's quotient 2.

The first two lines count applications of f. The output of `Cross` acts like 4 here even though its normal form differs from our usual term for 4. The final line runs in one go without p as an input. **The same card directs two actions.** One multiplies a number and the other handles a proof.

When c = 8, the degree search found a shortcut. Just use $y^2H=G^3$. The slightly longer route above lets all three examples share one program.

[Change the card](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-affine) · [General test and proof](../../research/prime_affine.md) · [Code](../../research/prime_affine.py)

<a id="prime-monomials"></a>
## 27 · Can two quotients give a third?

First build a ruler for reading square and cube roots. Each name below expands into S and K. `I` also represents 1, and `B` multiplies two numerals. Letters in brackets name inputs.

```text
I      = S K K
B      = S (K S) K
Zero   = K I
Next   = S B
Add    = B S (B B)
Cell   = [x t f] f x t
Tail   = [t] t Zero
Seed   = Cell I Zero
Step   = [j t] t ([a b] Cell (B (Next j) a) (Add a (B j b)))
Gap    = [r j] r (Step j) Seed Zero
Run    = [g r j] Gap r j (Cell j) (g g r (Next j))
Root   = [r n] n Tail (Run Run r Zero) K
Mix    = [h a b] Root (Next h) (B (h a) b)
```

**Read square roots first.** The squares are 0, 1, 4, 9, 16, … Their successive gaps are 1, 3, 5, 7, … Write 0 once, 1 three times, 2 five times and 3 seven times to get this ruler.

```text
j       0   1   2   3
Gap 2 j 1   3   5   7
n       0 | 1 2 3 | 4 5 6 7 8 | 9 10 11 12 13 14 15 | …
Root 2 n
        0 | 1 1 1 | 2 2 2 2 2 | 3  3  3  3  3  3  3 | …
```

`Cell` stores one number and the rest of the ruler. `Tail` skips a cell. Skip eight cells to read 2, or nine to read 3. This gives the square root rounded down.

How many copies do we need? Look at `Gap 2 2`. Begin with the pair (1,0). The action `Step 2` changes (a,b) into (3a,a+2b). Two steps give (3,1) and (9,5). The second entry 5 is $3^2-2^2$. Another step gives (27,19), and 19 is $3^3-2^3$. Running the same action once more switches from gaps between squares to gaps between cubes.

`Run` can keep writing forever. To read a particular cell, we never need to finish the ruler.

**Now apply the ruler to divisibility.** A positive integer d divides both $x^2$ and $y^2$. Keep just the two quotients a and b. Hide x, y and d. Can we still compute $xy/d$?

```text
x = 4     y = 6     d = 4
a = x²/d = 4         b = y²/d = 9
a × b = 36           (xy/d)² = 36

Mix 1 4 9 f z →* f (f (f (f (f (f z)))))
```

Count six applications of f. Multiply 6 by 4 to check that we get 24. The divisor 4 is composite. Why is the square root exact? Write $xy/d$ in lowest terms. If the denominator were greater than 1, squaring would leave a denominator because the squared numbers still have no common prime factor. But the square equals the integer ab, so the denominator must be 1.

**Change the first argument from 1 to 2.** This time take the quotients of two cubes.

```text
x = 2     y = 4     d = 4
a = x³/d = 2         b = y³/d = 16
a × a × b = 64       (x²y/d)³ = 64

Mix 2 2 16 f z →* f (f (f (f z)))
```

In `Mix h a b`, the expression `h a` raises a to power h, and `Next h` tells us which root to take. The first example uses h = 1 and the second uses h = 2. Both calls receive only h and the two quotients.

**Why can't we just add and subtract multiples?** Multiply any polynomial by $x^2$ and every expanded term contains at least two copies of x. The same goes for $y^2$ and y. Terms can cancel, but no term can supply $xy$, with just one copy of each letter. Divisibility at every input and a polynomial combination identity are different questions. Root extraction gives us another computation.

**When does hiding the original numbers lose information?** Suppose we keep only $x^2/d$ and want $x^3/d$. For x = 1 and d = 1 the given quotient is 1 and the answer is 1. For x = 2 and d = 4 the given quotient is still 1 but the answer is 2. Any program sees the same input.

Give it both $a=x/d$ and $b=x^2/d$ and it can recover the answer. Return zero if a is zero. Otherwise divide $b^2$ by a. For example a = 2 and b = 8 give 32. [Run this division in SK](../../research/prime_monomials.md#when-can-the-original-inputs-be-forgotten)

**Try finding a counterexample.** Suppose d divides $y^2$ and $x^4y$. Must d divide $x^3y$? Every pair from 0, 1, 2, 4, 8 passes. Try x = 2 and y = 16. Both premises are 256, yet the target is only 128. Taking d = 256 refutes the guess.

In another family of problems the least possible largest input of a counterexample grows through 2, 8, 128, 32,768 and 2,147,483,648. Repeatedly double the exponent and add one. Then apply it to the numeral 2.

```text
Tick = [w] Next (Add w w)
W    = [n] n Tick Zero
W 3 f z →* f (f (f (f (f (f (f z))))))
(W 5) 2 (K u) v →* u
```

`W 5` represents 31. The last line asks only whether $2^{31}$ is nonzero. One application of `K u` already returns u, while zero applications leave v. We can ask a small question of a very large number. [How is this family constructed?](../../research/prime_monomials.md#how-far-away-can-the-first-counterexample-be)

[Try two quotients](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-monomials) · [General proof](../../research/prime_monomials.md) · [Code](../../research/prime_monomials.py)

<a id="hidden-proof"></a>
## 28 · Can we compute why the answer cannot be smaller?

```text
I    = S K K
B    = S (K S) K
Zero = K I
Next = S B
Add  = B S (B B)
Two  = Next I
Tick = [t] Next (Add t t)
W    = [n] n Tick Zero
H    = [n] (W n) Two
Gap  = [z e] Add (Add z z) e
```

The last lesson gave us `Tick`. Hide it and ask the program to recover it. Above we have rewritten the results in familiar symbols. `W` counts the minimum number of factors of two, `H` multiplies those twos together, and `Gap` tracks how far an actual count lies above its lower bound.

Try three numbers. We want a positive integer that divides each of the first three expressions but fails to divide the last one.

$$
x^3y^2z^2,\quad y^3z^2,\quad x^2z^3,\qquad G=x^2y^2z^2.
$$

Some prime must occur at least once more in each of the first three expressions than in G. Count its copies in x, y and z. The first expression has one extra x, so x must contain at least one copy. The second removes two copies of x and adds one y. To finish one ahead, y must supply at least twice the count in x plus one. The third does the same for y and z.

The minimum counts returned by the program are 1, 3 and 7. Choose the smallest prime, two. The inputs are 2, 8 and 128. The first three expressions all equal $2^{23}$ while G equals $2^{22}$. Choosing $2^{23}$ as the divisor works.

**Could another choice do better?** Suppose a step supplies e copies beyond what the current requirement demands. If the previous count was already z above its bound, the next count must cover twice that gap as well as e. This is the recovered `Gap` rule. As long as z and e are nonnegative the new gap remains nonnegative. We can repeat this reasoning for any number of steps.

```text
W 3 f x →* f (f (f (f (f (f (f x))))))
H 2 f x →* f (f (f (f (f (f (f (f x)))))))
Gap (Gap 1 2) 0 f x →* f (f (f (f (f (f (f (f x)))))))
```

In the last line the first step supplies one extra copy, the second supplies two extra copies and the third exactly meets its requirement. The gap grows from 1 to 4 to 8. The actual counts are 2, 7 and 15. The final count of 15 exceeds the minimum of 7 by eight.

The minimum count doubles and gains one each time. Add one to every count and 0, 1, 3, 7 becomes 1, 2, 4, 8. Now each step just doubles. The search also found this change of variables, giving $W(n)=2^n-1$ and $H(n)=2^{2^n-1}$.

We supplied the prime counting argument and the forms of equations to try. The program solved for their coefficients and checked the identities for an arbitrary step. [Change the exponents](https://tertiozhang.github.io/algebra-in-sk/#numbers/hidden-proof) · [Raw SK terms](../../research/hidden_proof.json) · [Proof scope](../../research/hidden_proof.md)

<a id="proof-words"></a>
## 29 · Can a proof double as a number?

```text
I    = S K K
Zero = K I
T    = S (K (S I)) K
V    = S (S S) (K (S K))
Pick = [m n a b c] m T (S V (K (K (K a)))) (n T (K Zero)) (K b) c

A    = [a b c d] a
B    = [a b c d] b
C    = [a b c d] c
D    = [a b c d] d
Put  = [r p h z] h r (p h z)
Cat  = [p q h z] p h (q h z)
Size = [p f] p (K f)
Best = [p q] Pick (Size p) (Size q) q p p
```

In this lesson A, B, C and D are cards. Each picks one of four actions. `Zero` is the empty string. `Put` places a card at the front, `Cat` joins two strings, and `Size` counts cards. `Pick` compares its first two numbers and selects the next argument for less, the following one for equal and the last for greater. So `Best` keeps the longer string, preferring the left one on a tie.

**What do the cards say?** Suppose a positive integer divides every selected number below but fails to divide $G=x^2y^2z^2$. As in the last lesson, choose a prime that occurs at least once more in each selected number than in G. How many copies of it must occur in x, y and z?

| Card | Selected number | Required copies of this prime |
|---|---|---|
| A | $Gx$ | x needs at least one |
| B | $y^3z^2$ | y needs twice the count in x, plus one |
| C | $xyz^3$ | z needs the counts in x and y, plus one |
| D | $x^2z^3$ | z needs twice the count in y, plus one |

Use A to get a proof X for x. Then use B with two copies of X to get a proof Y for y. We have two ways to bound z. C gives U and D gives W. Both requirements apply, so `Best` can choose the stronger bound.

```text
X    = Put A Zero
Y    = Put B (Cat X X)
U    = Put C (Cat X Y)
W    = Put D (Cat Y Y)
Z    = Best U W
Show = [r] r a b c d
Cost = [r] r 1 2 5 0

U Show t →* c (a (b (a (a t))))
Z Show t →* d (b (a (a (b (a (a t))))))
Size Z f t →* f (f (f (f (f (f (f t))))))
Z ([r] Cost r f) t →* f (f (f (f (f (f (f (f t)))))))
```

**Read the same Z three ways.**

- With `Show` we get D B A A B A A. Add the seven requirements. The two Bs cover both copies of y needed by D, and four As cover all four copies of x needed by the Bs. What remains says z needs at least seven copies.
- With `Size` every card acts once on f, giving the natural number seven. Counts 1, 3 and 7 meet all four requirements. Choose the prime two to get 2, 8 and 128. With just the first three cards, U has five letters and the largest input need only be 32.
- With `Cost` suppose the actual counts are 2, 7 and 15. The amounts beyond the four requirements are 1, 2, 5 and 0. Use these as the number of times each card applies f. The result is eight, exactly the difference between 15 and seven. C is absent from Z, so its extra five do not contribute.

**Does a largest input of 128 force one answer?** To fit exactly seven copies into z, D and B cannot have any room to spare. The counts in x and y must be one and three. Multiply 2 and 8 independently by odd numbers, keeping both results at most 128. Their counts of twos stay the same. There are 32 choices for x and eight for y, giving 256 triples. For example, 6, 24 and 128 work too.

**What if we add a fifth card?** With $E=x^3y^2z$, the count in x must exceed that in z. Yet C demands more in z than in x. All counterexamples disappear. We can also check $E\times C\times y=G^2$ directly.

Here we used four-way selectors as cards and wrote out three stages by hand. The online program numbers the cards and chooses the proof or finds a path back to its starting point. [Change the cards](https://tertiozhang.github.io/algebra-in-sk/#numbers/proof-words) · [General argument](../../research/proof_words.md) · [Program](../../research/proof_words.py)

<a id="strict-means"></a>
## 30 · Why can a loop have a solution this time?

```text
I     = S K K
B     = S (K S) K
Zero  = K I
Next  = S B
Add   = B S (B B)
Pair  = [x y h] h x y
Shift = [p] p ([x y] Pair y (Next x))
Half  = [t] t Shift (Pair Zero Zero) K
Above = [x y] Next (Half (Add x y))
Bound = [n] n ([w] Next (Add w w)) Zero
```

`Pair` puts two numbers together. `Shift` moves the right number to the left and puts the old left number plus one on the right. Starting at (0,0) we get (0,1), (1,1), (1,2), (2,2). Use K to read the left entry. This gives `Half`, division by two with the remainder dropped.

`Above` finds the smallest integer strictly above the average of two numbers. The average of 2 and 3 is 2.5, so the answer is 3. The average of 2 and 2 is exactly 2, so we still need to move up to 3.

```text
Above 2 2 f t →* f (f (f t))
Above 2 3 f t →* f (f (f t))
Above 4 7 f t →* f (f (f (f (f (f t)))))
Bound 3 f t →* f (f (f (f (f (f (f t))))))
```

In the last lesson a prime count in x had to exceed the count in z, and the count in z had to exceed the count in x. That was impossible. Today we can add two factors at once. In $G=x^2y^2z^2$ replace one z with two copies of x. To increase the count of a prime, two copies of x together need only beat one z.

Call the counts of this prime in x, y and z X, Y and Z. Try three requirements.

- X must beat the average of zero and Z.
- Y must beat the average of X and Z.
- Z must beat the average of Y and Z. This means Z must beat Y.

Start at zero in all three places. Each round reads only the previous row and applies `Above 0 Z`, `Above X Z` and `Above Y Z`. The first column counts rounds.

|  | X | Y | Z |
|---|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 1 | 1 | 1 | 1 |
| 2 | 1 | 2 | 2 |
| 3 | 2 | 2 | 3 |
| 6 | 3 | 4 | 4 |
| 9 | 3 | 5 | 6 |
| 12 | 4 | 6 | 7 |

Another round returns the same numbers. Why can we do no better? Every solution starts at least as high as zero. Increasing either input of `Above` can never lower the output. So every row lies below or at every solution. The final row itself meets all the requirements. Choosing the prime two gives the least inputs 16, 64 and 128.

**When is it really impossible?** Add a requirement that X must beat the average of Y and Z. Now take the smallest of the three counts. It too must beat an average of two counts each at least as large as itself. It cannot.

**When should we round?** Change the last rule so Z must beat the average of Y and Y. For integers the answer stays the same. But if we allow fractions and require a margin of at least one in each doubled inequality, 3, 4.5 and 5 work. Rounding the answers up at the end gives 3, 5 and 5, violating the last rule. First use $2Z\ge2Y+1$ to deduce $Z\ge Y+1$. Carry that requirement back through the first two rules to prove Z must be at least seven.

`Bound 3` also gives seven. For any solvable problem of this kind with three variables and two added copies, the largest of the least counts never exceeds seven. This example attains the bound. [Try four systems](https://tertiozhang.github.io/algebra-in-sk/#numbers/strict-means) · [Proof and rounding](../../research/strict_means.md) · [Program](../../research/strict_means.py)

<a id="deep-cuts"></a>
## 31 · How many steps can a different proof rule save?

```text
I      = S K K
B      = S (K S) K
Zero   = K I
Next   = S B
Add    = B S (B B)
Length = [m] m ([u] Next (Add u u)) Zero
Proof  = [m f z] (Length m) ([p u] f (Add u u) (p (Next u))) (K z) I

Cell   = [a b h] h a b
Send   = [a r] r a
Carry  = [m q] m K (Send (Next q)) K
Slot   = [i q] i K (Cell q i)
Load   = [g i] g (Next i) (Slot i)
Div    = [n m] m Load (K (n (Send (Carry m)) (m K (Send Zero) K))) Zero
Round  = [w a b] Div (Add (B w a) (Add b w)) (Next w) K
Both   = [w p] p ([a b] Cell (Round w a b) (Round w b a))
```

Start with `Length`, `Proof`, `Round` and `Both`. The middle lines expand [integer division](natural-numbers.md) for replay. `Round w a b` averages w copies of a with one copy of b, rounding up any fraction. `Both` also does the calculation with a and b exchanged and packs the two answers into a pair.

```text
Length 2 f t →* f (f (f t))
Round 6 3 6 f t →* f (f (f (f t)))
Proof 2 Both (Cell 3 6) K f t →* f (f (f (f (f (f t)))))
Proof 2 (K Next) 3 f t →* f (f (f (f (f (f t)))))
```

**Why average these numbers?** Suppose X and Y count copies of a prime, and d is Y minus X. We know

$$
X-3d\ge3,\qquad X+4d\ge6.
$$

These conditions come from a divisibility question like the one in the previous lesson. Take them as clues for now. Our goal is to prove X is at least six.

**First method. Combine and round.** Add six copies of the first inequality to one of the second and divide by seven. The left side becomes $X-2d$ and the right side is $24/7$. Counts and their differences are integers, so $X-2d$ is at least four. Reverse the weights and we learn $X+3d$ is at least six. Repeat twice more, replacing six copies by four and then two.

| Round | First expression | At least | Second expression | At least |
|---|---|---:|---|---:|
| 0 | $X-3d$ | 3 | $X+4d$ | 6 |
| 1 | $X-2d$ | 4 | $X+3d$ | 6 |
| 2 | $X-d$ | 5 | $X+2d$ | 6 |
| 3 | $X$ | 6 | $X+d$ | 6 |

`Proof 2` nests three actions. The innermost uses six, followed by four and two. Give it `Both` to execute the table. Notice that the first bound increases by one each time. We can also have the same `Proof 2` ignore the weights and repeatedly add one to three. This gives the last calculation above.

**Second method. Ask which count is larger.** If Y is no larger than X, then d is at most zero and the second clue forces X to be at least six. If Y is larger, d is at least one and the first clue does the job. That covers both cases.

Suppose we may only combine and round. We may do as much as we like in parallel, but new results first become available in the next round. This example really takes three rounds. Increase the length of the two chains that generate the clues from two to three, four and five. The required rounds rise to seven, fifteen and thirty-one. The second method still asks only once which count is larger.

[Move the slider to the next-to-last round](https://tertiozhang.github.io/algebra-in-sk/#numbers/deep-cuts) to see which fractional answer still survives. [Why can’t rounding alone go faster?](../../research/deep_cuts.md) · [Program](../../research/deep_cuts.py)

<a id="split-search"></a>
## 32 · When do we need to compare sums?

```text
I      = S K K
Zero   = K I
T      = S (K (S I)) K
V      = S (S S) (K (S K))
Pick   = [m n a b c] m T (S V (K (K (K a)))) (n T (K Zero)) (K b) c
End    = [e f] Pick e f K K Zero
Edges  = [c d e f] Pick c d Zero (End e f) (End e f)
Filter = [a b c d e f] Pick a b Zero Zero (Edges c d e f)
```

`Pick` compares two numbers. It takes the first, second or third option for less, equal or greater. `K` selects the left answer and `Zero` the right. So `Filter` checks three pairs in order. The first needs a larger left entry, the second allows a tie as well, and the third needs a smaller or equal left entry. A failed test can end the calculation early.

```text
Filter 1 0 0 0 1 1 yes no →* yes
Filter 1 0 0 1 1 1 yes no →* no
Filter 5 2 1 1 1 1 yes no →* yes
Filter 2 1 2 3 1 1 yes no →* no
```

An integer strictly between 0 and 1 is impossible. Can we **find a quantity forced into that gap** when we have several unknowns?

Write five counts on cards A, B, C, D and E. Each counts the copies of the same prime in a different positive integer. The rules are

$$
2A\ge B+1,\quad 2B\ge C+1,\quad 2C\ge B+D+1,\quad D\ge E+1,\quad 2E\ge2A+1.
$$

The counts 2, 3, 4, 4, 3 work. Can every card stay below 4? If we allow fractions, try 1½, 2, 3, 3, 2. Requiring whole numbers changes the answer.

Starting from six fractional examples, the program found two comparisons. Write them as

$$U=(B+D)-(A+C),\qquad V'=(A+C)-(B+E).$$

1. Add the first and third inequalities and rearrange. This gives $2U\le D-2$. With D below 4, U is below 1.
2. The second and fifth give $2V'\le C-2$. With C below 4, $V'$ is below 1 too.
3. Now add the two differences. A, B and C cancel, leaving $D-E\ge1$.

Both differences must lie strictly between 0 and 1. **Even one of them being an integer rules this out.** The largest card must be at least 4 and our example attains it.

The first calculation shows $V'$ passing the filter. At the starting point it sits halfway across the gap. Doubling its distance from the nearer edge gives `1 > 0`. When we allow cards to reach 4, the minimum and maximum are 0 and 1, giving `0 ≥ 0` and `1 ≤ 1`. These endpoints become unreachable when all cards stay below 4.

We allow one decision by cases followed by ordinary real inequalities. No individual card or difference of two cards can finish this proof that way. Choosing which counts to add is part of solving the problem. Python prepares the fractional tests and candidates. SK runs `Filter`. The three steps above explain why the chosen comparisons work.

**Check this yourself.** Divide each row by four and try it in the five rules. Every row works and every entry after division is below four.

| 4A | 4B | 4C | 4D | 4E | Whole numbers after division |
|---:|---:|---:|---:|---:|---|
| 6 | 8 | 12 | 12 | 8 | B, C, D, E and their differences |
| 8 | 10 | 14 | 14 | 10 | A |
| 9 | 9 | 14 | 15 | 11 | A−B |
| 7 | 10 | 15 | 15 | 11 | A−C, A−D, A−E |

Whichever card or pair difference you pick, one row already makes it a whole number. Using just that fact cannot eliminate this row. This is why the proof needs a different choice.

[Try another comparison](https://tertiozhang.github.io/algebra-in-sk/#numbers/split-search) · [How six points constrain every integer coefficient](../../research/split_search.md)

<a id="wide-splits"></a>
## 33 · How many factors must a proof compare?

```text
I      = S K K
B      = S (K S) K
Zero   = K I
Next   = S B
Two    = Next I
Add    = B S (B B)
T      = S (K (S I)) K
V      = S (S S) (K (S K))
Pick   = [m n a b c] m T (S V (K (K (K a)))) (n T (K Zero)) (K b) c

Range  = [n h z] n ([p i] h i (p (Next i))) (K z) Two
Sum    = [n a] Range n ([i] Add (a i)) Zero
Branch = [n a b c d] Pick (Sum n a) (Sum n b) d c c
Base   = [i] B Two (Next i)
Raise  = [j i] Pick i j (Base i) (Next (Base i)) (Base i)
```

Start with `Range`, `Sum` and `Branch`. `Range n` visits n positions starting at index 2. `Sum` adds the entries in those positions. `Branch` selects d when the second row has the larger total and c otherwise. `Base` and `Raise` supply examples.

```text
Range 2 ([i r] put (i f x) r) end →* put (f (f x)) (put (f (f (f x))) end)
Sum 2 I f x →* f (f (f (f (f x))))
Branch 4 Base Base c d →* c
Branch 4 Base (Raise 3) c d →* d
```

The first calculation lists 2 and 3. The second visits the same positions and adds 2 and 3 to make 5. The last two use four pairs of entries. Start by adding one to each index and doubling the result.

| Index | 2 | 3 | 4 | 5 | Total |
|---|---:|---:|---:|---:|---:|
| First row | 6 | 8 | 10 | 12 | 36 |
| Second row | 6 | 8 | 10 | 12 | 36 |
| Second row after adding one at index 3 | 6 | 9 | 10 | 12 | 37 |

Imagine bags of twos. An entry says how many twos are in the bag. The first row represents $2^6,2^8,2^{10},2^{12}$. Multiplying those four numbers puts all 36 twos in one bag. Adding just one more two to the second row doubles its product.

**What can this comparison prove?** Call the rows A and B and add one more count E. Each rule below requires twice the left entry to exceed the sum of the two right entries by at least one. A zero means an empty bag.

| Left | Two entries | Left | Two entries |
|---|---|---|---|
| A₂ | 0, B₃ | B₂ | 0, A₄ |
| A₃ | B₂, B₂ | B₃ | A₂, A₃ |
| A₄ | B₃, B₄ | B₄ | A₂, A₅ |
| A₅ | B₄, B₅ | E | A₃, A₄ |

Also require B₅ to exceed E by at least one. Both examples above work with E set to 10. For **every** assignment that obeys the rules, can we guarantee that A₅ or B₅ reaches 6?

Let U be the B total minus the A total. To get W, take the A total and subtract the B total with E in place of B₅. Add up the four rules on the left. The slots use B₂, B₃ and B₄ twice each but B₅ only once. The four rules on the right have a similar pattern. Rearranging gives

$$B_5\ge4+2U,\qquad A_5\ge4+2W,\qquad U+W=B_5-E\ge1.$$

If B has the larger total, U is at least 1, so B₅ reaches 6. Choose d. Otherwise W is at least 1, so A₅ reaches 6. Choose c. Both rows can be 3, 4, 5, 6 with E set to 5, attaining the bound.

Allow the proof one decision based on a gap between consecutive integers. For everything else allow ordinary inequalities that also work with fractions. Here that single comparison must use at least eight different counts. Extending the construction can force more counts than any fixed limit. **The same program `Branch` works for every length.**

[Add one prime factor](https://tertiozhang.github.io/algebra-in-sk/#numbers/wide-splits) · [Why no fixed limit works](../../research/wide_splits.md)

<a id="sum-probes"></a>
## 34 · How much can a sum reveal?

```text
I      = S K K
B      = S (K S) K
Zero   = K I
Next   = S B
Add    = B S (B B)
Step   = [u g] g (u Next)
Pred   = [n] n Step (K Zero) I
Cell   = [a b h] h a b
Send   = [a r] r a
Carry  = [m q] m K (Send (Next q)) K
Slot   = [i q] i K (Cell q i)
Load   = [g i] g (Next i) (Slot i)
Div    = [n m] m Load (K (n (Send (Carry m)) (m K (Send Zero) K))) Zero

Lift   = [p g n] Div n p ([q d] d (K I) (B p (g q)))
Stride = [p h] h (Lift p) (K Zero)
Ask    = [p h x z] Stride p h (Add x z)
Jump   = [f z] Add z (f z)
Find   = [p h f] (B h (Pred p)) (Jump f) Zero
```

Start with the last five lines. The earlier names let you expand everything back into S and K. `Div` supplies a quotient and remainder together. `Pred` takes one off a positive number.

**Guess my number.** I pick a whole number x from 1 through 27. You may name any nonnegative number z. I add it to x and tell you only how many times the sum can be divided exactly by 3, stopping after three divisions. How can you find x?

Suppose I picked 10. You say 2. The sum is 12 so I answer “once”. Increasing your guess by 1 or 2 cannot complete 27. We would lose even divisibility by 3. Jump by 3 and say 5.

**Turn each answer into a step.** In `Ask 3 3 x` the first 3 is the prime and the second limits the number of divisions. It encodes zero, one, two and at least three divisions as 1, 3, 9 and 0. The last value means we have arrived. `Jump` adds the step to the last guess. Its output is the next question.

```text
Ask 3 3 10 0 f t →* f t
Ask 3 3 10 2 f t →* f (f (f t))
Ask 3 3 10 17 f t →* t
Jump (Ask 3 3 10) 2 f t →* f (f (f (f (f t))))
Find 2 3 (Ask 2 3 5) f t →* f (f (f t))
```

Starting at 0, `Find 3 3 (Ask 3 3 10)` visits

$$0\to1\to2\to5\to8\to17\to17.$$

At 8 the sum is 18, allowing two divisions. Add 9. At 17 the sum is 27, so stay there. Now x is 27 minus 17, giving 10. The last example switches to 2. The target is $2^3=8$ and the answer is 3, exactly what 5 needs.

**Why can we never jump too far?** When the sum is divisible by 9, the distance to 27 is divisible by 9 too. If positive, that distance is at least 9. The same reasoning works at every step.

**What if we have to ask several questions together?** For 27, submitting everything at once requires 18 questions in the worst case. Two batches need only 7. Following the replies one at a time needs at most 6.

First ask 0, 1, 2 together. In our example the replies are zero, zero and one. Of the 27 possible complements, only 5, 8, 14, 17, 23 and 26 remain. They differ from 2 by multiples of 3 but not of 9. In the second batch ask 5, 8, 14, 17. Even if none hits, we can separate 23 and 26. For 23 the probe 5 gives two divisions. For 26 the probe 8 gives two.

**Can we beat seven?** Divide the 27 possible complements into nine triples spaced nine apart, such as 5, 14, 23. Reduce any probe modulo 27. A probe outside a triple gives the same reply for all three members. Testing just one member leaves the other two tied at two divisions. In a final batch, separating a whole triple needs at least two probes inside it. A single batch therefore needs at least 9 × 2 = 18 probes.

Group the nine triples into three families by their remainders on division by 3. Consider the possible first batches.

| First batch | What can happen | Second batch needs at least |
|---|---|---:|
| 1 or 2 probes | An untouched family still has three whole triples. | 6 |
| 3 to 5 probes | A family tested at most once has at least two untouched triples. | 4 |
| 6 probes | At least one of the nine triples is untouched. | 2 |

In each row the correct complement can lie in the indicated untouched triples. All their members give identical first-batch replies. Adding the costs of the two batches always gives at least seven.

**Back to addition.** Both 2 and 14 contain a single copy of 2. Their sum contains four. Storing just the counts in each input loses information. Our game also tells us how much we must keep. To predict the number of divisions by 3 up to three for every possible addition partner, we need at least 27 different states. Any two different remainders can be separated by adding the complement of one.

[Choose a number and a schedule](https://tertiozhang.github.io/algebra-in-sk/#numbers/sum-probes) · [Formula and proof for any number of batches](../../research/sum_probes.md)

<a id="goldbach-words"></a>
## 35 · Can we prescribe the first prime in each sum?

```text
Cons   = [p u a z] a p (u a z)
Gate   = [x g r y] Div x r ([q t] t (K y) g)
Follow = [r d p g n] Gate (p Pred n) Zero r (g (Add n d))
Clear  = [r u d] u (Follow r d) (K I)
Any    = [w f] w ([a g] f a (K I) g) Zero
Local  = [r u v w] Any v ([d] Any w (Clear r u d))

Try    = [b w n p g] w (Gate (Add n (p Pred b)) g) p
First  = [b w u n] u (Try b w n) Zero
```

Use `Div`, `Pred` and `Add` from [the previous lesson](#sum-probes). `Zero` also serves as the empty list. `Cons 3 (Cons 5 Zero)` puts 3 in front of a list containing just 5. We write this as ⟨3,5⟩. `Gate x g r y` chooses g when r divides x and y otherwise.

Write 68 as a sum of two primes. Try the primes in increasing order. Subtracting 2, 3 and 5 leaves 66, 65 and 63. Each has a smaller factor. Subtracting 7 leaves the prime 61. Write **7** beside 68.

| Add 12 each time | First successful sum | Label |
|---:|---|---:|
| 32 | 3 + 29 | 3 |
| 44 | 3 + 41 | 3 |
| 56 | 3 + 53 | 3 |
| 68 | 7 + 61 | 7 |
| 80 | 7 + 73 | 7 |

Change the last 7 to 5. Could another start and step give **3, 3, 3, 7, 5**? Take even numbers above 14 so the other summand always exceeds 3.

1. If the step leaves a remainder on division by 3, the first three numbers visit remainders 0, 1 and 2 in some order. Subtract 3 from the multiple of 3 and it is still a multiple of 3. Its label cannot be 3.
2. The step must therefore be a multiple of 3. All five numbers now have the same remainder. The first three positions have already ruled out 0.
3. Remainder 1 fails at position four since 7 also leaves 1. Remainder 2 fails at position five since 5 leaves 2. No choice remains.

**Let SK try the nine choices.** Use ⟨3,3,3,7,5⟩ for `Bad` and ⟨3,3,3,7,7⟩ for `Good`. Take `Steps` to be ⟨0,1,2⟩ and `Starts` to be ⟨9,10,11⟩. These starts represent all three remainders and are large enough for the subtractions. Use ⟨3,5,7⟩ for both `Small` and `Trial`.

```text
Local 3 Bad Steps Starts f x →* x
Local 3 Good Steps Starts f x →* f x
First 7 Trial Small 61 f x →* f (f (f (f (f (f (f x))))))
```

The first two lines ask whether any start and step pass the remainder test. `Follow` adds the step after each success. `Any` returns 1 as soon as one choice passes. The third line tests 68 itself. Write it as 7 + 61 so we can subtract p by adding 7 minus p to 61. Trial division by 3, 5 and 7 suffices since all the complements are odd and 9 × 9 already exceeds 68. The result is 7. If `First` returns zero, a prime beyond our list might still work.

**How far does this go?** Write any finite string of 3s and 5s. Some equally spaced even numbers carry those labels. With 7 available too, the first impossible requests appear at length five. Of the 243 lists, 207 occur arbitrarily far out and 36 fail the nine checks above. We can choose both the start and the step. If the step is fixed at 2, even finding two labels of 3 arbitrarily far out is already the twin prime conjecture.

[Change one label](https://tertiozhang.github.io/algebra-in-sk/#numbers/goldbach-words) · [The general criterion and proof using a theorem on linear forms in primes](../../research/goldbach_words.md)

<a id="shared-step"></a>
## 36 · Lock the step

```text
Trial7 = Cons 3 (Cons 5 (Cons 7 Zero))
Only3  = Cons 3 Zero
Only5  = Cons 5 Zero
```

Use `First` from [the previous lesson](#goldbach-words). Try 3 and 5 separately so we can tell when both succeed. For instance 16 equals both 3 + 13 and 5 + 11. Keeping just the first success would hide the second.

```text
First 5 Trial7 Only3 35 f x →* f (f (f x))
First 5 Trial7 Only5 35 f x →* x
First 5 Trial7 Only3 49 f x →* x
First 5 Trial7 Only5 49 f x →* x
```

The first two lines test 40 since 5 + 35 = 40. Subtracting 3 leaves the prime 37. Subtracting 5 leaves 35. Only 3 succeeds. The next two lines test 54 since 5 + 49 = 54. The complements 51 and 49 are both composite. Write 0. **Zero means only that 3 and 5 both failed.** In fact 54 = 7 + 47.

Lock the step at 14 and move only the start.

| Four even numbers | Results for 3 and 5 |
|---|---|
| 40, 54, 68, 82 | 3, 0, 0, 3 |
| 136, 150, 164, 178 | 5, 0, 0, 5 |
| 38, 52, 66, 80 | 0, 5, 5, 0 |

Choose one symbol, 3 or 5. Put it in at most two places and put 0 in the rest. There is one empty pattern, four choices of one place and six choices of two. This gives 1 + 2 × (4 + 6) = 21 patterns. A place where both primes succeed fits none of them. With starts at least 12, step 14 shows all 21 by the time we reach 336. No common positive even step suffices through 334.

Why not pick any step? Try 2. If subtracting 3 from the first number gives a prime, subtracting 5 from the next number gives **the very same prime**. So 3 cannot be followed by 0.

**Can every pattern recur infinitely often?** Set any finite upper bound on the primes to try, and choose any finite number of places. Some single even step lets any one odd prime within the bound succeed alone at the chosen one or two places, with no success elsewhere. The empty pattern works too. Every request has infinitely many starts. The finite example leaves open whether 14 itself works infinitely often.

[All 21 starts and the general proof](../../research/shared_step.md)

<a id="prime-tables"></a>
## 37 · Choose a logic gate with one natural number

```text
Yes    = K
No     = K I
Trial  = [n g d] Gate n No d (g (Next d))
Prime  = [n] Pred (Pred n) (Trial n) (K Yes) 2
Row    = [n x] Prime (Add n x)
Logic  = [n a b] Row n (Add (a 12 0) (b 4 0))
```

`Yes u v` selects u and `No u v` selects v. Use `Gate` from [lesson 35](#goldbach-words). On an input n of at least 2, `Prime` tries divisors from 2 to one less than n. A single divisor gives an immediate no. `Pred` subtracts one, so `Pred (Pred n)` gives exactly the number of trials available.

Take two answers a and b. Add 12 for a first yes and 4 for a second yes. Is the sum prime?

| a | b | Starting at 49 | Prime? |
|---|---|---:|---|
| No | No | 49 | No, 7 × 7 |
| No | Yes | 53 | Yes |
| Yes | No | 61 | Yes |
| Yes | Yes | 65 | No, 5 × 13 |

So `Logic 49` tests whether the answers differ. This is **exclusive OR**, or **XOR**. Start at 21 instead. The sums are 21, 25, 33 and 37. Only the last is prime. `Logic 21` asks whether both answers are yes. This is **AND**. Starting at 25 gives **OR**.

```text
Logic 49 No  No  u v →* v
Logic 49 No  Yes u v →* u
Logic 49 Yes No  u v →* u
Logic 49 Yes Yes u v →* v
Logic 49 (Logic 21 Yes No) Yes u v →* u
```

The last line feeds one answer directly into another operation. The inner AND returns no. The outer XOR sees one no and one yes and returns yes. Nobody has to read the intermediate answer.

**Fill the four places any way you like.** Two choices per place give 16 possible tables. The search found the offsets 0, 4, 12 and 16. Keep them fixed and change only the start to get all 16. Try 0, 2 and 4 instead. Above a start of 3 one sum is always a multiple of 3, so three yes answers are impossible.

Can we ask for more places? For any finite number of places there is a fixed list of offsets that realizes each possible table infinitely often as we change the start. The proof leaves the offsets unspecified. Our four-place calculation only asks for one example per table.

[Toggle an output and watch the start change](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-tables) · [Proof and optimal bounds](../../research/prime_tables.md)

<a id="prime-steps"></a>
## 38 · Can primes count a majority of three votes?

```text
Pack   = [r n d f] f r n d
Check  = [i c g] c ([r n d] Gate (Add n (B i d)) No r g)
Read8  = [w i] w (Check i) Yes
Index  = [a b c] Add (a 4 0) (Add (b 2 0) (c 1 0))
Logic3 = [w a b c] Read8 w (Index a b c)
```

Take `Gate` from [lesson 35](#goldbach-words) and `Yes` and `No` from [the previous lesson](#prime-tables). `Index` converts three votes into a row number from 0 to 7. The first yes adds 4, the second adds 2 and the third adds 1. Each voter controls just one contribution.

Start at 3827 and add 210 each time you move down a row. Is the resulting number prime?

| Votes, with 1 for yes | Number | Prime? |
|---|---:|---|
| 000 | 3827 | No, divisible by 43 |
| 001 | 4037 | No, divisible by 11 |
| 010 | 4247 | No, divisible by 31 |
| 011 | 4457 | Yes |
| 100 | 4667 | No, divisible by 13 |
| 101 | 4877 | Yes |
| 110 | 5087 | Yes |
| 111 | 5297 | Yes |

Exactly two or three yes votes give a prime. Start at 3091 instead and the same additions tell you whether the number of yes votes is odd.

**How does SK read these numbers?** Represent the start by a list of remainders. For each prime r through 104, use `Pack` to store r and the remainders of the start and 210 on division by r. Join the cells with `Cons` and end with `Zero`. Call the list for 3827 W. For example, 3827 leaves 10 on division by 11, and 210 leaves 1. On row 1 these add up to 11, so 4037 is divisible by 11. `Check` works through the cells this way. `B i d` means multiplication.

```text
Logic3 W No  Yes No  u v →* v
Logic3 W No  Yes Yes u v →* u
Logic3 W Yes No  Yes u v →* u
```

Every number tested here exceeds 104 and is below 105 × 105. If two integers greater than 1 multiply to such a number, at least one must be below 105. So the list of trial primes suffices.

**Why 210?** For eight primes above 7 the step must be divisible by 2, 3, 5 and 7. For example, if 5 does not divide the step, the first five terms visit all five remainders and one is divisible by 5. The product of the four primes is 210.

All 256 ways to fill the eight outputs work with step 210. Longer tables also have suitable common steps. This does not imply that 210 works at every length.

[Toggle an output](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-steps) · [How common are suitable steps?](../../research/prime_steps.md)

<a id="phase-windows"></a>
## 39 · Can you find the start from the sieve alone?

```text
Mark   = [w n] w (Gate n No) Yes
T      = S (K (S I)) K
V      = S (S S) (K (S K))
Lesser = [a b] a T (S V (K (K (K a)))) (b T (K Zero)) (K a) b
Update = [r p d g] Div (B p d) r ([q t] Lesser t g)
Delta  = [r w p] w (Update r p) r
Window = [r j w p] Delta r w p Pred (B p j)
Primes = Cons 2 (Cons 3 (Cons 7 Zero))
Spans  = Cons 6 (Cons 29 Zero)
```

Begin with the first line and the next to last. `Primes` lists 2, 3 and 7. Using `Gate` from [lesson 35](#goldbach-words), `Mark` selects `No` when a divisor is found and `Yes` if all tests pass. Write 0 for no and 1 for yes. Both 17 and 25 give 1 since we only test three primes.

```text
Mark Primes 14 u v →* v
Mark Primes 17 u v →* u
Mark Primes 35 u v →* v
Mark Primes 29 u v →* u
```

Someone picks a secret start and reads the answers for consecutive numbers. The sequence repeats every 42 places, so at most we can recover the remainder of the start on division by 42.

Starting at 14, the first 21 answers are `000101 000101 000101 000`. Starting at 8 gives exactly the same answers. At the 22nd answer the first row reaches 35, struck out by 7. The second reaches 29, which survives. Trying all starts shows that 22 answers distinguish all 42 positions.

**A longer period can take fewer answers.** Start with the primes 5 and 7. The period is 35. The widest gaps between surviving numbers go from 13 to 16 and from 19 to 22. Put the two starting points on a circle of circumference 35. The two ways around the circle from one to the other measure 6 and 29. These go into `Spans`.

Add a prime p greater than 35. Along a route that advances by p, a gap of three steps now spans 3p. The more two gaps overlap, the harder it is to tell which route the new prime erased. `Delta` multiplies 6 and 29 by p, takes remainders modulo 35 and uses `Lesser` to pick the smaller one. `Window` subtracts it from 3p to get the number of answers needed in the worst case.

| p | Remainders | Period | Answers needed |
|---:|---|---:|---:|
| 41 | 1, 34 | 1435 | 123 − 1 = 122 |
| 43 | 13, 22 | 1505 | 129 − 13 = 116 |

`Window 35 3 Spans 41` reads as 122. Replace 41 by 43 and it reads as 116. Here the base period must be a product of at least two distinct primes, each used once, and the new prime must exceed that period.

[Move the window to the first difference](https://tertiozhang.github.io/algebra-in-sk/#numbers/phase-windows) · [Proof and the two-prime exception](../../research/phase_windows.md)

<a id="carry-queries"></a>
## 40 · Guess a number by counting carries

```text
Pick3   = [m n a b c] m T (S V (K (K (K a)))) (n T (K Zero)) (K b) c
StopIn  = [g i] g Zero
PassIn  = [g i] Add i (g i)
MakeIn  = [g i] Next (g I)
Digit   = [p x y] Pick3 (Add x y) (Pred p) StopIn PassIn MakeIn
Probe   = [p a b t l] Digit p b l (Digit p a t (K Zero)) Zero
Answers = Cons (Probe 3 1 2 0 2) (Cons (Probe 3 1 2 1 1) (Cons (Probe 3 1 2 2 0) Zero))

OneMore = [d g] d (K (Pred d (K Zero) (Next g))) Zero
Lead    = [w] w OneMore Zero
Trail   = [w] w ([d g x] g (OneMore d x)) I Zero
HasZero = [w] w ([d g] d (K g) K) Zero
ReadRow = [p w u v] HasZero w (Add (B p v) u) (Add (B p (u Pred (Pred p))) (v Pred p))
Recover = [p w] ReadRow p w (Lead w) (Trail w)
```

Start with `Probe` and `Answers`. We reuse `T` and `V` from lesson 39 and the earlier `Cons`, `Add` and `Pred`. `Pick3` compares two numbers and selects the next, middle or last option for less, equal or greater. We use the simplest set of questions here.

In base three each digit can be 0, 1 or 2. Writing 12 means one group of three plus two, or five. Ask a friend to pick a number from 0 through 8. Have them add 2, 4 and 6 separately to the original number. All they tell you is how many times they carried in each sum.

| Their sums in base three | Low carry | High carry | What you hear |
|---|---|---|---|
| 12 + 02 = 21 | Yes | No | 1 |
| 12 + 11 = 100 | Yes | Yes | 2 |
| 12 + 20 = 102 | No | Yes | 1 |

The first and third carries occur in different places. Both sound like 1. `Digit` adds two digits before the incoming carry. A sum below 2 stops any carry. A sum of 2 passes along the incoming carry. A larger sum always makes one. `Probe` sends the low carry to the high digit and totals the two outgoing carries.

```text
Probe 3 1 2 0 2 f x →* f x
Probe 3 1 2 1 1 f x →* f (f x)
Probe 3 1 2 2 0 f x →* f x
Lead Answers f x →* f x
Trail Answers f x →* f x
Recover 3 Answers f x →* f (f (f (f (f x))))
```

**Recover the input.** Count the run of ones at each end, u on the left and v on the right. What remains is always a single block of zeros or twos. In base p use the first p positive multiples of p−1 as lengths.

| Middle block | High digit | Low digit |
|---|---|---|
| Zeros | v | u |
| Twos | p−1−u | p−v |

Here `1 2 1` leaves a 2 with one 1 on each side. The high digit is 3−1−1 = 1 and the low digit is 3−1 = 2. Your friend chose 1×3+2 = 5. Try `1 0 1` and you will get 4.

**Where is the prime?** Take four numbers after 5. The product 6×7×8×9 contains three factors of 3. The product 1×2×3×4 contains one. The two extra factors match the two carries in the middle row. The correspondence holds for any prime in place of 3, so a list of products can reveal the starting number.

[Try other lengths](https://tertiozhang.github.io/algebra-in-sk/#numbers/carry-queries) · [All optimal sets and why one fewer question cannot work](../../research/carry_queries.md)

<a id="three-carries"></a>
## 41 · Compare two carry counts

```text
Three   = [p a m b t u l] Digit p b l (Digit p m u (Digit p a t (K Zero))) Zero
Larger  = [x y] Pick3 x y Zero Zero I
Ask40   = [a m b] Three 7 a m b 0 5 5
Ask43   = [a m b] Three 7 a m b 0 6 1
Ask167  = [a m b] Three 7 a m b 3 2 6
Ask172  = [a m b] Three 7 a m b 3 3 4
```

Reuse `Digit` and `Pick3` from the previous lesson. Chain three copies of `Digit` to count the carries in a three-digit sum. `Larger` gives 1 when the first number is larger and 0 otherwise.

Your friend chose 234 in base seven, or 2×49+3×7+4 = 123. Add these nine lengths separately. The table uses decimal lengths. In the program 40 becomes 055 in base seven and 43 becomes 061.

| 40 | 43 | 86 | 129 | 167 | 172 | 210 | 254 | 297 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1 | 1 | 2 | 1 | 2 | 0 | 1 | 2 |

```text
Ask40 2 3 4 f x →* f (f x)
Ask43 2 3 4 f x →* f x
Larger (Ask40 2 3 4) (Ask43 2 3 4) f x →* f x
Larger (Ask167 2 3 4) (Ask172 2 3 4) f x →* x
Ask172 2 2 4 f x →* f x
Ask172 2 3 4 f x →* f (f x)
```

**Listen to two pairs first.** Length 40 wins against 43, so the last digit is between 2 and 5. Why? Adding 055 makes a low carry starting at 2. Adding 061 needs a 6. When only the first sum carries, both additions send a total of 6 into the middle position. Everything above the low digit works identically. When both low carries agree, the first middle addend is smaller, so the first total cannot win.

Likewise 167 beats 172 only for a last digit of 1 or 2. It lost here, leaving 3, 4 and 5.

**Reuse the block rule.** For each pair keep its first answer minus one, using the answers to 40 and 167. With last digit 4, lengths 129 and 297 also get one carry each from the last digit. Subtract those contributions too. Here are the results for all three guesses.

| Last digit | Remaining counts |
|---|---|
| 3 | `1 1 2 0 0 1 2` |
| 4 | `1 1 1 0 0 1 1` |
| 5 | `1 0 1 0 0 0 1` |

Only 4 leaves a single block of zeros or twos. Two trailing ones give a high digit of 2. Three leading ones mean three middle carries. The middle digit could be 3 or it could be 2 helped by a low carry. The answer to 172 settles it. Only middle digit 3 gives two carries. We have recovered 234.

Nine questions distinguish all 343 starts. Eight cannot, when all lengths are fixed in advance between 1 and 342.

[General construction and the check that eight questions fail](../../research/three_carries.md)

<a id="carry-bound"></a>
## 42 · Two carries, but where?

```text
SmallStart = [t u l] Three 11 0 1 10 t u l
LargeStart = [t u l] Three 11 10 2 0 t u l
```

Use `Three` from the previous lesson, now in base eleven. Each of the three places can hold 0 through 10. The smaller number is (0, 1, 10), or 11+10 = 21. The larger one is (10, 2, 0), or 10×121+2×11 = 1232.

```text
SmallStart 0 9 9 f x →* f (f x)
LargeStart 0 9 9 f x →* f (f x)
SmallStart 1 8 8 f x →* f x
LargeStart 1 8 8 f x →* f x
```

First add 108, written (0, 9, 9). Work from right to left. Each time a sum reaches 11, carry 1 to the left.

| Start | Right | Middle | Left | Total carries |
|---|---|---|---|---|
| 21 | 10+9 = 19, carry 1 | 1+9+1 = 11, carry 1 | 0+0+1 = 1 | 2 |
| 1232 | 0+9 = 9 | 2+9 = 11, carry 1 | 10+0+1 = 11, carry 1 | 2 |

The smaller number gets an extra 1 from the right. That makes up for the 1 missing in the middle. Both middle sums now agree. At the left the larger number gets an extra carry of its own, tying the totals. Try 217, written (1, 8, 8). Neither middle sum carries, and the totals still tie.

How many questions could this fool? All fourteen of these lengths give the same answers for the two starts.

`108, 112, 217, 221, 333, 444, 555, 666, 769, 777, 883, 994, 1105, 1216`

These lengths give 1,322 different answer strings for 1,331 starts. Just nine more strings would do. Yet **no set of fourteen lengths is enough, and fifteen suffice**. The example rules out one choice. To rule out every choice we need to show how to find a pair of indistinguishable numbers for each list. The pair can change with the list.

[How to find a counterexample for any list that is too short](../../research/carry_bound.md)

<a id="adaptive-carries"></a>
## 43 · Let an answer choose the next question

```text
Turn      = [g x y z w] g y z w x
PickFirst = [x y z w] x
Query     = [t u l g] g t u l
Node      = [q t u v w g] q g Turn PickFirst t u v w g
Q1        = Query 0 0 1
Q3        = Query 0 1 1
Q4        = Query 1 0 0
After0    = Node Q4 (K 0) (K 4) (K 0) (K 0)
After2    = Node Q1 (K 6) (K 1) (K 3) (K 0)
After3    = Node Q1 (K 0) (K 5) (K 0) (K 7)
Guess     = Node Q3 After0 (K 2) After2 After3
Hide      = [a m b] Three 2 a m b
```

Start with `Turn`. `PickFirst` selects the first option. Turn once for the second, twice for the third. Put the carry count in front of `Turn` and the number itself selects the next program.

Ask a friend to choose a number from 0 to 7 and write it with three binary digits. `Hide` gives those digits to `Three` from lesson 41. The guessing program can only ask for the total carry count in a sum. `Q3` means add 3, written 011. Always add to the original number.

| Carries when adding 3 | Possible starts | Next action |
|---|---|---|
| 0 | 0, 4 | Ask about adding 4 |
| 1 | 2 | Return 2 |
| 2 | 1, 3, 6 | Ask about adding 1 |
| 3 | 5, 7 | Ask about adding 1 |

```text
2 Turn PickFirst a b c d →* c
Q3 (Hide 1 0 1) f x →* f (f (f x))
Q1 (Hide 1 0 1) f x →* f x
Guess (Hide 1 0 1) f x →* f (f (f (f (f x))))
Guess (Hide 1 0 0) f x →* f (f (f (f x)))
Guess (Hide 0 1 0) f x →* f (f x)
```

Your friend chose 5, written 101. Adding 011 gives 1000 with three carries. `Node` selects the fourth option `After3` and gives it the same `Hide 1 0 1`. Now ask about adding 1. The sum is 110 with one carry. Only 5 fits, since 7 plus 1 would give three carries. `K 5` discards the hidden input and returns 5. Unreachable slots in the program contain `K 0`.

**Could we fix both questions in advance?** Eight starts need three fixed questions. Let the first answer choose the next question and two suffice in the worst case. One question has only four answers, so two are optimal.

[Follow the branches](https://tertiozhang.github.io/algebra-in-sk/#numbers/adaptive-carries) · [Decision tree search and a general bound](../../research/adaptive_carries.md)

<a id="prime-clocks"></a>
## 44 · Can two clocks become one?

```text
Rate      = [d p h n] Div (Add (B d n) h) p K
Ways      = [p d b] Div (d Pred p) b ([c r] r (K Zero) (B (Pred b) c Pred d))
TwoClocks = [p d b] B (Rate b d (Pred b)) (Rate d p Zero)
OneClock  = [p b] Rate b p (Pred b)
Compile   = [p d b] Ways p d b (K (OneClock p b)) (TwoClocks p d b)
```

Imagine a clock with a box. Put in 5 beans per step. Whenever there are at least 13 beans, take out 13 and let the clock tick. `Rate 5 13 0 n` counts ticks after n steps. The third number, 0, means the box starts empty. `Div` from [lesson 34](#sum-probes) gives both quotient and remainder. `K` takes the quotient.

Give a second clock a box starting with 1 bean. Add 2 beans each time the first clock ticks. Take out 5 beans for each tick of the second clock.

| Steps | First clock | Second clock | One clock starting with 1, adding 2, removing 13 |
|---|---|---|---|
| 5 | 1 | 0 | 0 |
| 6 | 2 | 1 | 1 |
| 12 | 4 | 1 | 1 |
| 13 | 5 | 2 | 2 |

The last two columns agree at every step. After step 13 all boxes are back to their starting levels and everything repeats.

```text
Rate 5 13 0 6 f x →* f (f x)
Rate 2 5 1 2 f x →* f x
Ways 13 5 2 f x →* f x
TwoClocks 13 5 2 6 f x →* f x
Compile 13 5 2 6 f x →* f x
Ways 17 7 3 f x →* x
OneClock 17 3 10 f x →* f x
TwoClocks 17 7 3 10 f x →* f (f x)
Compile 17 7 3 10 f x →* f (f x)
```

**Equal rates can still miss a beat.** Now take 7 ticks in 17 steps and keep 3 ticks out of those 7. Start both the second and the single clock with 2 beans. At step 10 the first clock has ticked 4 times. The second box has received 2+3×4 = 14 beans in total, enough for two ticks. The single box has received 2+3×10 = 32, only enough to remove 17 once. At step 17 both totals are 3 again. Checking only the endpoint would miss the error.

**A number chooses a clock.** Here p is prime, 1 < b < d, b and d have no common divisor greater than 1, and 2d ≤ p. `Ways` counts pairs of initial bean amounts for the second clock and the single clock that make them agree at every step. Each initial amount must be below its box’s tick threshold. The first clock still starts empty. If any pair works, giving both boxes b−1 beans always works.

`Compile 13 5 2` finds one pair and returns a single clock. `Compile 17 7 3` finds zero and keeps the two clocks. The result is itself an operator waiting for the number of steps.

[Move the clock](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-clocks) · [Why a single choice of starting amounts works](../../research/prime_clocks.md)

<a id="clock-chains"></a>
## 45 · Why can five clocks become one when two cannot?

```text
Drop  = [m e] Rate (Pred m) m e
Five  = [n] Drop 3 1 (Drop 4 1 (Drop 5 1 (Drop 6 0 (Drop 7 0 n))))
Short = Rate 2 7 1
CanHide = [p b] Div p b ([q r] r (K 1) Zero)
```

Use the [previous lesson's clock](#prime-clocks) to filter ticks. `Drop 7 0` skips the first tick in each group of seven. In general `Drop m e` skips tick e+1 in each group of m. Read `Five` from the inside out. After every stage, start counting the remaining ticks from 1 again.

| Tick skipped at this stage | Ticks left, using the original labels |
|---|---|
| First of seven | 2 3 4 5 6 7 |
| First of six | 3 4 5 6 7 |
| Second of five | 3 5 6 7 |
| Second of four | 3 6 7 |
| Second of three | 3 7 |

`Short` starts with 1 bean, adds 2 per step, and takes out 7 per tick. It ticks at steps 3 and 7, ending with 1 bean again. Both patterns repeat every seven steps, so the totals agree however far we go.

```text
Drop 7 0 3 f x →* f (f x)
Five 2 f x →* x
Five 3 f x →* f x
Short 3 f x →* f x
Five 7 f x →* f (f x)
Short 7 f x →* f (f x)
CanHide 11 3 f x →* f x
CanHide 12 3 f x →* x
CanHide 12 5 f x →* f x
```

**Try combining just the first two.** To keep five ticks in seven steps, a single clock must add 5 beans per step and take out 7 per tick. Even starting empty, it receives 10 beans in two steps and ticks at least once. The first two stages skip both of those ticks! No initial supply of beans can fix that.

Try another stretch in the [demo](https://tertiozhang.github.io/algebra-in-sk/#numbers/clock-chains). There are nine ways to pick two, three or four consecutive stages here. None fits one clock. Seeing all five together reveals the shortcut. [Which lengths and periods work?](../../research/clock_chains.md)

**What makes primes special?** Keep b ticks out of p, dropping one per stage. Take p at least 8 and b from 2 to p−3. Can we arrange the drops so the full chain fits one clock and every shorter stretch of two or more stages fails? `CanHide` answers yes (1) or no (0). It asks `Div` for quotient q and remainder r and uses just r. Zero applications of `K 1` leave zero. One or more give 1.

To keep 3 out of 11, the remainder is 2, so we can. Keeping 3 out of 12 always leaves a shorter shortcut because 3 divides 12 exactly. Keeping 5 out of 12 works again. **In this range, exactly the prime periods answer yes for every allowed b.** The program uses the theorem linked above to decide existence. Checking a particular order takes a separate test.

<a id="interval-carries"></a>
## 46 · One prime can cover several inputs

```text
Rem   = [n d] Div n d Zero
Out   = [m a j y w] Rem a m Pred (Rem j m) (K y) w
Open  = [d j y w] Div j d ([a r] r (K (Out 2 a j (Out 3 a j y w) w)) w)
Seek  = [d g j] Open d j j (g (Next j))
Limit = [d h] h (Seek d) (K Zero) 2
```

Use division from [lesson 34](#sum-probes). We want a prime bigger than 4n and at most 5n. For n equal to 9, 10 and 11 the ranges run from 37 to 45, 41 to 50 and 45 to 55. The prime 43 covers the first two. The prime 47 covers the last two. Two primes settle three inputs.

**What if the inputs never end?** Count the ways to choose n objects from 5n distinct objects. Break this count into prime factors. Each prime above 4n and at most 5n occurs exactly once because it appears in the numerator and is absent from the denominator. Smaller primes also contribute. The hard part is showing that the product they supply is too small to explain the count.

Group these contributions by dividing 5n by a prime or prime power q. Keep the whole part j of the quotient. In row 1 the contributing q are exactly those with 4n < q ≤ 5n. For later rows we can bound many contributions with two smaller copies of the calculation, at half and one third of the scale.

**The program finds the first later row that neither copy covers.** Here d is 5. `Open` divides j by d to get quotient a and remainder r. Skip the row if r is zero. Otherwise divide j and a by 2, then by 3. If the remainder for j is at most the one for a in either comparison, that copy covers the row.

| j | a | r | Modulo 2 | Modulo 3 | Result |
|---|---|---|---|---|---|
| 22 | 4 | 2 | 0 ≤ 0 | 1 ≤ 1 | Covered |
| 23 | 4 | 3 | 1 > 0 | 2 > 1 | Neither |

```text
Rem 23 5 f x →* f (f (f x))
Open 5 22 1 0 f x →* x
Open 5 23 1 0 f x →* f x
Limit 5 21 f x →* x
Limit 6 24 f x →* f (f (f (f (f x))))
Div (Limit 5 24) 5 Zero f x →* f (f (f x))
```

`Limit 5 21` checks rows 2 through 22. Zero means the scan has yet to find a gap. One more row gives 23. The last line feeds that answer directly into another division to obtain remainder 3.

From row 23 onward q is at most one twenty-third of 5n. That bound is small enough. Together with estimates and a finite list of witnesses, the [full proof](../../research/interval_carries.md) gives a prime p with 4n < p < 5n for every n ≥ 3. With d equal to 6 the first gap comes as early as row 5 and the estimate runs out. [Try the rows](https://tertiozhang.github.io/algebra-in-sk/#numbers/interval-carries)

<a id="prime-filter"></a>
## 47 · A search that changes its own question

```text
Quo   = [n d] Div n d K
Flip  = [b y w] b w y
Mask  = [j] j Flip (Quo j 2 Flip (Quo j 3 Flip (Quo j 5 Flip (Quo j 30 Flip Zero))))
Pos   = [d j y w] Mask (Quo j (Pred d)) (Mask (Quo j d) w y) w
Visit = [g r i b c] b (g i) (Flip (g i)) (c i (r (Next i) (Flip b))) (r (Next i) b c)
End   = [i b c] Zero
Walk  = [g h j] h (Visit g) End j K
More  = [c j r] r c
Edge  = [d h t] Walk (Pos d) h d (t More K)
```

The [previous estimate](#interval-carries) could not guarantee a prime between 5n and 6n. Try a different grouping. Think of `Zero` as a light that starts off. `Flip` toggles the switch. `Mask j` toggles it in five batches. Use j, then the whole parts of j divided by 2, 3, 5 and 30. For 6 the total is 6+3+2+1+0 = 12 toggles, so the light is off. For 7 one more toggle turns it on.

For a prime or prime power q, call the whole part of 30n divided by q the row j. `Pos 6` divides j by 5 and by 6 and feeds the whole parts into two lights. Select the row only when the first light is on and the second is off.

| Row | Inputs | Lights | Selected? |
|---|---|---|---|
| 5 | 1, 0 | On, off | Yes, target |
| 36 | 7, 6 | On, off | Yes |
| 42 | 8, 7 | On, on | No |
| 65 | 13, 10 | On, off | Yes |

The target row 5 means 5n < q ≤ 6n. `Walk` starts at row 6 looking for a selected row. Once it finds one, `More` can take the rest of the search and look for an unselected row. A second handoff switches back to selected. `Edge 6 70` checks up to 70 rows. Final arguments 0, 1 and 2 give 36, 42 and 65. Feed the answers straight into division to keep the outputs easy to count.

```text
Mask 6 1 0 f x →* x
Mask 7 1 0 f x →* f x
Pos 6 36 1 0 f x →* f x
Pos 6 42 1 0 f x →* x
Quo (Edge 6 70 0) 6 f x →* f (f (f (f (f (f x)))))
Quo (Edge 6 70 1) 7 f x →* f (f (f (f (f (f x)))))
Quo (Edge 6 70 2) 13 f x →* f (f (f (f (f x))))
```

**Why do three numbers help?** Besides the target, only rows 36 through 41 can increase the total before row 65. It suffices to bound those six rows and the tail from 65 onward. The switches encode contributions of prime powers in factorials. For large inputs, a positive amount remains after accounting for the extra rows and higher powers. Another 71 prime witnesses handle small inputs. Together these prove there is a prime p with 5n < p < 6n for every integer n ≥ 2.

[Change the period](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-filter) · [Proof and witness list](../../research/prime_filter.md)

<a id="prime-cover"></a>
## 48 · Which gaps are worth skipping?

```text
Pick  = [a b y z] a T (S V (K (K (K y)))) (b T (K Zero)) (K z) z
Split = [b w y z] Pick (B 13 b) (B 77 w) y z
Item  = [b w h] h b w
Plan  = [l p n] l ([c r] c ([b w] Split b w (p b w r) r)) n
Tally = [l] Plan l ([b w r] Next r) Zero
Demo  = Cons (Item 49 21) (Cons (Item 72 12) (Cons (Item 119 21) Zero))
```

Reuse `T` and `V` from [lesson 39](#phase-windows). `Pick a b y z` returns y when a is smaller than b and z otherwise. In the [previous lesson](#prime-filter) we estimated groups of consecutive rows together. Let SK decide where to split them.

Write `Item b w` for a gap between two stretches of positive rows. It begins at b and has width w. Counting the entire gap overestimates the total. Splitting avoids that cost but adds two boundaries. In this estimate the split pays exactly when **77 times the width exceeds 13 times the starting row**. [Where the two numbers come from](../../research/prime_cover.md)

| Rows | Width | 77 times width | 13 times start | Skip? |
|---|---|---|---|---|
| 49 to 69 | 21 | 1617 | 637 | Yes |
| 72 to 83 | 12 | 924 | 936 | No |
| 119 to 139 | 21 | 1617 | 1547 | Yes |

```text
Split 49 21 1 0 f x →* f x
Split 72 12 1 0 f x →* x
Split 119 21 1 0 f x →* f x
Tally Demo f x →* f (f x)
```

`Plan` passes each chosen start, width and remaining result to another operation. `Tally` adds one each time and gets 2. A different receiver can collect the actual pairs into a new list. Compare the last two rows. The later gap is long enough to be worth skipping.

In the [demo](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-cover), choose (6n, 7n). Select the gaps starting at 49, 144 and 216. The margin is just positive. Add the gap at 119 to maximize it. Combined with estimates and a finite check, this proves there is a prime p with 6n < p < 7n for every integer n ≥ 5. At n = 4 the only candidates between 24 and 28 are 25, 26 and 27. All are composite.

<a id="linear-check"></a>
## 49 · Give SK a proof to check

```text
Pair   = [a b h] h a b
Equal  = [a b y z] a T (S V (K (K (K z)))) (b T (K Zero)) (K y) z
Check  = [l w] l ([c r] c ([u v] Equal (w u) (w v) r Zero)) K
ColX   = Pair ([a b] B a 2) ([a b] 6)
ColY   = Pair ([a b] a) ([a b] B b 3)
ColZ   = Pair ([a b] b) ([a b] 1)
Sheet  = Cons ColX (Cons ColY (Cons ColZ Zero))
```

`Equal` uses the comparison from [lesson 39](#phase-windows). It takes y on a tie and z otherwise. `Pair 3 1` hands 3 and 1 to the next operation it receives. This lets us write a short proof as a pair of numbers.

Suppose 2x ≤ y and 3y ≤ z. We want 6x ≤ z. Take three copies of the first inequality to get 6x ≤ 3y. One copy of the second then gives 6x ≤ z. The proof can be written as `Pair 3 1`. Why can we leave out the intermediate steps?

Use the first inequality a times and the second b times. Give each letter a column of its own. `B a 2` means a times 2.

| Column | Quantities that must match | a = 3, b = 1 |
|---|---|---|
| x | 2a and the target's 6 | 6 = 6 |
| y | a copies supplied and 3b used | 3 = 3 |
| z | b and the target's 1 | 1 = 1 |

```text
Equal 3 3 1 0 f x →* f x
Check Sheet (Pair 3 1) 1 0 f x →* f x
Check Sheet (Pair 2 1) 1 0 f x →* x
Check Sheet (Pair 0 0) 1 0 f x →* x
```

`Check` rejects the proof as soon as a column fails. Change 3 to 2 and the x column falls short. Using two zeros cancels y but misses the target. We never had to choose numerical values for x, y or z. The conclusion holds for every assignment satisfying the premises.

The [prime interval proof](../../research/linear_check.md) has five premises. Replace `Pair` with an operation supplying five numbers at once. The same `Check` can verify whether 420, 420, 35, 60 and 14 copies yield the goal. [Try reversing an inequality](https://tertiozhang.github.io/algebra-in-sk/#numbers/linear-check)

<a id="dual-goals"></a>
## 50 · A proof or a counterexample?

```text
Decide = [n a p q] Pick 6 n (q K) (Equal n 6 (p 3 1 Zero) (a (p 3 1 (n Pred 6)) (q Zero)))
Kind   = [n a] Decide n a ([u v w] 1) ([b] Zero)
Spare  = [n a] Decide n a ([u v w] w) ([b] Zero)
Sign   = [n a] Decide n a ([u v w] Zero) ([b] b 1 2)
```

Keep the two assumptions from [the previous lesson](#linear-check), 2x ≤ y and 3y ≤ z. Does nx ≤ z follow for a given natural number n? The second input a determines what else we know. Pass `K` if x ≥ 0 is given. Pass `Zero` if x may have either sign.

We already proved 6x ≤ z. Can we simply replace 6 by 5? Try both rows.

| x | y | z | 5x ≤ z | 7x ≤ z |
|---|---|---|---|---|
| 1 | 2 | 6 | Holds | 7 > 6 |
| −1 | −2 | −6 | −5 > −6 | Holds |

Both rows satisfy the original assumptions. The first defeats every n above 6. The second defeats every n below 6. Adding x ≥ 0 rules out the second row. Starting from 6x ≤ z, each use of x ≥ 0 now lets us subtract one x from the left side.

`Decide` sends a proof to p as three numbers counting uses of the first, second and extra assumptions. The predecessor `Pred` takes one away, so `n Pred 6` starts at six and takes one away n times. For a counterexample, q receives a choice between the two rows. `Kind` returns 1 for a proof and 0 for a counterexample. For a proof, read the number of uses of the extra assumption with `Spare`. For a counterexample, read the row number with `Sign`.

```text
Kind 6 Zero f x →* f x
Kind 5 Zero f x →* x
Sign 5 Zero f x →* f (f x)
Kind 5 K f x →* f x
Spare 5 K f x →* f x
Kind 7 K f x →* x
Sign 7 K f x →* f x
```

We wrote the two rows and branches by hand for this lesson. For the [nine variables in the prime interval argument](../../research/dual_goals.md), a program computes the test points from the assumptions. [Try 316](https://tertiozhang.github.io/algebra-in-sk/#numbers/dual-goals), then check D ≥ 0 to see a proof take the place of the counterexample.

<a id="prime-layers"></a>
## 51 · Counting repeated contributions in layers

```text
Vote = [a b h] Pick (Add b h) a 1 Zero
Stack = [a b] Add (Vote a b 0) (Add (Vote a b 1) (Vote a b 2))
TrialGaps = Cons (Item 24 5) (Cons (Item 31 5) (Cons (Item 67 29) Zero))
```

Imagine three votes for and three votes against. Each voter may abstain. Let a count the votes cast for and b the votes cast against. Cancel one vote of each kind at a time. To count the votes for that remain, we only need three questions.

| Three votes for, one against | Question | Answer |
|---|---|---|
| First layer | Is 1 less than 3? | Yes |
| Second layer | Is 1 + 1 less than 3? | Yes |
| Third layer | Is 1 + 2 less than 3? | No |

Using `Pick` from [Lesson 48](#prime-cover), `Vote a b h` returns 1 if b + h is less than a and 0 otherwise. `Stack` adds the three answers.

```text
Vote 3 1 0 f x →* f x
Vote 3 1 1 f x →* f x
Vote 3 1 2 f x →* x
Stack 3 1 f x →* f (f x)
Stack 1 2 f x →* x
Tally TrialGaps f x →* f (f x)
```

In the [prime interval argument](../../research/prime_layers.md), the same prime power can occur in three positive and three negative tables. We need an upper bound on its contribution, so we can replace negative totals by zero after cancellation. Each layer now has just two possibilities, present or absent. The gap selector from Lesson 48 works unchanged.

We can simplify the inputs too. Skip a gap if 77 times its width exceeds 13 times its start. Dividing both inputs by the same positive number preserves the answer. Thus (168,35), (248,40) and (536,232) shrink to the three pairs in `TrialGaps`. The first and third pass, so `Tally` returns 2.

<a id="prime-links"></a>
## 52 · The last time a prime is missing

```text
Link   = [p q] Pick (B 7 q) (B 8 p) K Zero
Latest = [l] l ([c r] c ([p q] Link p q r q)) Zero
Seen   = Cons (Pair 37 41) (Cons (Pair 31 37) (Cons (Pair 29 31) Zero))
```

Place the right edge of a window at q and its left edge at seven eighths of q. Count primes strictly inside. Suppose we want two. Find the two nearest primes below q and call the smaller one p. If p is still inside, the larger one must be inside too.

Multiply both sides by 8. The `Pick` from [Lesson 48](#prime-cover) compares 7q with 8p. Only when 7q is strictly less than 8p does `Link p q` choose the first answer. Equality puts p exactly on the left edge.

| q | Two preceding primes | 7q | 8p | Count inside |
|---|---|---|---|---|
| 131 | 113, 127 | 917 | 904 | 1 |
| 137 | 127, 131 | 959 | 1016 | 2 |

```text
Link 7 8 1 0 f x →* x
Link 31 37 1 0 f x →* x
Link 37 41 1 0 f x →* f x
Link 113 131 1 0 f x →* x
Link 127 137 1 0 f x →* f x
Equal (Latest Seen) 37 1 0 f x →* f x
```

`Latest` starts with the pair having the largest right endpoint. It keeps reading while there are enough primes and returns q at the first shortfall. If every pair passes, it returns zero. The sample `Seen` asks for just one prime, so each pair looks back one place. The test at 41 passes, the test at 37 fails, and the last line verifies that we get 37 back.

As the window moves right, a prime enters just after the right edge passes it. Until the right edge reaches the next prime, primes can only leave on the left. We can therefore check the most difficult moments and supply a separate proof for the infinite tail. For two primes the last shortfall is at 131. For three it is at 137.

[Change the required count](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-links) · [First 16 thresholds and proof for the infinite tail](../../research/prime_links.md). This lesson uses small numbers. The experiment compares larger ones by reading paired digits through 16 states.

<a id="sieve-states"></a>
## 53 · More tests, less memory

```text
R0 = [a b c d e f g] a
R1 = [a b c d e f g] b
R2 = [a b c d e f g] c
R3 = [a b c d e f g] d
R4 = [a b c d e f g] e
R5 = [a b c d e f g] f
R6 = [a b c d e f g] g
StartBit = [b r] b (r R3) Zero
ReadBit  = [b r j] r (b (j R4 R1 R5 R2 R6 R3 R0) (j R0 R4 R1 R5 R2 R6 R3))
Close    = [j] j K K K Zero K Zero Zero
```

Check that none of n, n + 2 and n + 6 is a multiple of 2 or 7. Write n in binary and start at the rightmost digit. Feed each 1 as `K` and each 0 as `Zero`. Binary here specifies how the input arrives.

`R0` through `R6` are seven positions. Given seven choices, each picks its own entry. `StartBit` rejects a 0 immediately because n is even. A 1 starts us at `R3`. Each `ReadBit` chooses a row with the digit and selects the next position with the current one. At the end `Close` accepts only positions 0, 1, 2 and 4.

| n | Reading order | Positions | Result |
|---|---|---|---|
| 29 | 1 0 1 1 1 | 3 → 5 → 3 → 2 → 5 | 35 is a multiple of 7 |
| 31 | 1 1 1 1 1 | 3 → 2 → 5 → 3 → 2 | 31, 33 and 37 all pass |

```text
StartBit Zero Close 1 0 f x →* x
StartBit K (ReadBit K Close) 1 0 f x →* f x
StartBit K (ReadBit Zero (ReadBit K (ReadBit K (ReadBit K Close)))) 1 0 f x →* x
StartBit K (ReadBit K (ReadBit K (ReadBit K (ReadBit K Close)))) 1 0 f x →* f x
```

Why these positions? Add 5 to n and take the remainder after dividing by 7. All three original numbers avoid multiples of 7 exactly when that remainder is among 0, 1, 2 and 4. Double these four numbers and take remainders again. We get 0, 2, 4 and 1, the same set. This lets us reuse seven positions at every digit. [Derive the transitions](../../research/sieve_states.md#seven-positions-for-the-lesson).

Including the start and rejection states gives nine states. Checking just n and n + 2 in this reading order takes at least 23. [Switch between the tests](https://tertiozhang.github.io/algebra-in-sk/#numbers/sieve-states). Passing still allows composite numbers such as 33, which is divisible by 3.

<a id="nested-tuples"></a>
## 54 · Can we add just one point at a time?

```text
Dead = [l r z y f] f
Tip  = [l r z y f] y z
Fork = [a b l r z y f] a l r z ([p] y (l p)) (b l r z ([p] y (r p)) f)
Duo  = Fork Tip Tip
Trio = Fork Dead Duo
```

Mark integer positions on a ruler. Slide the pair 0, 2 to the right by 11 and both marks land on primes, 11 and 13. What if we add 4? The three remainders on division by 3 are 0, 2 and 1. Every shift lands one mark on a multiple of 3. If that number happens to be 3 itself, we can still succeed, as in 3, 5, 7.

For repeated opportunities, we require at least one missing remainder for every prime. A pattern meeting this condition is **admissible**. This alone gives no guarantee that all the marks can land on primes together. The **span** is the largest position minus the smallest.

Try the admissible triple 0, 4, 6. Can we place one point at a time and keep the span as small as possible at every stage? Work backwards and see what could have been there one step earlier.

| Keep | Points left | Span | Smallest span for two |
|---|---|---|---|
| Left | 0, 4 | 4 | 2, too wide |
| Right | 4, 6 | 2 | 2, just right |

`Dead` means the span is too large. `Tip` means only one point remains. `Fork` tries the left branch first and tries the right if the left fails. It gives a successful path to y or returns f on failure. Below, `I` returns the path unchanged, x means failure and z ends the path.

```text
Duo l r z I x →* l z
Trio l r z I x →* r (l z)
Fork Dead Dead l r z I x →* x
```

Read `r (l z)` as keeping the right pair 4, 6 and then the left point 4. Reverse these steps to place 4, 6 and 0 in order without moving an earlier mark.

At seven points something changes. One tightest pattern is 0, 2, 6, 8, 12, 18, 20. Remove any one point and the six remaining marks span at least 18. Yet six points can fit in a span of 16. The only other tightest seven-point pattern is its reflection and has the same problem.

[Open the demo](https://tertiozhang.github.io/algebra-in-sk/#numbers/nested-tuples), change the extra span from 0 to 2 and place the points in sequence. [Why do two branches suffice, and how much room do we need through 50 points?](../../research/nested_tuples.md)

<a id="tuple-extensions"></a>
## 55 · Add the same points to both rulers

```text
ReadCell   = [a b r m c] a (r (b m K) c) (r m (Next c))
BothHere   = ReadCell K K
FirstOnly  = ReadCell K Zero
SecondOnly = ReadCell Zero K
Neither    = ReadCell Zero Zero
Finish     = [m c] m c Zero
HoleCost   = [w] w Zero Zero
Probe3     = BothHere (Neither (FirstOnly Finish))
Back3      = BothHere (Neither (SecondOnly Finish))
Back5      = BothHere (FirstOnly (BothHere (Neither (Neither Finish))))
```

Keep the [previous rule](#nested-tuples). Every prime must have at least one unused remainder. Mark 0, 2, 12 on the first ruler and 0, 6, 12 on the second. Add identical new marks to both. How few marks can rule out the first pattern while keeping the second admissible?

Start with remainders on division by 3. Use `K` for present and `Zero` for absent.

| Remainder | First | Second | Operator |
|---|---|---|---|
| 0 | Yes | Yes | BothHere |
| 1 | No | No | Neither |
| 2 | Yes | No | FirstOnly |

`ReadCell` remembers two things. The flag m records whether the first ruler has a remainder of its own. The count c measures how many holes the first ruler has. The continuation r handles the rows left to read. If we found a private remainder, we can fill every hole on the first ruler while leaving that remainder missing on the second. Otherwise `Finish` returns 0, meaning that this prime cannot separate the patterns in this direction.

```text
HoleCost Probe3 f x →* f x
HoleCost Back3 f x →* x
HoleCost Back5 f x →* f (f x)
```

The first line returns 1. Add 16. Its remainder is 1, so the first ruler covers all three remainders and the second still lacks 2. The second ruler has only even marks and four points, too few to cover any larger prime.

Swap the rulers. The second line says that 3 cannot help. Try 5. The original second ruler covers 0, 1, 2 and the original first covers only 0, 2. The third line returns 2. Adding 18 and 24 fills remainders 3 and 4, leaving the original first ruler short of 1. One new mark cannot suffice. Neither 2 nor 3 can block the original second ruler alone, and four marks cannot cover five remainders.

[Swap the rulers](https://tertiozhang.github.io/algebra-in-sk/#numbers/tuple-extensions) · [How to keep every other prime safe](../../research/tuple_extensions.md)

<a id="sieve-limit"></a>
## 56 · Every finite quiz has an answer. Which number is it?

```text
Unit    = S K K
Empty   = K Unit
Compose = S (K S) K
SumNat  = Compose S (Compose Compose)
Toggle  = [b] b Empty K
EvenAt  = [p] p Toggle K
OddZero = [p] EvenAt p Unit Empty
Other   = [p] EvenAt p Empty Unit
PlusAt  = [a b p] SumNat (a p) (b p)
TimesAt = [a b p] Compose (a p) (b p)
```

`Unit` stands for 1 and `Empty` for 0. Think of `K` and `Empty` as two sides of a card. `Toggle` turns it over. Start at `K` and let the number p flip it p times. After an even number of flips, `K` picks the first answer. After an odd number, `Empty` picks the second.

Ask only about prime divisors. Call `OddZero` E and `Other` F. What remainder does E give on division by 2? It gives 1. At 3, 5, 7 and every other odd prime it gives 0. F gives the opposite answers. `TimesAt` and `PlusAt` ask both terms the same question, then multiply or add their answers. Read `f x` as one use of f and `x` as zero uses.

```text
OddZero 2 f x →* f x
OddZero 3 f x →* x
TimesAt OddZero OddZero 2 f x →* f x
TimesAt OddZero Other 2 f x →* x
TimesAt OddZero Other 3 f x →* x
PlusAt OddZero Other 5 f x →* f x
```

Try to find a single ordinary number that can stand in for E.

| Primes asked so far | One match for E | One match for F |
|---|---:|---:|
| 2 and 3 | 3 | 4 |
| Add 5 | 15 | 16 |
| Add 7 | 105 | 106 |
| Add 11 | 1155 | 1156 |

For any finite quiz, multiply the distinct odd primes on the list. The product is odd and leaves remainder zero at every odd prime on the list. Can any integer keep answering correctly forever? For any nonzero integer, an odd prime larger than its absolute value rules it out. Zero is even.

Say two answers agree if they agree at every prime. E and F each give 1 somewhere, so each is nonzero. Yet at each prime one gives 0 and the other 1. Thus **E × F = 0 and E + F = 1**. Squaring E also leaves it unchanged. These equations compare entire lists of answers.

**Why be careful with division by two?** At the first four primes, 0 and 210 both give all zeros. Their halves, 0 and 105, already disagree at 2. Ask about more primes and use their product, always including 2 once. No finite list of prime questions suffices in general even to tell whether the half is odd.

[Ask more questions](https://tertiozhang.github.io/algebra-in-sk/#numbers/sieve-limit) · [From rulers to infinite answers](../../research/sieve_limit.md)

<a id="sieve-cutoff"></a>
## 57 · Where is the one remaining gap?

```text
Hit     = K
Miss    = K (S K K)
Supply  = [r u a z] a r (u a z)
Filled  = [b r] b r Miss
Every   = [l] l Filled Hit
TestRow = [a b c d h] a Miss (b (Every (c d h)) Miss)
Got     = Supply Hit Miss
Lack    = Supply Miss Miss
```

`Hit` selects the first answer and `Miss` selects the second. `Supply` puts one record at the front of a list. At the end, `Miss` also serves as the empty list. `Every` asks whether all the gaps have been filled. `Got` records one hit. `Lack` records one miss.

Take snapshots of a program. Snapshot 0 shows the initial term. Take another after each single S or K reduction, always choosing the leftmost outermost available step. The program finishes the first time no step remains.

Assign the prime 37 to step 1 of `K K K`. If the program first finishes at this step, occupy all but one of the residues from 0 through 36. Rule A leaves 4 open. Rule B leaves 36 open. Now add the same mark 4 to both.

```text
K K K →* K
TestRow Miss Hit Hit Got Lack y n →* y
TestRow Miss Hit Miss Got Lack y n →* n
TestRow Hit Hit Hit Got Lack y n →* n
Every (Supply Hit Lack) y n →* n
```

The first line shows that one step suffices. The first two inputs to `TestRow` ask whether the program had already finished and whether it has finished by now. The third chooses rule A or B. The last two supply the lists. Lines two and three give y and n. Only rule A fills this row. Line four shows that a program that finished earlier cannot count again. The last line checks two gaps. One hit is insufficient.

**When can we stop checking primes?** Rule B puts the gaps at the end, always leaving p−1 open. If you add only 4 and 16 you can stop after 17. For larger primes even the larger mark cannot reach p−1. Rows without a first finish contain only 0 before the additions, so those larger rows cannot fill either. Rule A can leave 4 open at 37 or even farther away. The positions of the gaps change what we can infer.

In the [full construction](../../research/sieve_cutoff.md), rule A assigns each program its own set of marks. Adding them fills some row exactly when the program eventually finishes. A method answering yes or no for every set of marks would decide the general halting problem. This takes a proof. The demo checks only the selected row.

[Change the program and see which row fills](https://tertiozhang.github.io/algebra-in-sk/#numbers/sieve-cutoff)

<a id="three-reciprocals"></a>
## 58 · How thin must the slices be?

```text
Ident   = S K K
Mult    = S (K S) K
Up      = S Mult
AddNat  = Mult S (Mult Mult)
Top     = [u v] AddNat (Mult 4 (Mult u v)) (AddNat (Mult 3 (AddNat u v)) 2)
Bottom  = [u v] Mult (Up u) (Up v)
Build   = [u v c] c (Top u v) (Bottom u v)
```

Cut a cake into five equal slices and take four. That gives 4/5 of a cake. Can you get the same amount by taking one slice from each of three identical cakes? Each cake must have equal slices, but different cakes may have different cuts. Each piece is a **unit fraction**, 1 divided by a positive integer.

`Up` adds one, `Mult` multiplies and `AddNat` adds. Give `Build` two inputs u and v, then a selector. `K` takes the first result and `K Ident` takes the second. Try inputs 0 and 1.

```text
Build 0 1 K f x →* f (f (f (f (f x))))
Build 0 1 (K Ident) f x →* f (f x)
```

Count the uses of f. We get 5 and 2. Here is how to use those answers.

1. Add one to each input to obtain a = 1 and b = 2.
2. Call the first result p and the second x. Here p = 5 and x = 2.
3. Cut the three cakes into x, a × p and b × p slices respectively.

So 4/5 = 1/2 + 1/5 + 1/10. In tenths of a cake, the pieces give 5 plus 2 plus 1.

**Why does this work?** Expanding the short names gives x = ab and p = 4ab − a − b. In units of 1/(abp), the three pieces contribute p, b and a units. They add up to 4ab units.

**Can we make even the thinnest slice as thick as possible?** Take a prime p with 71 < p ≤ 109. Look at the cake with the most slices. The [proof](../../research/three_reciprocals.md) gives the first two possible slice counts across this band.

| Largest count | a and b | Only possible p | The three counts |
|---|---|---:|---|
| 6p | 5 and 6 | 109 | 30, 545, 654 |
| 7p | 4 and 7 | 101 | 28, 404, 707 |

Move 5 and 6 one step farther apart on each side. Their sum stays the same. Their product falls from 30 to 28, so p drops by 8. For example, 4/101 = 1/28 + 1/404 + 1/707. No choice of slices can bring the largest count below 707. The absence of 103 only rules out these first two sizes. A larger choice works, since 4/103 = 1/28 + 1/412 + 1/1442.

[Try another band](https://tertiozhang.github.io/algebra-in-sk/#numbers/three-reciprocals)

<a id="prime-coins"></a>
## 59 · Which prime coins can we put away?

```text
Yes     = K
No      = K (S K K)
Ticket  = [u z v] v u
Done    = [p b y z] p (y end) z
TryOne  = [r p b y z] r (p No) b ([u] y (skip u)) (b z ([v] r (p Yes) v ([u] y (keep u)) z))
PickBag    = [n p b] n TryOne Done p (b Ticket K) (S K K) fail
Need19    = [a c d e] a Yes (c (d e No) No)
```

Take one denomination for every prime starting at 19. Use as many coins of each kind as you like. You can make 64 but you cannot make 63. A single coin cannot do it since 63 is composite. Two odd coins give an even sum. Three coins start at 19 + 19 + 19. The possible increases of 4, 10, 12 and more cannot supply the missing 6. Four coins already cost too much.

If we can make every total from 64 through 82, we can make every larger total. There are exactly 19 numbers in that interval. Add a 19 coin to each to get the next interval. So this short check suffices.

To keep 64 = 23 + 41, 65 = 19 + 23 + 23 and 68 = 31 + 37, we must retain 19, 23, 31, 37 and 41. Each of these three totals has only one representation. Try those five denominations from 64 through 82. Four totals are missing.

| Total | With 29 | One way without 29 |
|---:|---|---|
| 66 | 29 + 37 | 47 + 19 |
| 67 | 29 + 19 + 19 | 67 |
| 70 | 29 + 41 | 47 + 23 |
| 71 | 29 + 19 + 23 | 71 |

Without 29, the totals 67, 70 and 71 force us to add 67, 47 and 71 respectively. These also cover 66. Let a, c, d and e ask whether to include 29, 47, 67 and 71. `Need19` says that taking a suffices. Otherwise we need all of c, d and e.

Give `PickBag` the number of questions, the condition and a budget for extra denominations. `Ticket` adds one ticket. `TryOne` first tries skipping a coin. If that fails it spends a ticket to take it. `Done` checks the condition after the last question. The symbols `skip`, `keep`, `end` and `fail` make the answer readable.

```text
PickBag 4 Need19 0 →* fail
PickBag 4 Need19 1 →* keep (skip (skip (skip end)))
PickBag 4 Need19 3 →* skip (keep (keep (keep end)))
```

No tickets means failure. One ticket buys 29, for a minimum of six denominations. With three tickets, the program first finds a route without 29. Once we have a feasible answer, trying a smaller budget can tell us whether it is optimal. We count denominations, so any number of copies of the same coin costs just one ticket.

[Change the budget](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-coins) · [Why 83 matters when starting at 79](../../research/prime_coins.md)

<a id="prime-prune"></a>
## 60 · Can we rule out a choice before finishing?

```text
GuardPair = [g r h] h g r
CanSkip  = [g p] g (p No)
UseCoin   = [r p y z v] r (p Yes) v ([u] y (keep u)) z
Guarded   = [g r p b y z] CanSkip g p (r (p No) b ([u] y (skip u)) (b z (UseCoin r p y z))) (b z (UseCoin r p y z))
GrowGuard = [g r] GuardPair ([p] g (p Yes)) (Guarded g r)
MoreGuard = [w] w GrowGuard
ZeroGuard = GuardPair (S K K) Done
SearchBag = [n p b] n MoreGuard ZeroGuard No p (b Ticket K) (S K K) fail
```

Use `Yes`, `No`, `Ticket`, `Done` and `Need19` from the [previous lesson](#prime-coins). We are deciding whether to take 29, 47, 67 and 71. Suppose we have already skipped 29. Can we also skip 47?

Borrow every undecided denomination without spending tickets. If even this fails, returning some of them cannot help. This property is called **monotonicity**. It lets us discard every choice that skips both 29 and 47.

```text
Need19 No Yes Yes Yes y n →* y
Need19 No No Yes Yes y n →* n
SearchBag 4 Need19 0 →* fail
SearchBag 4 Need19 1 →* keep (skip (skip (skip end)))
SearchBag 4 Need19 3 →* skip (keep (keep (keep end)))
```

The first line says skipping 29 can work. The second says skipping 47 as well cannot work even if we get both 67 and 71. The final three lines agree with the previous lesson.

`GuardPair` carries two operators. The first, g, gives every undecided slot a `Yes`. The second, r, looks for a real answer with the tickets available. `CanSkip` first asks g about skipping the current coin. If that fails, only `UseCoin` remains. Borrowed coins never count toward the actual answer.

**Five questions rule out 165 triples.** Start at 29. Keep the required 29, 31, 37, 43 and 61. There are eleven optional denominations, hence 165 ways to choose three. Each row describes an experiment. Remove the coins on the right and give yourself every other option. The total on the left is still impossible.

| Unreachable total | Coins removed |
|---:|---|
| 94 | 41, 47 |
| 110 | 67, 73, 79 |
| 106 | 53, 59 |
| 112 | 59, 71, 83 |
| 112 | 53, 71, 83 |

The first two rows each require one coin and cannot share one. The last three need at least two coins because none occurs in all three rows. The two parts share no coins. This forces at least four denominations. The search from the previous lesson finds 47, 53, 59 and 79, which suffice.

[Try the 165 triples](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-prune) · [Why monotonicity alone needs five tests](../../research/prime_prune.md)

<a id="unique-sums"></a>
## 61 · One pair at every stop

```text
NoSum    = [z u m] z
AddHit   = [a b r z u m] r (u a b) (K (K m)) m
CheckSum = [t q r] q ([a b] Equal (SumNat a b) t (AddHit a b r) r)
ScanSum  = [l t] l (CheckSum t) NoSum
Pairs02  = Cons (Pair 0 0) (Cons (Pair 0 2) (Cons (Pair 2 2) Zero))
WithOne  = Cons (Pair 1 1) (Cons (Pair 0 1) (Cons (Pair 1 2) Pairs02))
FirstNum = [a b] a f x
LastNum  = [a b] b f x
```

Use `Pair` and `Equal` from [Lesson 49](#linear-check) and `SumNat` from [Lesson 56](#sieve-limit). `Cons` puts an item at the front of a list. Here `Zero` is the empty list.

Take just 0 and 2. Choose two numbers to add, allowing the same number twice. Swapping them gives the same pair. `Pairs02` lists the three possibilities. `ScanSum` adds each pair and compares the result with the target. `NoSum` starts with no matches. `AddHit` remembers the first match and switches to “many” at the second. The last three inputs tell it what to do with no match, one match or many.

```text
ScanSum Pairs02 2 none FirstNum many →* x
ScanSum Pairs02 2 none LastNum many →* f (f x)
ScanSum Pairs02 1 none FirstNum many →* none
ScanSum WithOne 2 none FirstNum many →* many
```

The first two lines read out 0 and 2. The only way to make 2 is 0 + 2. The third line says we cannot make 1. In the fourth line we allow 1 as well. Now 2 has another representation, 1 + 1. This is why the [previous lesson](#prime-prune) cannot simply try every option at once here.

Play the same game with the primes 7, 11, 17 and 19. Start at 14 and move forward by 4 each time. How many stops can we visit?

| Target | Only pair |
|---:|---|
| 14 | 7 + 7 |
| 18 | 7 + 11 |
| 22 | 11 + 11 |
| 26 | 7 + 19 |
| 30 | 11 + 19 |
| 34 | 17 + 17 |
| 38 | 19 + 19 |

Uniqueness is relative to the numbers in your hand. For example 22 also equals 3 + 19, but we have no 3. These four numbers give seven stops. Even changing all four numbers, the start and the step cannot give eight.

**Why start with ordinary numbers?** In an equally spaced row of primes, number the positions from 0. The value at each position is the start plus the position times the step. Adding two values counts the start twice. The rest depends only on the sum of the positions. Two pairs of positions give the same sum exactly when the corresponding prime pairs do. In our small example the four primes are 7 + 2 × position at positions 0, 2, 5 and 6. Here only the selected positions need to be prime.

[Add 179 at stop 5](https://tertiozhang.github.io/algebra-in-sk/#numbers/unique-sums) · [Why eight numbers stop at twenty](../../research/unique_sums.md)

<a id="inside-sums"></a>
## 62 · Why look back after filling a gap?

```text
HasPair  = [l t] ScanSum l t empty ([a b] once) twiceOrMore
WithFour = Cons (Pair 0 4) (Cons (Pair 2 4) (Cons (Pair 4 4) Pairs02))
WithSix  = Cons (Pair 0 6) (Cons (Pair 2 6) (Cons (Pair 6 6) Pairs02))
```

Use the lists and `ScanSum` from [Lesson 61](#unique-sums). `HasPair` reports only the number of matches, stopping the count at two. `WithFour` and `WithSix` extend the pair list for 0 and 2 with all pairs involving the new number.

Here is an extra rule for this game. Choose nonnegative integers. The targets run from 0 in steps of 2 up to twice the largest number chosen. Each target must have exactly one pair. With 0 and 2 in place, we have 0, 2 and 4. To go further we need 6.

```text
HasPair Pairs02 4  →* once
HasPair Pairs02 6  →* empty
HasPair WithFour 6 →* once
HasPair WithFour 4 →* twiceOrMore
HasPair WithSix 6  →* once
HasPair WithSix 4  →* once
```

Adding 4 makes 6 as 2 + 4. Look back at 4, though. Both 2 + 2 and 0 + 4 now work. No later addition can fix this. Adding 6 keeps the old pair for 4 and also gives 8 and 12. The gap at 10 can now be filled by adding 5 for 5 + 5. We have recovered 0, 2, 5 and 6, the positions of the four primes in the previous lesson.

**Why try only 3, 4 and 6?** The smaller number in a pair for 6 can only be 0, 1, 2 or 3. Adding 1 would make 1 + 1 compete with 0 + 2. This leaves 0 + 6, 2 + 4 and 3 + 3.

There is no need to set a largest allowed number in advance. At the first gap, earlier pairs restrict our next move. Following every branch gives exactly 15 complete arrangements. Allowing marks between grid points requires a separate argument. [Classification and proof](../../research/inside_sums.md)

<a id="two-palettes"></a>
## 63 · Both players want the last card

```text
TakeIt   = K
LeaveIt  = K (S K K)
NeedCard = [x] x
Enough   = [x] TakeIt
TryBoth  = [p q] p TakeIt (q TakeIt possible stuck) stuck
Assign   = [p q] p TakeIt (q LeaveIt left (p LeaveIt (q TakeIt right stuck) stuck)) (p LeaveIt (q TakeIt right stuck) stuck)
```

There is one card for each prime. Two players must each make the same total. With one card left to assign, `TakeIt` means the player gets it and `LeaveIt` means the player goes without. `NeedCard` requires the card. `Enough` already has a way to make the total. The letters `p` and `q` describe the left and right players.

```text
TryBoth NeedCard NeedCard →* possible
Assign NeedCard NeedCard  →* stuck
Assign NeedCard Enough    →* left
Assign Enough NeedCard    →* right
```

Suppose the target is 3, the last card is 3 and neither player has a usable card. `TryBoth` asks each player separately whether getting the card would work. Both say yes. When `Assign` actually gives it to one of them, the other cannot make 3. The first answer, `possible`, only means the branch is worth exploring.

Change the target to 5. The left player has 3, the right player has 5, and the remaining card is 2. The third line gives it to the left. Now 3 + 2 and 5 work together. Swap the hands and the last line gives 2 to the right.

**What if we deal before seeing the targets?** Each player gets the same cards back for each new question. Each card can be used once per sum. Here is a deal for 28, 29 and 32.

| Target | Left holds 2, 3, 7, 23, 29, 31 | Right holds 5, 11, 13, 17, 19 |
|---|---|---|
| 28 | 2 + 3 + 23 | 11 + 17 |
| 29 | 29 | 5 + 11 + 13 |
| 32 | 2 + 7 + 23 | 13 + 19 |

Add 34 and no deal works for all four questions. Drop any one question and a deal exists again. Larger targets allow a surprising shortcut. One fixed deal works for every integer from 37 onward. [Pick the targets](https://tertiozhang.github.io/algebra-in-sk/#numbers/two-palettes) · [Proof of three thresholds](../../research/two_palettes.md)

<a id="thin-palettes"></a>
## 64 · Keep 37 in reserve

```text
TickCard = [g n z] n z ([m] g m z)
TakeCard = [p r n z] Cons p (r n)
Extend   = [p r n] p TickCard (TakeCard p r) n (r n)
AtSlot   = [v u n] n v u
MoreSlot = [u z v] v u
Slot     = [i] i MoreSlot K
Row37    = Cons 5 (Cons 13 (Cons 19 Zero))
Row38    = Cons 3 (Cons 5 (Cons 13 (Cons 17 Zero)))
TinyBook = AtSlot Row37 (AtSlot Row38 (K Zero))
NewBook  = Extend 127 TinyBook
CountRow = [r] r ([p t] f t) x
```

Keep [the rule of one card per prime](#two-palettes). We may leave some cards in the box. Start with two answers on the right. For 37 use 5 + 13 + 19. For 38 use 3 + 5 + 13 + 17. `Cons` puts a card at the front of a list. `TinyBook` holds only these two rows, numbered from 0. `Slot` turns a row number into instructions. `Slot 0` takes the current row and `Slot 1` moves to the next one.

Add a card worth 127. To make 164, keep 37 in reserve. That leaves 127, just enough for the new card. Read row 0 to get 127 + 5 + 13 + 19. For 38 we have only 1 left after reserving 37. Skip the new card and read row 1.

In `Extend` the number 127 itself controls how many steps to try. Each `TickCard` removes one step from the row number. Running out early restores the original number. Only after all steps succeed does `TakeCard` add the card and look up the remaining row. `CountRow` adds one layer of `f` per card.

```text
CountRow (NewBook (Slot 0))   →* f (f (f x))
CountRow (NewBook (Slot 1))   →* f (f (f (f x)))
CountRow (NewBook (Slot 127)) →* f (f (f (f x)))
CountRow (NewBook (Slot 128)) →* f (f (f (f (f x))))
```

These inputs stand for 37, 38, 164 and 165. The rows have 3, 4, 4 and 5 cards. This tiny table illustrates only four inputs. The full right table covers 128 numbers from 37 through 164. Adding 127 shifts a copy of the table along by 127 and extends coverage through 291. Both methods work at 164. The program prefers taking the new card.

There is no gap as long as the new prime is at most the number of old rows. Choosing a prime close to that number lets a small deck cover a long interval. [Try 1000](https://tertiozhang.github.io/algebra-in-sk/#numbers/thin-palettes) · [Why the two sides never choose the same card](../../research/thin_palettes.md)

<a id="seam-counts"></a>
## 65 · Count the cards left behind

```text
PushRow = [x u h] h x u
BackRow = [x g u] g (PushRow x u)
ZipRow  = [x g u] u ([y r] Cons (SumNat x y) (g r))
Mirror  = [l] l ZipRow (K Zero) (l BackRow (S K K) Zero)
Counts6 = Cons 1 (Cons 0 (Cons 1 (Cons 1 (Cons 0 (Cons 2 (Cons 0 Zero))))))
ShowRow = [a r] cell (a f x) r
```

`Cons` puts a number at the front of a list. `Zero` is the empty list and `SumNat` adds two numbers as in [Lesson 56](#sieve-limit). `BackRow` pushes each number onto the front to make a reversed list. `ZipRow` reads the original and reversed lists together and adds matching entries. `Mirror` combines these operations.

Take the cards 2, 3, 5 and 7. They total 17. Each card can be used once. There is one way to make 0, by taking nothing. There are two ways to make 5, by taking 5 alone or 2 and 3 together. `Counts6` lists the numbers of ways to make 0 through 6.

Add an 11 card. How many ways can you make 14? Take 11 and you still need 3. Skip 11 and you must leave 3 behind from the old total of 17. The answers are 11 + 3 and 2 + 5 + 7.

| Target | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Take 11 and make 0 through 6 | 1 | 0 | 1 | 1 | 0 | 2 | 0 |
| Skip 11 and leave 6 through 0 | 0 | 2 | 0 | 1 | 1 | 0 | 1 |
| Total | 1 | 2 | 1 | 2 | 1 | 2 | 1 |

```text
Mirror Counts6 ShowRow end →* cell (f x) (cell (f (f x)) (cell (f x) (cell (f (f x)) (cell (f x) (cell (f (f x)) (cell (f x) end))))))
```

Each `cell` holds one entry. Count the layers of `f` to read it. The second entry has two layers, for 12 = 5 + 7 = 2 + 3 + 7. Below 11 we cannot use the new card. Above 17 we must use it. Only the seven entries in the table can raise the old record.

[Slide along the two rows](https://tertiozhang.github.io/algebra-in-sk/#numbers/seam-counts) · [When the number of representations grows without bound](../../research/seam_counts.md)

<a id="mirror-chains"></a>
## 66 · Divisor chains in a mirror

```text
NoTwo    = K
OneTwo   = K (S K K)
CutBack  = [a b] b Pred a
AtMostC  = [a b u v] a T (S V (K (K (K u)))) (b T (K Zero)) (K u) v
ArmU     = [h y z] AtMostC z h (Lesser y (CutBack h z)) (Next (Add h y))
ArmV     = [h y z] AtMostC h y (Next (Add h z)) (Lesser (Next z) (CutBack h y))
FoldRank = [h b y z d] AtMostC (Add (Add y z) (b 0 1)) d (b ArmU ArmV h y z) (b ArmV ArmU h (CutBack d y) (CutBack d z))
StartAt  = [h b y z] FoldRank h b y z (Add h h)
```

Start with a row where each step multiplies by one prime. Try 1 → 5 → 15 → 30 → 90 → 450. Divide 450 by each number and you read the same row backwards. What happens to the other divisors?

| Chain | Starting level |
|---|---:|
| 1 → 5 → 15 → 30 → 90 → 450 | 0 |
| 3 → 9 → 45 → 225 | 1 |
| 2 → 10 → 50 → 150 | 1 |
| 25 → 75 | 2 |
| 6 → 18 | 2 |

Count the prime cards used, including repeats, to get the level. The number 9 uses two copies of 3, so it is on level 2. Its chain starts at 3 on level 1. Divide 450 by the entries in the second row. The results 150, 50, 10, 2 are precisely the third row backwards. On every row, the starting and ending levels add to 5.

`StartAt` computes the starting level. For 450 = 2 × 3² × 5² take h = 1. `NoTwo` and `OneTwo` record whether the divisor lacks or contains 2. The last inputs count copies of 3 and 5. `AtMostC` takes the left choice if the first number is at most the second. `CutBack` subtracts, stopping at zero. See [Lesson 34](#sum-probes) for arithmetic and [Lesson 39](#phase-windows) for comparison.

```text
StartAt 1 NoTwo  2 0 f x →* f x
StartAt 1 OneTwo 0 2 f x →* f x
StartAt 1 NoTwo  1 1 f x →* x
StartAt 1 NoTwo  0 2 f x →* f (f x)
```

The inputs represent 9, 50, 15 and 25. The outputs read 1, 1, 0 and 2. Only one chain starts at level 0. Each other starting level has two chains, distinguished by the presence of 2. Setting h to 2 gives four copies each of 3 and 5. The same program still works.

[Pick a divisor to reflect](https://tertiozhang.github.io/algebra-in-sk/#numbers/mirror-chains) · [Why 450 works and 36 cannot](../../research/mirror_chains.md)

<a id="chain-tickets"></a>
## 67 · Change the order to change every chain

```text
TurnCard = [x g u] g (x (K (Cons x u)) u)
OtherRow = [l] l TurnCard (S K K) Zero
Seat     = [x r n] n x r
KeepLow  = [a x r] AtMostC x a (Seat x r) r
ReadSeat = [l a y] l (KeepLow a) (K Zero) (y Ticket K)
OnLevel  = [l b y d a] AtMostC a d (ReadSeat (b l (OtherRow l)) a y) (ReadSeat (b (OtherRow l) l) (CutBack (Next (Add d d)) a) (CutBack d y))
ChainId  = [l h b y z] OnLevel l b y (Add h h) (Add (Add y z) (b 0 1))
OrderA   = Cons 2 (Cons 0 (Cons 1 Zero))
OrderB   = Cons 1 (Cons 0 (Cons 2 Zero))
```

In the [previous lesson](#mirror-chains) we arranged the divisors of 450 in five chains. Could 9 start a chain of its own? Try changing just three numbers on a slip of paper.

At level 2 the divisors without a 2 are 25, 15 and 9, in order of how many threes they use. Under each divisor write the starting level of its chain.

| Slip | 25 | 15 | 9 |
|---|---:|---:|---:|
| `OrderA` from the previous lesson | 2 | 0 | 1 |
| `OrderB` | 1 | 0 | 2 |

Now find 3. It sits at level 1, so cross out every number greater than 1. The two remaining places belong to 5 and 3, in that order. The first slip reads 0, 1 and the second reads 1, 0. On the second slip, 3 joins the long chain from 1 and 9 can start its own chain.

```text
ChainId OrderA 1 NoTwo 2 0 f x →* f x
ChainId OrderB 1 NoTwo 2 0 f x →* f (f x)
ChainId OrderA 1 NoTwo 1 0 f x →* f x
ChainId OrderB 1 NoTwo 1 0 f x →* x
```

The first two lines ask about 9 and the last two ask about 3. Count the copies of `f` to read the starting level. Use `NoTwo` if there is no 2 and `OneTwo` otherwise. `OtherRow` uses `TurnCard` to skip zero and reverse the rest for divisors with a 2. `AtMostC` compares two numbers. `ReadSeat` keeps the entries at most as large as the current level and uses `y Ticket K` to skip y places. `K` reads the first place and each `Ticket` skips one more. Past the middle, `CutBack` finds the level and position of the complementary divisor. We read the opposite slip there.

With `OrderB` the long chain is 1 → 3 → 15 → 30 → 150 → 450 and the chain starting at 9 is 9 → 45. Both use the same `ChainId`. With four threes and four fives available, keep zero in the middle. The four remaining places can be filled in 4 × 3 × 2 × 1 = 24 ways. Every order works, and these give all the partitions satisfying the previous lesson’s rules.

[Change the order](https://tertiozhang.github.io/algebra-in-sk/#numbers/chain-tickets) · [Proof](../../research/chain_tickets.md)

<a id="middle-pairs"></a>
## 68 · Leave a way out for 225

```text
CarryOn  = K
StopHere = K (S K K)
AnyDoor  = [a b c rest] a rest (b rest (c rest reject))
```

`CarryOn` takes the left argument and `StopHere` takes the right. `AnyDoor` checks three choices. A single left choice returns the remaining question `rest`. Three right choices give `reject`, which rules out the entire branch.

Find 225 among the divisors of 2³ × 3² × 5² × 7² × 11². It uses both threes and both fives. There are just three ways to take one more prime.

| Take | Reach |
|---|---:|
| 2 | 450 |
| 7 | 1575 |
| 11 | 2475 |

Build the chains downwards from the middle. If the chains through all three places stop at level 5, who can reach 225 at level 4? Its chain must cross level 5. Now every exit is gone.

```text
AnyDoor StopHere StopHere StopHere later →* reject
AnyDoor StopHere CarryOn  StopHere later →* later
AnyDoor CarryOn  u        v        later →* later
```

The first line rules out a branch. The second leaves 1575 available. In the third line the first choice suffices, so `u` and `v` can remain unknown. A result of `later` leaves more work. Other divisors need exits too, and two divisors cannot use the same place.

In the previous lesson the number had three distinct primes. At each step any one pair of partner chains could stop. Here several pairs may have to stop together. Since partners stop together, the same pair in two questions must share a single choice.

[Research note and proof](../../research/middle_pairs.md)

<a id="prime-symmetry"></a>
## 69 · Can the chosen prime change when the input stays put?

```text
PickTwo   = [a b c d e f g h i] a
PickFive  = [a b c d e f g h i] c
PickLast  = [a b c d e f g h i] i
SpinSeven = [p a b c d e f g h i] p a b d e f g h i c
```

Give a selector nine prime cards in this order.

| Place | a | b | c | d | e | f | g | h | i |
|---|---|---|---|---|---|---|---|---|---|
| Prime | 2 | 3 | 5 | 7 | 11 | 13 | 17 | 19 | 23 |

`PickFive` takes the third card. `SpinSeven` keeps the first two in place and moves the other seven around by one place. Watch what happens to the selector.

```text
SpinSeven PickTwo  a b c d e f g h i →* a
SpinSeven PickFive a b c d e f g h i →* d
SpinSeven PickLast a b c d e f g h i →* c
7 SpinSeven PickFive a b c d e f g h i →* c
```

Choosing 2 still gives 2. Choosing 5 now gives 7, and choosing 23 wraps around to 5. In the last line the natural number 7 repeats the action seven times, bringing us back to 5.

Suppose we have seven copies of 2 and two copies of every other prime. Use up the twos and threes to get 2⁷ × 3² = 1152. It takes nine cards, so it sits at level 9. Can we multiply it by one more prime in a way that survives a single turn?

None of the moving cards occurs in 1152, so the starting point stays put. The next card must come from the seven moving cards. Every one of them changes. **Every step from here breaks the symmetry.** We know the request is impossible before we even choose a card.

Now take one of each card and two extra twos. This puts us at level 11 with twos to spare. Multiplying by 2 keeps both ends fixed. The research program arranged all 52,488 divisors in 5,981 chains. The sets of connections starting at levels 11 and 10 both survive one turn. At level 9, the single divisor 1152 shows why this cannot continue.

[Turn the seven cards](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-symmetry) · [General proof](../../research/prime_symmetry.md)

<a id="rotation-paths"></a>
## 70 · Can every step keep the fewest possible answers?

```text
OneSeat  = [f z] f Zero z
GrowRing = [p w f z] p ([g i] w ([x] f (Add (Mult p x) i)) (g (Next i))) (K z) Zero
RingPlan = [p e] e (GrowRing p) OneSeat
ShowRing = [cell f x end w] w ([u t] cell (u f x) t) end
```

Put four different primes at places 0, 1, 2, 3 on a ring. Multiply by one new prime at a time, using each card once. Keep every distinct rotation of the selected places as a possible answer.

One card gives four answers. Two neighbours also give four. Two opposite cards give only {0,2} and {1,3}. Can we add cards one at a time and keep the fewest possible answers at every step?

`OneSeat` writes just 0. With p = 2, `GrowRing` doubles each entry of the old list, then appends a copy of these doubled entries with one added to each. `RingPlan` uses the natural number e to repeat this operation e times. Here `Mult` multiplies, `Add` adds and `Next` adds one.

```text
ShowRing cell f x end (RingPlan 2 1) →* cell x (cell (f x) end)
ShowRing cell f x end (RingPlan 2 2) →* cell x (cell (f (f x)) (cell (f x) (cell (f (f (f x))) end)))
RingPlan 2 3 (K f) x →* f (f (f (f (f (f (f (f x)))))))
```

In the first two lines, count the copies of `f` in each `cell`. The first list reads 0, 1 and the second reads 0, 2, 1, 3. That puts opposite cards first. In the third line the reader `K f` counts each entry once. We get 8. Reading individual entries instead gives 0, 4, 2, 6, 1, 5, 3, 7.

| Cards taken | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| Distinct rotations | 1 | 8 | 4 | 8 | 2 | 8 | 4 | 8 | 1 |

On a ring of six, the second step requires an opposite pair for the minimum. The third requires alternate places. Neither {0,2,4} nor {1,3,5} contains an opposite pair. We cannot join the two steps without returning a card.

For two or more places, all the minima can be met along one path exactly when the size is a power of a prime. Both 8 = 2 × 2 × 2 and 9 = 3 × 3 work. Here we count distinct answers. The cost of computing the list is a separate question.

[Try a different ring](https://tertiozhang.github.io/algebra-in-sk/#numbers/rotation-paths) · [Proof and counts](../../research/rotation_paths.md)

<a id="lost-grid"></a>
## 71 · Can one question make up for a missing divisor?

```text
HadSix   = K
HadFive  = K (S K K)
FixGrid  = [b x y z out] b (out x (CutBack y 6) (Add z 7)) (out (CutBack x 4) (Add y 4) (Add z 1))
ReadGrid = [row f x a b c] row (a f x) (b f x) (c f x)
```

Put each divisor on a card. Join two cards if multiplying one by a prime gives the other. Among the divisors of 12, for instance, 6 touches 2 but has no line to 1. The cards touching a card are its neighbours.

Now use three distinct primes. Remove one card and its lines before counting the neighbours of every remaining card. Erase the names and keep just the counts. Here two different arrangements give exactly the same observations.

| Neighbours per card | After loss | Repair one | Repair two |
|---|---:|---:|---:|
| 3 | 8 | 8 | 8 |
| 4 | 120 | 116 | 120 |
| 5 | 508 | 512 | 502 |
| 6 | 623 | 624 | 630 |

Ask the keeper one question. Did the missing card have six neighbours?

- Yes. Restore one card with six neighbours and move six others from five neighbours to six. Subtract 6 from the middle count and add 7 to the last.
- No. Only one other repair fits this table. Restore a card with five neighbours. Four others move from four to five and one moves from five to six.

`FixGrid` takes a choice of repair, the three counts for four, five and six neighbours, and a reader. `CutBack` subtracts and `Add` adds. Try small inputs first so we can count the copies of `f`. Here 6, 6, 1 are just practice numbers.

```text
FixGrid HadFive 6 6 1 (ReadGrid row f x) →* row (f (f x)) (f (f (f (f (f (f (f (f (f (f x)))))))))) (f (f x))
FixGrid HadSix  6 6 1 (ReadGrid row f x) →* row (f (f (f (f (f (f x)))))) x (f (f (f (f (f (f (f (f x))))))))
```

Feed in the actual counts 120, 508, 623 to get the last two columns of the table. The first repair has 5, 13 and 14 copies of its three primes. The second has 6, 8 and 19. We recover the multiplicities. The names of the primes remain unknown.

With exactly three distinct primes, whenever one missing card leaves genuine ambiguity, this question always separates the two possibilities. `FixGrid` handles that ambiguous case. A separate program checks which repairs fit a given table.

[Put back a card](https://tertiozhang.github.io/algebra-in-sk/#numbers/lost-grid) · [Proof](../../research/lost_grid.md)

<a id="known-degree"></a>
## 72 · Why do five checks suffice?

```text
WasSeven  = K
WasEight  = K (S K K)
CheckFive = [a b c d e] a K (b K (c K (d K (e K (K (S K K))))))
```

In the [previous lesson](#lost-grid) we removed one divisor and counted the neighbours of the surviving cards. Now the keeper also records the original number of neighbours of the missing card. Do these data tell us how many copies of each prime we had?

Only four distinct primes can leave room for doubt. Each of the following boxes has 20,736 cards. The missing card in each box had eight neighbours.

| Original prime multiplicities | Cards with 4 neighbours after loss | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|
| 8, 8, 15, 15 | 16 | 336 | 2548 | 8240 | 9595 |
| 7, 11, 11, 17 | 16 | 336 | 2548 | 8240 | 9595 |

Look at the eight former neighbours of the missing card. In the first box all eight originally had eight neighbours each. In the second box four had seven and four had eight. Suppose the keeper writes these original counts on eight slips, shuffles them and places them face down.

One 7 tells us there are four sevens. Five eights tell us there are none. Why can four checks fall short? All four eights in the second box could come first.

```text
CheckFive WasSeven u v w z four none →* four
CheckFive WasEight WasEight WasEight WasEight WasSeven four none →* four
CheckFive WasEight WasEight WasEight WasEight WasEight four none →* none
```

`WasSeven` selects `K`, which eventually takes the left answer `four`. `WasEight` leaves the choice to the next slip. In the first line u, v, w and z can all remain unknown. The other two lines need the fifth slip.

This game works for every ambiguous table under these rules. The proof explains how to recognize ambiguity and why it can occur only for four primes.

[Turn over the cards](https://tertiozhang.github.io/algebra-in-sk/#numbers/known-degree) · [Proof](../../research/known_degree.md)

<a id="moment-gate"></a>
## 73 · Counting without seeing the list

```text
StartFour = [a b c d] a
TurnFour  = [u a b c d] u b c d a
TwoTurns  = [u] TurnFour (TurnFour u)
MoveFour  = [n r t u] n TwoTurns (r TurnFour (t TurnFour u))
GateFour  = [n r t] MoveFour n r t StartFour
```

Set four cards in a circle. StartFour selects the first. TurnFour moves the first card to the end. A number tells us how often to repeat a move. Four turns bring us back to the start.

Someone hides two lists. Both have four entries, sum to 22 and have squares adding up to 124. Can we tell whether each list has an odd or even number of multiples of four? Here are the lists.

| List | Sum of cubes | Multiples of four |
|---|---:|---:|
| 5, 5, 5, 7 | 718 | 0 |
| 4, 6, 6, 6 | 712 | 1 |

The cube of x is x × x × x. For each entry x, move 2 + x + x³ places. Try 0, 1, 2 and 3. You get 2, 4, 12 and 32 moves. Only 0 takes you to the opposite card. Adding four to x adds only whole laps. So each multiple of four switches the answer between even and odd.

Combine all moves. Keep just the remainders on division by four of the length n, sum r and sum of cubes t. The two lists give (0, 2, 2) and (0, 2, 0).

```text
MoveFour 1 0 0 u a b c d →* u c d a b
MoveFour 1 2 0 u a b c d →* u a b c d
GateFour 0 2 2 even badA odd badB →* even
GateFour 0 2 0 even badA odd badB →* odd
```

The first two lines leave u open to show how entries 0 and 2 move any four cards. The last two lines read the answers. Valid lists reach only the first or third card. The other two flag inconsistent inputs. We learn the parity of the count. Zero and two still look alike.

[Try the lists](https://tertiozhang.github.io/algebra-in-sk/#numbers/moment-gate) · [Why precision matters](../../research/moment_gate.md)

<a id="mixed-moments"></a>
## 74 · Seven digits saved, four read

```text
HomeThree = [x y z] x
TickThree = [u x y z] u y z x
BackThree = [u x y z] u z x y
ReadNine  = [n a b c d e f] n TickThree (a BackThree (c BackThree (f TickThree HomeThree)))
```

Put 0, 1 and 2 on a dial. HomeThree selects 0. TickThree moves one place forward and BackThree moves one place back. Count the multiples of nine in a list. We want the remainder when we divide this count by three.

Try 3, 9 and 10. A friend saves three rows. The first records the length modulo three. The other rows hold the sums of squares and twentieth powers modulo 27. A twentieth power multiplies twenty copies of the same number. You can take the remainder after each multiplication.

| Record | Remainder | Ones | Threes | Nines |
|---|---:|---:|---:|---:|
| Length | 0 | 0 | | |
| Sum of squares | 1 | 1 | 0 | 0 |
| Sum of twentieth powers | 19 | 1 | 0 | 2 |

For instance, 19 = 1 + 2 × 9. Reading the smallest place first gives n, (a,b,c) and (d,e,f). Start at n, go back a and c places, then forward f places. Here we go back one place from 0 to 2, then forward two places to 1. Indeed the list contains just one multiple of nine.

```text
ReadNine 0 1 b 0 d e 2 zero one two →* one
ReadNine 0 2 b 1 d e 0 zero one two →* zero
ReadNine 0 1 b 2 d e 2 zero one two →* two
```

These lines use (3,9,10), (1,2,3) and (9,10,27) in order. The inputs b, d and e disappear during reduction even when left open.

Why go up to twenty? Saving whole remainders of the second, fourth and eighth power sums takes nine base-three digits including the length. Switching to the second and twentieth powers takes seven. Both methods work for lists of any length. This comparison measures storage. Computing higher powers can take extra work.

[Cover three digits](https://tertiozhang.github.io/algebra-in-sk/#numbers/mixed-moments) · [Why seven digits require order twenty](../../research/mixed_moments.md)

<a id="overlap-weight"></a>
## 75 · Count each multiple once

```text
CoverYes = K
CoverNo  = K (S K K)
SignLeaf = [b u v z] b (u z) z
SignFork = [g h u v z] g (h CoverNo) u v (g (h CoverYes) v u z)
OverlapWord = [n h u v z] n SignFork SignLeaf h u v z
MeetTwo  = [a b c] a (b CoverYes c) (b c CoverNo)
MeetEnds = [a b c] a c CoverNo
MeetAll  = [a b c] a (b c CoverNo) CoverNo
```

Keep the numbers from 1 to 30 divisible by at least one of 6, 10 and 15. Make three lists.

| Rule | Hits |
|---|---|
| 6 | 6, 12, 18, 24, 30 |
| 10 | 10, 20, 30 |
| 15 | 15, 30 |

We have 5 + 3 + 2 = 10 records. The number 30 occurs three times. Subtract two copies to get eight distinct numbers.

What about longer lists? Add the three lengths, subtract the length of each pairwise intersection and add back the length of the triple intersection. This is inclusion and exclusion. Each pair gives the multiples of 30. So does the triple. Three minus signs and one plus sign give a coefficient of −2 for multiples of 30.

The inputs a, b and c say whether we took the first, second and third rules. CoverYes takes a rule and CoverNo skips it. We want the groups whose least common multiple (LCM) already equals that of the whole list. The LCM is the smallest positive multiple common to all the chosen numbers.

| Rules | Full LCM | Which groups reach it? |
|---|---:|---|
| 6, 10, 15 | 30 | MeetTwo takes at least two |
| 4, 6, 9 | 36 | MeetEnds takes the first and last |
| 2, 3, 5 | 30 | MeetAll takes all three |

SignFork tries skipping a rule, then taking it. Each take swaps the signs. Once all choices are made, SignLeaf writes a sign only for groups reaching the target. The number 3 repeats the same operator three times.

```text
OverlapWord 3 MeetTwo minus plus stop →* minus (minus (minus (plus stop)))
OverlapWord 3 MeetEnds minus plus stop →* minus (plus stop)
OverlapWord 3 MeetAll minus plus stop →* plus stop
```

Read up to stop. The totals are −2, 0 and +1. In the second line, multiples of 36 still belong to the answer. The other terms already count them correctly, so no further adjustment is needed.

[Inspect the groups](https://tertiozhang.github.io/algebra-in-sk/#numbers/overlap-weight) · [How large can the correction be?](../../research/overlap_weight.md)

<a id="edge-bound"></a>
## 76 · A triangle of primes

```text
EdgeOne   = [p d x] p x
EdgeNeg   = [u p d] u d p
EdgeSub   = [u v p d x] u p d (v d p x)
EdgeTimes = [u v p d] u (v p d) (v d p)
EdgeTri   = EdgeSub (EdgeNeg EdgeOne) EdgeOne
EdgePair  = EdgeNeg (EdgeTimes EdgeTri EdgeTri)
EdgeHome  = [a b c d e f g h i] a
EdgeUp    = [u a b c d e f g h i] u b c d e f g h i a
EdgeDown  = [u a b c d e f g h i] u i a b c d e f g h
EdgeRead  = [w] w EdgeUp EdgeDown EdgeHome
```

Label three dots 2, 3 and 5. Join each pair. Multiply the ends of each edge to get 6, 10 and 15. These are the three lists from the [previous lesson](#overlap-weight). What coefficient belongs to the multiples of 30?

Try picking dots. The only restriction is that you cannot pick both ends of an edge. Give each even-sized choice a score of +1 and each odd-sized choice a score of −1. Picking nothing counts as one choice. At the very end, if the whole graph has an even number of dots, reverse the sign of the total.

In a triangle we can pick nothing or any one of the three dots. That gives 1 − 3 = −2. Another way to see it starts with two joined dots, worth 1 − 2 = −1. Adding the third dot gives just one new choice, that dot alone. Subtract 1 more. This is EdgeTri.

Draw a separate triangle labelled 7, 11 and 13. Now there are six lists. Choose dots independently in each triangle. Two odd choices make an even choice together, so we can multiply the scores. We get (−2) × (−2) = 4. There are six dots in total, so reverse the sign to get −4.

```text
EdgeTri plus minus stop →* minus (minus stop)
EdgePair plus minus stop →* minus (minus (minus (minus stop)))
EdgeRead EdgeTri zero one two three four neg4 neg3 neg2 neg1 →* neg2
EdgeRead EdgePair zero one two three four neg4 neg3 neg2 neg1 →* neg4
```

EdgeOne takes one step, EdgeNeg swaps directions, EdgeSub subtracts and EdgeTimes uses one sequence of moves to repeat another. Give the same program to EdgeRead to read it on a dial. The positions are 0, 1, 2, 3, 4, −4, −3, −2 and −1 in order. This reading is unambiguous only when the answer is known to lie between −4 and 4.

Six edges allow magnitude four at most. Reconnect the same six dots in a ring and the magnitude drops to two. Switch graphs and see which dots you can now pick together.

[Switch graphs](https://tertiozhang.github.io/algebra-in-sk/#numbers/edge-bound) · [Why this scoring rule works](../../research/edge_bound.md)

<a id="tree-states"></a>
## 77 · When can one branch replace another?

```text
TreeA = [a b c d e f g] a
TreeB = [a b c d e f g] b
TreeC = [a b c d e f g] c
TreeD = [a b c d e f g] d
TreeE = [a b c d e f g] e
TreeF = [a b c d e f g] f
TreeG = [a b c d e f g] g
RowA = [y] y TreeB TreeC TreeA TreeE TreeF TreeD TreeG
RowB = [y] y TreeE TreeG TreeB TreeB TreeG TreeE TreeG
RowC = [y] y TreeG TreeF TreeC TreeG TreeC TreeF TreeG
RowD = [y] y TreeE TreeF TreeD TreeB TreeC TreeA TreeG
RowE = [y] y TreeB TreeG TreeE TreeE TreeG TreeB TreeG
RowF = [y] y TreeG TreeC TreeF TreeG TreeF TreeC TreeG
Graft    = [x y] x (RowA y) (RowB y) (RowC y) (RowD y) (RowE y) (RowF y) TreeG
NewRoot  = Graft TreeA
TreeRead = [x z p m] x z p m z m p z
```

Start with the last three definitions. TreeA stands for one dot. Choose one connection point on each tree, called its root. Graft x y joins the two roots with an edge and keeps the root of x. NewRoot attaches one new dot to the old root and makes the new dot the root. TreeRead gives the [coefficient from the last lesson](#edge-bound).

Each Tree name picks one of seven positions. For example, TreeC takes the third position. So Graft with TreeC on the left uses RowC. Find the row, then let the right tree pick a position in that row.

Join 2, 3 and 5 in a chain. The rules are 6 and 15. We subtract one copy of the multiples of 30, so the coefficient is −1. Now add a new prime, 7.

| Root | Old rules | New rule | New coefficient at the full LCM |
|---|---|---:|---:|
| End 2 | 6, 15 | 14 | 0 |
| Middle 3 | 6, 15 | 21 | +1 |

In the first row, 15 and 14 already cover all four primes. They contribute a minus sign and the triple contributes a plus sign. They cancel. In the second row, dropping any rule loses a prime. Only the triple covers everything, giving a single plus sign.

```text
Graft TreeA (Graft TreeA TreeA) →* TreeC
Graft (Graft TreeA TreeA) TreeA →* TreeE
TreeRead TreeC zero plus minus →* minus
TreeRead TreeE zero plus minus →* minus
TreeRead (NewRoot TreeC) zero plus minus →* zero
TreeRead (NewRoot TreeE) zero plus minus →* plus
NewRoot (NewRoot (NewRoot TreeC)) →* TreeC
Graft TreeG unfilled →* TreeG
```

The first two lines differ only in their parentheses. One chain connects at an end, the other in the middle. Looking only at −1 would hide the difference.

To decide if two branches are interchangeable, remember two answers. Read the score now and again with one new parent. If both answers match, the scores will agree after every further graft. The last line gives a shortcut. When TreeG is on the left we can leave the right input open.

[Add a parent](https://tertiozhang.github.io/algebra-in-sk/#numbers/tree-states) · [Why seven states suffice and are necessary](../../research/tree_states.md)

<a id="tree-copies"></a>
## 78 · Using a branch twice

```text
TwiceTree = [x] Graft x x
KeepAxis  = [x] Graft x (Graft (NewRoot (Graft (NewRoot x) x)) (NewRoot x))
```

Keep the [seven states from the last lesson](#tree-states). Graft joins the two roots and keeps the left one. NewRoot adds a parent. Now write the same x in two places. You choose the input once. Both places get branches of the same shape. Give the second copy fresh prime names so the result is still a tree.

Read a state twice, first as it stands and then after adding a parent. Call two states opposites if both readings have opposite signs with the same magnitude. Zero is its own opposite.

| State | Readings | Opposite | Its readings |
|---|---|---|---|
| A | 0, +1 | D | 0, −1 |
| B | +1, −1 | E | −1, +1 |
| C | −1, 0 | F | +1, 0 |
| G | 0, 0 | G | 0, 0 |

TwiceTree grafts a copy of a tree onto itself. A and D start out different, yet both become B. Check the graft table in the previous lesson. The first entry of the first row and the fourth entry of the fourth row both give B.

```text
TwiceTree TreeA →* TreeB
TwiceTree TreeD →* TreeB
TwiceTree TreeB →* TreeG
TwiceTree TreeC →* TreeC
KeepAxis TreeA →* TreeA
KeepAxis TreeD →* TreeA
KeepAxis TreeB →* TreeB
KeepAxis TreeE →* TreeB
KeepAxis TreeC →* TreeC
KeepAxis TreeF →* TreeC
KeepAxis TreeG →* TreeG
```

Now set a target. Merge each opposite pair, keeping A, B and C as the three representatives. Leave G alone. The program found KeepAxis above. Count the occurrences of x in its body.

One and three uses both fail. With an odd number of uses, opposite inputs still give opposite outputs. Two uses can merge opposites but cannot keep all three chosen representatives. Four uses suffice. We count occurrences in the graft expression. You still supply x only once.

[Choose another target](https://tertiozhang.github.io/algebra-in-sk/#numbers/tree-copies) · [Why four uses suffice](../../research/tree_copies.md)

<a id="tree-pairs"></a>
## 79 · If we can recognize a match, can we recognize a mismatch?

```text
PairLeft  = [x y] NewRoot (Graft (NewRoot x) y)
PairRight = [x y] NewRoot (Graft x (NewRoot (NewRoot y)))
SameDir   = [x y] Graft (PairLeft x y) (PairRight x y)
TreeAlive = [t u v] t u u u u u u v
```

Last time we used one tree several times. Now choose two trees x and y independently. Keep the [seven states](#tree-states). Group opposites into directions. A goes with D, B with E and C with F. For now leave G out of the inputs.

Here is a puzzle. If the two directions match, keep a state other than G. Otherwise make the result G. Once a branch becomes G, it stays G however we graft it. One score of zero is insufficient to spot G, since A also starts with a zero score.

| x and y | A or D | B or E | C or F |
|---|---|---|---|
| A or D | Keep | Lose | Lose |
| B or E | Lose | Keep | Lose |
| C or F | Lose | Lose | Keep |

The solver found SameDir above. It passes x and y to two graft expressions and joins the results. TreeAlive reads the final state. G selects the second answer and all other states select the first.

```text
SameDir TreeA TreeD →* TreeC
SameDir TreeB TreeE →* TreeA
SameDir TreeC TreeC →* TreeB
SameDir TreeA TreeB →* TreeG
TreeAlive (SameDir TreeB TreeE) yes no →* yes
TreeAlive (SameDir TreeA TreeB) yes no →* no
TreeAlive (SameDir TreeA TreeB) no yes →* yes
```

What if we reverse every keep and lose in the grid? Grafting alone can never do it, however often we copy. Trace three diagonals down and left, wrapping around the grid. In the reversed pattern the three lost cells lie on separate diagonals. When the inputs first meet, if every row and column must keep at least one cell, two cells on the same diagonal must be lost. Lost cells cannot come back.

The last reduction shows another option. If you only want a yes for a mismatch, swap the final answers. The reading changes and the tree is still G. The difference matters if we plan to graft again.

[Invert the grid](https://tertiozhang.github.io/algebra-in-sk/#numbers/tree-pairs) · [Full criterion and proof](../../research/tree_pairs.md)

<a id="tree-guards"></a>
## 80 · What should the next test receive?

```text
MatchDir  = [x y] NewRoot (SameDir x y)
TreeMul   = [u v] Graft u (NewRoot (NewRoot v))
TreePass  = [x t] TreeMul (TreeMul x t) t
KeepMatch = [x y] TreePass x (MatchDir x y)
```

Give D and A to [the previous lesson’s](#tree-pairs) SameDir. It returns C, so the directions agree. What if the next test needs the original state D?

One turn with NewRoot takes C to A. The direction is right, but the sign has changed. A stands for (1, 1) and D for (−1, −1).

```text
SameDir TreeD TreeA →* TreeC
MatchDir TreeD TreeA →* TreeA
TreeMul TreeA TreeA →* TreeA
KeepMatch TreeD TreeA →* TreeD
KeepMatch TreeD TreeB →* TreeG
KeepMatch TreeB TreeE →* TreeB
KeepMatch (KeepMatch TreeD TreeA) TreeD →* TreeD
```

TreeMul multiplies the first entries of the two pairs and then the second entries. Graft already turns its right input once. Two extra turns make three, which brings the input back to its starting position.

TreePass starts with the original x and multiplies by the test result t twice. Why twice? Both 1 and −1 give 1 when squared. Zero stays zero. When t and x have the same direction, their zeros are in the same places. Every nonzero entry of x gets multiplied by 1, keeping its sign. If t is G, both entries get multiplied by zero.

The last line passes D straight to a second test. We can now ask several questions in a row. Once any test returns G, all later tests return G. We preserve the tree’s state. Many different trees can share that state.

[Chain some filters](https://tertiozhang.github.io/algebra-in-sk/#numbers/tree-guards) · [Which patterns can pass an input through?](../../research/tree_guards.md)

<a id="branch-ring"></a>
## 81 · What changes when we add the last edge?

```text
RingFirst  = [t p d x] t (p x) x (d x) (d x) x (p x) x
RingSecond = [t p d x] t (p x) (d x) x (d x) (p x) x x
RingClose  = [h] EdgeSub (EdgeNeg (RingFirst (h TreeF))) (RingSecond (h TreeE))
RingAAA    = [z] Graft TreeA (Graft TreeA (Graft TreeA z))
RingABC    = [z] Graft TreeA (Graft TreeB (Graft TreeC z))
Opposite   = [z] Graft TreeB (Graft TreeA (Graft TreeC (Graft TreeA z)))
Adjacent   = [z] Graft TreeB (Graft TreeC (Graft TreeA (Graft TreeA z)))
```

Use the [triangle score](#edge-bound) and [seven tree states](#tree-states). Line up three points. Hang a leaf from the middle point and a two-edge path from the right end. This changes AAA into ABC. Viewed from the left, both open chains have state C.

Now join the two ends. We need to know how the right end affects the left. Leave an input z at the right end. The whole chain becomes an operator that accepts a tree. Give this operator itself to RingClose.

```text
Graft TreeA (Graft TreeA TreeA) →* TreeC
Graft TreeA (Graft TreeB TreeC) →* TreeC
RingClose RingAAA plus minus stop →* minus (minus stop)
RingClose RingABC plus minus stop →* minus stop
Opposite TreeF →* TreeG
Opposite TreeE →* TreeB
EdgeRead (RingClose Opposite) a b c d e f g h i →* b
EdgeRead (RingClose Adjacent) a b c d e f g h i →* a
```

The closed chains give −2 and −1. RingClose sends F through the chain and takes the first entry of the result. Then it sends E through and takes the second entry. It adds the two numbers and reverses the sign. F is (1, 0) and E is (0, 1). Each trial follows one of two choices around the ring. Closing requires the starting and ending choices to agree, so each trial reads back the position where it started.

Arrange 2, 3, 5 and 7 around a square. The edges give 6, 15, 35 and 14. Join 2 to 11, then go from 5 through 13 to 17, adding 22, 65 and 221. This is Opposite. The probes return G and B, the pairs (0, 0) and (0, −1). Take 0 and −1, add them and reverse the sign to get +1.

Replace 65 with 39. The path now starts at 3, next to the other branch. The LCM remains 510510, but its coefficient becomes zero. On the dial a means zero and b means +1. Cancellation removes the full-LCM term from the formula. The number 510510 itself still belongs to the union.

[Move a branch](https://tertiozhang.github.io/algebra-in-sk/#numbers/branch-ring) · [Why two trials suffice](../../research/branch_ring.md)

<a id="peak-probe"></a>
## 82 · Apply the same operator twice to get back home

```text
PeakZero = [p d x] x
PeakKeep = CoverYes
Lower    = CoverNo
UpSub    = [d f g b] d (f b) (g b)
Axis     = [d r h b] b (r (h PeakKeep)) (d (r (h PeakKeep)) (r (h Lower)))
TurnOne  = Axis EdgeSub (S K K)
TurnTwo  = Axis (UpSub EdgeSub) TurnOne
PeakTurn = Axis (UpSub (UpSub EdgeSub)) TurnTwo
MissL    = [a b c] b PeakZero (a (c PeakZero EdgeOne) EdgeOne)
MissR    = [a b c] c PeakZero (a (b PeakZero EdgeOne) EdgeOne)
MissTri  = [a b c] a (b PeakZero (c PeakZero EdgeOne)) (b (c PeakZero EdgeOne) EdgeOne)
```

Compare the divisors 6, 15, 20 on the left with 10, 12, 15 on the right. Both lists have LCM 60. Both assign coefficient −1 to the multiples of 60 in the inclusion-exclusion formula.

Add the multiples of 10 to each list. The right list already has 10. On the left, every multiple of 20 is now covered by 10. The remaining rules 6, 15, 10 need only 30 as their LCM. The coefficient at 60 goes from −1 to zero, a change of +1.

**How can we predict the difference?** Write 60 as 4 × 3 × 5. Give 2, 3 and 5 a switch each. PeakKeep leaves the power alone. Lower divides by the prime once. Choosing Lower on the first two switches gives 60 ÷ 2 ÷ 3 = 10.

MissL gives 1 if this number misses every list on the left and 0 otherwise. Removing 3 rules out both 6 and 15. To rule out 20 as well, remove one factor from 4 or 5. Dividing 4 by 2 still leaves enough twos for 6. MissR tests the right side. On the [nine-position dial](#edge-bound), a, b and c stand for 0, 1 and 2.

```text
EdgeRead (MissL Lower Lower PeakKeep) a b c d e f g h i →* b
EdgeRead (MissR Lower Lower PeakKeep) a b c d e f g h i →* a
EdgeRead (PeakTurn MissL Lower Lower PeakKeep) a b c d e f g h i →* b
EdgeRead (PeakTurn MissR Lower Lower PeakKeep) a b c d e f g h i →* a
EdgeRead (PeakTurn MissTri Lower Lower Lower) a b c d e f g h i →* c
EdgeRead (PeakTurn (PeakTurn MissTri) Lower Lower Lower) a b c d e f g h i →* b
```

PeakTurn takes a whole table of misses and returns a table of **changes in the coefficient at 60**. Each trial starts from the original rules. For one switch, take its pair of entries u and v. Keep u and replace v by u − v. Repeat and the second entry becomes u − (u − v) = v. Do this once along each of the three switches in any order.

The last two lines use 12, 15, 20. Lowering all three powers gives 2. Adding the multiples of 2 takes the coefficient from −2 to zero, a change of 2. A second turn reads back 1 because 2 misses all three original lists. The integer values return even when the action words differ.

[Switch off a test](https://tertiozhang.github.io/algebra-in-sk/#numbers/peak-probe) · [Which tests are essential?](../../research/peak_probe.md)

<a id="adaptive-probe"></a>
## 83 · Let the answer choose the next question

```text
Probe7   = [a b c d] a
Probe15  = [a b c d] b
Probe5   = [a b c d] c
Probe35  = [a b c d] d
DropOne  = [m z p d] m
NoChange = [m z p d] z
RiseOne  = [m z p d] p
RiseTwo  = [m z p d] d
TestStop = [o t x] x
TestAsk  = [q m z p d o t x] t q (o q (m o) (z o) (p o) (d o) t x)
LastTest = [q] TestAsk q TestStop TestStop TestStop TestStop
TwoTests = TestAsk Probe7 (LastTest Probe15) (LastTest Probe5) (LastTest Probe35) TestStop
ListA    = [q] q DropOne NoChange NoChange NoChange
ListB    = [q] q NoChange NoChange DropOne NoChange
ListC    = [q] q RiseOne NoChange DropOne NoChange
```

As in the [previous lesson](#peak-probe), every test starts with the original lists. We know the LCM is 210 and its coefficient in the combined formula is +1. There are 38 possible lists of divisors. Can we find the hidden one in a few questions?

Try adding the multiples of 7. A change from +1 to zero gives DropOne. Staying at +1 gives NoChange. Going up to +2 gives RiseOne. The program also allows a rise of two, which cannot occur on this first test.

| List | Original divisors | Add 7 | Add 15 | Add 5 | Add 35 |
|---|---|---:|---:|---:|---:|
| ListA | 2, 5, 21 | −1 | 0 | 0 | 0 |
| ListB | 2, 7, 15 | 0 | 0 | −1 | 0 |
| ListC | 6, 10, 15, 35 | +1 | 0 | −1 | 0 |

The entries are changes. In ListA, adding 7 covers every multiple of 21. The remaining divisors 2, 5 and 7 need only 70, so the term for 210 disappears. ListB already includes 7 and stays unchanged.

```text
ListA Probe7 →* DropOne
ListB Probe7 →* NoChange
ListC Probe7 →* RiseOne
TwoTests ListA ask end →* ask Probe7 (ask Probe15 end)
TwoTests ListB ask end →* ask Probe7 (ask Probe5 end)
TwoTests ListC ask end →* ask Probe7 (ask Probe35 end)
```

Compare the first two groups of definitions. Probe7 and DropOne expand to the same SK term. As a question it selects the first answer in a list. As an answer it selects the first of four possible continuations. A question and an answer can have the very same form.

The first question splits the 38 lists into groups of 11, 24 and 3. If the answer is RiseOne, only three remain. Try adding 35. Only ListC gives zero in that group. We have identified it in two questions. Other lists may take longer. TwoTests shows the first two levels. The full program needs seven tests in the worst case. Choosing all tests in advance requires at least ten.

[Follow the answers](https://tertiozhang.github.io/algebra-in-sk/#numbers/adaptive-probe) · [Why six cannot suffice](../../research/adaptive_probe.md)

<a id="response-period"></a>
## 84 · Can odd and even give us back −2?

```text
OddLamp   = CoverYes
EvenLamp  = CoverNo
LampXor   = [a b] a (b EvenLamp OddLamp) b
LampOne   = Axis LampXor (S K K)
LampTwo   = Axis (UpSub LampXor) LampOne
LampTurn  = Axis (UpSub (UpSub LampXor)) LampTwo
LampInt   = [b] b EdgeOne PeakZero
MapSwitch = [r h b] r (h b)
AsNumbers = MapSwitch (MapSwitch (MapSwitch LampInt))
ReadExact = [h] PeakTurn (AsNumbers (LampTurn h))
Lamps30   = [a b c] a (b EvenLamp (c EvenLamp OddLamp)) (b (c EvenLamp OddLamp) (c OddLamp EvenLamp))
```

Hide the [triangle](#edge-bound) with divisors 6, 10 and 15. All we know is that the old LCM is at most 120. Try adding one divisor and read the coefficient at the new LCM. An odd answer turns a lamp on. An even answer leaves it off. Start over after every trial.

At position j, add 127 × j. The extra factor 127 exceeds 120 and shares no prime with the old LCM. Every selection reaching the new LCM has to include this new rule. The original list fills in the missing powers.

Walk from position 1 to 120. Whenever a lamp is on, record its position and flip that lamp and all its multiples. This removes the effect of the recorded position on later lamps. Here we record 2, 3, 5 and 30. The last recorded number, 30, is the original LCM.

Read eight lamps **before the flips**. Start at 30 and use the three switches from [Lesson 82](#peak-probe) to keep or lower the powers of 2, 3 and 5. Lowering the first two directs us to lamp 5. Lamps30 stores these eight readings as one operator.

```text
LampXor OddLamp OddLamp →* EvenLamp
Lamps30 Lower Lower Lower →* EvenLamp
Lamps30 Lower Lower PeakKeep →* OddLamp
LampTurn Lamps30 Lower Lower Lower →* OddLamp
EdgeRead (ReadExact Lamps30 Lower Lower Lower) a b c d e f g h i →* c
EdgeRead (EdgeNeg (ReadExact Lamps30 Lower Lower Lower)) a b c d e f g h i →* h
```

With parity alone, both 1 − 1 and 1 + 1 are even. LampTurn replaces the subtraction in Lesson 82 with this parity calculation. It recovers a table indicating which numbers miss every original list. Each entry can only be 0 or 1. Its parity gives the entire value. Now PeakTurn can use ordinary integer subtraction.

On the [nine-position dial](#edge-bound), c means +2. This is the coefficient after adding a new rule coprime to 30. Each old selection reaching 30 now needs one more rule, reversing its sign. Reverse the sign again to get h, or −2.

What if every lamp stays off? In 4, 6, 9 the rule 6 supplies neither 4 nor 9. Every selection reaching the full powers can be paired with the selection that toggles 6. Their signs cancel. Further additions preserve this cancellation. The lamps cannot reveal the old LCM in this case.

[See the lamps](https://tertiozhang.github.io/algebra-in-sk/#numbers/response-period) · [Why the last position works](../../research/response_period.md)

<a id="successor-lamps"></a>
## 85 · Can one bit per number tell primes apart?

```text
Slot0   = [a b c d] a
Slot1   = [a b c d] b
Slot2   = [a b c d] c
Slot3   = [a b c d] d
Shift4  = [x] x Slot1 Slot2 Slot3 Slot0
Dial4   = [n] n Shift4 Slot0 CoverNo CoverNo CoverNo CoverYes
LampHit = [w a t] w (S (K S) K a t)
Block4  = LampHit Dial4
```

Erase the names of the positive integers and keep the entire multiplication table. You can recognize 1 because it leaves every input unchanged. Primes are the remaining entries that cannot be written as products of two entries other than 1. Which prime is 2?

Give each n a lamp. Look at the next number n + 1. If a prime square such as 4, 9 or 25 divides it, turn the lamp off. Otherwise turn it on. Once the lamps are installed, we can only inspect them and multiply.

Practice with the names visible. Choose the prime 2 and require t to be odd. Can the lamps at t and 3t both be on? Slot0 through Slot3 are four positions on a dial. Shift4 turns it one step. Dial4 checks for position 3. In LampHit the term S (K S) K multiplies iteration counts. A hit means one more step wraps back to zero, so we found a multiple of 4.

```text
Block4 1 1 hit clear →* clear
Block4 3 1 hit clear →* hit
Block4 1 3 hit clear →* hit
Block4 3 3 hit clear →* clear
Block4 3 5 hit clear →* hit
```

An odd t can stop only at 1 or 3. At 1, multiplying by 3 puts us at 3. At 3, t is already there. At least one lamp is off. Remove either lamp and the other can light. Checking 4 alone proves the obstruction. A clear result on one dial still leaves other prime squares to check.

Choose 3 instead and exclude multiples of 3. On a nine-position dial the possible positions are 1, 2, 4, 5, 7 and 8. Use these six numbers as multipliers. Each blocks exactly one position.

**What if we remove multiplier 5?** It blocked position 7 because 5 × 7 + 1 = 36. Try t = 7. The first lamp is still off because 4 divides 7 + 1 = 8. Try the next number at the same position, 16. The five remaining successors are 17, 33, 65, 113 and 129. All are squarefree.

Could fewer than six multipliers work by enlisting other prime squares? The [proof](../../research/successor_lamps.md) rules this out. For a prime p the minimum is p × (p − 1) lamps. The three minima 2, 6 and 20 therefore identify 2, 3 and 5.

The statement concerns all permitted t. Stopping at 15 would have missed the solution.

[Remove a lamp](https://tertiozhang.github.io/algebra-in-sk/#numbers/successor-lamps)

<a id="lamp-matching"></a>
## 86 · Store an entire matching in one number

```text
Lit      = K
Dark     = S K
LampPut  = [x t f z] f x (t f z)
HitStep  = [f x g u v] f x (g v Dark) (g u v)
JustOne  = [z f] z (HitStep f) K Dark Lit
EveryLit = [z f] z ([x g] f x g Dark) Lit
RowTest  = [r c] EveryLit r ([x] JustOne c x)
ColTest  = [r c] EveryLit c ([y] JustOne r ([x] x y))
LampPair = [r c] RowTest r c (ColTest r c) Dark
Tags     = LampPut K (LampPut (S K) Dark)
LeftOn   = [b] b Lit Dark
RightOn  = [b] b Dark Lit
BothOn   = [b] b Lit Lit
Diag     = LampPut LeftOn (LampPut RightOn Dark)
CrossLit = LampPut RightOn (LampPut LeftOn Dark)
SameSide = LampPut LeftOn (LampPut LeftOn Dark)
Flood    = LampPut BothOn (LampPut BothOn Dark)
```

Pair two keys with two doors. Each key must open exactly one door and each door must have exactly one key. Give each key a row and each door a column. Light a cell if the key opens the door.

Use the lamps from the previous lesson. Call the rows 2 and 4 and the columns 11 and 13. Pick one more number c. Read the lamp at the least common multiple of the row, the column and c. For c = 1 we get this table.

| Row | 11 | 13 |
|---|---|---|
| 2 | 22 is followed by 23, on | 26 is followed by 27, off |
| 4 | 44 is followed by 45, off | 52 is followed by 53, on |

Both 27 and 45 are multiples of 9. Only the diagonal lights up. Change c to 23 and the opposite diagonal lights up. Change c to 3 and all four lights come on, spoiling the match. [Try it](https://tertiozhang.github.io/algebra-in-sk/#numbers/lamp-matching). All 16 patterns have codes.

**How do we check?** Lit takes the first choice and Dark takes the second. Dark also serves as the empty list. LampPut places one item at the front. Tags holds two column selectors. Give the row LeftOn the first selector to see a light, the second to see darkness. JustOne requires exactly one light. It starts waiting for a light. After one light it can finish successfully. A second light forces failure. EveryLit requires each item to pass.

```text
RowTest SameSide Tags yes no →* yes
ColTest SameSide Tags yes no →* no
LampPair SameSide Tags yes no →* no
LampPair Flood Tags yes no →* no
LampPair Diag Tags yes no →* yes
LampPair CrossLit Tags yes no →* yes
```

In SameSide both keys open the left door. Checking rows alone would accept it. LampPair also checks every column. The same program works for larger tables.

**Where is multiplication?** Look only at powers of 2 with positive exponents. Among the divisors of 2 there is just 2. Among the divisors of 4 there are 2 and 4. Give two copies of 2 different tags, 11 and 13. The table pairs their combined tags with exactly the two levels in 4. This checks 2 × 2 = 4 at the prime 2. Every other prime has zero levels in all three numbers.

The [general proof](../../research/lamp_matching.md) defines multiplication and addition by fixed logical formulas using only divisibility and these lamps. The SK program checks the supplied table. It does not search all possible integers.

**Now try 2 + 3 = 5.** Give each number n a bag of tags. Here are three worked examples. Let d run through the divisors of n. The last column lists the tags r for which the lamp at c × d × r is on. The available tags for each bag are those shown in its final row.

| n | c | d | { r } |
|---|---|---|---|
| 2 | 4 | 1 | 7 |
| 2 | 4 | 2 | 7, 11 |
| 3 | 48 | 1 | 7 |
| 3 | 48 | 3 | 7, 11, 13 |
| 5 | 12072 | 1 | 7 |
| 5 | 12072 | 5 | 7, 11, 13, 17, 19 |

The first bag uses c = 4. Its first row reads lamps 28 and 44. Their successors are 29 and 45, so only one lamp is on. The next row reads 56 and 88. Their successors are 57 and 89, so both lamps are on.

Each bag starts with one light. How can we check the final count? All three numbers here are prime. Their minimum obstruction sizes from the last lesson are 2, 6 and 20. Choose two different lit tags in order from each final row. The counts of ordered pairs are precisely 2, 6 and 20. This checks each bag size.

Copy the tags from the first two bags onto cards of different colors. Even the two copies of 7 are now separate cards. Pair them with the tags in the third bag. None are left over. This is addition.

<a id="finite-views"></a>
## 87 · Why did the square change?

```text
ViewB   = S (K S) K
ViewAdd = ViewB S (ViewB ViewB)
ViewT   = S (K (S (S K K))) K
ViewD   = K (K (S K K))
ViewV   = S (S S) (K (S K))
SumOK   = [a b c] ViewAdd a b ViewT (S ViewV (K (K (K Dark)))) (c ViewT ViewD) (K Lit) Dark
ViewRow = [a b c f] f a b c
ViewAll = [l] l ([r t] r SumOK t Dark) Lit
View4   = LampPut (ViewRow 1 1 2) Dark
View7   = LampPut (ViewRow 2 2 3) Dark
ViewEnd = LampPut (ViewRow 1 1 2) (LampPut (ViewRow 2 2 4) Dark)
```

Reuse Lit, Dark and LampPut from the previous lesson. ViewAdd joins two runs of repeated actions. SumOK uses a [comparator](natural-numbers.md) to check whether their combined length equals the third length. ViewRow passes three numbers to the checker. ViewAll requires every row to pass.

Four cards have labels for calling them by name. Their actual values are hidden. You can ask which card divides which and see the lamps from the last lesson.

| Label | Table A | Table B | Lamp on both tables |
|---|---|---|---|
| 1 | 1 | 1 | On |
| 2 | 2 | 28 | On |
| 3 | 3 | 63 | Off |
| 4 | 4 | 112 | On |

On both tables label 1 divides everything and label 2 divides label 4. Each card divides itself. There are no other links. The lamp at label 3 is off on both tables. The successors of 3 and 63 are 4 and 64, both multiples of 4.

**Is label 4 the square of label 2?** Yes on table A. On table B we have 28 × 28 = 784. The four cards and all their lights leave the two possibilities open.

[Reveal more of table B](https://tertiozhang.github.io/algebra-in-sk/#numbers/finite-views). Among the first four cards there is one step from label 1 to label 2 and two steps to label 4 along divisibility links. We check 1 + 1 = 2. Label 7 then appears between labels 1 and 2. Now we compare 2 + 2 with 3.

```text
ViewAll View4   yes no →* yes
ViewAll View7   yes no →* no
ViewAll ViewEnd yes no →* yes
```

Finally try the correct answer, label 784. We have 28 = 7 × 2 × 2 and 784 = 7 × 7 × 2 × 2 × 2 × 2. For the prime 7 we see 1 + 1 = 2. For the prime 2 we see 2 + 2 = 4. Both rows pass.

**When can we stop?** Complete divisor lists for the three cards let us count every prime level and decide the product. Pairwise questions can leave a divisor hidden. Guesses can eventually settle, yet no program using these questions and lamps can always stop with a correct answer for every labeling. The [general proof](../../research/finite_views.md) covers adaptive questions too.

**Two witnesses can share a lamp.** Remember t and 3t from lesson 85? For odd t their lamps cannot both be on. Switch just the lamp at 3 from off to on. Now t = 1 sees lights at 1 and 3, and t = 3 sees lights at 3 and 9. One error explains both successes. If at most one lamp is wrong, two successes using disjoint sets of lamps rule out that explanation.

<a id="unitary-lamps"></a>
## 88 · How can we square 5 with only coprime products?

```text
SameDot = [a b] a b (b Dark Lit)
AgreeOn = [l x y] EveryLit l ([t] SameDot (t x) (t y))
TryPair = [l y z g u v] AgreeOn l y u (AgreeOn l z v u g) g
FindFit = [l y z h d] h ([r g] r (TryPair l y z g)) d
Card5   = [a b c d e f g] a
Card41  = [a b c d e f g] b
Card205 = [a b c d e f g] c
Card13  = [a b c d e f g] d
Card65  = [a b c d e f g] e
Card25  = [a b c d e f g] f
Card61  = [a b c d e f g] g
Offers  = LampPut ([f] f Card13 Card65) (LampPut ([f] f Card41 Card205) Dark)
Dot3    = [b] b Lit Lit Lit Lit Lit Lit Lit
Dot8    = [b] b Dark Dark Dark Dark Dark Dark Dark
Dot58   = [b] b Dark Dark Dark Dark Lit Dark Dark
Dot2    = [b] b Dark Dark Dark Lit Dark Dark Dark
Dot16   = [b] b Lit Lit Dark Dark Dark Dark Dark
Dot32   = [b] b Dark Dark Lit Dark Dark Lit Lit
Only4   = LampPut Dot3 Dark
Both49  = LampPut Dot3 (LampPut Dot8 (LampPut Dot58 (LampPut Dot2 (LampPut Dot16 (LampPut Dot32 Dark)))))
ShowFit = [l z n x y] FindFit l Card5 z Offers ([a b c d e f g] n) n y n x n n n
```

This table supplies a product when its two factors share no divisor greater than 1. Such factors are called coprime. We can read 5 × 13 = 65 and 5 × 41 = 205. Two copies of 5 share the divisor 5, so their product is missing. Offers stores the two available substitutions.

**First imagine seeing only remainders.** Both 5 and 13 leave 1 on division by 4. Substitute 13 for the second 5 to get 65. That leaves 1 too, just like our guess 25. But 5 and 13 leave 5 and 4 on division by 9. Now try 41. Its remainders on division by 4 and 9 are 1 and 5, just like those of 5. Its product 205 leaves 1 and 7, just like 25.

**Where do the comparisons come from?** Use the lamps of lesson 85 to tell which cards look alike. Card5 through Card61 are seven selectors in the order 5, 41, 205, 13, 65, 25, 61. Dot32 multiplies the card value by 32 and asks whether the successor has a square factor greater than 1. All seven values are coprime to 32, so these products are available. Both 25 × 32 + 1 = 801 and 205 × 32 + 1 = 6561 are divisible by 9. Both lamps go out.

We count an unlit lamp as a hit. That is why positions three and six in Dot32 contain Lit, meaning take the first branch. Dark takes the second branch. Reuse LampPut and EveryLit from lesson 86. SameDot compares one position and AgreeOn compares every position. TryPair checks whether the substitute looks like 5 and whether its product looks like the proposed answer. FindFit tries the pairs in order and returns a supplied default if none fits.

```text
ShowFit Only4  Card25 none use13 use41 →* use13
ShowFit Both49 Card25 none use13 use41 →* use41
ShowFit Both49 Card13 none use13 use41 →* none
ShowFit Both49 Card65 none use13 use41 →* none
ShowFit Both49 Card61 none use13 use41 →* use41
```

[Try 61](https://tertiozhang.github.io/algebra-in-sk/#numbers/unitary-lamps). It passes too. The difference from 25 is 36, divisible by both 4 and 9. In contrast 65 fails even though it occurs in the product table. Its partner 13 failed the second remainder comparison.

The six positions were chosen for these seven cards. Reusing them for arbitrary numbers can give wrong answers. The [general proof](../../research/unitary_lamps.md) expresses agreement of remainders using just coprime splits and one kind of lamp. Testing across all eligible primes defines the entire multiplication table.

<a id="split-overlaps"></a>
## 89 · If each pair shares one block, do all three share one?

```text
SideA   = [a b c] a
SideB   = [a b c] b
SideC   = [a b c] c
AskAB   = LampPut SideA (LampPut SideB Dark)
AskABC  = LampPut SideA (LampPut SideB (LampPut SideC Dark))
MoreOne = S (S (K S) K)
HitPlus = [q x n] EveryLit q x (MoreOne n) n
Shared  = [q l] l (HitPlus q) (K (S K K))
RRR     = [i] i Dark Dark Dark
RLL     = [i] i Dark Lit Lit
LRL     = [i] i Lit Dark Lit
LLR     = [i] i Lit Lit Dark
LLL     = [i] i Lit Lit Lit
LRR     = [i] i Lit Dark Dark
RLR     = [i] i Dark Lit Dark
RRL     = [i] i Dark Dark Lit
DeckA   = LampPut RRR (LampPut RLL (LampPut LRL (LampPut LLR Dark)))
DeckB   = LampPut LLL (LampPut LRR (LampPut RLR (LampPut RRL Dark)))
```

Break 210 into the four blocks 2, 3, 5 and 7. Put each block on the left or right and multiply the numbers on each side. The two products are coprime. For 60 the two copies of 2 in 2 × 2 × 3 × 5 must travel together, so there are only three blocks, 4, 3 and 5.

Make three splits A, B and C of 210. Each cell below shows the product on the left. The remaining blocks go on the right.

| Plan | A | B | C |
|---|---|---|---|
| DeckA | 35 = 5 × 7 | 21 = 3 × 7 | 15 = 3 × 5 |
| DeckB | 6 = 2 × 3 | 10 = 2 × 5 | 14 = 2 × 7 |

Suppose you hear only how many blocks each split takes on the left and how many each pair takes together. Can you distinguish the two plans? Every split takes two blocks and every pair shares one. Ask instead how many blocks all three take together.

Each block has a record. L means left and R means right. In DeckA the block 3 goes right in A and left in B and C, giving RLL. Lit and Dark from lesson 86 now stand for left and right. AskAB selects the first two positions and AskABC selects all three. EveryLit checks whether all selected positions say L. HitPlus adds one action per matching record.

```text
Shared AskAB  DeckA f x →* f x
Shared AskAB  DeckB f x →* f x
Shared AskABC DeckA f x →* x
Shared AskABC DeckB f x →* f x
```

Count the occurrences of f in the result. Both plans share one block across the first two splits. Across all three, one returns zero and the other returns one. In the second plan the shared block is 2.

**Can we save the last question?** [Switch to 30](https://tertiozhang.github.io/algebra-in-sk/#numbers/split-overlaps). The left factors are 5, 3 and 15. The first two have no shared block, so all three cannot share one. This time the pair counts settle the question.

More generally, if we know the total number of blocks and there are at most three different records, single and pair counts recover the multiplicity of every record, however many splits we make. Allow four records and 210 gives a counterexample. Naming a particular block as 2 still takes other information.

The [proof and query strategy](../../research/split_overlaps.md) explain how earlier answers let us skip many later questions.

<a id="four-splits"></a>
## 90 · Any three splits work. Why does the fourth fail?

```text
SideD    = [a b c d] d
PickA4   = [a b c d] a
PickB4   = [a b c d] b
CheckA4  = LampPut PickA4 Dark
CheckAB4 = LampPut PickA4 (LampPut PickB4 Dark)
CheckCD4 = LampPut ([a b c d] c) (LampPut SideD Dark)
TurnBits = [v x i] v i (x i Dark Lit) (x i)
TurnDeck = [v l] l ([x t] LampPut (TurnBits v x) t) Dark
RRRR     = [i] i Dark Dark Dark Dark
LRRR     = [i] i Lit Dark Dark Dark
RLRR     = [i] i Dark Lit Dark Dark
RRLR     = [i] i Dark Dark Lit Dark
RRRL     = [i] i Dark Dark Dark Lit
LLLL     = [i] i Lit Lit Lit Lit
LLRR     = [i] i Lit Lit Dark Dark
FivePlan = LampPut LRRR (LampPut RLRR (LampPut RRLR (LampPut RRRL (LampPut LLLL Dark))))
NewPlan  = TurnDeck LLRR FivePlan
```

Continue using Shared from the last lesson to count common blocks. We have four splits A, B, C and D on four blocks. Each left side must contain two blocks. Each pair of left sides must share exactly one.

Try the four blocks 2, 3, 5 and 7 of 210. The first three left factors can be 6, 10 and 14. They all take 2, with partners 3, 5 and 7. What is left for the fourth split?

**Reverse a split to see the obstacle.** Whenever a left side omits 2, exchange its left and right sides. It used to share one block with any other left side. Now it shares that other side’s remaining block. Repeat until all four take 2. We need four different partners, but only 3, 5 and 7 remain. This rules out every starting arrangement.

What if we could cut a block into pieces? Each of four positions has two choices, giving 16 records. Give each record a quarter of a block. That makes four blocks in total. Eight records take the left side at each position, giving two blocks. Four records take it at both positions in any pair, giving one block. Every count works, yet a prime-power block must stay whole.

**One extra block helps.** Keep the individual and pair counts and raise the total to five. This adds the counts of RRRR. Surprisingly FivePlan contains no RRRR at all. It uses LLLL and the four records with just one L. Take the five blocks 2, 3, 5, 7 and 11 of 2310. Put 11 on the left every time. The left factors are 22, 33, 55 and 77.

What if we add the counts of LLRR instead? TurnBits switches sides at each L in the instruction and leaves each R position alone. TurnDeck applies the same change to every record. The first two left factors become their partners 105 and 70. The other two stay 55 and 77.

```text
Shared CheckA4  FivePlan f x →* f (f x)
Shared CheckAB4 FivePlan f x →* f x
Shared CheckA4  NewPlan  f x →* f (f (f x))
Shared CheckAB4 NewPlan  f x →* f (f x)
Shared CheckCD4 NewPlan  f x →* f x
```

Now A has three blocks, A and B share two, and C and D still share just one. [Try any record](https://tertiozhang.github.io/algebra-in-sk/#numbers/four-splits). The targets change and all blocks may be rearranged.

For four splits suppose the total, the four left counts and all six pair counts are integers. If nonnegative fractions can meet them but whole blocks cannot, the table at the beginning of this lesson is the only possibility. The [proof](../../research/four_splits.md) gives a derivation of this known result.

<a id="split-sums"></a>
## 91 · Can four sums tell us about all seven?

```text
Sum0    = [a b c] a
Sum1    = [a b c] b
Sum2    = [a b c] c
Act0    = [i] i Sum0 Sum0 Sum0
Act1    = [i] i Sum0 Sum1 Sum2
Act2    = [i] i Sum0 Sum2 Sum1
IsOne3  = [i] i Dark Lit Dark
End3    = [i] i Dark Dark Lit
SumStep = [z e a g r] e (a (a z)) (g (a r)) Dark
SumTest = [z e h l] l (SumStep z e) h z
Check3  = SumTest Sum1 IsOne3 End3
Deck770 = LampPut Act2 (LampPut Act2 (LampPut Act1 (LampPut Act2 Dark)))
Deck546 = LampPut Act2 (LampPut Act0 (LampPut Act1 (LampPut Act1 Dark)))
```

As before, `LampPut` builds a list and `Dark` ends it. The three possible remainders on division by 3 select three positions, `Sum0`, `Sum1` and `Sum2`. Read 2 as a multiplication action, `Act2`. It fixes 0 and swaps 1 and 2.

```text
Act2 Sum1                 →* Sum2
Act2 (Act2 Sum1)          →* Sum1
Check3 Deck770 yes no     →* yes
Check3 Deck546 yes no     →* no
```

Put the four blocks of 770, namely 2, 5, 7 and 11, into two nonempty groups. Multiply within each group, then add the products. One sum is (2 × 5) + (7 × 11) = 87. Counting a swap of sides just once gives seven sums. Does 3 divide every one?

`Deck770` represents the blocks by actions 2, 2, 1, 2. For each block, `SumStep` checks if applying it twice brings 1 back to 1. If so, apply it once to the running remainder. The path is 1 → 2 → 1 → 1 → 2. At the end `End3` sees 2 and selects `yes`. Why? Each side has remainder 1 or 2. Their product has remainder 2, so one side must give 1 and the other 2. Their sum is divisible by 3.

Now try 546 = 2 × 3 × 7 × 13. Leaving one block alone gives 275, 185, 85 and 55, all multiples of 5. Yet 6 + 91 = 97 slips through. Replace the last sum, 55, with 97.

With three or more pairwise coprime blocks, leave each block except the last alone once. Then put the first two together against all the others. The greatest common divisor of these sums equals that of all the sums. The SK instance above checks divisibility by 3. The page lets you try other divisors too.

[Try it](https://tertiozhang.github.io/algebra-in-sk/#numbers/split-sums) · [General proof](../../research/split_sums.md)

<a id="split-counts"></a>
## 92 · Why can removing one choice require more memory?

```text
Rem1     = [a b c d] a
Rem2     = [a b c d] b
Rem3     = [a b c d] c
Rem4     = [a b c d] d
Twice5   = [i] i Rem2 Rem4 Rem1 Rem3
Thrice5  = [i] i Rem3 Rem1 Rem4 Rem2
Finish5  = [x t] t (x Zero Zero Zero I) Zero
ForkSum  = [a b g x t] ViewAdd (g (a x) t) (g (b x) Lit)
Block2   = ForkSum Twice5 Thrice5
Block3   = ForkSum Thrice5 Twice5
Count66  = Block2 (Block3 Finish5) Rem1
Count154 = Block2 (Block2 Finish5) Rem1
```

`Rem1` through `Rem4` each pick one of four positions. We only use numbers with a nonzero remainder on division by 5. `Twice5` multiplies by 2 and `Thrice5` multiplies by 3. Together they multiply by 6, returning to the same remainder. Multiplication by 3 can undo multiplication by 2. As before, `Zero = K I`, `I = S K K` and `ViewAdd` give zero, one iteration and addition.

```text
Twice5 (Thrice5 Rem1) →* Rem1
Count66 Lit   f x     →* f (f x)
Count154 Lit  f x     →* f (f x)
Count66 Dark  f x     →* f (f x)
Count154 Dark f x     →* f x
```

66 = 2 × 3 × 11 and 154 = 2 × 7 × 11. Keep 11 on the right. Put each remaining block on either side. How many choices give a sum of the two products divisible by 5?

| Number | Sums that pass | After excluding an empty left side |
| --- | --- | --- |
| 66 | 2 + 33, 3 + 22 | 2 remain |
| 154 | 1 + 154, 7 + 22 | 1 remains |

`x` tracks the right product divided by the left, using remainder arithmetic. Start at `Rem1` because 11 leaves remainder 1. Putting 2 on the right multiplies by 2. Putting it on the left undoes that action, so multiply by 3. Since 7 has the same remainder as 2, use `Block2` again.

`ForkSum` gives both choices to the same continuation `g` and adds its answers. `Finish5` awards one hit for remainder 4 because 4 plus 1 is 5. The switch `t` must also be on. Start with it on to allow an empty left side. Start with it off to require a block to go left and turn it on. Count the copies of `f` in each result.

When counting all choices we can group a ratio with its inverse by swapping sides. Removing the empty side requires remembering whether that particular split passes. In a model with fixed linear updates per input and linear readout, the minimum for divisor 5 rises from 3 counters to 7. These numbers describe a class of algorithms. The SK terms above have their own costs.

[Toggle the switch](https://tertiozhang.github.io/algebra-in-sk/#numbers/split-counts) · [General proof](../../research/split_counts.md)

<a id="short-packs"></a>
## 93 · When should we break a winning pair?

```text
Pos1 = [a b c d e f g h] a
Pos5 = [a b c d e f g h] b
Pos7 = [a b c d e f g h] c
Pos11 = [a b c d e f g h] d
Pos13 = [a b c d e f g h] e
Pos17 = [a b c d e f g h] f
Pos19 = [a b c d e f g h] g
Pos23 = [a b c d e f g h] h
By5 = [i] i Pos5 Pos1 Pos11 Pos7 Pos17 Pos13 Pos23 Pos19
By7 = [i] i Pos7 Pos11 Pos1 Pos5 Pos19 Pos23 Pos13 Pos17
By11 = [i] i Pos11 Pos7 Pos5 Pos1 Pos23 Pos19 Pos17 Pos13
By13 = [i] i Pos13 Pos17 Pos19 Pos23 Pos1 Pos5 Pos7 Pos11
By17 = [i] i Pos17 Pos13 Pos23 Pos19 Pos5 Pos1 Pos11 Pos7
By19 = [i] i Pos19 Pos23 Pos13 Pos17 Pos7 Pos11 Pos1 Pos5
By23 = [i] i Pos23 Pos19 Pos17 Pos13 Pos11 Pos7 Pos5 Pos1
Fits24 = [p a b] p (a (b Pos1)) Lit Dark Dark Dark Dark Dark Dark Dark
ViaB   = [p q a b c d h g] h p a b q c d
ViaC   = [p q a b c d h g] h p a c q b d
ViaD   = [p q a b c d h g] h p a d q b c
Stay24 = [p q a b c d h g] g p q a b c d
Pick24 = [f b c d] f b ViaB (f c ViaC (f d ViaD Stay24))
Deal24 = [p a] Pick24 (Fits24 p a)
OnFour = [p] Deal24 p By13 By17 By19 By23
```

A prime above 3 can leave just eight possible remainders on division by 24. `Pos5` selects the position for remainder 5. `By5` multiplies by 5 by rearranging the eight positions. For instance `By5 Pos5` selects `Pos1` since 5 × 5 = 24 + 1. As before, `Lit = K` chooses the first argument and `Dark = S K` the second.

```text
OnFour By5  p q a b c d two one →* two p a b q c d
OnFour By7  p q a b c d two one →* two p a c q b d
OnFour By11 p q a b c d two one →* two p a d q b c
OnFour By13 p q a b c d two one →* one p q a b c d
```

Make as many groups as possible. Use one to three entries per group and each position at most once. Each product must leave remainder 1 on division by 24. Try 5, 29, 13, 17, 19 and 23. The first two already work since 5 × 29 = 24 × 6 + 1. The four leftovers cannot form another winning group of the allowed size.

Label the positions `p q a b c d`. The first calculation gives `two p a b q c d`. Reading off the two groups gives 5 × 13 × 17 = 24 × 46 + 1 and 29 × 19 × 23 = 24 × 528 + 1.

Why only three tests? Put 5 with 13. The third entry must be 17, 19 or 23. All six together leave remainder 1, so success for the first triple guarantees success for the other. Since 5 and 29 have the same remainder, either can go with 13.

`OnFour By5` is itself a rearrangement operator. It can rearrange six names, six numbers or six other operators. Replace the opening pair with 13 and 37, using 61 for the leftover of remainder 13. The last calculation returns `one`. Keeping the original pair is optimal here.

[Try other leftovers](https://tertiozhang.github.io/algebra-in-sk/#numbers/short-packs) · [Why eight primes above 3 guarantee two groups and nine guarantee three](../../research/short_packs.md)

<a id="divisor-gaps"></a>
## 94 · Is the first gap the widest?

```text
GapT    = S (K (S I)) K
GapV    = S (S S) (K (S K))
GapOld  = [a b x y h] h a b
GapNew  = [a b x y h] h x y
GapStep = [d g u a b] (ViewAdd d a) GapT (S GapV (K (K (K GapOld)))) ((ViewAdd u b) GapT (K Zero)) (K GapOld) GapNew a b u d (g (ViewAdd u d))
GapEnd  = [u a b h] h a b
Widest  = [l] l GapStep GapEnd Zero Zero Zero
Deck9   = LampPut 1 (LampPut 3 (LampPut 9 Dark))
Deck15  = LampPut 1 (LampPut 3 (LampPut 5 (LampPut 15 Dark)))
LowEnd  = [a b] a
HighEnd = [a b] b
```

As before, `LampPut` and `Dark` build a deck, `ViewAdd` adds and `Zero = K I` stands for zero. `GapT` and `GapV` use the comparison from Lesson 33. `GapOld` keeps the previous endpoints and `GapNew` replaces them. Give `Widest` either `LowEnd` or `HighEnd` to read one endpoint after the scan.

```text
Widest Deck9 LowEnd f x   →* f (f (f (f x)))
Widest Deck9 HighEnd f x  →* f (f (f (f (f (f (f (f (f x))))))))
Widest Deck15 LowEnd f x  →* f (f (f (f (f (f (f (f (f x))))))))
```

The positive divisors of 9 are 1, 3 and 9. Take each card at most once. Taking none gives 0. Here are all reachable sums in order.

**0, 1, 3, 4, 9, 10, 12, 13**

The first missing sum is 2. The longest blank lies between 4 and 9, skipping 5, 6, 7 and 8. Count the copies of `f` in the first two calculations to read off 4 and 9.

Can we skip the list? Read the cards in increasing order. Even taking every card below 9 gives only 1 + 3 = 4. Taking 9 gives at least 9. Make this comparison for every card and keep the widest interval. For 15 the third calculation gives the left endpoint 9, since 1 + 3 + 5 = 9 and the next card is 15.

`GapStep` stores the sum `u` of all cards seen and the best endpoints `a,b`. For the next card `d`, compare `d − u` with `b − a`. Moving terms across gives a simple question. Is `d + a` greater than `u + b`? Every intermediate value can use our natural numbers.

**How can we fill the gaps?** Allow any positive integer cards, including repeats. Add two 2s to 1, 3 and 9. The cards 1, 2, 2, 3 make every sum from 0 to 8. Adding 9 covers 9 through 17. A single new card must be at most 2 to make 2, so it cannot help us reach 8. A supplement worth less than 4 in total cannot reach 8 even with the original 1 and 3. Two 2s minimize both the count and the total value added.

[Try the divisors of 5530](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-gaps) · [Proof of both minima](../../research/divisor_gaps.md)

<a id="divisor-moves"></a>
## 95 · How can one carry change every card?

```text
Fall95 = [g u v w z] u (g Zero I u v w z)
Stay95 = [g u v w z] v (g Zero Zero u v w z)
Rise95 = [g u v w z] w (g I Zero u v w z)
Hop95  = [x y g a b] (ViewAdd x a) GapT (S GapV (K (K (K Fall95)))) ((ViewAdd y b) GapT (K Zero)) (K Stay95) Rise95 g
End95  = [a b u v w z] z
Trip21 = Hop95 1 6 (Hop95 4 3 End95) Zero Zero
Trip40 = Hop95 5 0 (Hop95 7 3 (Hop95 0 1 End95)) Zero Zero
Steps95 = [t] t Next I Next Zero
```

Use comparison and addition from the previous lesson. `Next` adds one, `I` returns its input and `Zero` stands for zero. `Hop95` compares two entries in one layer, including the difference passed from below. It selects `Fall95`, `Stay95` or `Rise95`. See how the same `Trip21` answers two questions.

```text
Trip21 down stay up end →* down (stay end)
Steps95 Trip21 f x      →* f x
Trip40 down stay up end →* up (up (stay end))
Steps95 Trip40 f x      →* f (f x)
```

Put the divisors of 20 in two rows. Use each card at most once.

| Layer | Cards | What to record |
| --- | --- | --- |
| Lower | 1, 2, 4 | The sum |
| Upper | 5, 10, 20 | The sum divided by 5 |

There are exactly two ways to make 21. Pick 1 and 20 for (1, 4). Pick 2, 4, 5 and 10 for (6, 3). Remove the original two cards and take all four others. Every card changes hands.

In the two-layer record, one unit upstairs becomes five downstairs. That is `down`. The last `stay` means the top layer balances. To ask for the distance, `Steps95` supplies the successor for both directions and the identity for no change. One copy of `f` means one move.

Add a third row of 25, 50 and 100 to get all divisors of 100. Try changing 40 from (5, 7, 0) to (0, 3, 1). Both boundaries need an upward carry. The middle layer can hold at most 7, so first take 5 from it.

**(5, 7, 0) → (5, 2, 1) → (0, 3, 1)**

The output lists what each boundary needs from low to high. The order of execution depends on which layer has room. This short reading assumes at most one move per boundary. The proof below shows when that holds.

[Try both directions](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-moves) · [Shortest routes and full-deck exchanges](../../research/divisor_moves.md)

<a id="prime-reserve"></a>
## 96 · If a prime becomes unavailable, who has to switch?

```text
Bare96  = [p h] h Dark I
Or96    = [a b] a Lit b
Join96  = [l x d v h p] h (Or96 l d) (ViewB (l p x) v)
Close96 = [l x u p h d v] Join96 l x d (ViewB u v) h p
Merge96 = [a x r p h b u] r p (Close96 (Or96 a b) x u p h)
Node96  = [a x c r p h] c x (Merge96 a x r p h)
Line96  = [a b] Node96 a five (Node96 b thirteen Bare96 Bare96) Bare96 two Dark end
```

As before, `Lit = K` selects the first argument and `Dark = S K` the second. `ViewB = S (K S) K` composes two operations. Here `two`, `five` and `thirteen` are names for 2, 5 and 13. Each puts itself at the front of the answer. `end` marks the end.

```text
Line96 Dark Dark →* five (thirteen end)
Line96 Lit Dark  →* two (thirteen end)
Line96 Dark Lit  →* two (five end)
```

Give 320 and 325 different prime divisors. Here are the choices.

| Number | Available primes |
| --- | --- |
| 320 = 2 × 2 × 2 × 2 × 2 × 2 × 5 | 2 or 5 |
| 325 = 5 × 5 × 13 | 5 or 13 |

Join the two choices for each number. Write that number on the link.

**2 —— 320 —— 5 —— 325 —— 13**

The two switches of `Line96` mark 5 and 13. A lit switch means the prime is unavailable. With both off, 320 gets 5 and 325 gets 13, leaving 2 in reserve. If 5 is unavailable, only 320 has to switch to 2. If 13 is unavailable, first switch 320 to 2, then give the released 5 to 325. These are the three calculations above.

Why should 320 hear about 13? Each `Node96` looks at its own mark and the branch beyond it. If there is a mark anywhere in that branch, choose the prime closer to the spare one. Otherwise choose the farther prime. `Or96` passes the news back.

Add 321, 322, 323 and 324 to form a run of six consecutive numbers. We can assign them 107, 7, 17 and 3 respectively. Try blocking 107 on the page. The panel shows just one tree. On a separate link, 323 can independently take 17 or 19.

[Try rerouting](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-reserve) · [Conditions and proof of the two-change bound](../../research/prime_reserve.md)

<a id="pair-clues"></a>
## 97 · Can shared factors reveal the starting number?

```text
Lit     = K
Dark    = S K
Not97   = [u] u Dark Lit
Or97    = [u v] u Lit v
Pick97  = [f z] f Lit (f Dark z)
Gate97  = [b t z] b (t z) z
Find97  = Pick97 ([u] Pick97 ([v]
            Gate97 (Or97 (Not97 u) (Not97 v))
           (Gate97 (Or97 (Not97 u) v)
           (Gate97 (Or97 u (Not97 v))
           ([z c d] c u v))))) Dark
```

`Lit` chooses the first input and `Dark` the second. Here they stand for remainders 1 and 0. `Not97` swaps them. `Or97` returns `Lit` if either input is `Lit`.

`Pick97` tries 1 first and saves the attempt with 0 as a fallback. `Gate97` continues if its test passes and uses the fallback otherwise. On the last line `c` accepts a solution and `d` signals failure. Expand brackets by the opening rules. The names `hit` and `miss` only read the output.

```text
Find97 hit miss →* hit Dark Dark
```

Write consecutive numbers starting at a positive integer $x$. Position 0 holds $x$, so position 2 holds $x+2$. The numbers in each pair below must share a prime. Each gap is 6. A shared prime must divide 6, leaving just 2 and 3.

| Positions | Requirement | Test |
| --- | --- | --- |
| 0 and 6 | $x$ is even or leaves 0 on division by 3 | `Or97 (Not97 u) (Not97 v)` |
| 2 and 8 | $x$ is even or leaves 1 on division by 3 | `Or97 (Not97 u) v` |
| 3 and 9 | $x$ is odd or leaves 0 on division by 3 | `Or97 u (Not97 v)` |

Here $u$ records the remainder on division by 2 and $v$ the remainder on division by 3. What about remainder 2 on division by 3? No row asks for it. Replacing it by 0 keeps every satisfied row true.

If $x$ were odd, the first two rows would demand both 0 and 1 on division by 3. So $x$ is even. Now the third row forces divisibility by 3. This is exactly `Dark Dark`. One possible start is 6.

**Add positions 5 and 11.** Neither 2 nor 3 can divide $x+5$. No start works for all four pairs. Move 11 to 35 and the gap becomes 30, giving 5 a chance. Try starting at 30. The last pair is 35 and 65.

Keep the last pair at positions 5 and 11. Cross out the first, second, third or fourth row in turn. Starts 1, 3, 4 and 6 each violate only the corresponding crossed-out row. All four clues matter. Whenever the only primes dividing the gaps are 2 and 3, at most four shared-factor clues suffice to keep every solution, however many clues we started with. [Why exactly four?](../../research/pair_clues.md#a-sharp-limit-on-how-many-positive-clues-matter)

[Change the last pair](https://tertiozhang.github.io/algebra-in-sk/#numbers/pair-clues) · [Two choices versus three](../../research/pair_clues.md)

<a id="prime-blocks"></a>
## 98 · Do eleven ways produce eleven numbers?

```text
I = S K K
B = S (K S) K
0 = K I
1 = I
Next = S B
Add = B S (B B)
T = S (K (S I)) K
D = K 0
Le = [a b] a T 0 (b T D) (K K) 0
```

Use the natural number notation from the opening lessons. Starting at 1, apply `Next` once for each extra step. For example, `3 = Next (Next 1)`. Add a block from right to left, placing 0 at the end so even a singleton follows the same rule. If the sum is at most 15, `Le` chooses 1. Otherwise it chooses 0. The final `f x` lets us see 1 use `f` once and 0 use it zero times.

```text
Le (Add 3 (Add 5 (Add 7 0))) 15 1 0 f x →* f x
Le (Add 5 (Add 7 (Add 11 0))) 15 1 0 f x →* x
```

Write **2, 3, 5, 7, 11, 13** in a row. Take a nonempty block without skipping any numbers. Keep sums up to and including 15.

| Length | Sums kept | Ways |
| --- | --- | --- |
| One | 2, 3, 5, 7, 11, 13 | 6 |
| Two | 5, 8, 12 | 3 |
| Three | 10, 15 | 2 |
| Four or more | Even the smallest sum is 17 | 0 |

Use `Add` to combine all the ones and zeros. We get 11. But 5 occurs twice, once alone and once as 2 plus 3. So **eleven ways give ten numbers, nine of them exactly once**.

For comparison change only the last number from 13 to 15, which is composite. Every row keeps its count. Now 15 occurs on its own and as 3 plus 5 plus 7. Only nine numbers appear and just seven appear once.

When averaging the number of ways, include the targets with zero ways in the denominator. Both lists give 11 divided by 15. To count how many targets occur, we also need to know which sums coincide.

[Proof and numerical checks](../../research/prime_blocks.md) · [Replay the calculations](../../research/prime_blocks.py)

<a id="prime-spacing"></a>
## 99 · What if we add the same block to both sides?

```text
B      = S (K S) K
C      = [f u v] f v u
Turn99 = B C
```

```text
Turn99 read a b c d          →* read a c b d
Turn99 (Turn99 read) a b c d →* read a b c d
```

`read` stands for any reader of four cuts. Here we take the first two as the start and end of one block, the last two as the start and end of another. `Turn99` takes a reader and returns a reader that exchanges the middle cuts. Apply it twice to get back the original order.

Put cuts between the primes. Cut 0 comes before the first prime and cut 4 comes after the fourth.

```text
  | 2 | 3 | 5 | 7 | 11 | 13 | 17 |
  ↑   ↑   ↑   ↑   ↑    ↑    ↑    ↑
  0   1   2   3   4    5    6    7
```

```text
read 0 4 6 7     2 + 3 + 5 + 7 = 17
                            17 = 17

read 0 6 4 7     2 + 3 + 5 + 7 + 11 + 13 = 41
                            11 + 13 + 17 = 41
```

In the first reading, 11 and 13 are in the gap. In the second, both blocks include 11 and 13. Each side gains 24, preserving equality. Here SK moves the cuts. We get the totals by adding the primes in the selected blocks.

Try `read 0 2 2 3`. One side is 2 plus 3 and the other is 5. The inner cuts coincide. Exchanging them gives nothing new.

**Watch the cutoff.** If we count only up to 40, the pair at 17 counts and its partner at 41 falls outside the range. To count pairs of representations we must remember both the touching blocks and the exchanges that cross the cutoff.

[Swap the cuts](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-spacing) · [Counting formula and a test for nearby matches](../../research/prime_spacing.md)

<a id="factorial-tests"></a>

## 100 · Eight whole answers. What happens on the ninth try?

```text
I = S K K
B = S (K S) K
0 = K I
1 = I
Next = S B
Add = B S (B B)
T = S (K (S I)) K
D = K 0
Le = [a b] a T 0 (b T D) (K K) 0
Mul = B
2 = Next 1
3 = Next 2
7 = Next (Next (Next (Next 3)))
Probe100 = [n p] Le (Add (Div (Mul 2 n) p K)
                          (Mul 2 (Div (Mul 3 n) p K)))
                     (Div (Mul 7 n) p K)
```

`Div` is `DivMod` from [How many full bags?](natural-numbers.md#how-many-full-bags). The final `K` keeps just the number of full bags. For example, `Div 7 3 K` gives 2. `Next` adds one, `Mul` multiplies, `Add` adds and `Le` selects the first answer when the left side is at most the right. Keep using `Next` for larger numbers. `[n p]` compiles the two input slots into S and K.

```text
Probe100 9  43 ok bad →* ok
Probe100 9  13 ok bad →* bad
Probe100 29 43 ok bad →* bad
Probe100 30 43 ok bad →* bad
```

Why does 9 get two different answers? Look at this division.

$$
\frac{n!(7n)!}{(2n)!(3n)!(3n)!}
$$

The exclamation mark tells us to multiply from 1 up to that number. For instance, $4!=1\times2\times3\times4=24$. For 1 through 8 everything downstairs cancels. At 9 we have $9!$ and $63!$ upstairs, with $18!$ and two copies of $27!$ downstairs.

- Count 43s. There is one upstairs and none downstairs. This check passes.
- Count 13s. Upstairs, 13, 26, 39 and 52 each give one. Downstairs we get $1+2+2=5$. One 13 remains in the denominator.

The largest factor is 63, below $13\times13$. Every multiple of 13 here supplies exactly one 13. `Probe100` counts multiples by counting full bags. `ok` clears one row. Here `bad` rules out the claim that we always get a whole number. For smaller primes take care. Counting multiples of 3 only once misses the second 3 in 9.

**Can one division settle every input?** Take any number of copies of the factorials from $n!$ through $(7n)!$ on either side. Require the multipliers on the two sides to have the same total, as in $1+7=2+3+3$. For this whole family, **if everything cancels downstairs at 30, it will cancel at every positive integer**. The smallest input with that guarantee is 30.

The choice of 30 matters. Even 31 will not do. The example above gives a whole number at 31 despite leaving a 13 downstairs at 9. Why might one well-chosen input tell us more than several small ones?

One division lets us count many primes at once. At 30, for example, we get four 43s upstairs and $1+2+2=5$ downstairs. Another prime checks another pattern. [Eleven primes in this table](../../research/factorial_tests.md#the-certificate-for-seven) cover every possibility. Or [keep 43 and change the input eleven times](https://tertiozhang.github.io/algebra-in-sk/#numbers/factorial-tests). Mathematics explains why the table suffices. SK runs the individual checks.

<a id="digit-neighbors"></a>
## 101 · Can one digit test another?

```text
U0 = [g v t] v K K K K
U1 = [g v t] v S K (S K) K
U2 = [g v t] v (K S) K K K
U3 = [g v t] v K (K S) K K
U4 = [g v t] v K S (S K) K
U6 = [g v t] v K K (S K) K

D0 = [f] f U0 K
D1 = [f] f U1 K
D2 = [f] f U2 (K (K K))
D3 = [f] f U3 (K (K K))
D4 = [f] f U4 (S K)
D5 = [f] f U0 (S K)
D6 = [f] f U6 (K (K (K S)))

Link = [d f e] d e (f d) (S K)
Done = K K
```

```text
D1 D0 ok bad →* ok
D3 D0 ok bad →* ok
D1 D3 ok bad →* bad
D3 D1 ok bad →* ok

Link D3 (Link D1 Done) D0 ok bad →* bad
Link D1 (Link D3 Done) D0 ok bad →* ok
```

Here `D1` stands for one digit. On the left it tests a neighbor. On the right it takes the test. Letters in brackets mark input slots. The usual rules expand everything into S and K.

Unpack the third calculation. `D1 D3` gives `D3 U1 K`, then `U1 U3 (K (K K)) K`. Only the middle input matters to `U1`. Give it four arguments and we have `(K (K K)) S K (S K) K`. This reduces to `S K`, which picks the second answer, `bad`.

**What does this compute?** There are six ways to choose two people from four. Write that count as $C(4,2)$. Make two choices and multiply the counts.

$$
Q(n)=C(12n,6n)\times C(2n,n)
$$

Does 13 divide $Q(n)$? The answer `ok` means 13 does not divide it. The answer `bad` means it does. Bundle thirteen ones into a group, then thirteen groups into a larger group. Each digit can range from 0 to 12. Digits 6 through 12 always fail here, so all use `D6`.

- 16 is one group and three ones. The units test `D3 D0` passes. The next test `D1 D3` fails. Hence 13 divides $Q(16)$.
- 40 is three groups and one unit. Both `D1 D0` and `D3 D1` pass. Hence 13 does not divide $Q(40)$.

Put an extra `D0` just to the right of the units. `Link` hands the current digit to the next test. One failure stops the calculation. If all pass, `Done` picks `ok`. Each digit serves as both data and a test.

**A small puzzle.** Read from the units toward the left. Once the right neighbor has passed, what can come next?

| Right neighbor | Choices for the next digit |
|---|---|
| 0 or 1 | 0, 1, 3, 5 |
| 2 or 3 | 0, 2, 3, 5 |
| 4 or 5 | 0, 2, 4, 5 |

Halve each option, rounding halves up. All three rows become exactly 0, 1, 2, 3! Each place gives four choices. Allow leading zeros and $4\times4\times4=64$ strings of length three pass. To recover a string from its labels, begin with the extra 0 on the right and use each label to select an entry in the current row, counting from zero.

For 11, make groups of eleven instead. Any string using only 0, 2 and 4 passes, in any order. Encode those digits by `D0` and the rest by `D6`. The same `Link` still works.

[Swap the digits](https://tertiozhang.github.io/algebra-in-sk/#numbers/digit-neighbors) · [Why the table works at any length](../../research/digit_neighbors.md)

<a id="digit-weights"></a>
## 102 · Why does reversal preserve the remainder?

```text
I = S K K
B = S (K S) K
N = S B
0 = K I
1 = I
2 = N 1
3 = N 2
5 = N (N 3)
7 = N (N 5)
9 = N (N 7)
11 = N (N 9)
W = S (S I (K K)) I
Fill = S (S (K S) (S B (K N))) (K W)
Rem = [n m] m Fill (K (n (S I (K (m K I K))) (m K I K))) 0

V0 = [a b c] a
V2 = [a b c] b
V4 = [a b c] c
U0 = [g v t] v 1 1 1
U2 = [g v t] v 2 3 7
U4 = [g v t] v 1 9 5
Ux = [g v t] v 0 0 0
A0 = [f] f U0 V0
A2 = [f] f U2 V2
A4 = [f] f U4 V4
Ax = [f] f Ux V0

Roll = [d f e] B (d e) (f d)
End = K I
Finish = [z] Rem (z A0) 11
```

```text
A2 A0 f x →* f (f x)
A4 A2 f x →* f (f (f (f (f (f (f (f (f x))))))))
A4 A0 f x →* f x
A2 A4 f x →* f (f (f (f (f (f (f x))))))

Finish (Roll A2 (Roll A4 End)) f x →* f (f (f (f (f (f (f x))))))
Finish (Roll A4 (Roll A2 End)) f x →* f (f (f (f (f (f (f x))))))
Finish (Roll Ax (Roll A2 End)) f x →* x
```

Keep $Q(n)=C(12n,6n)\times C(2n,n)$ from the last lesson. Here $C(a,b)$ still counts ways to choose $b$ objects from $a$. This time we want **the actual remainder after division by 11**. Numbers count repetitions. `N` adds one. `B` nests two repetitions, multiplying their counts. `Rem` uses the [bag method](natural-numbers.md#eight-beans-in-groups-of-three) to find the remainder.

Each digit carries a row of numbers and a way to select a position. `A2` carries 2, 3, 7 and selects the second position. `A4` carries 1, 9, 5 and selects the third.

- `A4 A2` expands to `U4 U2 V2 V4`, then `V2 1 9 5`. The second entry is 9.
- `A2 A4` expands to `V4 2 3 7`. The third entry is 7.

**Swapping the neighbors changed the local answer.** Include the extra `A0` just to the right of the units to see why the final answers agree.

| Base 11, high digit first | Decimal | Factors from the units up | Remainder modulo 11 |
|---|---:|---|---:|
| 4, 2 | 46 | 2 × 9 = 18 | 7 |
| 2, 4 | 26 | 1 × 7 = 7 | 7 |

`Roll` multiplies the contributions. `End` supplies a final factor of 1 and `Finish` takes the remainder. Use `Ax` for any digit other than 0, 2 and 4. It gives a factor of zero.

This works for a base-11 string of any length. Regroup the factors. Each digit contributes one factor, and each neighboring pair contributes another depending only on the sum of the two digits. Put a zero at both ends. Reversal keeps the same digits and the same adjacent sums in reverse order. [The proof](../../research/digit_weights.md#reversal-is-exact-at-just-one-prime) gives the individual factors.

Try 13 with digits 1 and 3 on the [interactive page](https://tertiozhang.github.io/algebra-in-sk/#numbers/digit-neighbors). The remainder is 0. Swap them and it becomes 10. Changing the prime also changes the digit table.

<a id="prefix-meet"></a>
## 103 · One number, two ways to fill the blanks

```text
I = S K K
B = S (K S) K
0 = K I
1 = I
N = S B
Add = B S (B B)
T = S (K (S I)) K
D = K 0
Le = [a b] a T 0 (b T D) (K K) 0
C = [f x y] f y x
Move = [w t f x y] Le y (Add x t) (f x y) (f (Add x w) y)

Last = Move 1 0 K
Third = C (Move 1 0 (C Last))
Second = C (Move 1 1 (C Third))
Meet = Move 3 1 Second
```

```text
Move 3 1 K 9 10 f x →* f (f (f (f (f (f (f (f (f x))))))))
Move 3 1 K 9 12 f x →* f (f (f (f (f (f (f (f (f (f (f (f x)))))))))))
Meet 9 10 f x →* f (f (f (f (f (f (f (f (f (f x)))))))))
```

Write the larger numbers by applying `N` to 1 repeatedly. For instance, 3 means `N (N 1)`. `Add` adds, `Le` selects the first answer when the left side is at most the right, and `C` exchanges two inputs.

- In base three, write `1□□`. Each blank can be 0 or 1. The first digit is worth 9. We may add a 3 and a 1.
- In base five, write `2□`. The blank can be 0, 1 or 2. The first digit is worth 10. We may add two ones.

Can we fill both rows to make the same number? What is the smallest possible answer?

The first row can give 9, 10, 12 or 13. The second can give 10, 11 or 12. Both 10 and 12 work. Now try to reach 10 without listing all the possibilities.

`Move w t f x y` makes one choice. The two rows start at `x` and `y`. The first row can add `w`. If we skip it, the most we can still add to that row is `t`. If `x + t` reaches `y`, skip. Otherwise we must add. Pass the two new starting numbers to the next step `f`. The first two calculations above use `K` to read just the new first number.

| Choice | Farthest reach if skipped | New starting numbers |
|---|---|---|
| The 3 in base three | 9 + 1 = 10 reaches 10 | 9 and 10 |
| First 1 in base five | 10 + 1 = 11 reaches 9 | 9 and 10 |
| Second 1 in base five | 10 + 0 = 10 reaches 9 | 9 and 10 |
| The 1 in base three | 9 + 0 = 9 falls short of 10 | 10 and 10 |

When the second row takes a turn, `C` puts it first and then restores the order. We end up with `101` in base three and `20` in base five. Both mean ten. Count the copies of `f` in the last answer. There are ten.

**Why trust the rule?** The first row cannot even make 11, although it lies between 9 and 13. The key is to process both rows together, largest place value first. At each choice, the remaining increments on the two sides together can cover the gap between taking and skipping. [The proof](../../research/prefix_meet.md#when-an-interval-test-is-exact) gives the precise conditions.

**Where are the primes?** Adding ten to itself produces no carry in either base. Consequently the 184,756 ways to choose 10 objects out of 20 form a count divisible by neither 3 nor 5.

[Try the four choices or a larger example](https://tertiozhang.github.io/algebra-in-sk/#numbers/prefix-meet)

<a id="abundant-marks"></a>

## 104 · Which unnamed prime is smaller?

```text
T = K       F = S K
Vote = [x y] x (y F T) F
Maj  = [a b c] a (b T c) (b c F)
Panel = [a b c d e f] Maj (Vote a b) (Vote c d) (Vote e f)
```

T chooses the first answer and F the second. Brackets eliminate temporary names, leaving S, K and application. Try both votes.

```text
Vote T F →* T (F F T) F →* F F T →* T
Vote T T →* T (T F T) F →* T F T →* F
Panel T F T F T T →* Maj T T F →* T
```

Hide the names of two primes X and Y. Each number with no repeated prime factor has a lamp. It lights up if all its positive divisors, including 1 and itself, add up to more than twice the number. You see only the lamps and divisibility.

Uncover one example. Take X = 2 and Y = 3 and pair each with 35. The divisors of 70 add up to 1 + 2 + 5 + 7 + 10 + 14 + 35 + 70 = 144, above 140. Those of 105 add up to 192, below 210. This row gives T and F.

| Partner | X lamp | Y lamp |
|---|---|---|
| 35 | on | off |
| 715 | on | off |
| 935 | on | on (deliberate error) |

Why does a light only on the left prove X is smaller? Neither prime divides the partner. Multiplying by X gives each old divisor d a new companion dX. The sum grows by a factor of X + 1 while the number grows by a factor of X. The smaller X is, the more that extra share matters.

All six lamps are distinct. With at most one error, two votes guarantee at least one reliable vote. Panel combines the three rows. Too few votes leave the question open.

[Flip one lamp](https://tertiozhang.github.io/algebra-in-sk/#numbers/factorial-marks) · [Why suitable partners exist](../../research/abundant_marks.md)

<a id="power-marks"></a>

## 105 · What can repeating a prime reveal?

```text
T = K     F = S K
Vote = [x y] x (y F T) F
Maj = [a b c] a (b T c) (b c F)
Maj (Vote T F) (Vote T F) (Vote T F) →* T
```

Keep the lamps and voting terms from the last lesson. Allow repeated factors. For example, 12 = 2 × 2 × 3 uses just two distinct primes. Compare 857 and 859, then their squares, then their cubes. Multiply both sides by the same partner before checking the lights.

| Partner | First powers | Squares | Cubes |
|---|---|---|---|
| 2⁵ × 73 × 1021 | on, off | on, on | on, on |
| 2⁶ × 151 × 12889 | on, off | on, off | on, off |

Why does the first partner stop working? Add all positive divisors and divide by the original number. For prime p this ratio is 1 + 1/p. Squaring adds 1/p² to the ratio, and cubing adds another 1/p³. With the first partner, 859 was so close to the threshold that the square's tiny extra share turns the light on.

With 859 the extra shares sum to just 1/858 even if we continue forever. With 857 the first share 1/857 already exceeds that. The second partner puts the required extra share between those values. So the first lamp stays on and the second stays off. Feeding the first three pairs to the term above leaves two reliable votes even if one lamp is wrong.

Each partner uses three primes. The tested prime brings the count to four. With only three distinct primes in total, no amount of repetition distinguishes this pair. [Why three fail](../../research/power_marks.md)

<a id="forced-sums"></a>

## 106 · Why does knowing 1 plus 2 help with 1 plus 8?

```text
Nil  = K
Cons = [p t n c] c p t
Two = [a b c] a     Three = [a b c] b     Other = [a b c] c
Miss = [g y n] n    Hit(w) = [g y n] y (w ++ g)
R(w) = [x] x Out(w) ([p t] p R(w2) R(w3) (K Miss) t)
Solve = [a b] a (R(ε) b) (K (K (b (R(ε) a) (K (K Miss)))))
```

These names expand into S and K. Nil is an empty bag, representing 1. Cons puts a prime factor at the front. For example `Cons Two Nil` represents 2, and `Cons Two (Cons Three Nil)` represents 6. Joining bags multiplies their values.

Let ⊕ be associative and commutative, and let multiplication distribute over it. Suppose we know just 1 ⊕ 1 = 2 and 1 ⊕ 2 = 3. Multiply both sides by x to get x ⊕ x = 2x and x ⊕ 2x = 3x. We can now split and merge.

```text
1 ⊕ 8 = 1 ⊕ 4 ⊕ 4
      = 1 ⊕ 2 ⊕ 2 ⊕ 4
      = 1 ⊕ 2 ⊕ 6
      = 3 ⊕ 6
      = 9
```

What about 2 ⊕ 3? Both 5 and 7 are possible. Exchange every 5 and 7 in the prime bags, add the resulting numbers in the usual way, then exchange back. This preserves bag merging and both clues. The names of 2 and 3 stay put, but the 5 in the result becomes 7.

### Let SK read the bags

Remove the common factors and save them as g. Solve finds an empty bag and hands the other one to R. Two nonempty bags give Miss. The word w records the tags already read, ε is empty and w2 appends Two. Expand R using the table. For any word outside these keys and their prefixes use K Miss. At the unfinished prefix 22, Out is Miss but reading may continue. The expansion is finite.

| w | ε | 2 | 3 | 222 |
|---|---|---|---|---|
| Out(w) | Hit(2) | Hit(3) | Hit(22) | Hit(33) |

In Hit, ++ prepends tags to g using Cons. The continuation y receives a forced answer and n means there is too little information. For 5 and 40, save the common 5. An empty bag and three copies of Two remain.

```text
Solve Nil [2,2,2] g y n →* Hit(33) g y n
                        →* y (Cons Three (Cons Three g))
```

Two copies of 3 and the original 5 give 45. We never needed an addition table for 5. [Full classification](../../research/forced_sums.md) · [Try it](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-addition)

<a id="one-sided-sums"></a>

## 107 · Can adding 1 make a number smaller?

```text
I = S K K      B = S (K S) K       Z = K I
T = S (K (S I)) K                  D = K Z
LE = [a b] a T Z (b T D) (K K) Z
End = [p u v z] z u v
Step = [x r p] LE p x (r x) ([u v] r x (B p u) (B x v))
```

Numbers count repetitions. I acts once, Z acts zero times and B nests two repetitions, so B p u represents p×u. LE p x chooses the first branch when p is at most x and the second otherwise. Brackets expand to SK by abstraction.

Take the last lesson's addition that swaps the prime factors 5 and 7. Start with 1 and repeatedly add 1. Each step swaps the factors before adding, then swaps them back. The final swap in one step cancels the first swap in the next. We see the ordinary counting sequence with the labels exchanged.

```text
1 → 2 → 3 → 4 → 7 → 6 → 5 → 8
```

On each fall, multiply the numerator by the old label and the denominator by the new one. Both start at 1. In Step, x is the new label, p the previous one and r continues the computation. Starting at 7, trace the next three steps.

```text
Step 6 (Step 5 (Step 8 End)) 7 1 1
→* Step 5 (Step 8 End) 6 (7×1) (6×1)
→* Step 8 End 5 (6×7) (5×6)
→* End 8 42 30
```

The two falls contribute 42/30, or 7/5. The page takes a natural logarithm to turn products into sums, then divides by the number of labels. Rises never cancel falls.

The first four terms look ordinary. No finite prefix rules out swapping two primes beyond it. But suppose we know the average loss tends to zero. On positive integers with ordinary multiplication, associativity, commutativity and distribution, if 1 ⊕ 1 differs from 1, this forces ordinary addition.

[Change the prefix length](https://tertiozhang.github.io/algebra-in-sk/#numbers/ordered-sum) · [Proof](../../research/one_sided_sums.md)

<a id="divisor-labels"></a>

## 108 · Count the divisors of each divisor

```text
I = S K K     B = S (K S) K      Z = K I
Next = S B    Plus = B S (B B)
T = S (K (S I)) K
P = [n] n (S (K T) (T Next)) (K Z) I
Sub = [a b] b P a
Step = [w a b] w (Next a) (Plus b a)
Pairs = [n] n Step ([a b] b) Z Z
Read4 = [h r] Sub h (Pairs r)
```

Z is zero, Next adds one, P steps back without going below zero, and Sub subtracts. Step updates a pair a,b to a+1,b+a. Starting from two zeros gives (1,0), (2,1), (3,3). The second entry counts ways to choose two things from a. Pairs returns that entry.

Give each proper divisor of 12 a card. Write its own number of positive divisors on the back. For instance 6 has divisors 1, 2, 3 and 6, so its back reads 4.

| Front | 1 | 2 | 3 | 4 | 6 |
|---|---|---|---|---|---|
| Back | 1 | 2 | 2 | 3 | 4 |

Hide the fronts and shuffle. Two cards labeled 2 tell us there are two distinct primes. One card labeled 3 means one prime occurs at least twice. What about the 4? A number with four divisors can be a prime cubed or a product of two distinct primes. Subtract the second contribution.

```text
Pairs 2 ⇒ₙ 1
Read4 1 2 ⇒ₙ 0       Sub 1 1 ⇒ₙ 0
```

No prime occurs three times. The exponents are 2 and 1, though the names of the primes are hidden. In general put the original number's own card back before counting. Its label is one more than the deck size. Here that is 6, outside the first four labels.

Now try 35 proper divisor cards. Two different shapes have identical counts for the first four labels.

| Exponents | Label 1 | Label 2 | Label 3 | Label 4 | Label 5 |
|---|---:|---:|---:|---:|---:|
| 3 and 8 | 1 | 2 | 2 | 3 | 1 |
| 5 and 5 | 1 | 2 | 2 | 3 | 2 |

Since 5 is prime, only a fourth power of a prime can have label 5. The first shape has one prime available four times. The second has two. Uncovering that one label separates the shapes.

[Reveal the next label](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-levels) · [Why fewer than 35 cards cannot give this ambiguity](../../research/divisor_labels.md)

<a id="split-residues"></a>

## 109 · When does parity hide the difference?

```text
I = S K K      B = S (K S) K      Plus = B S (B B)
Z = K I        R = S K
Pad = [t h] h Z t
O = [g h] h Z (g g)
Unit = [h] h I (O O)
J = [g a b h] h (Plus (a K) (b K)) (g g (a R) (b R))
Block = [d t] J J t (d Pad t)
```

Write 12 as a product of two coprime positive integers. Left and right are distinct and 1 is allowed. Both copies of 2 must go together, or both sides would be even. We have two blocks, 2² and 3. Each can go to either side, giving four splits.

| Left | Right | Prime factors on the left, with repeats |
|---:|---:|---:|
| 1 | 12 | 0 |
| 3 | 4 | 1 |
| 4 | 3 | 2 |
| 12 | 1 | 3 |

Group the rows by the last column. Each group has one split. Unit starts with 1 followed by zeros. Pad puts a zero in front. J J adds two streams term by term. Block d adds the current stream to a copy shifted right by d places, corresponding to sending that block right or left. We only read finite prefixes.

```text
Unit                     →  1 0 0 0 …
Block 2 Unit             →  1 0 1 0 …
Block 1 (Block 2 Unit)   →  1 1 1 1 …
```

If we only keep odd and even, one block of size 2 looks like two blocks of size 1. Their rows are 1, 0, 1 and 1, 2, 1. But their block counts differ. What if we keep that count too?

| Block sizes | Counts starting with group zero |
|---|---|
| 1, 1, 4 | 1, 2, 1, 0, 1, 2, 1 |
| 2, 2, 2 | 1, 0, 3, 0, 3, 0, 1 |

Both have three blocks, eight splits and the same parity in every column. The first ambiguous total size rose from 2 to 6. Keeping the block count triples this threshold even when we replace parity with remainders modulo any integer at least two.

[Compare five pairs](https://tertiozhang.github.io/algebra-in-sk/#numbers/split-counts) · [Proof](../../research/split_residues.md)

<a id="split-switch"></a>
## 110 · How can one term know whether to add or remove?

Use the exact counts from the previous lesson. `Block d` adds a prime power of size d. `At j t` reads position j, starting at zero. In these SK abbreviations `Pad` puts a zero in front and `Diff` subtracts row by row, stopping at zero.

```text
Undo d t      = Diff t (d Pad (Undo d t))
Peel d t      = (At d t) (Undo d) t
Advance h d t = h (Next d) (Peel d t)
Count d t     = (Pred d) Advance At 1 t
Flip d c t    = c ((Quot (Count d t) c) Not K (Block d) (Undo d)) t
```

Take 6 = 2 × 3. Both blocks have size 1. The left side can be 1, 2, 3 or 6. Group these choices by their number of prime factors to get `1 2 1`. The 1 at position 2 counts the choice of both blocks. Reading it as one block of size 2 would be a mistake.

`Count 2` removes both smaller blocks on a working copy, leaving `1 0 0 …`. Now position 2 gives the correct answer, zero. Each `Undo` uses earlier outputs to subtract the extra choices introduced by a block. Divide the count by the step c. The quotient tells us how often to negate K. Even selects insertion, odd selects removal. Apply that operation c times to the original row.

```text
                  1 2 1 0 0 …
Flip 2 1       →  1 2 2 2 1 …
Flip 2 1 again →  1 2 1 0 0 …
```

Fix one size and start with zero blocks. Steps 1 then 3 give 4. Starting with 3 instead makes the quotient for step 1 odd, so we go back to 2. Require each fixed step to undo itself, allow any order and demand access to every count from zero. This forces steps 1, 2, 4, 8, … . [Try both orders](https://tertiozhang.github.io/algebra-in-sk/#numbers/split-counts) · [Proof and assumptions](../../research/split_switch.md)

<a id="split-memory"></a>
## 111 · Can we keep computing after forgetting the counts?

Use the SK abbreviations of lesson 110. Let `I = S K K` mean once and `Two = Next I` mean twice. Unit starts with 1 followed by zeros. Try two inputs.

```text
A = Block I (Block I Unit)
B = Block Two Unit
```

A can come from 6 = 2 × 3 and B from 4 = 2². Send whole blocks left or right and group the choices by the number of prime factors on the left. A gives 1, 2, 1 and B gives 1, 0, 1. Keeping only parity gives 101 for both.

| Edit the original exact row | Parity from A | Parity from B |
|---|---|---|
| Flip I I | 1111 | 1111 |
| Flip Two I | 10001 | 1 |

The first instruction needs the parity of the number of size-1 blocks. Getting exactly one prime factor on the left requires choosing one size-1 block, so position 1 tells us enough. If even, add a block by adding a copy shifted one place right. If odd, remove one by subtracting the previous output from the current input, starting with zero. Both calculations work directly in parity.

The second instruction must add a size-2 block to A and remove the only block from B. The same 101 cannot tell us which row to return. Whether a short description is enough depends on what we want to do next.

[Which edits survive and how much memory is needed?](../../research/split_memory.md)

<a id="split-views"></a>
## 112 · Can one person's counts tell us about all three?

Use the SK terms from the preceding lessons. Unit starts with 1 followed by zeros. Pad puts a zero in front and Add adds two rows entry by entry. When A receives a prime power of size d the position stays put. When B or C receives it the position moves right by d.

```text
Add       = ZIP ZIP
Block d t = Add t (d Pad t)
Next row  = Add (Block d t) (d Pad t)
```

Start with 30 = 2 × 3 × 5, three blocks of size 1. Group assignments by the number of prime factors A misses, starting at zero. Compare 8 = 2³, one block of size 3.

| Input | Exact counts | Parity | Remainders modulo 3 |
|---|---|---|---|
| 30 | 1, 6, 12, 8 | 1000 | 1002 |
| 8 | 1, 0, 0, 2 | 1000 | 1002 |

Neither shortened row separates these inputs. How many assignments give A two prime factors, B one and C none? Three for 30 and zero for 8. **Three and zero have different parity but the same remainder modulo 3.**

If we want answers modulo 3, A's row modulo 3 suffices to recover every joint count modulo 3 for every positive integer. Take three equal blocks. Unless all go to one person, cycling their destinations groups the assignments in threes with unchanged loads. Modulo 3 only unanimous assignments survive, so the three blocks can merge into one. Repeat until at most two of each size remain. Read A’s row in increasing order. After removing smaller contributions, each block has two destinations outside A, so residues 0, 2, 1 indicate zero, one, two blocks respectively.

To display the whole table directly, change the last shift in the SK expression. Here there are three prime factors in total. Move one place per factor for B and four per factor for C. Each pair of loads now has its own position.

[General proof and replay](../../research/split_views.md)

<a id="divisor-median"></a>
## 113 · Where is the middle of 6, 10 and 15 without arrows?

Give the ends of one edge two SK names. Either end can be T.

```text
T = K
F = S K
M = [x y z] x (y y z) (y z y)
M T F T →* F F T →* T
M F T F →* T F T →* F
```

Expand brackets by abstraction as before. M selects the endpoint appearing twice or three times. Swapping the names throughout leaves the selected physical endpoint unchanged.

Draw the positive divisors of 30. Join two when the larger divided by the smaller is prime. For instance 6 and 30 are adjacent, while 6 and 10 are not. Erase the arrows and numbers. We can still seek a middle vertex lying on some shortest path for each of the three pairs.

Try 6, 10 and 15. Each is adjacent to 30 and no two are adjacent, so every pair has a shortest path of two steps through 30. Why is this the only answer?

| Question | 6 | 10 | 15 | Majority |
|---|---|---|---|---|
| Contains 2? | T | T | F | T |
| Contains 3? | T | F | T | T |
| Contains 5? | F | T | T | T |

Each edge changes just one answer. Where two vertices agree, a shortest path between them cannot change that answer and then change it back. Each majority answer is therefore forced. Three true answers give 2 × 3 × 5 = 30. The middle vertex is larger than all three inputs.

[Swap the labels](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-median) · [Why one edge can reveal an operation on the whole graph](../../research/divisor_median.md)

<a id="divisor-batches"></a>
## 114 · Asking two questions with 1, 2 and 4

Keep T = K, F = S K and the median M from the previous lesson. An unknown five-input formula uses M and its inputs. Would it return T if only slots 1 and 2 received T? What about slots 3 and 5?

First read the answer. L means reaching 2 and H means reaching 4. The three names one, two and four stand for possible outputs.

```text
Read = [l h] l (h four two) one
Read T F →* F four two →* two
```

Send 4, 4, 1, 2, 1 to the formula in one call. Each slot answers two questions.

| Threshold | Slot 1 | Slot 2 | Slot 3 | Slot 4 | Slot 5 |
|---|---|---|---|---|---|
| L | T | T | F | T | F |
| H | T | T | F | F | F |

H asks about slots 1 and 2. L reverses every input of the question about slots 3 and 5, which also reverses the answer. Output 4 means the first pair wins, 1 means the second wins, and 2 means neither wins. For instance, majority of five returns 2.

Can we ask about slots 1 and 2 alongside slots 2 and 3? No power of 2 suffices for these two direct readings. Every slot reaching the higher threshold must reach the lower one. The two sets cannot be nested even after reversing either or both questions. Divisors of 6 do work. Send 2, 6, 3, 1, 1 and check whether the output contains 2 and whether it contains 3.

[How five calls distinguish 81 operations](../../research/divisor_batches.md)

<a id="product-space"></a>
## 115 · Why can multiplying by 1 unblock a calculation?

Reuse the [distance readings](../../research/step_balance.md). A card a is an SK term. Apply it to a probe t to get its distance to t. Add the readings of two cards as follows.

```text
L       = S (K S)
B       = L K
Lift(g) = L (S (K g))
Add     = Lift(B)
Merge   = Lift(Add)

Merge a b t f x →* a t f (b t f x)
```

The right side applies f to x a number of times, then continues from there. A merged result can be merged again. The following lists each have three cards. Their distance sums agree at all seven chosen probes, which suffices here to establish equal products.

```text
6 × 35 × 143 = 15 × 77 × 26
```

Now try to turn the left list into the right one. Arrange 2, 3, 5, 7, 11, 13 in a circle with the last next to the first. The available cards are 1, these six primes and products of neighbors. Each move replaces two cards with two cards of equal product.

Six primes in three slots require three pairs. Pair 2 with either 3 or 13 and the remaining pairs are forced. The two possible lists have no card in common. Every move must leave at least one card untouched, so we are stuck.

Add a single 1.

```text
6 × 35 × 143 × 1
2 × 3 × 35 × 143
2 × 15 × 7 × 143
2 × 15 × 77 × 13
1 × 15 × 77 × 26
```

The first move exchanges 6 and 1 for 2 and 3. The last returns the 1. Equality tells us whether the destination is correct. The extra card gives us room to separate factors along the way. Space here counts card slots.

[When is one enough, and when is there no fixed bound?](../../research/product_space.md)

<a id="common-paths"></a>
## 116 · Two cards can play 1. Which one helps?

Use the SK terms from the previous lesson. Merge adds distances and Same compares the totals at the probes selected by v.

```text
Three a b c = Merge (Merge a b) c
Check v a b c d e f = Same v (Three a b c) (Three d e f)
```

Write four prime exponents as four digits. Thus 4000 is the fourth power of the first prime, and 0103 is the second prime times the cube of the fourth. Each digit can be 0, 1 or 2. One digit may instead be 3 or 4 if the preceding digit is zero. The fourth digit precedes the first.

Connect cards differing by a prime step and erase the labels. The card called 0000 can be 1. Under another numbering the card called 2222 can be 1. Keep the original names to track the cards. Each replacement must preserve the product under both numberings.

Borrow one 2222 and change at most three cards per move.

```text
0040  0103  0301  2222  4000
0042  0103  0301  3010  3210
0103  0420  1030  2103  3010
0004  0400  1030  2222  3010
```

The first move keeps 0103 and 0301. Check compares the remaining triples and finds equal distance sums at all ten probes. The final move returns 2222.

No number of extra copies of 0000 allows moves of width three to succeed. The card 0000 gives room. In the original numbering 2222 also supplies four prime powers that can be split and returned. The common product may change when the loan is added to both endpoints. Returning the loan restores it.

[Why four cards can be necessary](../../research/common_paths.md)

<a id="power-roots"></a>
## 117 · Which card is 1 after the numbers disappear?

Reuse the SK terms [GCD and Equal](../../research/strong_divisibility.py). I = S K K represents one iteration. Start with numbers of the form 2ᵃ × 3ᵇ. The exponents count copies of the two primes. Light a lamp when a card is a square, a cube or any higher power of a positive integer. Include 1 since 1 × 1 = 1.

```text
Lamp a b = Equal (GCD a b) I off on
Lamp 2 2 →* on
Lamp 2 1 →* off
Lamp 0 0 →* on
```

For example, 36 = 2² × 3² splits into two identical factors of 6. The exponents of 12 = 2² × 3 cannot be divided into two or more identical groups. We use GCD 0 0 = 0.

Arrange all positive divisors of 36 in a grid. Neighbors have a prime ratio in one direction. Add 8, joined only to 4. Here are two ways to label the same positions.

```text
 1 —  2 —  4 — 8          36 — 18 — 9 — 27
 |    |    |               |    |   |
 3 —  6 — 12              12 —  6 — 3
 |    |    |               |    |   |
 9 — 18 — 36               4 —  2 — 1
```

The four corners and the extra card light up in both readings. The edges and lamps match, but 1 moves from the top left to the bottom right. Asking which cards are squares still leaves both readings possible. Asking which are cubes separates the corners. The number 1 is a cube and 36 is not.

For any finite deck containing all positive divisors of every card, the perfect-power lamp together with the cube lamp always locates 1. [Why two lamps suffice](../../research/power_roots.md)

<a id="divisor-chains"></a>
## 118 · One neighbor per lamp after a change of coordinates

Use K for on and K I for off, with I = S K K. Xor lights up when exactly one input is on.

```text
Not = [b] b (K I) K
Xor = [a b] a (Not b) b
Xor K K →* K I
Xor K (K I) →* K
```

The original rule Z combines all positive divisors of each position by Xor. Lamp 6 reads lamps 1, 2, 3 and 6. For eight lamps define two abbreviations. Each update uses the previous row throughout.

```text
C [a b c d e f g h] =
  [a b (Xor c b) (Xor d b) (Xor e b) (Xor f b) (Xor g b) (Xor h b)]
L [a b c d e f g h] =
  [a (Xor b a) c (Xor d b) e (Xor f c) g (Xor h d)]
```

C flips lamps 3 through 8 if lamp 2 is on. Since lamp 2 stays unchanged, repeating C restores the input. Under L each even position listens to the lamp at half its index. Odd positions stay put.

List only the lit positions. Change coordinates, run L and change back.

```text
    2 3 4
C → 2 5 6 7 8
L → 2 4 5 6 7 8
C → 2 3
```

One direct pass of Z also leaves only 2 and 3. In the changed coordinates the eight lamps form four independent groups, 1→2→4→8, 3→6, 5 and 7. The displayed formula for C is specific to eight lamps. Its details change with length, but C still undoes itself and C L C still gives Z.

[Try 16 lamps](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-lamps) · [General proof and recovery from the upper half](../../research/divisor_chains.md)

<a id="prime-cutoffs"></a>

## 119 · Change only the middle step

K means on and K I means off. Xor lights up when its two inputs differ. Each line uses the old states of all five lamps.

```text
I = S K K
Not = [b] b (K I) K
Xor = [a b] a (Not b) b

E  [a b c d e] = [a b (Xor b c) (Xor b d) (Xor c e)]
D  [a b c d e] = [a b (Xor b c) (Xor b d) (Xor b (Xor c e))]
L₂ [a b c d e] = [a (Xor a b) c (Xor b d) e]
L₃ [a b c d e] = [a b (Xor a c) d e]
L₅ [a b c d e] = [a b c d (Xor a e)]
```

Start with only lamp 1 on. Encoding with E leaves it alone. Choose one middle step and read the result with the same D each time.

| Middle step | On after the step | On after D |
|---|---|---|
| L₂ | 1, 2 | 1, 2, 3, 4, 5 |
| L₃ | 1, 3 | 1, 3, 5 |
| L₅ | 1, 5 | 1, 5 |

Look at the middle row. L₃ toggles only lamp 3. The last entry of D picks up that signal too. Now all the odd positions are lit.

For any input, a lit lamp at d signals positions d times t. L₂ allows every positive t, L₃ only odd t, and L₅ only t divisible by neither 2 nor 3. Two signals at one position cancel. Longer rows need extended formulas for E and D.

Try starting with only lamp 2 on. E followed by D restores it. Applying D twice instead lights 2 and 5. Two more applications of D bring you back.

[Try 16 lamps](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-lamps) · [General proof](../../research/prime_cutoffs.md)

<a id="missing-squares"></a>

## 120 · Which square laws survive when we erase the diagonal?

Start with a proof generator. Numbers count repetitions as before. B nests two repetitions to multiply their counts. Brackets turn the body into an SK term waiting for its arguments.

```text
B = S (K S) K
Cert = [p q r a m] m (a (r p (B p q)) (r p q)) (r (B p p) q)
Cert 2 3 R Add Sub →* Sub (Add (R 2 6) (R 2 3)) (R 4 3)
```

Each number carries an integer label w. R measures the error in a record. For example, R 2 3 means w(2) plus w(3) minus w(6). Add and Sub combine errors by addition and subtraction. The last line shows the numbers after reading their counts.

Suppose labels add when we multiply **different** numbers, both at least 2, with product at most 12. Does w(4) equal two copies of w(2) added together? Read the three records selected by Cert.

```text
2 × 6 = 12     w(12) = w(2) + w(6)
2 × 3 =  6     w(6)  = w(2) + w(3)
4 × 3 = 12     w(12) = w(4) + w(3)
```

Substitute the second line into the first. Compare with the third and cancel w(3) on both sides. This leaves w(4) = w(2) + w(2). We borrowed the number 3 and then removed its contribution.

**What if we stop at 11?** Give 4 and 8 label 1, and every other number label 0. The only affected record is 2 × 4 = 8, which still works. Yet two zeros do not add to one. So 12 is exactly the first cutoff that forces this law.

[Why does the square of 3 have to wait until 18?](../../research/missing_squares.md)

<a id="successor-tags"></a>

## 121 · Two neighbor pairs identify four primes

Use numbers that count repetitions. B multiplies. Applying j to p iterates the operation “repeat p times” j times, giving p to the power j. Tag adds those copies as factors. Query uses the [divisibility test](../../research/number_divisibility.py) to choose x if enough copies are present and y otherwise.

```text
B = S (K S) K
Tag   = [t p j] B t (j p)
Query = [t p j x y] Test t (j p) x y
Tag 7 3 2          ⇒ₙ 63
Query 63 3 2 x y   →* x
Query 63 3 3 x y   →* y
```

Numbers here show the observed counts. There are exactly two copies of 3 in 63. This repetition can help us identify 3.

Imagine swapping prime names and renaming all products accordingly. Swapping 3 and 5 leaves 15 unchanged but turns 63 from 3 × 3 × 7 into 5 × 5 × 7. Both namings respect multiplication.

Now require 15 and 16 to remain neighbors, and likewise 63 and 64. Either side may be larger. Write a, b, c, d for the new names of 2, 3, 5, 7.

| Original neighbors | New names must differ by one |
|---|---|
| 15 and 16 | b × c and a⁴ |
| 63 and 64 | b × b × d and a⁶ |

If a is odd, both products on the left must be even. Their only shared prime is b, so b must be 2. Then b × b × d leaves remainder 4 on division by 8. Every odd square leaves remainder 1, including a⁶. Numbers with remainders 4 and 1 cannot be neighbors. So a must be 2.

Of the neighbors of 16, the prime 17 cannot split into b × c, leaving 15. Of the neighbors of 64, the number 65 = 5 × 13 has no repeated prime, leaving 63. Its repeated factor b must be 3. The other two names must be 5 and 7.

We can still swap 11 and 13. To identify more primes we can choose two different pairs. [Construction and proof for any finite set](../../research/successor_tags.md)

**Try a smaller example.** The pairs 9 and 10, 14 and 15 also work. Now b² and ac are neighbors, as are ad and bc. Why can't ac equal b² − 1? Hint: for odd b, at least three copies of 2 divide b² − 1. The last section of the linked proof gives the solution.

<a id="window-repair"></a>

## 122 · Five numbers and a wrong product

Use repetition counts again. P takes one step back, stopping at zero. Choose x y selects the first, second or third following argument according as x is less than, equal to or greater than y. Brackets abbreviate SK abstraction.

```text
Sub  = [x y] y P x
Vote = [x y z] Choose x y z x z
Vote 0 1 1 →* 1
Vote 1 1 5 →* 1
```

Vote keeps the first answer when the first two agree. Otherwise it takes the third. This works whenever at least two answers are correct.

Hide the row 2, 3, 5, 7, 11. Its consecutive pairs give products 6, 15, 35, 77. Triples give 30, 105, 385. Blocks of four give 210, 1155. Someone copies 30 as 45. Without knowing which record is wrong, try three ways to recover the first entry.

```text
  45 ÷   15 = 3
 210 ÷  105 = 2
(6 × 385) ÷ 1155 = 2
```

The first line should cancel the second and third entries from the first three. The second extends both blocks by one. The third forms the product of the whole row and divides out its last four entries. Each reading occurs in only one line, so at least two answers still give the correct value 2.

In SK we can work with one prime at a time. For the prime 2, multiplication adds counts and division subtracts them.

```text
Vote (Sub 0 0) (Sub 1 0) (Sub (Plus 1 0) 0)
⇒ₙ 1
```

Even if this prime were called A, we could tell that it occurs once in the first entry. Its name must stay the same across readings. The method also works for the other primes and positions.

[Predecessor](../../research/number_steps.py) · [Comparison](../../research/number_choice.py) · [Why all five entries can be recovered](../../research/window_products.md)

<a id="four-states"></a>

## 123 · One parity row, four futures

Two selectors and a row make one SK term. On selects the first argument and Off the second. Xor returns On when the selectors differ. State hands the two flags and the row to the next instruction.

```text
I = S K K
On = K
Off = K I
Not = [b] b Off On
Xor = [x y] x (Not y) y
State = [u v row f] f u v row
```

Put all copies of each prime in one block. For example, 12 = 2 × 2 × 3 gives blocks of sizes 2 and 1. Choose any subset, including the empty one. Starting at total size 0, write 1 when the number of choices is odd and 0 otherwise.

The following four lists of total size 8 all give 100000001. The flags control sizes 1 and 2 respectively. Count the blocks of that size in groups of four. With zero or one left over, write 0 and add two on the next flip. With two or three left over, write 1 and remove two. Each flip toggles its own flag.

| Block sizes | Flags | Total after flipping size 1 then size 2 |
|---|---|---|
| 4,4 | 00 | 8 + 2 + 4 = 14 |
| 2,2,4 | 01 | 8 + 2 − 4 = 6 |
| 1,1,2,4 | 10 | 8 − 2 + 4 = 10 |
| 1,1,2,2,2 | 11 | 8 − 2 − 4 = 2 |

The same instructions give four different lengths. With just three labels two lists would have to share one, forcing the machine to give them the same answer.

What if we insert just one size-2 block? To make total size 2, take one size-2 block or two size-1 blocks. The parity of the number of such pairs is exactly the first flag. Xor it with the third entry of the row to get the parity of the old size-2 count. Toggle the second flag only if that count was odd. The original list can stay hidden.

[Try four instruction sequences](https://tertiozhang.github.io/algebra-in-sk/#numbers/split-counts) · [Full terms](../../research/four_states.py) · [Proof](../../research/four_states.md)

<a id="divisor-noise"></a>

## 124 · Why can one extra question settle a disagreement?

Return to the five-input divisor operation. Each input and the answer can be 1, 2 or 4. Use three SK selectors A, B and C for those answers respectively. An answer can itself act as an instruction choosing one of three alternatives.

```text
A = [x y z] x
B = [x y z] y
C = [x y z] z

Pair = [a b keep retry]
       a (b (keep A) retry retry)
         (b retry (keep B) retry)
         (b retry retry (keep C))

Pair B B keep retry →* keep B
Pair B C keep retry →* retry
```

In the last calculation B picks the middle row. C picks its last entry, retry.

Assume at most one answer in the entire conversation is wrong. Start by asking each question twice.

- Two answers of 2 let us keep 2. Two identical wrong answers would require two errors.
- If one answer is 2 and the other is 4, ask again. Trust the third answer. One of the first two was already wrong, so every later question needs only one call.

[The earlier plan](#divisor-batches) identifies one of 81 operations in at most five questions with reliable answers. If the first disagreement occurs on the fifth question, the first four cost eight calls and the last costs three, giving eleven. If the very first question produces a disagreement, at most three plus four calls are needed.

**Confirm the answer before choosing the next question.** Trusting the first reply immediately could send the rest of the conversation down the wrong branch.

[Why ten calls cannot guarantee success](../../research/divisor_noise.md) · [Replay](../../research/divisor_noise.py)

<a id="anonymous-windows"></a>

## 125 · Counting shared primes without names

Keep representing numbers by repetition. Pairs adds the integers from 0 through n−1. It counts ways to choose two occurrences out of n. For three occurrences the choices are the first and second, first and third, or second and third.

```text
Pairs = [n] n ([g i] Plus i (g (Next i))) (K Zero) Zero
Pairs 1 ⇒ₙ 0
Pairs 2 ⇒ₙ 1
Pairs 3 ⇒ₙ 3
Pairs 3 f x →* f (f (f x))
```

Take a row of squarefree numbers. Select a consecutive block and learn only the multiplicities of primes in its product. For example, 21 × 6 = 2 × 3 × 3 × 7 gives 1, 1, 2. The next answer gives no clue which entry refers to the same prime 3.

Use these four readings to find how many primes the first and fourth entries share.

| Positions | Answer | Sum of Pairs over the answer |
|---|---|---:|
| 1 through 4 | 1, 2, 2, 3 | 5 |
| 1 through 3 | 1, 1, 2, 2 | 2 |
| 2 through 4 | 1, 1, 2, 2 | 2 |
| 2 through 3 | 1, 1, 1, 1 | 0 |

From the five pairs remove those missing position 4 and those missing position 1. Pairs entirely inside the middle were removed twice, so add them back once. This gives 5 − 2 − 2 + 0 = 1. Each entry contains each prime at most once, so the surviving pair represents exactly one shared prime.

Yet even all consecutive blocks fail to distinguish these rows.

- 21, 6, 35, 15
- 21, 6, 35, 14

Positions 1, 2 and 4 share 3 in the first row and no prime in the second. If we may skip position 3, the answers become 1, 1, 1, 3 and 2, 2, 2.

[Why ambiguity first occurs at four positions](../../research/anonymous_windows.md) · [SK computation](../../research/anonymous_windows.py)

<a id="anonymous-powers"></a>

## 126 · Can we decide divisibility without matching the primes?

```text
Nil = [c z] z
Cons = [a r c z] c a r
Tail = [l] l (K I) Nil
At = [w e] (e Tail w) K Zero
U = [u h z l] l ([a r] h a (u u h z r)) z
Fold = U U
Tally = [w] Fold ([e n] Plus (At w e) n) Zero
IsZero = [n] n (K Zero) K
```

Use Plus and the predecessor P from §108, with Zero = K I. A list such as [2,5] stands for Cons 2 (Cons 5 Nil). Tail skips one cell. At lets the number e itself perform e skips, then reads the current cell. Tally looks up every number in a list and adds the results.

This time a prime can occur more than once. Which y below is divisible by 12? Each entry reports how many times one prime occurs. For instance, 12 = 2 × 2 × 3 gives the list 1, 2. Every reading sorts the counts afresh and erases the names.

| Number read | First case | Second case |
|---|---|---|
| x | 1, 2 | 1, 2 |
| y | 1, 2, 3 | 1, 2, 3 |
| xy | 2, 3, 4 | 2, 3, 4 |
| x²y | 3, 3, 6 | 2, 5, 5 |

The first three readings agree. How can we use the fourth? The program found the following scorecard. It works whenever no count for x or y alone exceeds 5. Each row starts at cell 1. The omitted cell 0 always scores zero.

```text
x      0  0  1  3  2
y      0 -2 -1 -2 -1
xy     0  0  1  1  1  1  2  0 -2  0
x²y    0  2  0  1  0  1  0  1 -1 -1  0 -1  0  3 -1
```

In the fourth row cell 2 scores two points and cell 3 scores zero. Neither example needs a cell past 6. Put cell 0 back and compute the two totals for this row.

```text
At [0,0,2,0,1,0,1] 2 →* 2
Tally [0,0,2,0,1,0,1] [3,3,6] ⇒ₙ 1
Tally [0,0,2,0,1,0,1] [2,5,5] ⇒ₙ 2
```

The first three rows score 0, −3 and 2. Including the fourth gives 0 for the first case and 1 for the second. **The score is zero exactly when x divides y.** The hidden values of y could be 1500 and 1350. Indeed, 1500 = 12 × 125 while 1350 = 12 × 112 + 6.

Why does this work? A prime occurring a times in x and b times in y visits cells a, b, a+b and 2a+b. The program solves for the scores of all cells together. Those four scores must add to zero when a ≤ b and to at least one when a > b. No prime can cancel a shortage at another. We may add by row without tracking any prime across readings.

In SK, use Tally separately for the points earned and the magnitudes of the deductions. Apply P to the total earned as many times as the total deducted, then select the answer with IsZero. Subtracting too early could hit zero and lose a deduction.

When exponents may reach 4, identical readings can already hide different matchings. Divisibility remains decidable through 5. At 6, even the verdicts can disagree.

[Three sharp bounds and the scorecard](../../research/anonymous_powers.md) · [Search and SK replay](../../research/anonymous_powers.py)
