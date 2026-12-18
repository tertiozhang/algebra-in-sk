# Four positions suffice. Three cannot.

[Interactive SK wheel](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-checksum) · [Program](prime_checksum.py) · [Complete partner lists](prime_partners.md) · [Extension through ten million](prime_census.md) · [Lesson](../book/en/primes.md#four-positions)

Given a positive integer n, someone has supplied the **set** of primes dividing $z=n(n+1)$. We can also read its prime factors with repetitions once in any order. What is the smallest extra memory that lets us answer “is n a prime up to two million?” The input n itself is unbounded.

Allow a deterministic transition for each prime and a final decision based on the supplied set and the final state. We exclude storage of the set, the fixed reference table and the cost of factoring. A free clock, a position index, separate length information or access to n would change the problem. **Exactly four reachable states are necessary and sufficient.** The upper bound uses an existing computer-assisted census. The lower bound needs only four small numbers. It even permits choosing the transitions after seeing the set.

## A weighted sum with just two exceptions

Start at zero and go around a wheel of size four. Each factor 2 advances two places. An 11 does nothing. Every other prime advances one. If $\Omega$ counts factors with repetitions, the final position is

$$
C(z)=\Omega(z)+v_2(z)-v_{11}(z)\pmod 4.
$$

Accept if and only if **both** the set and the position agree with those of a single target prime. An unseen set is an immediate no. This is a lookup problem with additional information, not a primality test from the score alone.

For instance 5 gives $30=2\cdot3\cdot5$ and ends at 0. The composite 80 gives $6480=2^4\cdot3^4\cdot5$ and ends at 1. They share their set. The [partner census](prime_partners.md#extension-through-two-million) lists every mixed case. The program verifies all 21 prime–composite pairs. It also checks the shared set of 2, 3 and 8, where two different positions are accepted. Outside mixed sets the decision already follows from the supplied set.

We searched for weight changes in order of increasing number of exceptions to a default weight of one. A column where every exponent difference is zero cannot help. The first successful level is two exceptions. The only solutions change the weight at 2 to two and the weight at 11 to zero or three. We chose zero. Just counting all factors modulo a fixed integer works first at modulus seven. The earlier [seven parity questions](prime_partners.md#seven-extra-parity-questions) minimized the number of separately named coordinates. Here we allow their contributions to be combined.

## A small finite impossibility proof

5, 9, 15 and 80 all have the same set of primes. Feed in a 5 first and rename the resulting state 0. Write A for multiplying by 2 and B for multiplying by 3.

| n | Remaining inputs in one allowed order | Required | Pairs of functions left |
|---:|---|---|---:|
| 5 | AB and BA | yes for both | 729 |
| 9 | ABB | no | 210 |
| 15 | AAABA | no | 54 |
| 80 | ABBAABBA | no | 0 |

On three named states there are $3^3=27$ maps per letter, including constant maps. For each pair, remember the two states reached by AB and BA. Discard it as soon as any required no word reaches either. The program checks all $27^2$ pairs. A contradiction on these few orders suffices since every order is required to work. The two maps need not commute. Unreachable dummy states cover smaller machines too.

This lower bound works for **every prime bound at least 5**. For every bound from 5 through two million the same four-state score still works with the reference table restricted to that bound. Indeed two different odd primes cannot share a set since each is the largest prime in its own set. The only two primes sharing one are 2 and 3, which are both included. For bounds 3 and 4 just the parity at 3 separates them from 8. For bound 2 take the parity of the total count of 2 and 3. These smaller bounds require two states since the set alone fails.

## Where the rule breaks

The score was chosen on the finite census. We then tested the [known parametric construction](prime_partners.md#a-useful-source-of-examples) with $t=2^{37}+1$.

$$
p=t(t+1)-1=18889465931890897715201,\qquad
n=tp-1=2596148429342971677991712243843072 .
$$

Here $n=(t-1)(t+1)^2$ is composite. To verify p, factor $p-1=2^{37}5^2\cdot35573\cdot154543$. Trial division checks these factors. Direct modular powering gives $3^{p-1}=1\bmod p$ and $\gcd(3^{(p-1)/q}-1,p)=1$ for each listed q. Thus 3 has order $p-1$ modulo p. Its powers exhaust the nonzero residues, all units, which proves primality.

$$
\frac{n(n+1)}{p(p+1)}=t^2-1=2^{38}\cdot17\cdot241\cdot433\cdot38737.
$$

All these primes already divide $p+1$. The total factor count increases by 42 and the weighted sum by 80. So **both** the unweighted seven-position rule and the chosen four-position rule collide. Both two-exception rules fail since 11 is absent from the change. The seven separate parity tests still distinguish this example at 17. A search allowing three exceptions finds 20 assignments passing the original pairs and this additional pair. One changes the weight of 17 to three. This repairs these particular cases only. We do not assert this is the first failure, or that every four-state machine fails on larger primes.

## SK execution

Define $I=S K K$, $H_0=I$, $H_{j+1}=K H_j$. Position r is $H_{3-r}$, initially $H_3$. The three updates are

```text
Stay = I
One  = [x] x H₃
Two  = [x] x H₃ H₃
```

Brackets expand to pure SK. Each application to $H_3$ removes one K or resets I to $H_3$. The host supplies the factor list and selects an action for each label. The wheel is never decoded between factors. The final [selector](prime_staircase.py) supplies four delayed yes/no values determined by the set. Its result applied to two fresh symbols must reduce to the expected one. The graph displays positions, allowing the reader to compare the two calculations.

Run `python3 -B research/prime_checksum.py`. The program replays the 37 inputs in the mixed sets in increasing and decreasing factor order, giving 74 decisions and 4,570 contractions. It also checks all 12 transitions and reduces both long products of the counterexample to the same normal form. The transition law proves order independence. The external support census uses the two earlier searches. The browser runs the displayed SK terms, including the collision. No finite search is used to infer that a score works at arbitrary prime bounds.
