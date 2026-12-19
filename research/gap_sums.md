# How many ways can we write the same integer?

Pick positions at most once. No two chosen positions may have a distance in a fixed nonempty finite set $S$ of positive integers. Start at position 1. Each weight $a_n$ is the smallest positive integer missing from the legal sums of earlier weights. The empty sum represents zero. In this note $S$ in formulas about distances denotes a set. In SK code it denotes the combinator.

This is the S-LID construction of Dantas e Moura et al., [Definitions 1.9–1.10](https://arxiv.org/pdf/2210.10577#page=4). We address [Question 5](https://arxiv.org/pdf/2210.10577#page=17) for a class of these sequences. Their Lemma 4.1 and discussion suggest comparing growth rates for a single missing distance. We use a finite transition matrix, prove strict separation, and account for sums beyond the cutoff. The argument below is mathematical reasoning outside SK. No priority claim is intended.

## From a rule to weights

If strictly increasing positive weights give exactly one legal representation of every integer, the first missing value forces each next weight. A smaller choice would duplicate an earlier sum. A larger choice would leave a permanent hole. Conversely the first-missing rule always gives coverage since the first missing value strictly increases. Uniqueness is a separate question.

Write $k=\max S$ and $[k]=\{1,\ldots,k\}$. For $S=[k]$, all legal sums on the first $n$ positions fill $[0,a_{n+1})$ exactly once. For $n\le k$ we have just the empty set and singletons, so $a_i=i$ through $k+1$. Thereafter separate the sums omitting $n$ from those using it. By induction the intervals are $[0,a_n)$ and $a_n+[0,a_{n-k})$. This gives

$$
a_{n+1}=a_n+a_{n-k}\qquad (n>k).
$$

For $k=1$ this recovers weights $1,2,3,5,8,\ldots$ from the ban on consecutive positions. For the empty forbidden set the same interval argument doubles each weight.

## The mean with a value cutoff

Let $D_m$ count legal subsets of the first $m$ positions. Let $R(v)$ count representations with sum $v$ and put

$$
B_n=\sum_{0\le v<a_n}R(v),\qquad M_n=B_n/a_n.
$$

**Claim 1.** For every such finite $S$ there is an explicitly specified $\mu>1$ with $M_n=\Theta(\mu^n/a_n)$.

Read a word of zeros and ones in order, remembering the last $k$ digits, initially zeros. The states are all legal words of length $k$. Append 0 freely. Append 1 exactly when all positions at forbidden distances are zero. Drop the oldest digit. Let $A$ count these transitions, with rows indexed by source. The order may run from high to low since only distances matter. All entries of $A^{2k}$ are positive by clearing the memory with zeros and writing any target. With $o$ the empty state, the [primitive matrix power theorem](https://motion.me.ucsb.edu/pdf/phd-wm-mar18.pdf#page=19) gives

$$
D_m=(A^m\mathbf 1)_o\sim d\mu^m,\qquad d>0,\quad \mu=\rho(A).
$$

Positions spaced $k+1$ apart can be selected independently, so $\mu>1$.

One cannot simply count all $D_{n-1}$ choices. Some exceed the value cutoff. The two intervals in the previous argument are still covered, possibly with overlaps among representations, so $a_{n+1}\ge a_n+a_{n-k}$ for $n>k$ (also [Proposition 1.11](https://arxiv.org/pdf/2210.10577#page=5)). Thus $a_{j+k+1}\ge2a_j$ for $j\ge1$. Grouping backwards in blocks of $k+1$ gives $\sum_{i\le m}a_i\le 2(k+1)a_m$. Fix $L=(k+1)r$ with $2^r>2(k+1)$. For $n>L$,

$$
D_{n-L}\le B_n\le D_{n-1}.
$$

The lower bound keeps even the largest possible sum below $a_n$. The upper bound uses positivity. This proves Claim 1.

**Claim 2.** Suppose the weights eventually satisfy $a_{n+1}=a_n+a_{n-k}$. Write $\lambda>1$ for the solution of $\lambda^{-1}+\lambda^{-k-1}=1$. Then for some $C>0$

$$
M_n\sim C(\mu/\lambda)^n.
$$

If even one gap in $[k]$ is allowed, $\mu>\lambda$. In particular the mean grows exponentially in the index. For the mean below an arbitrary positive integer $X$, the order is $\Theta(X^{\log_\lambda\mu-1})$. This last assertion follows by sandwiching the cumulative count between those at consecutive weights.

Indeed the recurrence matrix on $(a_n,\ldots,a_{n-k})$ is primitive (a cycle through every coordinate and a loop at the first). Its Perron root is $\lambda$, and the vector at the start of the recurrence is positive. Thus $a_n\sim b\lambda^n$ with $b>0$. For an allowed distance $g<k$, we have, for $m\ge k+g+1$,

$$
D_m\ge D_{m-1}+D_{m-k-1}+D_{m-g-k-1}.
$$

Omit $m$, take only $m$ in the last $k+1$ positions, or take exactly $m,m-g$ in the last $k+g+1$. The earlier positions remain free subject to their own distance rule. For the root $r>1$ of $r^{-1}+r^{-k-1}+r^{-k-g-1}=1$, induction gives $D_m\ge c r^m$ with a sufficiently small positive $c$. Hence $\mu\ge r>\lambda$. This already proves exponential growth up to constant factors.

### Why the cutoff has a limiting fraction

Take a uniform legal word of length $n-1$, highest positions first. For a fixed legal prefix of length $h$ ending in state $s$, its probability is

$$
\frac{(A^{n-1-h}\mathbf1)_s}{D_{n-1}}
\longrightarrow \mu^{-h}\frac{v_s}{v_o},
$$

where $v$ is a positive right Perron vector. These limits describe a Markov chain starting at $o$ with each allowed edge $s\to t$ assigned probability $v_t/(\mu v_s)$. Denote its digits by $E_j$, starting at $j=1$. Since $a_{n-j}/a_n\to\lambda^{-j}$ and these ratios are bounded by a fixed multiple of $\lambda^{-j}$ uniformly for $1\le j<n$, the normalized sum converges in distribution to

$$
Z=\sum_{j\ge1} E_j\lambda^{-j}.
$$

Indeed finite prefixes converge and the geometric tail is uniformly small for both sums.

There is no atom in this distribution. Otherwise take an atom of maximal positive mass over **all** initial states. A maximum exists since each probability distribution has only finitely many atoms above any fixed positive threshold and the state set is finite. For an atom at $x$ in state $s$, conditioning on the first digit expresses its mass as a weighted average of the successor masses at $\lambda x-E_1$. At a maximum all allowed successors inherit the maximum. Always choosing zero would give atoms at $\lambda^j x$ in bounded support, forcing $x=0$. After $k$ zeros the digit 1 is allowed, forcing an atom at $-1$, impossible.

Consequently $B_n/D_{n-1}\to p=\Pr(Z<1)$, and $C=pd/(b\mu)$. Long initial runs of zeros give $p>0$. For any allowed $g<k$, two ones in positions $1,g+1$ already give $\lambda^{-1}+\lambda^{-g-1}>1$, so $p<1$. Finite legal prefixes give convergent bounds on $p$ by adding either zero or $\lambda^{-h}/(\lambda-1)$ to the partial sum before comparing with 1.

[Theorem 1.12](https://arxiv.org/pdf/2210.10577#page=6) supplies the recurrence for every fixed nonempty finite set $T$ of positive integers and all sufficiently large $k$ with $S=[k]\setminus\{k-t:t\in T\}$. Thus Claim 2 applies unconditionally to those families. [Example 3.11](https://arxiv.org/pdf/2210.10577#page=16) suffices for $T=\{1\}, k=12$. We do not infer eventual recurrence from a finite run. For example, for $S=\{1,5\}$ the eighth weight is 21 whereas $a_7+a_2=16$. This single failure does not settle the tail.

## The first formal two-pair switch

Suppose $k\ge2$ and distance $k-1$ is allowed. At any sufficiently late starting position $t$, put $x=a_t,\ y=a_{t+k},\ z=a_{t+2k}$. The two equations at $t+k$ and $t+2k$ give

$$
a_{t+2k}+a_{t+k+1}=z+(y+x)=(z+y)+x=a_{t+2k+1}+a_t.
$$

The two distances are $k-1$ and $2k+1$. Other selected positions must stay compatible after the switch.

No shorter span works for two distinct pairs **as an identity for arbitrary initial weights**. Take positions $0,\ldots,k$ to carry independent basis vectors $e_0,\ldots,e_k$. Through position $2k$, each high position $k+i$ carries $e_k+\sum_{j<i}e_j$ for $0\le i\le k$. The last coordinate tells how many high positions were used. Two low positions are read off directly. With one high position the total coefficient sum $2+i$ determines $i$, leaving the other position by subtraction. With two high positions, coordinate $j<k$ counts how many of their offsets exceed $j$, determining both offsets. Thus no collision exists through span $2k$. The displayed switch attains $2k+1$. Numerical initial data can have shorter coincidences.

The host search generates coefficient vectors by recurrence and buckets each legal pair by its sum, stopping at the first repeated key. It tests $O(k^2)$ pairs instead of comparing every pair with every other pair. Keys have $k+1$ coordinates. For $2\le k\le40$ the first collision with only $k-1$ reopened matches the identity above. With every small distance banned there is none through that span.

On the SK side use $B=S(KS)K$ and $\mathrm{Add}=B\,S\,(B\,B)$. With arbitrary inert symbols the two observed terms both reduce in 26 contractions to the same expression.

```text
Add z (Add y x) f u  →*  z f (y f (x f u))
Add (Add z y) x f u  →*  z f (y f (x f u))
```

This is equality after supplying the observation arguments. The search, index legality, and asymptotic proofs are external. The [lesson](../book/en/natural-numbers.md#gap-sums) and [interactive example](https://tertiozhang.github.io/algebra-in-sk/#numbers/gap-sums) use concrete Church numerals.

## Are a few exceptional integers responsible?

**Claim 3.** Under the eventual recurrence with $k-1$ allowed and $k\ge2$, there are $\epsilon,\delta>0$ such that all but $O(X^{1-\delta})$ integers $0\le m<X$ have at least $X^\epsilon$ representations for sufficiently large $X$.

Choose a fixed $N>k$ from which the recurrence holds. Given $m<a_n$, greedily inspect positions $n-1$ down to $N$. On reaching $j$ the remainder is below $a_{j+1}$. If we take $a_j$, the new remainder is below $a_{j-k}$. Thus all chosen high positions are more than $k$ apart. The final remainder is below $a_N$. Represent it using any fixed legal choice for that value among the lower positions. If a last high position $j$ was taken, the remainder is also below $a_{j-k}$, so all chosen lower positions are strictly below $j-k$. The result is legal. At most $a_N$ integers share one high word.

Partition the high word into $b=\lfloor(n-N)/(4k+2)\rfloor$ disjoint full blocks and a leftover. A good block consists of $k$ zeros, two ones separated by distance $2k+1$ with only zeros between, and $k$ zeros. Its two ones can be moved to the inner pair of the switch. Both versions have zero margins of at least $k$, so any subset of good blocks can be switched independently. With $h$ good blocks we get at least $2^h$ distinct representations.

For the estimate, sample uniformly from **all** words of length $n-N$ having gaps greater than $k$. There are $O(\lambda^n)$ by the interval argument for $[k]$. Conditional on any fixed exterior of a block with positive probability, at least one of at most $2^{4k+2}$ possible fillings is good. Thus a block is good with conditional probability at least $q=2^{-(4k+2)}$, even given only previous blocks. With $H$ the count of good blocks, successive conditioning gives

$$
\mathbb E[2^{-H}]\le(1-q/2)^b,\qquad
\Pr(H\le\eta b)\le [2^\eta(1-q/2)]^b
$$

for any $\eta>0$. Choose $\eta$ small enough to make the bracket less than one. Multiplying by the word count and the fixed factor $a_N$ bounds the exceptional integers by $O(\lambda^n e^{-c n})$ for some $c>0$. For the others $2^{\eta b}$ grows exponentially in $n$. Taking $a_{n-1}<X\le a_n$ proves the claim with sufficiently small positive exponents. This lower bound is qualitative. It does not assert that typical counts reach the arithmetic mean.

## Reproduce

Run `python3 -B research/gap_sums.py`. The [script](gap_sums.py) checks 372 prefixes independently by subsets for every nonempty forbidden set in $[5]$ through position 12. With $k=12$ and only gap 11 reopened, direct enumeration gives

| $n$ | $a_n$ | $B_n$ | $D_{n-1}$ |
|---:|---:|---:|---:|
| 27 | 121 | 138 | 143 |
| 40 | 865 | 1145 | 1179 |
| 50 | 3835 | 5738 | 5904 |
| 60 | 17457 | 28584 | 29440 |

One can also enumerate exact multiplicities independently of the word counts. Start with a list containing just the empty tuple of positions. For each position 1 through 59, retain every old tuple and append the position to a copy whenever all distances are allowed and the sum stays below 17457. Histogram the resulting tuples first by sum and then by multiplicity. We get 8804, 6523, 1814, 288 and 28 integers with 1 through 5 representations respectively. In particular 123 has exactly the two pairs shown. Even at this cutoff a majority still have unique representations. Claim 3 is asymptotic.

The two independent switches at $t=2,40$ give four sums of 38082, extending the directly generated weights from position 60 to 65 by the cited recurrence. The two SK reducers check the symbolic identity and eight displayed numerical terms (137, 172, 257, 632 steps per side, budget 5000 per numerical term). None hit the budget. These checks alone establish no infinite limit.
