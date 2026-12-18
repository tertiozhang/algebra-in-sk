# Keep the proof, change the iterator

[Code](prime_iterator.py) · [The checked power proof](prime_proof.md) · [The quotient program](prime_witness.md) · [Lesson](../book/en/primes.md#endless-proof)

For a prime p and positive integers a, n and d satisfying $a^n=pd$, compute the integer $a/p$. The **same 22-leaf SK expression** accepts a finite proof of how to build the power, or a program that will keep offering steps. The second execution needs neither p nor n as a numerical input.

## One product rule for a fixed left factor

```text
I = S K K
F = S I (K I)
E = S (K (S F)) (S (K K) F)
E q h →* h I (q I)
Q = [a l r d] Run d a l r
```

Here `Run` is the [289-leaf division loop](prime_witness.md). If $av=pd$, then `Q a l r d` returns `l` applied to $a/p$ if $a\nmid d$ and `r` applied to $d/a=v/p$ otherwise. It does not see v or p. In particular it returns **right** whenever both sides qualify.

The original proof uses the prime product law only at $x=a$. The checker verifies the same erased E with the weaker premise

$$
\forall y,Z.\ (D(a)\to Z)\to(D(y)\to Z)\to D(ay)\to Z.
$$

Here $D(u)$ means $p\mid u$. The checker also verifies each power witness $N_k$ used below. The numerical adapter Q realizes that fixed-left operation on positive inputs by the arithmetic proof of the division loop. Its code is not itself a typed derivation inside the checker.

## The finite execution

`N_k z f` performs $k-1$ iterations of f starting at z. This counts multiplications from a, so the first power needs no steps. Use `E (Q a) N_n d`. When $n=1$, the identity returns d. When $n>1$, the program either returns $a/p$ immediately or hands $d/a$ to the previous stage. In the latter case $a^{n-1}=p(d/a)$, exactly the premise that stage requires. This is a direct induction proving the integer result without assuming that p already divides a.

## The endless execution

```text
Self = S I I
B(f) = S (K f) Self
M = K ([f] Self (B(f)))
M z f →* B(f) B(f) →* f (B(f) B(f))
```

All brackets are standard SK abstraction. The closed term M has 23 leaves. With a free step f the last subterm keeps reproducing itself. In `E (Q a) M d` each expansion offers another application of `Q a I`. Under leftmost outermost reduction the recursive argument is demanded only for a right answer.

For $a\ge2,d>0$, each right answer strictly decreases d by exact division by a. Write $d=a^t b$ where $a\nmid b$. The remaining left answer returns $\gcd(a,b)$. Thus the program terminates even on this broader domain. For the promised prime power put $c=a/p$ using the finite argument. Then $0<c<a$, $c\mid a$ and $d=a^{n-1}c$. There are exactly $n-1$ right answers and one left answer returning c.

The two missing inputs are recoverable under the promise, since $n=t+1$ and $p=a/b$. Given arbitrary positive d and $a\ge2$, a valid completion exists exactly when b divides a and $a/b$ is prime. The program assumes the promise. For example $(a,d)=(4,3)$ has no completion even though the loop returns 1. Inputs with $a=1$ or $d=0$ are outside the terminating domain used here.

## Run it

For $4^3=2\cdot32$, hold E, Q, a and d fixed.

| Iterator h | Result of `E (Q 4) h 32` | Contractions including the reader |
|---|---:|---:|
| $N_1$ | 32 | 167 |
| $N_2$ | 8 | 1,139 |
| $N_3$ | 2 | 1,613 |
| $N_4$ | 2 | 2,357 |
| M | 2 | 2,377 |

For the original statement only $N_3$ supplies the indicated power witness. Using too few iterations leaves a quotient for an intermediate power. Extra iterations give the same answer here because the left branch discards its continuation. **Matching outputs do not make the other iterators proofs of the same premise.** M is an untyped self-application program. The correctness and termination argument for it is external.

`python3 -B research/prime_iterator.py --full` checks 45 triples with $2\le a\le12$, prime $p\mid a$, $1\le n\le9$ and $a^n/p\le160$. For each triple, the reducers try all $N_1,\ldots,N_{n+1}$ and M. They agree on 203 runs totaling 409,014 contractions. This is a finite test of the implementations, separate from the argument for arbitrary powers.

## What if the input promise is missing?

All 1,760 pairs with $2\le a\le12$ and $1\le d\le160$ returned the predicted gcd. Only 45 pairs were consistent with a prime and an exponent. Thus 1,715 normal numerical outputs on this grid did **not** provide evidence for the proposed prime-power application. Run from the repository root. The direct check of possible primes uses $p\le a$ from the finite proof.

```sh
cd research
python3 -B - <<'PY'
from math import gcd
from prime_iterator import M, compute, prime
valid = cost = 0
for a in range(2, 13):
    for d in range(1, 161):
        b = d
        while b % a == 0:
            b //= a
        answer, steps = compute(a, d, M)
        assert answer == gcd(a, b)
        cost += steps
        candidates = []
        for p in range(2, a + 1):
            if not prime(p):
                continue
            power = a
            while power < p*d:
                power *= a
            if power == p*d:
                candidates.append(p)
        if a % b == 0 and prime(a//b):
            assert candidates == [a//b] and answer == b
            valid += 1
        else:
            assert not candidates
assert (valid, cost) == (45, 5789788)
PY
```
