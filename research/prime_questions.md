# Which prime should we ask next?

[Try a decision tree](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-questions) · [Python and SK](prime_questions.py) · [First lesson](../book/en/natural-numbers.md#prime-questions)

We know the exact set $R$ of primes dividing $n(n+1)$ for a positive integer $n$. We can ask whether a named prime occurs an odd or even number of times in the product. A query costs one, independent of the cost of answering it. All decisions must be exact. We minimize the **worst case** over all possible $n$ with this support, with no upper bound on $n$.

## A separation you can play

For $R=\{2,3,5,7\}$ these are **all** the possibilities. A 1 denotes an odd exponent.

| n | 2 | 3 | 5 | 7 |
|---:|---:|---:|---:|---:|
| 14 | 1 | 1 | 1 | 1 |
| 20 | 0 | 1 | 1 | 1 |
| 35 | 0 | 0 | 1 | 1 |
| 125 | 1 | 0 | 1 | 1 |
| 224 | 1 | 0 | 0 | 1 |
| 2400 | 1 | 1 | 0 | 0 |
| 4374 | 1 | 1 | 0 | 1 |

Four pairs differ in just one column each. Compare 14 with 20, 125 and 4374, then compare 2400 with 4374. A fixed list must contain every column. An adaptive tree needs three questions, optimal since two binary answers distinguish at most four candidates.

Write $Q_p(x,y)$ for applying the answer at p to the odd branch x and the even branch y. The leaves below name output **slots**, so large integers cost no more than small ones to select.

```text
Q3(Q5(Q2(14,20), Q7(4374,2400)), Q2(Q5(125,224),35))
```

Odd supplies $K$, even supplies $K\,I$, with $I=S\,K\,K$. The source abstracts the input variables and supplies closed selectors for the seven leaves. The resulting program has 173 S/K leaves. Applied to the parity inputs and seven distinct free output symbols, it takes 78, 78, 66, 67, 67, 71 and 71 leftmost outermost contractions respectively in table order. Unasked inputs stay free in these tests. In the browser we can also reduce **before** answering. The head variable of the open result identifies the next question. The candidate filter in the display does not control the SK computation.

## Why primality is different

If n is an odd prime then $n=\max R$ since $n+1$ is even and its prime divisors are smaller. Except for $R=\{2,3\}$ there is at most one prime input. If there is one, follow it through any correct adaptive tree. The questions on that path already separate it from every composite, since a composite agreeing on all of them would reach the same leaf. Asking this fixed list never costs more in the worst case. If there is no prime, no question is needed.

The exceptional class is exactly $2,3,8$ by the enumeration below. Asking about 3 separates the two primes from 8. Thus adaptation can never improve the optimal worst-case query count for **primality with R given**, for any attainable R. This says nothing about average cost. In $R=\{2,3,5\}$, 5 differs from 15, 9 and 24 only at 2, 3 and 5 respectively. All three questions are needed in the worst case, yet an even exponent of 2 rules out 5 immediately.

## Why the lists end

This is a reconstruction of smooth-neighbor mathematics in the tradition of Størmer and Lehmer. For the key lemma and historical references see [the three-state proof](prime_decode.md). [Najman, p. 1](https://web.math.pmf.unizg.hr/~fnajman/smooth.pdf#page=1) reports Lehmer's 869 solutions through 41. The prefix counts are compared with [OEIS A002071](https://oeis.org/A002071). The project adds a question about which observations to make, its bounded computations and SK decision programs. There is no priority claim.

Take a finite alphabet A of allowed primes. Split $n(n+1)=d y^2$ with $d$ squarefree. Here $d>1$ because the product lies strictly between consecutive squares. For each nonempty subset of A, set d to its product and solve

$$
x^2-4d y^2=1,\qquad n=(x-1)/2.
$$

All positive solutions are powers of the fundamental unit $u=x_1+y_1\sqrt{4d}$. The continued fraction of $\sqrt{4d}$ gives the first solution at the end of its first period, since the negative Pell equation is impossible modulo 4. Write $u^j=x_j+y_j\sqrt{4d}$. The recurrence $U_0=0$, $U_1=1$, $U_{i+1}=2x_1U_i-U_{i-1}$ gives $y_j=y_1U_j$. More generally $y_k$ divides $y_{k\ell}$. A prime outside A can never be removed by taking a further power.

* Start at index 1 if $y_1$ has no prime outside A. For each $p\in A$ outside $2dy_1$, find the first positive index $r_p$ with $U_{r_p}=0\bmod p$. The indices giving zero are precisely its multiples. Indeed modulo p in the quadratic splitting field, $U_j=0$ iff $u^{2j}=1$, since the two roots are distinct inverses. Frobenius fixes or exchanges them, so $r_p$ divides $(p-1)/2$ or $(p+1)/2$ respectively. The implementation can just step the recurrence for these small primes.
* From an accepted index k try an extension by a prime factor $\ell$. A new prime must occur in $y_{k\ell}$ outside $2dy_k$. Apply the Størmer lemma to $x_k+\sqrt{4d y_k^2}$ raised to $\ell$. For that new p we have $r_p\mid k\ell$ but $r_p\nmid k$, so $\ell=r_p/\gcd(r_p,k)$. These are the only extensions we need to test.
* Take factors in nondecreasing order. Each step adds at least one prime. Every admissible final index has admissible intermediate divisors. This exhausts the search without a bound on n. Record the actual support of $d y_k$ and group the answers.

The fundamental denominator can be huge. For $M=(\prod_{p\in A}p)^c$ we represent $z<M$ exactly and larger z by $M+(z\bmod M)$. This commutes with addition and multiplication of nonnegative integers, including multiplication by zero. If $y\ge M$ but no $p^c$ divides y, y cannot be A-smooth. Otherwise double c and repeat if exact recovery is still needed. The continued-fraction state determining the period stays exact. These are integer calculations outside SK.

## Measurements and verification

Within a group, each parity vector is distinct by the [three-state theorem](prime_decode.md). For fixed questions we search increasing subset sizes until every pair of differently labelled rows differs somewhere in the subset. For adaptive questions memoize the surviving row set. Stop at a constant label, otherwise minimize one plus the larger of the two child costs over columns that split the set.

| Allowed primes | Pairs | Exact supports | Singleton groups | Groups where adapting helps recovery | Groups mixing prime and nonprime |
|---|---:|---:|---:|---:|---:|
| through 41 | 869 | 632 | 470 | 7 | 6 |
| through 61 | 3,106 | 2,726 | 2,430 | 8 | 6 |

Through 61, six groups improve from three fixed queries to two adaptive, and two improve from four to three. What if the list must be fixed even **before** learning R? The output still has access to R. The unique least lists through 61 are

* recovery — 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 41, 43, 59
* primality — 2, 3, 5, 17.

For each listed prime the script prints a pair with equal support and equal answers everywhere else. Every pair needing distinction differs on at least one listed coordinate. The lists are specific to the allowed primes.

```sh
python3 -B research/prime_questions.py
python3 -B research/prime_questions.py --through 61 --odd-check
```

The second command is a longer optional check. The largest n found is 31,887,350,832,896. Independently generating all 13,834,409 odd smooth inputs up to that number plus one and testing their even neighbors recovers exactly the same set. This second check alone is bounded. The proof of completeness comes from the Pell search. Both tasks for every nonsingleton support are compiled and replayed on all their rows. Compilation, support enumeration and proof of optimality take place in Python. The SK terms select the answers on their promised domains.
