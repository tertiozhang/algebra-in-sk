# How much memory does a prime factor save?

[Multiply in SK](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-memory) · [Executable checks](prime_memory.py) · [Origin of the predicate](prime_branches.md)

Start with one question about a positive integer n. **Does the five-prime list miss the pair at index n?** For 1 set the answer to no. The [previous calculation](prime_branches.md) proves that a miss means

$$
2\mid n,\qquad v_p(n)\text{ odd for each }p\in P=\{3,7,127,337\}.
$$

Call this predicate E. Here are three ways to supply exactly the same integer.

| Stream | Deterministic states needed |
|---|---|
| Its prime factors, any order with repetitions | Exactly 32 for unbounded n |
| One successor per step | Every two positive prefixes are distinguishable |
| Its ordinary binary or decimal digits, most significant first | $\Theta(N^{4/5})$ for correctness through N |

The unit of cost is a state in a one-pass deterministic machine. The last entry is an asymptotic **state count**, not a number of bits or a running time. It is not a numerical estimate for small N. In fact no input below 1,797,558 is accepted in this example. The prime stream must already be supplied. Factoring an integer, converting between representations and storing the problem description are separate costs.

## An exact quotient for multiplication

Record one flag for the presence of 2 and one parity flag for each prime in P. Multiplication combines the first flags by OR and the others by addition modulo two. The quotient is the product of the two-element idempotent monoid and four copies of the cyclic group of order two. Other primes act as identity. Every state occurs on a squarefree product, including the empty product 1. E asks whether all flags are set.

Take two distinct states. If they differ at 2, choose the one already containing 2 as the target. Otherwise choose either. Multiply by the product of exactly its missing labels. The target reaches all flags set. The other still differs in at least one coordinate. Thus no two states can be merged even if only the final yes or no is needed. The experiment replays all 496 such continuations on both states in SK.

### The prime labels become SK operators

Let $L=K$, $R=S\,K$ and $T=S\,(S\,S\,(K\,(K\,K)))\,S$, so $T\,L\to^* R$ and $T\,R\to^* L$. L means the test for that position has not been met. R means it has. Brackets below mean standard abstraction into S and K. A tuple supplies its five entries to any consumer.

```text
Initial = [f] f L L L L L
M₂      = [s f] s ([a b c d e] f R b c d e)
M₃      = [s f] s ([a b c d e] f a (T b) c d e)
M₇      = [s f] s ([a b c d e] f a b (T c) d e)
M₁₂₇    = [s f] s ([a b c d e] f a b c (T d) e)
M₃₃₇    = [s f] s ([a b c d e] f a b c d (T e))
M₅      = S K K
```

The last rule applies to all other primes. The reader feeds the tuple to a consumer that selects the first unmet label, or the sixth slot if all are met. The first five actions have 16, 27, 37, 49 and 63 S/K leaves, the identity has 3 and the reader 153. Transition checks compare the full observable tuple on a free consumer. No step requires treating two extensionally equal programs as syntactically identical.

The product word $2,3,7,127,337$ selects the sixth slot in 298 contractions in either order tested. Appending 2 keeps that answer (310 steps), appending 3 selects 3 (259 steps). These are full leftmost outermost readings including the final slot selection. The general proof of order independence uses the state law above.

## What happens when we add?

1 and 5 are indistinguishable under **every multiplication** followed by E. Add 1,797,557 to each. We get 1,797,558 and 1,797,562. The first passes E and the second does not.

In fact no two distinct positive integers can be identified by any equivalence relation compatible with successor and preserving E. Fix $a<c$ and one $p\in P$. Put $d=v_p(c-a)$. Choose a common shift z by the Chinese remainder theorem as follows.

* If d is even, require $a+z\equiv p^{d+1}\pmod{p^{d+2}}$.
* If d is odd, impose the same congruence on $c+z$ instead.
* Make $a+z$ even and $a+z\equiv q\bmod q^2$ for all other $q\in P$.

The two valuations at p are d and $d+1$ because the difference has valuation d. The odd valuation is always at $a+z$. Thus the same number of successor steps gives opposite answers. This also proves that any quotient respecting both addition and multiplication and preserving E must distinguish every positive integer.

## A sharp digit bound

Here is a general form. Fix **any** set P of $r\ge2$ distinct odd primes and use the same predicate. For a fixed integer base $b\ge2$, let $A_b(N)$ be the minimum number of states of a deterministic machine that reads the canonical digits of n once, most significant first, and answers correctly for $1\le n\le N$. Its design may depend on N. No behavior on longer inputs is prescribed. This uses the automaticity framework of [Shallit, *Automaticity IV*](https://cs.uwaterloo.ca/~shallit/Papers/auto4.pdf). We supply the proof here and make no claim of priority for the formula.

Define $c_p=v_p(b)$, $h_p=b/p^{c_p}$, and $H=\prod_{p\in P} h_p$. Then

$$
A_b(N)=\Theta_{b,P}\!\left(N^\gamma\right),
\qquad \gamma=\frac{\log H}{\log(bH)}.
$$

Indeed $b^{r-1}\le H\le b^r$, since $\prod p^{c_p}$ divides b. The exponent ranges from $(r-1)/r$ to $r/(r+1)$. If b is prime to the product of P, the upper endpoint is attained. The base $b=\prod P$ attains the lower one.

### Upper bound

Consider a positive prefix a with at most j digits left, and for a moment look just at full-length suffixes $0\le z<b^j$. Fix p. Put $w=h_p^j$ and let M be the smallest power of p at least w, allowing $M=1$.

1. If $p^{jc_p}$ does not divide z, the valuation of $ab^j+z$ is already that of z.
2. Otherwise $z=p^{jc_p}u$ with $0\le u<w$. The valuation is $jc_p+v_p(aw+u)$. Knowing $a\bmod M$ determines the last valuation whenever $aw+u$ is nonzero modulo M. There is at most **one** exceptional u, since $w\le M$. Store one further bit for the parity of its valuation.

These at most $2M\le 2p h_p^j$ possibilities also suffice for **all shorter suffixes**. Append zeros on the right to reach length j, evaluate each parity separately, then subtract the known valuation contributed by those zeros. For evenness store the prefix parity as well. Hence the entire table of answers to suffixes up to length j has at most $C H^j$ possible forms, for a constant depending only on P. The program implements the transition on the stored residues and exceptional bits directly.

Take $m=\lfloor\log_b N\rfloor+1$. In the digit trie through m places, merge prefixes at the same depth with identical remaining answer tables. Equality of tables implies equality of the corresponding child tables. Including the initial state, the state count is at most

$$
1+\sum_{j=0}^{m-1}\min(b^{m-j}, C H^j)=O_{b,P}(N^\gamma).
$$

To see the estimate, split at $j=m\log b/\log(bH)$. On either side the smaller term falls geometrically. We used $H>1$.

### Matching lower bound

Take $j=\lfloor\log_{bH}N\rfloor$. For each p set $C_p=2\prod_{q\in P,\ q\ne p}q^2$. Let $D_p=p^{s_p}$ be the largest power satisfying $p C_p D_p\le h_p^j$, or 1 if none exists. Then $D=\prod D_p=\Theta_P(H^j)$ and $D\le H^j$. Use the prefixes $1,\ldots,D-1$. Even their largest j-digit extensions are below $D b^j\le N$.

For distinct prefixes $a<c$, some $D_p$ does not divide $c-a$, since otherwise their product divides a smaller positive difference. Now

$$
d=v_p((c-a)b^j)\le jc_p+s_p-1.
$$

Apply the shift argument above to $ab^j$ and $cb^j$. Its modulus $C_p p^{d+2}$ is at most $p^{jc_p} C_p p D_p\le b^j$. We can therefore take the common shift in $[0,b^j)$ and write it in exactly j digits, padding the **suffix** on the left with zeros. The two continuations differ in output. Every prefix in the chosen set needs its own state. Since $D-1=\Omega_{b,P}(N^\gamma)$ asymptotically, this proves the formula.

### Why it matters for the prime experiment

The [infinite branching construction](prime_branches.md) gives lists of any length whose misses are precisely even inputs with odd valuations at the selected odd primes. With r odd labels, exactly $2^{r+1}$ multiplicative states suffice for all n. At the same time the exponent in the digit state count is at least $1-1/r$ in **every** fixed base. The exponent can thus approach 1 while the multiplicative state count, for each chosen problem, stays independent of N.

## Reproduce

```sh
python3 -B research/prime_memory.py
python3 -B research/prime_memory.py --exhaustive
```

The default run checks all 192 displayed SK transitions and all state pairs. It builds concrete distinguishing suffixes with the stated length bound, including bases that share factors with P. The longer run uses only the digit state to advance. It compares against independent integer labels for each positive canonical binary word of at most 22 digits and decimal word of at most seven digits (4,194,303 and 9,999,999 inputs, respectively). These finite runs check implementations. The upper and lower bounds are mathematical arguments outside SK.
