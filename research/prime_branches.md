# Five primes or 78,498?

[Interactive calculation](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-branches) · [Program](prime_branches.py) · [First lesson](../book/en/natural-numbers.md#prime-branches)

For every integer $k\ge2$, take

$$
x=2^k-2,\qquad y=2^k x,\qquad A=x(x+1),\qquad B=y(y+1).
$$

This is the classical length-two Erdős–Woods example. See [Waldschmidt, p. 256](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/odp.pdf#page=12) and [Althöfer & Müller, `3](https://arxiv.org/pdf/2612.20200#page=4). Since x is even and $y+1=(x+1)^2$, A and B have identical sets of prime divisors, even if we keep the two sides of each product separate.

**Our question.** Choose a fixed set of prime names, before knowing k. For each name p, record the parity of its exponent in the supplied product. How many names make the two records different **within every pair** up to index N? The names themselves are unrestricted unless stated. We count one parity coordinate per prime. We do not ask to recover k, to distinguish products across pairs, or to test primality. The result does not resolve the Erdős–Woods conjecture.

| Rule | Optimum at N = 1,000,000 |
|---|---:|
| Any primes | **5** |
| All primes except 2 | **78,498** |
| Smallest possible maximum prime in a successful list | **337** |

The family is classical. The list optimization, proofs and SK experiments below are project work. A targeted literature check does not establish priority.

## One ratio controls every question

Write $v_p$ for the exponent of p. Because $B/A=2^k(2^k-1)$ the increase in an exponent is

$$
\Delta_p(k)=
\begin{cases}
k & p=2,\\
v_p(2^k-1) & p \text{ odd}.
\end{cases}
$$

A question distinguishes A from B exactly when its increase is odd. At index 6, compare $62\cdot63$ and $3968\cdot3969$. Their ratio is $2^6\,3^2\,7$, so only 7 can distinguish them.

We will use the elementary lifting rule. If p is odd and divides $a-1$, then $v_p(a^h-1)=v_p(a-1)+v_p(h)$. For h coprime to p the geometric sum is h modulo p. Raising to p adds exactly one factor of p by expanding $(1+(a-1))^p$. Iterating gives the rule.

## Forbidding 2 costs exactly the number of primes through N

At $k=2$ we must have 3. At every odd prime index r we need a prime q occurring to odd multiplicity in $2^r-1$. Such a q exists since this number is 3 modulo 4. The first positive exponent with $2^j=1\bmod q$ is r. Thus q exceeds r, and two different r cannot share one q. None can use 3. This proves the lower bound $\pi(N)$, where $\pi$ counts primes.

Conversely, take 3 and one such $q_r$ for each odd prime $r\le N$. If k has an odd prime divisor, take its largest one r. Then $q_r$ cannot divide k. Lifting gives $\Delta_{q_r}(k)=v_{q_r}(2^r-1)$, which is odd. If k is a power of two, $\Delta_3(k)=1$. This proves sufficiency. It also characterizes the inclusion-minimal lists without 2. The number of names is small compared with the possible sizes of the names. We count them without constructing 78,497 large prime labels.

## When 2 is allowed

All odd k are now covered. For an even index to escape the list $2,3,7,127,337$ the following conditions must hold, in this order.

1. $\Delta_3(k)=1+v_3(k)$ must be even. Hence $3\mid k$.
2. Since $2^3-1=7$, $\Delta_7(k)=1+v_7(k)$ must be even. Hence $7\mid k$.
3. Since $2^7-1=127$, $\Delta_{127}(k)=1+v_{127}(k)$ must be even.
4. Since $21\mid k$ and $2^{21}-1=7^2\cdot127\cdot337$, $\Delta_{337}(k)=1+v_{337}(k)$ must be even.

Thus all misses are exactly the even k with **odd** valuations at 3, 7, 127 and 337. The first is their product times 2, or **1,797,558**. A multiple of this index can be detected again if one of the four valuations becomes even.

Can four questions do as well? Without 2 we already know the cost. With 2 we must also include 3 and 7 by indices 2 and 6. At 42 the remaining question must be one of four primes since

$$
2^{42}-1=3^2\,7^2\cdot43\cdot127\cdot337\cdot5419.
$$

For each such prime q the list misses $42q$. Even the largest choice fails at 227,598. In fact that is the best first miss achievable with four questions, by lifting at 3, 7 and 5419 (the order of 2 at 5419 is 42). This proves the five-question minimum at one million.

**Smallest labels.** For each row, check all primes through 337. Exactly one can distinguish the given pair. These finite certificates use modular powers, without expanding the pair. This forces the five labels individually under this cap. In particular, even asking **every** prime below 337 fails.

| k | Only distinguishing prime through 337 |
|---:|---:|
| 173 | 2 |
| 2 | 3 |
| 6 | 7 |
| 608,622 | 127 |
| 229,362 | 337 |

## Why every finite list eventually fails

Allow even more information. At finitely many primes p, request the exponent modulo **any fixed positive** $m_p$. Start with $k=\operatorname{lcm}(2,m_2)$, using $m_2=1$ if absent. Process watched odd primes in increasing order. Put $v=v_p(2^k-1)$ and multiply k by $p^{(-v\bmod m_p)}$, using the least nonnegative residue.

If v is positive, lifting proves this makes the change a multiple of $m_p$ and every even miss divisible by the current k must also be divisible by the enlarged k. At v zero no action is needed. An enlargement cannot change an earlier answer at q. The order at q divides $q-1<p$, so a previously absent q stays absent, and a present q keeps the same valuation by lifting. Induction proves the result is itself a miss and **divides every even miss**. Multiplying by fresh larger primes yields infinitely many misses. The construction concerns modular reports, not arbitrary functions of exponents.

For parity and 2 included, write the running index as $2a$. The odd part a is squarefree. When processing p we only need $g=\gcd(a,p-1)$. Test the parity of $v_p(4^g-1)$ by modular powering and multiply a by p exactly when odd. Indeed, divisibility by p depends only on whether the order of 4 divides g, and $p\nmid a/g$. As a consequence **an arbitrary list containing 2 distinguishes every pair iff this procedure makes infinitely many enlargements**. A finite result is a counterexample. An infinite sequence would force any missed positive k to have infinitely many prime factors.

Watching every prime through one million forces just 68 enlargements. The least missed index has 322 decimal digits. For the full prefix one has $a^2\mid 4^a-1$, since each selected odd prime ends with positive even valuation. [Smyth's divisibility problem](https://arxiv.org/abs/0909.2598) concerns that broader arithmetic relation. The parity conditions also constrain primes not dividing a.

## An infinite binary tree of sparse lists

Start at 3, then 7. For any prime p reached from 7 onward, pick one prime $q\equiv3\bmod4$ of odd multiplicity from **each** of

$$
2^p-1,\qquad (2^p+1)/3 .
$$

Both integers are 3 modulo 4. The second is prime to 3 since $v_3(2^p+1)=1$ for prime $p\ge5$ (apply lifting to $(-2)^p-1$). The orders of 2 at the children are p and $2p$ respectively. Each child exceeds twice p and has order p for 4. No two different parents can share a child. At 7 the children are 127 and 43. At 43 one can take 431 and 2,932,031,007,403.

Include 2, 3, 7 and follow **just one** child at each step. A missed k would have to be even with odd valuations at 3 and 7. Once a parent p divides that k, the exponent change at its chosen child is an odd number plus $v_q(k)$, forcing the child to divide k too. No finite positive k can do this forever.

Every label in this infinite list is necessary **within that list**. For 2 take $k=5$. For any other label take k equal to the product of all earlier labels. At that index all earlier changes are even, the chosen change is odd and later changes vanish because their required parents are absent. For the first odd label, k is 2 and the only odd change is at 3. This gives infinitely many different minimal lists, even a distinct one for each infinite binary path. This necessity is relative to the chosen path. Other lists may use other primes.

The first missed index of a path prefix is the product of its labels. As every child more than doubles its parent, the first t odd labels give a product greater than $2^{t(t+1)/2}$. Thus with 2 available, $O(\sqrt{\log N})$ fixed questions suffice, compared with exactly $\pi(N)$ without 2. This upper bound need not be sharp.

## A seven-leaf switch synthesized for the reader

Use $L=K$ and $R=S\,K$. Applied to two arguments, they select left and right. Ask for a closed raw SK term T with **literal normal forms** $T\,L\to^* R$ and $T\,R\to^* L$. The program finds

$$
T=S\,(S\,S\,(K\,(K\,K)))\,S,\qquad T\,z\to^* z\,(S\,z)\,K.
$$

The second formula proves both laws. Among 20,134 raw ordered applications of at most seven S/K leaves this is the unique solution. This statement depends on the chosen pair and literal equality. Here is how the search avoids treating a timeout as a disproof.

The 933 terms made solely by applying the three blocks $S,R,J=S\,S\,K$ cannot yield bare K on input R. To see it, close these blocks under application and also admit $S\,a\,(K\,b)$ and $K\,a\,b$ for admitted a,b. This class excludes bare K and is closed under single contractions. For K at the root the result is a. For S at the root, the ordinary case uses admitted arguments. The exceptional prefixes are $S\,K$, $S\,S\,K$ and $S\,a\,(K\,b)$. Their complete redexes reduce to $K\,y\,(z\,y)$, $S\,y\,(K\,y)$ and $a\,y\,(K\,b\,y)$ respectively, all admitted. Contractions inside constituent terms preserve membership by induction. The remaining candidates are decided by reduction and uniqueness of normal forms, with zero unresolved tests. Any budget exception stops the run.

Let an exponent e be its Church iterator. At 2 use $e\,(K\,R)\,L$. At the four odd labels use $e\,T\,L$. In each case apply the resulting selector to the current label and the rest of the list. The first test stops at zero, subsequent tests at even exponents. The input exponents here are **those of k**, not those of the two giant products. The theorem above justifies the shortcut. The program reads $v_p(k)$ supplied externally, selecting a label or the free tail `more`. No large factorization occurs inside SK.

```sh
python3 -B research/prime_branches.py
python3 -B research/prime_branches.py --million
```

For $2\le k\le10^6$, the selected labels 2, 3, 7, 127 and 337 occur 499,999, 375,000, 109,375, 15,503 and 122 times respectively. Both reducers agree on all 999,999 results and a total of 18,738,308 S/K contractions. Each result is also checked by computing the first odd change directly with modular powers. The step count excludes forming the input and checking the answer.
