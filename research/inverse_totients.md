# When a product can have a totient that no prime can have

[Try the two examples](https://tertiozhang.github.io/algebra-in-sk/#numbers/inverse-totients) · [Begin with 8](../book/en/natural-numbers.md#which-numbers-have-exactly-eight-coprime-partners) · [Source](inverse_totients.py) · [中文记录](../研究日志.md#inverse-totients)

Let $p=271129$ and let $a$ be a nonnegative integer. The number $2^a p^5+1$ is **always composite**. Yet

$$
\big(\exists n\ge1\colon\ \varphi(n)=2^a p^5\big)\quad\Longleftrightarrow\quad a\ge58.
$$

At $a=58$ there are exactly two choices. Write

$$
Q=(2^{12}p^2+1)(2^{46}p^3+1).
$$

They are $Q$ and $2Q$. At 57 there are none. Why does splitting the exponent 5 solve a problem that adding more factors of 2 to a single prime candidate can never solve?

## Start with all the inverse images of 8

Euler's $\varphi(n)$ counts the integers from 1 to $n$ coprime to $n$, including $\varphi(1)=1$. Each distinct prime $q$ dividing $n$ removes the multiples of $q$. Inclusion and exclusion give

$$
\varphi(n)=n\prod_{q\mid n,\ q\text{ prime}}(1-1/q)
          =\prod_{q^e\parallel n}(q-1)q^{e-1}.
$$

Here $q^e\parallel n$ means $e$ is the exact positive exponent of $q$ in $n$. Fix a target $t\ge1$. Take the divisors $d$ of $t$ and keep the primes $q=d+1$. Process each such prime once. Skip it, or take a whole power $q^e$ whose contribution $c=(q-1)q^{e-1}$ divides the remaining target. The next target is divided by $c$. Recursion ends after the last prime. Ending as soon as the remaining target reaches 1 could miss a factor 2, since $\varphi(2)=1$.

For $t=8$ we need only 2, 3 and 5. The choices without 5 give 16 and 24. With 5 we need an earlier contribution of 2, available from 3, 4 or 6. Multiplication by 5 supplies 15, 20 and 30. For $t=14$ the factor 7 cannot be supplied. A prime with $7\mid q-1$ would have to be 8 or 15. A repeated 7 would also introduce a factor 6.

### One SK program with several interpretations

The host compiler generates one table transformation per prime with a slot for each divisor of $t$. Start with $F[1]=U$ and $F[d]=Z$ elsewhere. Given an input label $x_q$, write the new slots as

$$
F'[d]=F[d]\oplus\bigoplus_{e\ge1,\ c=(q-1)q^{e-1}\mid d}
        (x_q^{\otimes e}\otimes F[d/c]).
$$

The exponent denotes repeated use of the supplied combination operation. Every term on the right reads the old table. The first summand skips the prime. The other summands classify answers by its exact exponent. Unique factorization makes the alternatives disjoint and proves completeness by induction. In particular the update for 2 uses the old slot $d$ twice, once for skipping and once for taking a single 2.

| Desired answer | Merge alternatives | Combine | Z | U | Label for q |
| --- | --- | --- | --- | --- | --- |
| Count | add | multiply | 0 | 1 | 1 |
| Sum | add | multiply | 0 | 1 | q |
| List | concatenate | all pairwise products | empty list | list containing 1 | list containing q |

An excluded prime gets label Z. The count and sum do not require materializing the list. For 8 the three readings yield 5, 105 and the five numbers above. Disabling 5 leaves count 2 and sum 40. The [lesson](../book/en/natural-numbers.md#which-numbers-have-exactly-eight-coprime-partners) gives the actual bracket abstractions. In the experiment `program(t)` is specialized to $t$ but reusable for all its divisors, labels and readings.

This reconstructs established methods. See [Contini, Croot and Shparlinski on inverting the Euler function](https://ecroot.math.gatech.edu/shparlinski_final.pdf) and [Alekseyev on inverse images and power sums](https://cs.uwaterloo.ca/journals/JIS/VOL19/Alekseyev/alek5.pdf#page=2). We use finite tables and functions that consume lists, all compiled to application, S and K.

## A finite SK term supplying divisors forever

The choice of $p$ was deliberate. [Trifonov and Behum, p. 2](https://www.kurims.kyoto-u.ac.jp/EMIS/journals/INTEGERS/papers/a6int2005/a6int2005.pdf#page=2) recall the example $271129$ and the obstruction for $2^a p$. For a broader study of powers see [Filaseta, Finch and Kozek, Theorem 1](https://people.math.sc.edu/filaseta/papers/SierpinskiEtCoPapNew.pdf#page=2).

Search for a fixed proper divisor for each residue of $a$ modulo a proposed period $d$. Any divisor common to $p2^r+1$ and $p2^{r+d}+1$ divides $2^d-1$ by subtraction. Conversely a divisor of both $p2^r+1$ and $2^d-1$ persists along the progression. So examine

$$
g(d,r)=\gcd(2^d-1,p2^r+1).
$$

A single 1 rules out that period. Here are witnesses covering every $1\le d<24$.

| Proposed period d | r with g(d,r) = 1 |
| --- | --- |
| 4, 8, 16, 20 | 2 |
| 12 | 10 |
| 18 | 4 |
| All other d below 24 | 0 |

At 24 the program takes the smallest divisor above 1 in each slot, numbered from 0.

```text
5  3  7  3  5  3  13  3  5  3  241  3
5  3  7  3  5  3  13  3  5  3   17  3
```

Each entry is smaller than $p$ and divides $2^{24}-1$. This proves minimality for periodic schedules returning one divisor per exponent for this $p$. It gives no lower bound on the size of a general SK program.

The compiler nests 24 pairs in order with the tail `g g` after the final 3. The dots below abbreviate those intervening pairs. A numeral applies its first input repeatedly to its second.

```text
Pair  := [x y h] h x y
Tail  := [t] t 0
Loop  := [g] Pair 5 (Pair 3 (Pair 7 (... (Pair 17 (Pair 3 (g g))) ...)))
Wheel := Loop Loop
Mark  := [b a] a (b Tail) Wheel K
```

Here $0=K\,I$ selects the second part and $K$ selects the first. No full normal form of the stream is needed. The observer advances $a$ times by $b$ cells and selects the head. For example `Mark 1 10` and `Mark 5 2` both read 241.

Why does a stride of $b$ work? Whenever $b$ is positive and coprime to 6, it is odd and $b^2\equiv1\pmod{24}$ by reduction modulo 8 and 3. For the divisor $v$ returned at position $ab$,

$$
p\,2^{ab}\equiv-1\pmod v
\quad\Longrightarrow\quad
p^b2^{ab^2}\equiv-1\pmod v
\quad\Longrightarrow\quad
p^b2^a\equiv-1\pmod v.
$$

Thus the same term certifies compositeness for an unbounded family of powers, including 1 and 5. In fact the least common multiple of the entries is 5592405. Every positive integer congruent to 271129 modulo 5592405 has the very same divisors at the same positions, all proper. This assertion does not transfer the *minimality* of the period.

## Why five must split into two and three

Now take any **prime** $p\equiv271129\pmod{5592405}$. Define $A_p(b)$ to be the least nonnegative $a$ for which $2^a p^b$ occurs as a totient. Set it to infinity if there is no such $a$. For every prime in this class we have

$$
A_p(1)=\infty,\qquad A_p(5)=A_p(2)+A_p(3)
$$

with infinity absorbing under addition. If the second threshold is finite, exactly two numbers attain it.

To prove this, suppose $\varphi(n)=2^a p^b$ with $b>0$.

1. We have $p\equiv1\pmod3$. If $p$ divided $n$, the factor $p-1$ would introduce a 3, impossible. Any other odd prime $q$ can occur at most once, since $q^2\mid n$ would imply $q\mid\varphi(n)$.
2. Every odd prime divisor $q$ must satisfy $q-1=2^i p^j$ with $i\ge1$ and $j\ge0$. The positive $j$ values must add to $b$. The corresponding $i$ values add to at most $a$. Adding an odd prime with $j=0$ increases $a$ without helping with $b$. Either 1 or 2 can be the even part at no cost. The factor $2^e$ for $e>1$ adds $e-1$ to $a$.
3. The cycle rules out $j=1$ and $j=5$ at every exponent. Hence $b=1$ is impossible, and 2 and 3 each require a single positive contribution. To reach 5 the only partition left is $2+3$. The two cheapest primes for these two parts are automatically distinct by unique factorization of $q-1$. Either part missing makes 5 impossible.
4. At a finite minimum the two primes are uniquely determined by the two least exponents. Their product $Q$ and $2Q$ are the only choices. For $a>A_p(5)$, multiplying $Q$ by $2^{a-A_p(5)+1}$ supplies the extra factors. This proves existence at every higher exponent.

The same reasoning for 4 permits either one prime contributing 4, or **two distinct** primes contributing 2 each. Reusing the cheapest prime would give the wrong totient.

## Exact thresholds for 271129

Trial division through 520 certifies $p$. Inspect all 290 candidates $q=2^i p^j+1$ with $1\le i\le58$ and $1\le j\le5$. Only four are prime.

| Copies j of p in q−1 | Factors i of 2 in q−1 | q |
| --- | --- | --- |
| 2 | 12 | 301100788289537 |
| 2 | 44 | 1293218038503376899014657 |
| 3 | 46 | 1402515654245528301011778666497 |
| 4 | 40 | 5941604169061497542578477157318657 |

For 286 cases $2^{q-1}\not\equiv1\pmod q$, proving compositeness. For each remaining $q$, the code checks $3^{q-1}\equiv1\pmod q$ and

$$
\gcd(3^{(q-1)/r}-1,q)=1\quad(r=2,p).
$$

Thus modulo every prime divisor of $q$ the order of 3 divides $q-1$ but divides neither quotient. The only prime factors of $q-1$ are 2 and $p$, so the order must be $q-1$. Each prime divisor of $q$ is therefore at least $q$. This proves primality. A candidate passing neither test would stop the experiment as unclassified.

Reuse the table compiler with slots 0 through 5. Start with the singleton list containing 0 in slot 0. For each certified pair $(j,i)$, merge the old list in slot $b$ with the list from slot $b-j$ after adding $i$ to every entry. Omit the latter when $b<j$. In SK this changes the list combination from `Cross B` to `Cross Add`. It enforces single use and keeps all alternatives.

| b | Sums from these four primes alone | First possible a |
| --- | --- | --- |
| 1 | none | never, by the cycle |
| 2 | 12, 44 | 12 |
| 3 | 46 | 46 |
| 4 | 40, 56 | 40 |
| 5 | 58, 90 | 58 |

A prime outside the scanned rectangle cannot improve or tie any of these finite minima. The 90 is one attainable sum from the four primes. The search makes no completeness claim about the full list at 90. A useful check is the dip from 46 to 40. Adding a copy of $p$ can make a new prime available.

### Check again with whole prime powers

We can check all 295 displayed targets together without using the minimum-cost argument. They all divide $T=2^{58}p^5$. To the four certified primes add 2 and every prime of the form $2^i+1$ for $1\le i\le58$. Here $i$ must be a power of two, since an odd factor greater than one would make $2^i+1$ factor as a sum of odd powers. For $i=0$ and positive $j$, the candidate $p^j+1$ is even and greater than 2. This exhausts the possible primes.

Use the following check with `research/` on the Python import path. It shares the primality decisions and uses full powers for *every* prime. The entry for $d$ contains all numbers with totient $d$ using the primes seen so far. No separate rule for the two minimizers is used to build the lists.

```python
from inverse_totients import P, prime, offers, costs

T = 2**58 * P**5
primes = [2] + [2**i+1 for i in (1, 2, 4, 8, 16, 32) if prime(2**i+1)]
primes += [2**i * P**j+1 for j,i in offers()]
records = {1: [1]}
for q in primes:
    new = {}
    for d, xs in records.items():
        for c, e in [(1, 0), *costs(T//d, q)]:
            new.setdefault(d*c, []).extend(x*q**e for x in xs)
    records = new

for b, first in enumerate((None, 12, 46, 40, 58), 1):
    for a in range(59):
        xs = records.get(2**a * P**b, [])
        assert bool(xs) == (first is not None and a >= first)
        if a == first:
            x, y = sorted(xs)
            assert x % 2 == 1 and y == 2*x
Q = (2**12 * P**2+1) * (2**46 * P**3+1)
assert sorted(records[T]) == [Q, 2*Q]
```

## Reproduction and scope

Run `python3 -B research/inverse_totients.py` from the repository root. The arithmetic argument and the choice of example are human directed. Python builds the tables, finds the cycle, proves the individual prime decisions and reconstructs witnesses. Closed SK terms carry out the updates, combine the costs and read the stream. The general proofs above use ordinary mathematics.

- For every $t$ from 1 to 400 the memoized inverse search agrees with an independent sieve up to 320000, giving 790 preimages in total. The bound follows by multiplying $\varphi(q^e)^2/q^e=q^{e-2}(q-1)^2$, at least 1 except for $2^1$, where it is $1/2$. Therefore $n\le2\varphi(n)^2$. Direct gcd counts check the sieve through 500.
- The program checks every shorter period and all eight invertible strides modulo 24 at all 24 offsets. It compares the six SK cost lists with all 16 subsets of the four primes.
- Two reducers compare every contraction for 100 small readings, 50 stream readings and six cost lists. The maximum is 29541 steps under a 500000-step cutoff. A cutoff would leave the reading unknown. Numerals are observed on fresh symbols, lists by consuming their entries, with sorting only for comparison.
- Run `node research/check_symbols.js` to compare the exported SK terms on all 140 combinations of displayed targets and allowed primes, all unfiltered divisor cells and all 295 large settings. Large products use exact integers in the browser.

These are reconstructions and example-specific deductions. No priority claim is made.
