# How much memory does equality of legal sums require?

Two rows select cards from the same sequence. A column tells whether each row uses that position. Read the aligned columns once, with zero padding, in either direction. All inputs below are promised legal. Any two selected positions must differ by 11 or at least 13. Starting at position 1, each weight is the least positive value still missing from legal sums of the preceding weights.

**Result.** Exact equality requires $\Theta(N)$ bits of deterministic working memory in the worst case for rows of length $N$. At a single cut, even a nondeterministic recognizer needs exponentially many possible states. The lower bound holds when the second row is the same greedy representation throughout the hard family, even if the machine knows the length and the cut. In particular there is no synchronous finite-state test for the graph of greedy normalization, and no fixed-state synchronous normalizer.

The [previous obstruction](gap_triples.md) concerns changing a bounded number of cards. It does not prove this claim. A machine can change many output symbols while storing only a few bits. We need many histories with distinguishable continuations.

## A small example

For the target 9885, cut after the high part and before positions 8 through 1. Unused positions between the parts are zero. Pair any row with any column of this table.

| High positions | Add card 8 | Add card 5 | Add nothing |
|---|---:|---:|---:|
| 56, 33 | **9885** | 9882 | 9877 |
| 55, 44, 24 | 9888 | **9885** | 9880 |
| 56, 32, 21 | 9893 | 9890 | **9885** |

Every combination is legal. Fix the comparison row at positions 56, 33 and 8. Only diagonal pairs pass. Merging two of the high histories would allow an incorrect continuation. The same argument works on the columns when reading from the low end.

## A code with more words than ordinary place values

The [recurrence proof](gap_recurrences.md) gives $a_{i+1}=a_i+a_{i-12}$ from $i=13$. Let $\lambda>1$ be the root of $P(X)=X^{13}-X^{12}-1$. We will use two [certified facts](gap_triples.md) about this polynomial. It is irreducible over the rationals, and a conjugate $z$ satisfies

$$
1.07<|z|<1.08,\qquad
|z^{30}+z^{19}+z^8-z^{31}-z^{11}|>3.5.
$$

Build finite high-to-low words by concatenating three tiles. A superscript denotes repeated zeros. The tiles are an auxiliary code inside the set of legal selections. They need not describe every selection.

| Tile | Word | Length |
|---|---|---:|
| Skip | $0$ | 1 |
| Single | $1\,0^{12}$ | 13 |
| Triple | $0\,1\,0^{10}\,1\,0^{10}\,1\,0^{17}$ | 41 |

Within a triple, consecutive gaps are 11. Between tiles they are at least 13. For a word of digits $e_0,e_1,\ldots$ let its real value be $\sum_j e_j\lambda^{-j}$. We first prove that **different tile sequences of the same total length have different real values**.

Put $H=1/(1-\lambda^{-11})$ and $T=1+\lambda^{-11}+\lambda^{-22}$. The tail of a legal selection starting at offset $j$ is at most $H\lambda^{-j}$. The inequalities used below are

$$
H\lambda^{-20}<T-\lambda,\quad
T+H\lambda^{-40}-\lambda<\lambda^{-18},\quad
T+H\lambda^{-40}<\lambda^2 .
$$

They follow by substituting the rational endpoints $1.163119<\lambda<1.163120$ as in [the script](gap_memory.py). The last selected digit of a triple is 22 places below its first selected digit. Another tile cannot contribute until at least 40 places below that first digit. Seventeen trailing zeros are the first count at least 12 passing our sufficient tests. This does not establish optimality.

Every finite tiled value is strictly less than $\lambda$. Induct on tiles. A skip gives less than 1, a single gives less than $1+\lambda^{-13}\lambda=\lambda$, and the triple is bounded by $(T+H\lambda^{-40})/\lambda$. Thus a skip cannot be confused with either other tile, both of which give at least 1.

Cancel identical initial tiles. The remaining lengths still agree, so either both words end here or both have another tile. The only remaining possible first disagreement is a single against a triple. Measure offsets from the first selected digit of the triple, multiplying both values by $\lambda$. The single contributes $\lambda$. Its remaining terms must sum to more than $H\lambda^{-20}$ and less than $\lambda^{-18}$. Consequently their first offset is exactly 19. The following terms have offsets at least 30.

Both values are finite Laurent polynomials, so equality at $\lambda$ implies equality at $z$ by irreducibility. Multiply by $z^{30}$ and separate the five forced terms. The modulus of their difference is greater than 3.5. The two remaining tails together have modulus at most

$$
\frac{1+1.07^{-10}}{1-1.07^{-11}}<2.88.
$$

This contradiction proves injectivity at each fixed length.

The count $C_m$ of tile sequences of total length $m$ satisfies $C_0=1$ and

$$
C_m=C_{m-1}+C_{m-13}+C_{m-41}\quad(m>0),
$$

with negative indices contributing zero. Hence $C_m=\Theta(\gamma^m)$ where $\gamma^{-1}+\gamma^{-13}+\gamma^{-41}=1$. Bound the initial ratios $C_j/\gamma^j$ for $0\le j<41$ above and below by positive constants, then use induction. Crucially $\gamma>\lambda$ since $\lambda^{-1}+\lambda^{-13}=1$.

## From algebraic powers to integer weights

Distinct real values alone do not guarantee distinct integer sums. Here the distance between real values has a uniform lower bound. Multiply a nonzero difference of length $m$ by $\lambda^{m-1}$ to get $F(\lambda)$ for a polynomial of degree below $m$ with coefficients in $\{-1,0,1\}$. The product over all 13 roots of $P$ is a nonzero integer, the resultant. Every root has modulus below 2, so each of the other twelve factors has modulus below $2^m$. Thus the real difference has absolute value at least $2^{-13m}$.

Place a word at positions $N$ down to $N-m+1$. By the [dominant root estimate](gap_triples.md), $a_j=b\lambda^j+O(\rho^j)$ with $b>0$ and $1<\rho<\lambda$. After division by $b\lambda^N$ each word's integer sum differs from its real value by $O((\rho/\lambda)^N)$ uniformly in $m$ because the errors form a geometric bound. Fix a small constant $0<\alpha<1$ with $2^{13\alpha}\rho<\lambda$ and put $m=\lfloor\alpha N\rfloor$. For sufficiently large $N$, twice the error is less than the separation. All $C_m$ high sums are then distinct integers. The estimate is asymptotic and the choice of $\alpha$ is conservative.

## Complete many histories to one target

Reserve positions $1,\ldots,t$ for the low part with $t=N-m-12$. Leave the intervening 12 positions blank. Any legal completion on those low positions is compatible with any coded high part. Every integer below $a_{t+1}$ can be made there by the least-missing definition.

Group the high sums in consecutive half-open bins of width $a_{t+1}$. Their range is at most $\sum_{j\le N}a_j=O(\lambda^N)$, so only $O(\lambda^m)$ bins are needed. Some bin contains at least

$$
\Omega\big((\gamma/\lambda)^m\big)=2^{\Omega(N)}
$$

different high sums $s_i$. Choose the largest of them as $Y$. For each $i$ choose a low word of value $Y-s_i$. Joining high part $i$ to low part $j$ gives $Y+s_i-s_j$, equal to $Y$ exactly when $i=j$.

For the fixed second row use the greedy representation of $Y$. It fits after padding both rows by a constant number of high zeros since $Y=O(\lambda^N)$. Equivalently reserve that constant up front for any requested total length. Greedy is legal here. Taking $a_j$ with remainder below $a_{j+1}$ before the pick leaves less than $a_{j-12}$ for $j\ge13$. Below that boundary cards 1 to 12 have their face values, and 13 uses positions 12 and 1. The latter gap of 11 is allowed.

For each diagonal pair take an accepting computation. If two such computations share a state at the cut, combining the first part of one with the last part of the other accepts a crossed pair. This is impossible, even under the legality promise. Reversing the reading order transposes this argument. The second row can be fixed because every diagonal input has the same value. Thus even for checking greedy outputs the lower bound applies. A deterministic machine with $s$ bits has at most $2^s$ possible memory contents, proving $s=\Omega(N)$.

Conversely, keeping both sums and a fixed number of recent weights uses $O(N)$ bits since $a_N=O(\lambda^N)$. When reading high first, initialize from the known length and use $a_{j-12}=a_{j+1}-a_j$ to step down, with the small seeds handled separately. Alternatively store both words and evaluate afterwards. This proves the matching upper bound. The result concerns exact aligned one-pass tests. It places no lower bound on SK **source** length, approximate tests or unrestricted rereading.

## Evidence and boundaries

Run `python3 -B research/gap_memory.py`. The host selects the trailing margin, checks the algebraic certificates and finds 93,245 different sums for the length-82 code on positions 101 through 182. The finite test is independent of the asymptotic choice of $\alpha$.

For the small table the host generates all legal high choices with a 12-position buffer, keeps one representative per sum and slides a window of width $a_9=9$ over the sorted sums. This directly optimizes the number of distinct balances in that window without enumerating tuples of rows. It finds 3, 4 and 5 separate balances with highest available positions 56, 76 and 86 respectively. These are lower bounds on states, not exact machine sizes.

The existing Church addition term, run by two SK reducers, reads all nine crossed sums with at most 49,492 contractions per sum (budget 60,000). No run was unknown. The host supplies the weights and checks the readings. The lower bound is a mathematical argument outside SK. See the [Chinese](../book/zh/natural-numbers.md#gap-memory) and [English](../book/en/natural-numbers.md#gap-memory) lessons.

For context, [Frougny and Pelantová](https://arxiv.org/abs/1512.04234) study spectra and finite Büchi recognition of infinite zero representations. The present inputs are finite, constrained rows of integer weights from the [S-LID construction](https://arxiv.org/abs/2210.10577). Our proof uses a particular S-LID distance rule and the extra triple tile. No claim of priority or independent review.
