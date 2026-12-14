# Halving a missing divisor sum

[Run six examples](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-halves) · [Code](divisor_halves.py) · [First lesson](../book/en/natural-numbers.md#divisor-halves)

There is no way to take 4 from the proper divisors of 70, but moving
just 2 from them to the side containing 70 gives a perfect balance.
For one family we can count **all** such partitions from a single
remainder and a quotient, once we know that the full excess is missing.

## From balance to a subset

A Zumkeller partition divides all positive divisors into two sets of
equal sum. Count it once by marking the side containing $n$. Write
$\sigma(n)$ for the sum of all the divisors and $\Delta=\sigma(n)-2n$.
That side has the form $\{n\}\cup A$, where $A$ is a subset of the
proper divisors. We need

$$
n+\sum A=n+\Delta-\sum A,\qquad\text{so}\qquad \sum A=\Delta/2.
$$

This is [Bhaskara Rao and Peng, Fact 3](https://arxiv.org/pdf/0912.0052#page=3).
Recording the actual subset gives a bijection, including the empty
choice when $\Delta=0$. A negative or odd excess rules out a split.

Take $n=2^k p q$ with $k\ge1$ and distinct odd primes $p<q$. Write
$M=2^{k+1}-1$. The excess is even since
$\sigma(n)=M(p+1)(q+1)$. There is a quick sufficient condition.
If $p\le M$, first split the divisors of $2^k p$. Its excess is $M-p$.
Next to $2^k p$ put the powers of two summing to $(M-p)/2$. This is
possible since the powers from $1$ to $2^k$ make every sum through $M$.
Add a copy of each side multiplied by $q$ to that same side. The two
copies are disjoint from the original divisors and cover everything
that was missing.

Now assume $p>M$ and $\Delta>0$. Call $t$ a **gap** if no subset of
distinct proper divisors sums to $t$. The special case where $\Delta$
is a gap means $n$ is weird, since taking complements exchanges
sums of $\Delta$ and $n$.

## The count

For **any positive even gap** $t\le\Delta$, the number of subsets
of proper divisors of sum $t/2$ is

$$
\begin{cases}
1+\lfloor t/(2q)\rfloor & \text{if } t\bmod p \text{ is even},\\
0 & \text{if } t\bmod p \text{ is odd}.
\end{cases}
$$

Only $t=\Delta$ counts partitions of all the divisors into equal sums.
The other gaps give a statement about subset sums.

**Proof.** We have
$\Delta=M(M+1)-(p-M)(q-M)$. If $p\ge 2M$, then $q-M\ge M+1$
and the excess could not be positive. Thus $p<2M$, and
$\Delta<M(M+1)<Mp<pq$.

For any target $0\le u\le\Delta$ the divisors containing both primes
are too large. The remaining three disjoint lists consist of powers of
two times $1,p,q$. Each coefficient from $0$ through $M$ has exactly
one expansion using its list. So a subset is the same thing as a triple

$$
u=c+bp+jq,\qquad 0\le c,b,j\le M.
$$

For each $0\le j\le\lfloor u/q\rfloor$, division of $u-jq$ by $p$
fixes $b$ and $c$ uniquely, since $M<p$. Both $b$ and $j$ are below
$M$ by the bound on $u$. We need only check $c\le M$.

Set $r_i=(t-iq)\bmod p$ for $0\le i\le\lfloor t/q\rfloor$. The gap
hypothesis puts every $r_i$ in the interval $[M+1,p-1]$. Its width
is less than $p/2$. All successive differences are congruent to $-q$
modulo $p$ and lie strictly between $-p/2$ and $p/2$. Hence they are
the same integer. In particular **all the even-indexed remainders
have the parity of $r_0$**, including when only $r_0$ is available.

For the half target take any $0\le j\le\lfloor t/(2q)\rfloor$. The
remainder $c$ of $t/2-jq$ upon division by $p$ satisfies

$$
2c=r_{2j}\quad\text{or}\quad 2c=r_{2j}+p.
$$

Since $p$ is odd, an even $r_{2j}$ forces the first case, giving
$c<p/2<M$. An odd one forces the second, giving $c>M$.
Thus either every allowed $j$ gives exactly one subset, or none do.
This proves the formula.

**Why the hypothesis matters.** At $3496=2^3\cdot19\cdot23$, $M=15$
and $\Delta=208$. We can make 208 as $14+9\cdot19+23$ using the
three lists. At 104 the five remainders are $9,5,1,16,12$. Exactly
four fit. A parity rule applied without the gap check would predict
five. For existence alone, the [first-exit test](weird_numbers.md#a-decision-without-trying-every-subset)
can still be applied to $\Delta/2$ in this range, even when $\Delta$
is attainable.

## How many halvings?

Let $v_2(x)$ count how many times a positive integer is divisible by 2.
Starting at a positive even gap $t\le\Delta$, put $g=p-(t\bmod p)$.
If $g$ is odd the first half is attainable. If $g$ is even the first
half is a gap with remainder $p-g/2$, so its new distance to $p$ is
$g/2$. It follows by induction that the first attainable integer half,
quarter, eighth and so on occurs at depth $1+v_2(g)$, provided this is
at most $v_2(t)$. Otherwise every integer obtained by successive
halving is a gap. The count at the first hit is $1+\lfloor u/q\rfloor$
for that first attainable target $u$.

For $73616=2^4\cdot43\cdot107$ we have $M=31$, $\Delta=80$ and
$g=43-37=6$. Neither 80 nor 40 can be made. The first hit is 20,
from $4+16$. This last representation does not split the divisors
of 73616 equally.

## SK realization

Reuse [the remainder](number_remainder.py), [quotient](number_division.py),
[clock flip](clock_bit.py) and [gap test](weird_numbers.py).
Brackets denote elimination of variables by SK abstraction. All numbers
are Church numerals. The symbol `S K` below selects the second argument.

```text
I := S K K           B := S (K S) K       N := S B
0 := K I             1 := I               2 := N 1
Flip := [x] x (S K) K
Gate := [r j] r Flip K (N j) 0
Count := [p q t] Gate (Rem t p) (DivMod t (B 2 q) K)
```

The remainder acts directly as an iterator on two selectors. An even
number of flips selects the successor of the quotient. An odd number
selects zero. The host supplies the primes, $M$ and the excess, checks
the domain and asks the previous SK term `Test M p q t` about the
full sum first. When that sum is attainable the shortcut is withheld.
The selector inside `Count` needs no host decoding of the remainder.

For $4486208=2^6\cdot191\cdot367$, $M=127$ and $t=896$. The full
remainders are $132,147,162$, all too large. Their even-indexed
entries halve to 66 and 81. The two choices give

$$
448=66+2\cdot191=81+367.
$$

Thus the companions of $n$ are either $\{2,64,382\}$ or
$\{1,16,64,367\}$. Each complement supplies the other side.

## Checks and provenance

Run `python3 -B research/divisor_halves.py` at the repository root.

- On 129 triples with $k\le4$, $p>M$ and positive excess, independent
  subset counting checks **all 816** positive even gaps through the
  excess. Of these, 719 reach a representable integer by halving.
- For the 450 weird numbers in this family through $k=10$, a separate
  loop over all $j$ gives 296 with a split, including 52 with multiple
  splits, and 154 without one. These are counts in a bounded family.
- For six displayed numbers, trial division and subset counting check
  the answers and both sides. Twenty SK calls include the full-sum
  tests, the gate and the count down to the first hit. The maximum
  was 484,819 contractions. Exhaustion at 500,000 would be unknown.
  The four splits of 3496 come from ordinary enumeration.

The family and complement argument follow
[Iannucci](https://arxiv.org/pdf/1504.02761#page=2).
The constant-difference observation is also used in
[Yi Yu's preprint](https://doi.org/10.5281/zenodo.24721868).
[OEIS A337740](https://oeis.org/A337740) already lists 73616 as a
weird number with even divisor sum and no equal split. Here the
parity and repeated-halving arguments are mathematical deductions.
The SK terms were built by hand to compute their consequences.
The tests are finite, and no priority claim is made.
