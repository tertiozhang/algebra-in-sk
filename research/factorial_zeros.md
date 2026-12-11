# Inverting factorial zeros and recognizing a prime's entire sequence

Fix an integer base $b\ge2$ and include $0!=1$. Write $Z_b(n)$ for the number of trailing base-$b$ zeros in $n!$. Equivalently, this is the largest $k$ for which $b^k$ divides $n!$. Let $T_b(k)$ be the least $n$ with at least $k$ zeros. Then

$$
T_b(k)\le n\quad\Longleftrightarrow\quad k\le Z_b(n).
$$

The whole inverse image of $k$ is the half-open interval $[T_b(k),T_b(k+1))$ of integer indices. Equal endpoints certify a missing count. There is no bound on the input index in this conclusion.

## A two-factorial test for agreement everywhere

For a prime $p$, the following three conditions are equivalent:

1. $Z_b(n)=Z_p(n)$ for every $n\ge0$.
2. The first trailing zero in base $b$ appears at $p!$.
3. $b=p d$ for a divisor $d$ of $(p-1)!$.

The first condition implies the second. The second means $b\mid p!$ and $b\nmid (p-1)!$. The ratio of these factorials is the prime $p$, and $p$ occurs just once in $p!$, giving the third condition.

For sufficiency, put $e_p(n)=v_p(n!)$, the exponent of $p$ in $n!$. The useful divisibility is

$$
(p!)^{e_p(n)}\mid n!.
$$

Write $n=pm+r$, $0\le r<p$. There are $(pm)!/((p!)^m m!)$ partitions of $pm$ labelled objects into unordered groups of $p$ objects each, so $(p!)^m m!$ divides $(pm)!$. By induction on $n$, $m!$ is divisible by $(p!)^{e_p(m)}$, with base case $n=0$. Since $e_p(n)=m+e_p(m)$ and $(pm)!\mid n!$, the divisibility follows. Now $b\mid p!$ supplies $b^{e_p(n)}\mid n!$, while $p\mid b$ prevents even one more power of $b$ from dividing. This proves equality on every factorial. Extending the input to all positive integers separates any two different bases $b<c$ immediately: the integer $b$ has one trailing zero in base $b$ and none in base $c$. For bases 5 and 120, the input 5 thus distinguishes two operations that agree on the entire factorial sequence.

For $p=5$ the eight bases are $5,10,15,20,30,40,60,120$, obtained from the divisors of 24. In particular a single trailing zero in base 120 costs three factors of 2, one factor of 3 and one factor of 5, yet on factorials the 5 alone gives the exact count. The test is specific to a **prime** first index. Bases 4 and 8 both first give a zero at $4!$, but $6!$ has two zeros in base 4 and one in base 8.

## Compute the two endpoints

Factor $b=\prod p^a$. The forward and inverse operations combine in opposite directions:

$$
Z_b(n)=\min_{p^a\parallel b}\left\lfloor e_p(n)/a\right\rfloor,
\qquad
T_b(k)=\max_{p^a\parallel b}\mu_p(ak),
$$

where $\mu_p(t)$ is the first index with $e_p(n)\ge t$. In particular the operator for $\operatorname{lcm}(b,c)$ takes the pointwise maximum of the two threshold operators, even when $b,c$ have common factors. This follows directly by testing whether both $b^k$ and $c^k$ divide the factorial. Ordering factors by their numerical size gives a wrong shortcut. In base 12, the right endpoint for count 2 is 9 (the factor 3 sets it), and the right endpoint for count 3 is 10 (the two factors of 2 set it). Thus only $9!$ has exactly three base-12 zeros.

**Read the index from the demand.** Legendre's formula adds the quotients $\lfloor n/p\rfloor,\lfloor n/p^2\rfloor,\ldots$. The value is constant from $pm$ through $pm+p-1$ and strictly increases from block to block. Put $W_0=1$ and $W_{j+1}=pW_j+1$. If $m$ has ordinary base-$p$ digits $d_j$, summing the quotients gives

$$
V(m)=e_p((pm)!)=\sum_j d_j W_j.
$$

Generate the weights up to $t$. Divide the remaining demand by each weight from largest to smallest, retaining the quotient and continuing with the remainder. Read the resulting digits by Horner's rule in ordinary base $p$ to get $m$. Then $\mu_p(t)=pm$, including $t=0$ with an empty digit list. The repunit inversion and its exceptional digit appear in Hemer's treatment of the factorial prime-power inverse. [Hemer, §III](https://archive.ymsc.tsinghua.edu.cn/pacm_download/116/6860-11512_2007_Article_BF02591375.pdf#page=5)

Here is why the exceptional digit rounds the answer *up*. Each remainder before division by $W_j$ is smaller than $pW_j+1$, so the quotient is at most $p$. If all digits are below $p$, the target is hit exactly and strict increase makes this the first block. If a digit equals $p$, the remainder is zero, including all lower digits. In ordinary base $p$, this digit carries, so $p^{j+1}$ divides the decoded $m$. In $m-1$ the original higher prefix is followed by $j+1$ digits equal to $p-1$. The identity $(p-1)\sum_{i=0}^j W_i=pW_j-(j+1)$ gives $V(m-1)=t-(j+1)$. The next block gains $1+v_p(m)\ge j+2$, so $V(m-1)<t<V(m)$. This proves minimality and certifies a skipped prime-exponent demand. In a composite base take both endpoint maxima before deciding whether the requested *zero count* is skipped.

For $p=5$ the weights begin $1,6,31$. Demand 5 gives the exceptional digit $[5]$, hence first index 25; demand 6 gives $[1,0]$, again 25. The empty interval certifies the absence of exactly five trailing zeros in decimal. Demand 7 gives $[1,1]$ and first index 30, so the indices for exactly six zeros are 25 through 29.

## How large are the gaps?

Between prime blocks $m-1$ and $m$ there are exactly $v_p(m)$ missing zero counts. Among $m=1,\ldots,p^d$, exactly $(p-1)p^{d-j-1}$ gaps have length $j$ for $0\le j<d$; the last has length $d$. This counts blocks, including the ones with gap zero. Among *targets*, the asymptotic fraction missing is $1/p$: exactly $M+1$ counts from 0 through $V(M)$ are attained, and $V(M)=M+e_p(M)=pM/(p-1)+O(\log(M+2))$ by the quotient sum. Intermediate targets are squeezed between consecutive such endpoints. This applies unchanged to every base in the prime's class.

For every base, including bases outside those classes, there are infinitely many gaps of **each positive length**. Choose $n=b^h u$ with $\gcd(u,b)=1$. Writing $n!=b^h u(n-1)!$ gives exactly $h$ more zeros than $(n-1)!$. Thus exactly $h-1$ consecutive counts between these two attained values are absent. Taking $h=L+1$ and $u=1,b+1,2b+1,\ldots$ proves the claim for any $L\ge1$; the endpoint counts tend to infinity.

## Implementation and scope

The mathematical constructions and encodings were chosen by hand. `Places` constructs the weights, `Read` sends successive quotient digits to a supplied operator, and the same term can produce the digits themselves or interpret them as a number. `Axis` and `Supply` build one threshold or forward operation per prime power; the base factorization is supplied by the host. The SK folds `Base` and `Zeros` combine these operations. `Band` accepts the resulting threshold operator as an argument. `Match` checks its first positive threshold against a supplied prime. All named terms expand to S, K and application. Natural numbers are compared by iteration on two fresh symbols and lists by their entries. The number of greedy place divisions is logarithmic for fixed $p$; this does not give a logarithmic bound on elementary SK steps with Church numerals.

Run `python3 -B research/factorial_zeros.py`. The audit checks 9,006 prime thresholds against a separate quotient sum, 1,949 complete inverse intervals against literal factorials for bases 2 through 40 and indices through 240, and 24 finite gap histograms. It recovers all 41 members of the four prime classes for $p=2,3,5,7$, tests their forward readings through index 100, and checks the composite-index counterexample. Two reducers agree on 162 numeric or list readings with a peak of 27,054 steps under a 500,000-step limit per reading. The universal claims follow from the proofs above. No literature priority is claimed.

[Code](factorial_zeros.py) · [Beginner's lesson](../book/en/natural-numbers.md#can-a-factorial-end-in-exactly-five-zeros) · [Choose a base and target](https://tertiozhang.github.io/algebra-in-sk/#numbers/factorial-zeros)
