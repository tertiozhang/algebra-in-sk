# The exact number of fixed carry queries for three digits

[Construction](three_carries.md#a-construction-using-two-copies-of-the-same-run) · [Collision finder](carry_bound.py) · [Example for beginners](../book/en/primes.md#carry-bound)

**Theorem.** Choose lengths $1\le k<p^3$ before receiving any answers. For every prime $p$ the minimum number of lengths whose binomial valuations $\nu_p\binom{n+k}{k}$ identify every $0\le n<p^3$ is

$$
N(p)=\left\lceil\frac{4p-1}{3}\right\rceil.
$$

Equivalently one can ask how many factors of $p$ occur in the product of the next $k$ integers after $n$, since subtracting $\nu_p(k!)$ gives the valuation above. [Kummer's theorem](https://doi.org/10.1515/crll.1852.44.93) gives the number of carries in $n+k$, including the carry out of the top digit. See [Granville's proof](https://www.cecm.sfu.ca/organics/papers/granville/paper/binomial/html/node3-an.shtml). In this range one can also count multiples of $p,p^2,p^3$ separately. For each power $Q$ the excess is $\lfloor(n+k)/Q\rfloor-\lfloor n/Q\rfloor-\lfloor k/Q\rfloor$, precisely its carry.

For the carry problem itself, the same formula holds in every integer base $p\ge2$ except $N(4)=6$. No valuation interpretation is assumed for composite bases. All questions use the same unknown, with exact answers and no adaptive choices. We make no claim of priority.

The [previous proof](three_carries.md) supplies the construction for $p\ge6$ and the small cases by explicit lists, a general obstruction and finite elimination. Here we prove the matching lower bound for $p\ge6$. First we show why at least two units of weight are needed at each interior threshold. The key step is to follow the **same weight across several rows**, which rules out the final candidate size.

## 1. Counting one row

Suppose a separating list has $q=\lceil(4p-1)/3\rceil-1$ lengths. A shorter list could always be padded to this size. Write $n=ap^2+mp+b$ and $k=tp^2+up+l$. In one question the three carries are

$$
L=[b+l\ge p],\quad M=[m+u+L\ge p],\quad T=[a+E\ge p],\qquad E=t+M.
$$

The answer is $L+M+T$. Fixing $m$ and sweeping $b$ from 0 to $p-1$ makes one row. Every low digit $1,\ldots,p-1$ must occur in the list to distinguish adjacent $b$. Every middle digit $1,\ldots,p-1$ must likewise occur by considering adjacent $m$ at $b=0$. At any $m,b$, each interior threshold $E=1,\ldots,p-1$ is needed to distinguish adjacent $a$.

Call a question single if its low digit is nonzero and occurs just once. Let $S$ count these questions and $z$ count zero low digits. Every other required low digit occurs at least twice. Thus

$$
S\ge 2(p-1)-q+z.
$$

Place weights at the possible thresholds $0,\ldots,p$ of a row.

* If $E$ stays fixed, place 1 there for a single question and 2 otherwise.
* If $E$ changes, place 1 at $t$ and 1 at $t+1$. This happens only for $m=p-1-u$ and $l>0$.

**Each interior threshold has weight at least 2.** A sole moving contribution would leave the threshold absent at one end of the row. A sole stationary single question also fails. When $b$ rises from $p-l-1$ to $p-l$, only its low carry changes. Its middle carry stays fixed. Simultaneously decrease $a$ from $p-E$ to $p-E-1$. Only its top carry drops, cancelling the low carry. This gives two different starts with identical answers.

Let $h_m$ count the single questions moving in row $m$. Each moves in just one row. The total row weight is $W+h_m$ with

$$
W=2q-S\le3q-2(p-1)-z\le2p-z,\qquad \sum_m h_m=S.
$$

Call a row quiet if $h_m=0$. A question with a repeated low digit can still move in that row.

## 2. Moving two units across a cut

There are at least two quiet rows. Indeed $S\le q<2p$, so some row has $h_m\le1$. Its required weight implies $S\le 2q-2(p-1)+1<p$ for $p\ge6$. Hence a quiet row exists and gives $W\ge2p-2$. Now $S\le2q-2(p-1)\le p-2$.

For $0\le i\le p-1$ define the excess in the prefix through $i$ by

$$
C_i(m)=\sum_{j=0}^{i}\text{weight at }j-2i.
$$

It is nondecreasing in $i$ since each interior threshold has weight at least 2. In a quiet row it lies between 0 and $W-2(p-1)\le2$. In particular $C_0$ is the weight at 0. The complementary excess $W-2(p-1)-C_{p-1}$ in a quiet row is the weight at $p$.

Between any two quiet rows in increasing order the weight belonging to each question only moves right. A single question has weight 1 at either observation. Every other question has weight 2, possibly split between adjacent positions. In detail, a question with $l>0$ and weight 2 places its units at $(t,t)$ before row $p-1-u$, at $(t,t+1)$ in that row, and at $(t+1,t+1)$ afterwards. For $l=0$ both units move together after that row. So no other question can offset a loss in a fixed prefix.

* For two quiet rows $r<s$, take a question with $u=p-1-r$, which exists since $r\le p-2$. It cannot be single. Its contribution to the prefix through its own $t$ drops by at least one from $r$ to $s$. This also holds for $l=0$, when both units move between rows. Hence $W\ge2p-1$.
* Consequently $S\le2q-2p+1\le p-3$. Take three quiet rows $r<s<v$. A question with $u=p-1-s$ has both units at $t$ in row $r$ and both at $t+1$ in row $v$. The prefix through $t$ loses at least 2. Therefore $W=2p$.

To attain $W=2p$ we must have $z=0$ and $3q=4p-2$. In particular $p=3d+2$, $q=4d+2$ and $S=2d$. There are at least $d+2$ quiet rows. In particular this already excludes the proposed smaller size in the other two residue classes.

## 3. The end positions cannot both disappear

If $1\le m<p$ and at $b=0$ all effective digits $t+[m+u\ge p]$ lie in $1,\ldots,p-1$, compare the two digit triples

$$
(p-1,m,0)\quad\text{and}\quad(0,m-1,p-1).
$$

Since every $l>0$, the first has low carry 0 and the second has low carry 1. The middle carries agree. At every interior threshold the first has top carry 1 and the second has top carry 0. All the totals match. Thus separation requires at least one endpoint, 0 or $p$, to be occupied at the beginning of each such row.

For $d\ge3$ choose five quiet rows $r_1<\cdots<r_5$. At the cut $i$ belonging to a question with $u=p-1-r_2$, the excess drops by at least 2 between rows $r_1$ and $r_3$. So $C_i(r_3)=0$ and threshold 0 is empty. At the cut $j$ for $u=p-1-r_4$, the excess drops by at least 2 between $r_3$ and $r_5$. Thus $C_j(r_3)=2$ and threshold $p$ is empty. This contradicts the endpoint requirement. Together with the small cases, this finishes the proof for every prime.

### The remaining composite base 8

Here $d=2$. Five quiet rows would suffice as above. If there are just four, write them $r_1<r_2<r_3<r_4$. Every other row has exactly one moving single since $S=4$. Choose cuts $i,j$ as above using $u=p-1-r_2,p-1-r_3$ respectively. We have $C_j(r_2)=2$ and $C_i(r_3)=0$. The right endpoint is empty throughout row $r_2$ and the left endpoint throughout $r_3$.

For any row $r_2<m<r_3$, the one moving single has top digit $t_\ast$. Comparing with $r_1$ gives $C_i(m)\le[t_\ast+1\le i]$. Indeed the chosen question of weight 2 has already moved both units right of $i$, and the moving single can add only its extra unit at $t_\ast+1$. Symmetrically the excess in the suffix strictly beyond $j$ is at most $[t_\ast>j]$ by comparison with $r_4$. The total excess is 3 here, so $C_i(m)\le1$ and $C_j(m)\ge2$, forcing $i<j$. Both indicators cannot equal 1. No intervening row can therefore contain both endpoints.

As $z=0$, the effective digits at the end of any row equal those at the beginning of the next. There must always be an endpoint at these joins. Changing from left only to right only would require a row containing both. This final contradiction proves the base 8 case as well.

## Constructive checks

The proof yields an algorithm for **any** undersized list in base at least 6. Test for missing low and middle digits. Build the threshold weights row by row. If an interior bin has weight below 2, extract the corresponding adjacent pair or the exchange in section 1. Also test the endpoint pair in section 3 whenever all low digits are nonzero. The proof guarantees at least one witness. The same argument applies to shorter lists directly since all upper bounds on weight and on the number of singles are then at least as strong. This costs $O(p(q+p))$ elementary operations and $O(q+p)$ working space, without comparing all pairs of starts.

A tempting failed construction in base 11 gives these 14 lengths.

```text
108 112 217 221 333 444 555 666 769 777 883 994 1105 1216
```

It gives 1,322 distinct rows among 1,331 starts. Yet 21 and 1,232 agree on every answer, giving the row `2 2 1 2 1 1 1 1 1 1 1 1 1 1`. They are the endpoint pair at $m=2$. This example rules out only that list. The weight argument rules out **every** list of size 14. The previous construction gives 15.

Run `python3 -B research/carry_bound.py --full`. The host extracts and checks 41,148 witnesses in bases 6 through 41 by deleting one question from the construction, rotating the remaining low digits, and trying the failed family above in bases of the form $3d+2$. Rotations can repeat lengths. They test the extractor, without any sampling claim about optimal designs. For the base 11 example and all nine single deletions in base 7, both starts are independently checked by direct binomial valuation and by composing the three [SK digit operations](kummer_blocks.md). These cover all five return reasons. The general argument is an external proof. The finite SK replays check individual counterexamples. A reduction timeout would interrupt a check, never certify a collision.
