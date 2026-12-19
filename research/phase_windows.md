# How many sieve answers identify the starting position?

[Move the observation window](https://tertiozhang.github.io/algebra-in-sk/#numbers/phase-windows) · [Code](phase_windows.py) · [First example](../book/en/primes.md#phase-windows)

For a squarefree integer $M>1$ write 1 at each integer coprime to $M$ and 0 elsewhere. The start is known only modulo $M$. Let $C_M(L)$ count the different words of length $L$ obtained from the $M$ possible starts. Let $L(M)$ be the least length with $C_M(L)=M$. This is worst-case identification, with no adaptive choice of positions. Prime powers add no information to this test. If one used a nonsquarefree modulus, one could recover at most the position modulo its radical.

For example $L(35\cdot41)=122$ while $L(35\cdot43)=116$. At 116 answers there are 1,429 words for 1,435 starts in the first case and 1,505 words for 1,505 starts in the second. Extending the period by changing a prime can make the start **easier** to identify.

## Geometry of the last ambiguous words

Take a squarefree base $R\ge2$ and a prime $p>R$. Look at the cyclic gaps between the units modulo $R$. Use $J$ for the longest gap and $H$ for all its left endpoints. These are the gaps used in the [earlier Jacobsthal experiment](coprime_gaps.md). For background see [Hagedorn](https://hagedorn.pages.tcnj.edu/files/2022/08/Jacobsthal.pdf) and [Holt and Rudd](https://arxiv.org/abs/1408.6002).

Multiply $H$ by $p$ modulo $R$. Let $d_1,\ldots,d_s$ be the cyclic spacings of the resulting points, including the wraparound. A singleton has spacing $R$. Put $\delta=\min d_i$.

**Counting formula.** For every $L\ge\max(2R,p(J-1))$,

$$C_{Rp}(L)=Rp-\sum_i\max(0,pJ-L-d_i).$$

**Threshold.** If $R$ is composite, then

$$L(Rp)=pJ-\delta.$$

If $R$ itself is prime, the answer is $\max(2p-R,2R-1)$. The extra term detects a possible exchange of the roles of two primes.

### What two base periods reveal

Different starts modulo $R$ give distinct full base periods. For a nonzero displacement $v\bmod R$, pick a prime $r\mid R$ not dividing $v$. Choose an integer congruent to $-v$ modulo $r$ and to 1 modulo the other primes dividing $R$. The Chinese remainder theorem gives a unit which becomes a nonunit after the displacement.

A base disagreement recurs exactly $R$ places later (possibly also elsewhere). On its 1 side both entries would need to be erased by the new prime to conceal both disagreements. This is impossible since $p$ does not divide $R$. Therefore any $2R$ observations distinguish different base phases.

### What remains hidden within one base phase

Fix the start modulo $R$. The $p$ lifts of this start erase different residue classes modulo $p$ in the same base sequence. If an erased class contains at least one base 1 in the window, the missing 1 identifies the class. All classes with no base 1 in the window give the same word. If there are $k$ such classes, the loss in word count is $\max(0,k-1)$.

Trace just one residue class modulo $p$ by stepping by $p$. Divide its visited residues modulo $R$ by $p$ using the inverse of $p$ modulo $R$. This changes the step to 1 and preserves being a unit. Thus consecutive base hits along that class are separated by at most $pJ$ in the original integer line, and a gap of length $pJ$ starts exactly at a point congruent to a member of $pH$ modulo $R$.

Suppose a window starts at $x$ and has length $L\ge p(J-1)$. A class can be invisible only inside a longest gap. Its preceding hit $u$ must satisfy

$$x+L-pJ\le u\le x-1.$$

These inequalities are also sufficient. The interval contains $t=\max(0,pJ-L)\le p$ integers, so distinct hits in it belong to distinct classes modulo $p$. Count the periodic copies of $pH$ in that interval, including repeated turns if $t>R$.

A window with $k$ such points contains exactly $\max(0,k-1)$ adjacent pairs in their linear order. Sum over all $R$ window origins. A consecutive pair at distance $d_i$ fits in $t$ cells in $\max(0,t-d_i)$ ways. This counts each placement modulo simultaneous translation by $R$ once, even when the window wraps several times. Summing proves the formula.

For a composite squarefree $R$, two different prime divisors can cover two consecutive integers by the Chinese remainder theorem. Thus $J\ge3$. Since $\delta\le R<p$, both $pJ-\delta$ and the preceding length lie in the range of the formula. At the former the loss vanishes and at the latter it is positive. More precisely, the last loss is the number of occurrences of the minimum spacing.

### Explicit witnesses and the two-prime exception

Pick $a,b\in H$ with $pa+\delta\equiv pb\bmod R$, allowing $a=b$ for a singleton. The starts

$$x=pa+\delta+1,\qquad y=pb+1$$

agree modulo $R$ and differ modulo $p$. The previous multiples of $p$ at $pa$ and $pb$ begin longest gaps along their respective erased classes. Neither window loses a base 1 for the first $pJ-\delta-1$ observations. At the next observation the first loses one and the second does not. This construction needs no assumption that $L\ge2R$.

If $R$ is prime, then $J=2$ and $\delta=R$. The witness gives a lower bound $2p-R$. For starts agreeing modulo $R$, the single-base-phase argument above also gives that upper bound without using two base periods.

If only the $R$-class changes, the first $R$ places already contain a disagreement since the shared $p$-class covers at most one of the two different $R$-hits. If both classes change, every $R$-hit in either word must be a $p$-hit in the other. Two $R$-hits separated by $R$ cannot both be $p$-hits. In $2R-1$ places only one residue modulo $R$ occurs just once, so two different single-hit classes cannot fit. Conversely, in $2R-2$ places numbered from 0, put the $R$-hit at $R-2$ and the $p$-hit at $R-1$, then exchange them. Each appears only once. Both choices of classes are realizable by the Chinese remainder theorem and give identical words. This proves the second threshold. For $R=11,p=13$ the exchange needs 21 observations while variation of the 13-class alone needs only 15.

## The calculation in SK

The host computes $J,H$ on the **base period alone** and supplies the list of distinct nonzero differences $b-a\bmod R$ between members of $H$. The smallest positive residue after multiplication by $p$ is the smallest circular spacing. The initial minimum $R$ handles an empty list. `Window` uses a Church fold, division with remainder, a comparison and repeated predecessor. It computes $pJ-\delta$, the full threshold in the composite-base case. `Mark` independently tests a supplied number against a list of primes. The general proofs, base gap construction and count of words use external mathematics or host code. We make no claim of priority.

For $R=35$, the longest gaps start at 13 and 19 and have length 3. The two differences are 6 and 29. Multiplying by 41 gives residues 1 and 34, while multiplying by 43 gives 13 and 22. The longest gap alone is insufficient to predict the change in the threshold. For fixed composite $R$ the correction to $pJ$ depends only on $p\bmod R$.

Run `python3 -B research/phase_windows.py --full`. Independent enumeration compares actual words at the threshold and one position earlier for all 474 pairs with squarefree $2\le R\le60$ and prime $R<p\le83$. It checks 24,495 counts in the formula's range through $pJ$. The SK replay checks the ten displayed composite-base cases and the 42 individual answers of the small example. Equality is equality of decoded numerals or selection of the same fresh symbol. A reduction timeout stops verification and cannot be used to declare two words identical.
