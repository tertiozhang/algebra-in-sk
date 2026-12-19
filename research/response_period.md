# Recovering the full-LCM coefficient from parity alone

[Lesson 84](../book/en/primes.md#response-period) · [Decode the lamps](https://tertiozhang.github.io/algebra-in-sk/#numbers/response-period) · [Experiment](response_period.py)

Let $X$ be a finite nonempty list of positive divisors with LCM $M>1$.
Use the LCM of **all supplied rules** even if one rule divides another.
Write $c(X)$ for the coefficient of the multiples of $M$ in their
[inclusion-exclusion expansion](overlap_weight.md). Duplicate entries
are allowed. Each probe starts afresh and adds a single positive
integer $d$. This time the observed coefficient $r_X(d)=c(X+d)$
belongs to the **new** LCM. Here $+$ appends a rule.

**Theorem.** Knowing only the parity of $r_X(d)$ for all sufficiently
large $d$ determines every signed coefficient after any finite sequence
of additions, including the initial coefficient. There are two cases.

* If some rule supplies no prime to its full exponent in $M$, the
  coefficient is zero permanently. The observations cannot identify $M$.
* Otherwise the least eventual period of the parity sequence is
  **exactly $M$**, even when $c(X)=0$. The period and one period of
  answers suffice for reconstruction.

With a known bound $2\le M\le B$, just $B$ specified parity probes
suffice. We do not assert that this many are necessary. The infinite
sequence theorem does not prescribe a stopping rule for unknown $B$.

## Fresh additions and an exact update

Let $L_S$ be the LCM of entries in a selection $S$, with $L_\emptyset=1$.
Define the integer function

$$H_X(d)=\sum_{S\subseteq X}(-1)^{|S|}[M\mid\operatorname{lcm}(L_S,d)].$$

Separate selections that use the new rule from those that omit it.
The former sum to $H_X(d)$. The latter can reach the new LCM only
when $d\mid M$. Consequently

$$r_X(d)=H_X(d)+[d\mid M]c(X),\qquad c(X)=-H_X(1).$$

In particular the tail beyond $M$ equals $H_X$. For an update $y$
put $N=\operatorname{lcm}(M,y)$. The same split inside the defining sum
gives a closed update for the entire function:

$$H_{X+y}(d)=[N\mid\operatorname{lcm}(M,d)]H_X(d)
             -H_X(\operatorname{lcm}(y,d)).$$

Indeed if $y$ is omitted, every power raised beyond $M$ must be
supplied by $d$. Once this condition holds the old test suffices.
Including $y$ reverses the sign. Thus $M$ and $H_X$ are enough for
unlimited additions.

## The last surviving position

For $p\mid M$ prime let $q_p$ denote its full power in $M$.
Write $E_x=\{p:q_p\mid x\}$ and let $P$ be the set of these primes.
The missing powers in $S$ have product
$D_S=\prod_{p\notin\cup_{x\in S}E_x} q_p$. The test in $H_X$ is
exactly $[D_S\mid d]$. Hence

$$H_X(d)=\sum_{v\mid M}a_v[v\mid d].$$

The empty selection gives one copy of $[M\mid d]$. If all rows $E_x$
are nonempty, no other selection contributes to it, so **$a_M=1$**.
If a row is empty, every selection pairs with the one toggling that
row. All terms cancel. Raising the LCM cannot make such an old row
supply a maximum later.

To see why parity has full period in the first case, let $b(d)$ be
$H_X(d)$ modulo two. Its divisor expansion modulo two is unique:
at position $j$ subtract what has already been supplied by proper
divisors of $j$. Suppose $b$ had period $M/p$. For all $d\mid M$
divisible by $q_p$, the expansion would have zero coefficient at
$d$. Indeed the function depends only on $\gcd(d,M)$, and values at
the divisors $d$ and $d/p$ agree in this case. To justify the latter,
write $M=p^e u$ with $p\nmid u$. Then $d+M/p$ has $p$-exponent $e-1$
and the same gcd with $u$ as $d$, so $\gcd(d+M/p,M)=d/p$.
Subtract the two divisor sums in increasing order of $d$. Their
difference contains just the coefficients at divisors with the
full $p$-power, all smaller ones already zero. This contradicts
$a_M=1$. The least period divides $M$ by division with remainder,
so excluding all $M/p$ excludes every smaller period. Any eventual
period of $b$ is a period everywhere by translating arguments by
multiples of $M$. This proves the tail claim.

For bounded recovery choose any $s>B$ coprime to every integer from
1 to $B$, for example $B!+1$. Probe $sj$ for $1\le j\le B$.
The returned parity is $b(j)$ because $sj>M$ and $s$ contributes
no prime of $M$. Eliminate smaller divisors as above. The largest
marked position is $M$ unless the entire sequence is silent. The
demo uses $B=120$ and $s=127$. It needs no period-fitting heuristic.

## From parity to signed integers

For $A\subseteq P$, set $d_A=M/\prod_{p\in A}p$ and
$g(A)=H_X(d_A)$. As in the [fixed-LCM derivation](peak_probe.md),
$g=Tf$ where $f(A)$ is the indicator that $A$ meets every row and

$$Tf(A)=\sum_{C\subseteq A}(-1)^{|C|}f(C).$$

Apply $T$ modulo two to the measured parity values. Along each
coordinate the operation is $(u,v)\mapsto(u,u\mathbin{\mathrm{xor}}v)$.
Two applications cancel. This recovers $f$ modulo two, which recovers
$f$ **exactly** because its entries are zero or one. Now apply $T$
over the integers, giving $g$ with signs and magnitudes. Every
$H_X(d)$ equals $g(\{p:q_p\nmid d\})$, completing the proof.
For background on the signed subset transform see Björklund,
Husfeldt, Kaski and Koivisto, [Eq. 2.2](https://arxiv.org/pdf/0802.2834#page=4).
We give the arithmetic arguments directly without claiming priority.

Example: 6, 10, 15 give odd divisor coefficients at 2, 3, 5 and 30.
The parity table indexed by the missing powers of 2, 3 and 5 is
one precisely on the three pairs. The first transform restores the
indicator of sets of size at least two. Ordinary signed subtraction
at the full set gives $3-1=2$. Negating gives the old coefficient −2.

## What fails under withdrawal?

The lists $(8,10,12,15)$ and $(8,20,12,15)$ both have $M=120$.
Their labelled rows are identical: $\{2\},\{5\},\{3\},\{3,5\}$.
Both have coefficient +1. Every continuation by additions agrees.
Remove the common 8. Both LCMs drop to 60, but the coefficients
become −1 and −2. The difference between 10 and 20 now matters.

More generally, suppose at most $k$ individual labelled rules can be
deleted. For each prime, retain every positive exponent occurrence
with **at most $k$ strictly higher occurrences**, including all ties.
Keep the rule identifiers even for empty rows. This suffices to track
the current LCM and every maximum holder. A discarded occurrence has
at least $k+1$ higher competitors, so it cannot become maximal.
Conversely every retained occurrence can become maximal by deleting
all its higher competitors. This criterion concerns possible maximum
holders. A smaller summary may suffice for individual inputs if only
the coefficient matters. After additions the same criterion can be
reapplied with the remaining deletion budget.

There is a matching worst-case obstruction to keeping just the first
$k$ ranks. For $k\ge1$ replace 8 in both examples by the same $k$
rules $2^{i+2}p_i$ for $1\le i\le k$ with fresh distinct primes
$p_i>5$. The lists are irredundant. Only the exponent of 2 on the
second original rule differs, hidden beneath all $k$ larger powers.
Even the labelled top $k$ occurrences with ties agree prime by prime.
Delete those $k$ common rules and the same −1 versus −2 difference
appears. This lower bound applies to that truncation scheme.

## Reproduction and division of work

Run `python3 -B research/response_period.py`. The host constructs
442 input lists: all irredundant lists with LCM 2 through 120 and
additional pairs from 2 through 10, deduplicated. Independent integer
LCM merging supplies the observations. There are 430 live and 12
silent lists. The program checks every prime-shortened period of
each live sequence and tests the update identity at six additions
and five arguments per list.

For each divisor position the host supplies indices for the
squarefree-divisor XOR formula. Pure SK evaluates all 53040 entries
with at most 147 contractions each. The host takes the last marked
index and selects the required parity coordinates. A second closed
SK program composes parity inversion, Boolean-to-integer conversion
and the signed transform without intermediate decoding. All 2424
signed entries agree with direct observations, using at most 7177
contractions. The limits were 50000 and 100000 respectively, with
no unknowns. The nine-position dial is sufficient because $M\le120$
has at most three primes and at most four terms of either sign.
The unrestricted proofs, choice of probes and withdrawal construction
are mathematical arguments outside the SK evaluator.
