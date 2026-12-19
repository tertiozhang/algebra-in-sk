# One more condition can save an arbitrarily large factor in states

[Lesson 53](../book/en/primes.md#sieve-states) · [Compare reading orders](https://tertiozhang.github.io/algebra-in-sk/#numbers/sieve-states) · [Experiment](sieve_states.py)

Check that none of the numbers $n+h$ for $h$ in a finite set $H$ is divisible by 2 or 7. How many states must a deterministic machine remember as it reads the binary digits of $n$?

| Offsets $H$ | High bit first | Low bit first |
|---|---|---|
| 0 | 13 | 9 |
| 0, 2 | 12 | 23 |
| 0, 2, 4 | 11 | 23 |
| 0, 2, 6 | 11 | 9 |
| 0, 2, 8 | 11 | 23 |
| 0, 2, 10 | 11 | 9 |
| 0, 2, 12 | 11 | 23 |

The entries are exact minima over all deterministic finite automata for the given reading order, including start and rejection states. The two orders recognize the same set of numbers. The direction requiring fewer states switches twice in the first four rows. At $n=29$ the pair 29, 31 passes, but adding 35 makes the test fail. The stronger requirement also makes the low-bit machine smaller.

This is a special case of periodic sets in numeration systems. For related theory see [Marsault on least-significant-digit-first automata](https://lmcs.episciences.org/5656/pdf). We derive the counts and the family below directly and make no priority claim. State counts measure distinguishable histories. They do not measure SK source length, reduction steps or the size of a transition table.

## Exact formula

Let $M$ be a product of distinct odd primes and $H$ a nonempty finite set of nonnegative even offsets. Test $\gcd(n+h,2M)=1$ for every $h\in H$. All binary strings are allowed, including padding at the high end. The empty string represents zero. For each prime $p$ dividing $M$ let $H_p$ be the set of offsets modulo $p$. If any $H_p$ covers all residues, the machine always rejects and needs one state.

Otherwise put

$$
C=\prod_{p\mid M}(p-|H_p|).
$$

Let $d$ be the smallest positive integer for which $2^dH_p$ is a translate of $H_p$ for every $p$ dividing $M$. Translations may differ across primes. Such a $d$ exists since multiplication by 2 permutes the residues. Then

$$
\boxed{\text{high first}=M+C,\qquad \text{low first}=Md+2.}
$$

To count states, identify two histories precisely when every possible continuation gives the same final answer. Distinguishable histories cannot use the same state. Conversely a machine can store the continuation behavior itself, since appending one digit updates that behavior unambiguously.

Let $A$ be the allowed residues modulo $M$ before testing parity. By the Chinese remainder theorem, $A$ is the product of the complements of $-H_p$, so $|A|=C$. Only translation by zero preserves $A$. In a prime coordinate any nonzero translation cycles through every residue and cannot preserve a proper nonempty subset. The same theorem gives a second useful fact. Multiplying $A$ by $2^j$ produces a translate of $A$ exactly when each $2^j H_p$ is a translate of $H_p$. This follows by taking complements and negating in each coordinate.

### High bit first

A prefix with value $v$ followed by $r$ digits of value $t$ gives $2^r v+t$. For $r>0$ parity depends only on $t$. Thus $v\bmod M$ suffices for all nonempty continuations. Different residues must be separated. For any fixed $2^r\ge 2M$, the two shifted allowed sets differ because $2^r$ is invertible modulo $M$. Choose an odd $t$ representing a residue in their difference.

The empty continuation also tests the current parity. For each of the $C$ allowed residues there are two distinguishable prefixes, one odd and one even. For all other residues both parities currently reject. This gives $2C+(M-C)$.

### Low bit first

After reading $r>0$ low digits with value $v$, the unseen part $t$ gives $v+2^r t$. An even $v$ rejects forever. For an odd $v$, the machine needs exactly the set of allowed continuations modulo $M$,

$$
2^{-r}(A-v).
$$

For fixed $r$ these are translates of one pattern. There are exactly $d$ different patterns up to translation as $r$ varies, since doubling acts as a permutation on translation classes. Each pattern has $M$ distinct shifts. Every shift occurs by choosing $r$ sufficiently large in the desired class and an odd $v<2^r$ of the desired residue. Distinct sets are separated by a continuation in their difference.

Add the permanent rejection state and the initial state. The initial test still depends on parity, so it differs from every nonempty-prefix test that depends only on the residue modulo odd $M$. This proves $Md+2$.

## An unbounded saving from one added offset

Choose any odd prime $r$ and a prime divisor $p$ of $2^r-1$. The order of 2 modulo $p$ is $r$ because it divides $r$ and cannot be 1. Hence $p>r$. Use the two divisors 2 and $p$, and form

$$
H=\{2(2^i-1):0\le i<r\},\qquad H'=H\setminus\{2(2^{r-1}-1)\}.
$$

The $r$ residues in $H$ are distinct. Modulo $p$, adding 2 to the entire set gives one orbit under doubling. Thus $d(H)=1$. The period for $H'$ divides the prime $r$. If it were 1, we would have $2H'=H'+c$ for some $c$. Subtracting $c$ from $H'$ gives a set invariant under doubling. Its size would be $r-1$. This is impossible because zero is the only fixed point and every other orbit has size $r$.

Consequently adding the one missing offset changes the low-first minimum from $pr+2$ to $p+2$. Their ratio exceeds $r/2$ and is unbounded. Both sieves admit infinitely many inputs. The high-first count drops by exactly one, from $2p-r+1$ to $2p-r$.

| $r$ | $p$ | High first | Low first |
|---|---|---|---|
| 3 | 7 | 12 → 11 | 23 → 9 |
| 5 | 31 | 58 → 57 | 157 → 33 |
| 7 | 127 | 248 → 247 | 891 → 129 |
| 11 | 23 | 36 → 35 | 255 → 25 |

These four rows can be checked by constructing and minimizing the machines without using the count formula. Run from `research/`.

```python
from sieve_states import machine, period

for r,p in [(3,7),(5,31),(7,127),(11,23)]:
    full = tuple(2*(2**i-1) for i in range(r))
    for h in (full[:-1],full):
        counts = tuple(len(machine((p,),h,low)[0]) for low in (False,True))
        assert counts == period((p,),h)[:2]
        print(r,p,counts)
```

## Seven positions for the lesson

For $H=\{0,2,6\}$ and $p=7$, the permitted residues of $n$ are $2,3,4,6$. Equivalently $n+5$ must lie in $D=\{0,1,2,4\}$ modulo 7. Doubling preserves $D$.

Store a position $j$ meaning that the remaining number $t$ must satisfy $t+j\in D$ modulo 7. Initially $j=5$, with parity still to check. If $t=2u+b$, the new position is $4(j+b)\bmod 7$ since $2\cdot4\equiv1$ and halving preserves $D$. A first digit 0 fails parity, and a first digit 1 sends us to $4(5+1)\equiv3$. At the end $t=0$, so accept exactly the four positions in $D$. The [lesson](../book/en/primes.md#sieve-states) writes these transitions with seven selectors. The machine generated by minimization can use different state numbers.

## Why a finite sieve cannot settle primality

Even a perfect implementation of a fixed sieve accepts composites. There is also a stronger obstruction for arbitrary finite automata. See [Hartmanis and Shank, On the Recognition of Primes by Automata](https://ecommons.cornell.edu/entities/publication/a065595f-9181-4c54-833f-dd743aff69e3) for a more general result.

Suppose a high-first finite machine accepts infinitely many primes and no composites. Choose an accepted odd prime $P$ whose binary word is longer than the state count. Some nonempty block returns to the same state, so inserting any number of additional copies preserves acceptance. A block of length $b$ and value $v$ acts on the numeric prefix by $x\mapsto 2^b x+v$. Modulo $P$ this affine map raised to $P(P-1)$ iterations is the identity. If $2^b=1$ modulo $P$, $P$ translations cancel. Otherwise translating the fixed point to zero reduces the map to multiplication, and Fermat's little theorem applies.

Insert that many extra copies. The longer canonical binary word is a larger multiple of $P$, yet still accepted. Reversing a finite machine by the preimage construction below covers the other reading order too. This argument limits finite-state readers. Unrestricted SK programs can use unbounded memory.

## What was run

Run `python3 -B research/sieve_states.py`. Python builds the high-first remainder machine. For the opposite direction it starts with the accepting set and takes its preimage under each input transition, retaining every reachable subset. At the end it tests whether the initial state lies in the subset. This reverses the input because each new preimage prepends one transition to the previously tested word. Repeated refinement by acceptance and the two successor classes gives the minimal machines.

For the seven examples at the top, both directions compile to pure SK using [branch selectors](prime_links.md#comparing-arbitrarily-large-endpoints-in-sk). The 14 machines have 199 states in total. Each of 398 transitions is reduced with a free continuation and compared with the exact expected state term. All 199 final outputs are checked too. Induction on the remaining digits extends those local checks to any word. There are 66 additional numeric inputs per machine. The budget is 20,000 steps per local equation and two million per complete test. Budget exhaustion is unknown.

The program also compares the formulas with minimization for every nonempty offset subset modulo 7 and selected larger systems. `pump` checks all block positions on eleven small primes. The choice of sieves, the state bounds, the unbounded family and the proof about primes are external mathematics. The SK terms execute the compiled sieves. The browser reports the SK result alongside a separate transition trace and checks both against direct arithmetic.
