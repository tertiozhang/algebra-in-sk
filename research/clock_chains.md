# When only the whole chain fits one clock

[Try a stretch](https://tertiozhang.github.io/algebra-in-sk/#numbers/clock-chains) · [Lesson 45](../book/en/primes.md#clock-chains) · [Experiment](clock_chains.py) · [Two clocks](prime_clocks.md)

Write $R(k,m,h)(n)=\lfloor(kn+h)/m\rfloor$ for the number of ticks in the first $n$ steps, with integer phase $0\le h<m$. A unit drop $D(m,e)=R(m-1,m,e)$ skips tick $e+1$ of each block of $m$. At the next stage count the survivors afresh from 1. Thus a chain from $p$ to $b$ is specified by ordering $p-b$ distinct original positions to delete, one per stage. To implement a deletion set $e$ to the current rank of the position minus one.

A stretch from $m$ to $k$ **fits** if its count function on all natural inputs equals some $R(k,m,h)$. This also covers arbitrary single affine floors. The asymptotic slope must be $k/m$, the output at zero fixes the intercept in $[0,1)$, and rounding the intercept down to a multiple of $1/m$ preserves every output.

**Theorem.** Let $2\le b\le p-3$. A chain from $p$ to $b$ can fit while **every proper consecutive stretch of at least two stages fails to fit** exactly when

$$
b\nmid p \qquad\text{and}\qquad (p,b)\notin\{(5,2),(7,3)\}.
$$

This is an existence statement for each pair. The successful order can always be chosen to give final phase 1.

* For $p\ge8$ the missing output sizes are precisely the nontrivial proper divisors of $p$. Indeed each such divisor is at most $p/2\le p-3$. There are $p-2-\tau(p)$ possible sizes, where $\tau$ counts positive divisors. **All sizes work exactly for prime periods.**
* Every length $L\ge3$ is possible. Take $p=2L+1$, $b=L+1$. A search that insists on first replacing two through $L-1$ adjacent stages by a single clock can miss an exact shortcut. The claim is confined to this family of replacements. It gives no lower bound for arbitrary SK programs.

## A five-stage witness

From 7 delete original positions 1, 2, 4, 5, 6 in order. The phases are 0, 0, 1, 1, 1. The chain keeps positions 3 and 7, exactly the ticks of $R(2,7,1)$. All nine shorter stretches of length at least two fail. The order matters. Delete 1, 5, 2, 4, 6 instead and the final ticks are unchanged, but the first two stages now fit $R(5,7,1)$.

In fact for any odd $p=2a+1\ge7$ keep positions $a,p$, deleting the others in increasing order. The phase list is $a-1$ zeros followed by $a$ ones. The two gaps of deleted positions have lengths $a-1,a$, in the order used in the sparse construction below.

## How to refute a proposed shortcut

Starting with $m$ ticks, draw them on a circle. Mark the $k$ survivors. In any fitting pattern the cyclic distances between successive marks differ by at most one, since tick $j$ occurs at $\lceil(jm-h)/k\rceil$. The same holds for holes, since the skipped count is $R(m-k,m,m-1-h)$. In particular a fitting pattern cannot have both adjacent marks and adjacent holes. Rotations preserve fitting, since shifting the input by $t$ and resetting the count changes the phase to $(h+kt)\bmod m$.

These are necessary tests. For an exact test use the prefix counts $Y(n)$ and set $E(n)=mY(n)-kn$. The full interval of possible integer phases is

$$
\max_{0\le n\le m} E(n) \ \le h\le\
m-1+\min_{0\le n\le m} E(n).
$$

This follows by clearing the denominator in each floor equality. Both sides gain $k$ ticks in another $m$ steps because each stage sends a whole block to a whole block. The finite test therefore decides equality everywhere. The two extrema identify conflicting observations when the interval is empty.

## Why some sizes are impossible

If $b$ divides $p$, the final marks of any fitting chain are equally spaced. After the first deletion their distances in the remaining circle are all $p/b$ except one shorter by 1. This is exactly the spacing of a clock keeping $b$ of $p-1$, up to rotation. The suffix after the first stage already fits.

For $p=2b+1$ the holes of any fitting output come in one gap of length two and $b-1$ gaps of length one. Deleting first from the double gap leaves a fitting suffix with equally spaced marks. That leaves two small cases.

* For $(5,2)$, starting with the singleton forces the first two holes to be at cyclic distances 2 and 3. This prefix fits.
* For $(7,3)$, rotate the holes to positions 1, 3, 5, 6 and by reflection start at 1. If 3 is next, either third choice gives distances 2, 2, 3 for the first three holes, so the prefix fits. If 5 or 6 is next, the last two holes have ranks 2 and 4 among five, so the suffix fits.

In each small argument the given distances determine a rotation of a clock pattern, since only one distance differs from the others.

## Construction when survivors are sparse

Choose the marks of $R(b,p,1)$. Suppose $p>2b$ and $b$ does not divide $p$. The $b$ gaps of holes between consecutive marks are nonempty and take two consecutive sizes. Delete the holes clockwise, exhausting one gap before starting the next.

1. If $p\ge 2b+2$, start with a short gap immediately after a long gap. The last gap is long.
2. If $p=2b+1$, we have $b\ge4$ after the exceptions. Start so the unique double gap comes third.

**Proper suffixes.** Consider at least two deletions still to come. In case 1 the first gap has shrunk by at least one while the last is untouched, or only the last gap remains and still has size at least two. Thus two remaining gap sizes differ by at least two. In case 2, after one or two deletions an empty gap and the double gap coexist. After three or more deletions, the remaining $r$ holes occupy consecutive singleton gaps, $2\le r\le b-2$. Their successive distances are 2 except for the return distance $b+r-2(r-1)\ge4$. In both cases a clock is impossible.

**Stretches ending early.** Work in the circle at the start of the stretch. At its end $k\ge b+1$ positions remain. In sweeping from the first to the last new hole we cross $u\le b-1$ isolated final marks. All other $k-u\ge2$ survivors form one consecutive run on the return arc. Adjacent new holes now rule out fitting immediately. Otherwise the sweep alternates holes and marks. The distances between holes inside it are 2, while the return distance is $k-u+1$. Fitting requires $k-u=2$, hence $k=b+1$ and $u=b-1$.

Such a sweep would visit every gap, deleting one hole per gap. The one outstanding hole must be in the last gap, so that gap had size two and every middle gap had size one. In case 1 the first gap was shorter than the last, forcing $p=2b+1$, excluded there. In case 2 the last gap has size one. This exhausts the proper stretches.

## Construction when survivors are dense

For $p<2b$, set $r=p-b\ge3$. The holes of $R(b,p,1)$ have successive cyclic distances $A=\lfloor p/r\rfloor\ge2$ or $A+1$. Delete them clockwise, starting just after a longest distance. If only one distance is short, choose the start between two long distances, possible since $r\ge3$.

Take any proper stretch of $\ell\ge2$ deletions with $s$ earlier deletions. Write $t=r-\ell\ge1$, so $s\le t$. Distances between the newly deleted holes inside the stretch stay unchanged. Their return distance is the sum of the other $t+1$ distances minus $s$, as all earlier deletions lie on that arc.

* If distances are equal, $A\ge3$ since $p>2r$. The return distance is at least $A+t(A-1)\ge A+2$.
* Otherwise the return arc contains a long distance, so its length is at least $A+1+t(A-1)$. This exceeds every internal distance by at least two unless $A=2,t=1$.
* In that last case, the return distance is at least 5 if $s=0$. If $s=1$, it is at least 4 and some internal distance is 2. Indeed the return arc contains the two distances flanking the starting hole. One is long, and when there is only one short distance both are long by construction.

Thus no proper stretch fits. Equality $p=2b$ was already excluded by divisibility. This proves the theorem.

## SK and evidence

The theorem and both orders were derived externally. With the [lesson's abbreviations](../book/en/primes.md#clock-chains), `Drop = [m e] Rate (Pred m) m e` implements a stage. For $p\ge8$ in the stated range, `CanHide = [p b] Div p b ([q r] r (K 1) Zero)` decides existence using the theorem. It does not synthesize a schedule. The Python constructor supplies each phase. The composed SK program consumes the previous output directly, with no intermediate decoding. Equality refers to natural number observations.

Run `python3 -B research/clock_chains.py --full` from the root.

* The control enumerates all 53,934 orders with fitting final sets through period 9 in the theorem's domain. It reranks survivors and tests membership in the set of clock patterns. Exactly 414 orders qualify.
* The construction is checked through period 55, covering 1,203 pairs and 291,104 stretches including full chains, by intersecting phase bounds.
* For $(7,2),(7,4),(8,5),(11,8)$ the SK replay checks 154 stretch/input pairs through one complete block, including both endpoints. At input 7 the first example takes 203,009 contractions versus 634 for a single clock, including the numeral observation. These counts use the script's terms. Equivalent abbreviations can change the cost.

The circular words here are related to the classical balanced binary words reviewed by [Bulgakova, Buzhinsky and Goncharov](https://arxiv.org/abs/2012.15818). The argument above addresses ordered deletions with reranking and proves the claims directly. No literature priority claim is made.
