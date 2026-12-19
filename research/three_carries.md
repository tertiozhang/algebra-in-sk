# Three digits from carry totals, within one question of optimal

[Experiment](three_carries.py) · [Two-digit inverse](carry_queries.md) · [Worked example](../book/en/primes.md#three-carries)

Let $N(p)$ be the fewest lengths $1\le k<p^3$, fixed in advance, for which the vector of carry counts in $n+k$ determines every $0\le n<p^3$. Count the carry out of the top digit. For prime $p$ the count is $\nu_p\binom{n+k}{k}$ by [Kummer's theorem](https://www.cecm.sfu.ca/organics/papers/granville/paper/binomial/html/node2.html). Equivalently, count copies of $p$ in the next $k$ integers multiplied together and subtract the known count in $k!$. The carry arguments also work in composite bases. The valuation interpretation is only for primes.

**Bounds.** For every integer base $p\ge5$,

$$
\left\lceil\frac{4p-4}{3}\right\rceil\le N(p)\le
\left\lceil\frac{4p-1}{3}\right\rceil.
$$

The two integers differ by **one**. In particular $N(p)/p\to4/3$. The exact values for bases 2 through 7 at the primes are $N(2)=3$, $N(3)=4$, $N(5)=7$, $N(7)=9$. The [previous obstruction](carry_queries.md#a-third-digit-breaks-every-one-of-these-designs) already gives $p+1$ as a lower bound. The sharper small cases use finite elimination below. We make no priority claim.

## Why four questions per three digit values are necessary asymptotically

Write the start as $ap^2+mp+b$. Each question has digits $t,u,l$. Its three contributions are

$$
L=[b+l\ge p],\quad M=[m+u+L\ge p],\quad T=[a+t+M\ge p].
$$

Let a separating family have $q$ questions. We may assume $q<2p$. For each fixed $m,b$ the effective top digits $E=t+M$ must contain every value $1,\ldots,p-1$ to distinguish adjacent top digits. Write $D=q-(p-1)$. At most $2D$ questions can have an effective digit outside that range or sharing its value with another question. Indeed an interior group of size $r\ge2$ uses $r-1$ spare slots and $r\le2(r-1)$. Each boundary entry consumes a whole spare slot.

Every low digit $1,\ldots,p-1$ must occur, or a step in $b$ changes nothing. Let $S$ count the questions whose **nonzero** low digit occurs exactly once. Counting at least two for every other required value gives

$$
S\ge 2(p-1)-q.
$$

Fix the middle digit $m$ and let $b$ increase from 0 to $p-1$. Call a question a mover in this row if its $M$ changes. Each question moves in at most one row, since this requires $m+u=p-1$ and $l>0$.

**The exchange test.** Consider one of the $S$ questions when its low carry switches on. No other low or middle carry changes at this step. If this question does not move, its effective digit must be a boundary or a repeated value. Otherwise take the unique interior value $E$ and decrease $a$ from $p-E$ to $p-E-1$ at that very step. Exactly its top carry drops. Its total stays fixed and so does every other total, a collision.

There is a row with at most one mover because $q<2p$. At the beginning at most $2D$ questions are boundary or repeated. A sole mover must already be among those, since leaving a unique interior value would uncover it. Its arrival can make at most one previously unique interior question repeated. Thus $S\le2D+1$. If the mover is outside the $S$ questions it uses up one of the initial slots, giving $S\le2D$ in that row. The latter bound holds also with no mover.

* If any row has no mover or a sole mover outside the $S$ questions, then $2(p-1)-q\le2D$, as required.
* Otherwise every row has a mover among the $S$ or at least two movers. Counting each question at most once gives $2p\le q+S\le q+2D+1$, even stronger.

## A construction using two copies of the same run

For $p\ge6$ put

$$
d=\lceil(p-1)/3\rceil,\quad w=p-2d-1,\quad e=d+w.
$$

Both $w$ and $p-e-w$ are positive. Start with slots $j=1,\ldots,p$ at lengths $jp(p-1)$. Apply the offsets below. Two offsets in one slot give two questions.

| Slots | Offsets |
|---|---|
| $1\le j<d$ | $-(j+1),\ d-j$ |
| $d\le j<e$ | $d,d+1,\ldots,e-1$ in order |
| $j=e$ | $-1,\ p-d-1$ |
| $e<j\le p-w$ | 0 |
| $p-w<j\le p$ | $d,d+1,\ldots,e-1$ in order |

All lengths are distinct and strictly between 0 and $p^3$. There are $d$ paired slots and $p+d$ questions. At $p=7$ the grouped lengths are

$$
(40,43),\quad86,\quad129,\quad(167,172),\quad210,\quad254,\quad297.
$$

### Step 1. Locate the low digit by comparisons

Write $R=p-a$. At a slot with nonnegative offset $y$, let $L=[b+y\ge p]$. The middle carry is $M=[m+L\ge j]$. With offset $-x$ it becomes $M=[m+L\ge j+1]$ and $L=[b\ge x]$. Both total counts have the same form

$$
L+[j>R]+(1+[j=R])M.
$$

In a pair $(-x,y)$ the first count exceeds the second **exactly** when $x\le b<p-y$. Inside the interval the middle carries agree and the low carries differ. Outside it the first middle carry is at most the second and the low carries agree.

In the order $e,1,2,\ldots,d-1$ the marked pairs grow by one per step up to $b=d$, then slot $e$ turns off at $d+1$. The others turn off one at a time at $p-d+1,\ldots,p-1$. This distinguishes all low digits except two kinds of ties.

1. The two ends $b=0,p-1$ have no marks.
2. Throughout $d+1\le b\le p-d$ the marks are constant. Each further step in this range activates one more low carry at the right end of **both** copies of the run.

### Step 2. Decode under a proposed low digit

For a pair use its negative member minus 1 if $b\ge x$, otherwise its positive member unchanged. Either choice leaves middle carry $[m\ge j]$. In a single slot subtract its known low carry. Call a single slot shifted if that carry is 1. Its middle test then starts at $j-1$.

Together the middle carries after selection are a prefix of length $c=m+[m+1\text{ is shifted}]$. The cleaned row becomes

$$
H_j=[j>R]+(1+[j=R])[j\le c].
$$

This is the [two-digit block formula](carry_queries.md#a-constructive-inverse), now allowing $c=p$. If $c<R$, the ones contain a block of zeros on $c+1,\ldots,R$. Otherwise the ones contain a block of twos on $R,\ldots,c$. Both $R$ and $c$ are recoverable. If $m=c-1$ and $m=c$ are both possible, slot $c$ is shifted and $c+1$ is not. This can only be the end of the first run, $c=e-1$. Slot $e$ then has an active positive member because $b\ge d+2$. Its middle test $[m+1\ge e]$ distinguishes the two candidates. Thus a fixed low digit cannot give two solutions.

### Step 3. Eliminate the remaining ties

Suppose $b<b'$ give identical raw answers. Denote the cleaned rows by $H,H'$. In the constant-mark range the selected pair members coincide. Hence $H-H'$ is positive precisely on two nonempty separated intervals, the newly shifted slots in the two runs, and zero elsewhere.

For $b=0,b'=p-1$ this same sign pattern holds. At every pair the early positive member gives $H_j$, at least as large as the early negative member. The latter equals the late negative member $1+H'_j$. Every single slot in either run contributes a difference of 1. The unchanged slots between the runs contribute 0. Thus the two intervals are $[1,e]$ and $[p-w+1,p]$.

Here is a useful fact about the block formula. When $H\ge H'$ and strict inequality occupies two separated intervals, **one interval must start at $c'+1$**, where $c'$ is the prefix length for $H'$.

* With two zero blocks, the zero block of $H$ lies inside that of $H'$. The left difference begins at the first zero of $H'$.
* With two blocks of twos, the block of $H'$ lies inside that of $H$. The right difference starts immediately after the last two of $H'$.
* With opposite kinds the upper row has twos and the lower row has zeros. Their blocks must be separated, so one difference starts at the first zero of $H'$.

But a newly shifted run starts at some $s$ with slot $s$ shifted and slot $s-1$ unshifted in the later selection. Its prefix length $m'+[m'+1\text{ is shifted}]$ cannot equal $s-1$. This rules out both starts in the constant-mark range and the second start in the endpoint case.

The only remaining possibility is the endpoint case with $c'=0$. Then $H'$ starts with a zero and $H_1=1$ by the same block argument. At slot 1 the early positive member therefore reads 1. The late positive member has both a low and a middle carry, so reads at least 2. This final contradiction proves the construction separates all starts.

## Small bases and independent checks

For the upper bounds in small bases the following lists can be checked directly.

| Base | Lengths | Distinct rows |
|---|---|---:|
| 2 | 1, 2, 4 | 8 |
| 3 | 2, 7, 14, 19 | 27 |
| 4 | 2, 12, 24, 35, 37, 48 | 64 |
| 5 | 18, 21, 40, 59, 62, 80, 100 | 125 |

**Eliminating a whole size.** To test $p+1$ questions, require each of the three digit columns to include $1,\ldots,p-1$ when the lower input is zero. That leaves just two extra entries per column. Lift the already chosen lower parts $x$ modulo $Q$ by choosing a digit $t$. Over lower inputs $z=0,\ldots,Q-1$ the effective digit $t+[x+z\ge Q]$ must keep covering all required values. For each $1\le t<p$ we need

$$
\min\{x:\text{digit }t\}\le \max(\{0\}\cup\{x:\text{digit }t-1\}).
$$

Otherwise all entries at $t$ would move away before any arrival from $t-1$. A zero lower part never moves. Equal thresholds are allowed. Apply this at $Q=p,p^2$ in succession. The generator chooses multisets within each digit and keeps ties in lower parts until the last lift. Only then can duplicate final lengths and zero be discarded.

| Base | Sets of size $p+1$ before pruning | Surviving coverage | Separating |
|---|---:|---:|---:|
| 3 | 14,950 | 525 | 40 |
| 4 | 7,028,847 | 4,908 | 0 |
| 5 | 4,465,475,476 | 34,839 | 0 |
| 7 | 4,274,341,943,967,810 | 1,178,028 | 0 |

The last column uses complete row comparisons with early exit on a duplicate. Since extra questions preserve separation, eliminating a size also eliminates all smaller sizes. Thus 7 and 9 are exact for bases 5 and 7. Base 4 needs six questions and is outside the bound stated for $p\ge5$.

Run `python3 -B research/three_carries.py --full`. The program checks the displayed designs in bases 2 through 13 on all 8,280 starts, compares with direct binomial valuations for the prime bases, runs the inverse for bases at least 5 and repeats the coverage searches. At base 3 it checks the pruning against all four-subsets. The SK checks use all 503 starts in bases 2, 3, 5 and 7. Each question composes three existing [digit operations](kummer_blocks.md). For the paired examples the [comparison term](number_choice.py) consumes both unreduced totals directly. The host chooses lengths and digits, reconstructs the start and checks the results. The bounds are external mathematical proofs. No timeout counts as a rejected candidate.

The grouped construction grew out of trying nearby offsets on either side of a two-digit question. Splitting every second slot cost about $3p/2$ questions. Repeating the same sequence of offsets in two separated runs lets each change in the low digit appear twice without requiring a pair at every such change. The bounds leave a choice of two consecutive values in larger bases. They do not cover adaptive questions.

[The exact lower bound](carry_bound.md) now closes the gap for every prime and shows how to return a pair of indistinguishable starts for any undersized list in bases at least 6.
