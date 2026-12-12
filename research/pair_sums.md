# What do pair sums forget?

Take a set of $n\ge2$ distinct integers. Its **table** is the sorted list of $a_i+a_j$ for $i<j$. Equal sums keep separate places. We know $n$. The SK programs below work with nonnegative integers. The polynomial proof also permits negative integers.

* Different sets can give the same table precisely at sizes $2,4,8,16,\ldots$. This is an existence statement for each size.
* For eight numbers, any ambiguity forces central symmetry. Under that symmetry promise, the first **four** entries and the **14th** entry determine the entire table and all possible originals. At most three sets survive.
* Under that promise, recovering the full table takes exactly five entry queries in the worst case. This counts readings, without charging an algorithm for obtaining the sorted order. It says nothing about the shortest possible bit encoding.
* For eight numbers without the symmetry promise, deciding uniqueness takes exactly six readings in the worst case. [Proof and executable certificate](#exactly-six-readings-decide-uniqueness-without-a-symmetry-promise)

The power-of-two obstruction is classical. See [Selfridge and Straus, *On the determination of numbers by their sums of a fixed order*](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/selfridgeorig.pdf), Theorems 1 and 2. [Gordon, Fraenkel and Straus](https://msp.org/pjm/1962/12-1/pjm-v12-n1-p17-p.pdf) establish the bound of three for eight and give a construction in a wider setting. Here we derive an ordered integer decoder, a query bound and a count by diameter, then implement the calculations in SK. No claim of priority is intended.

## A polynomial test for ambiguity

Suppose two sets give the same table. Translate both by the same amount so their joint minimum is zero. Write $U(X)=\sum_{a\in A}X^a$, and define $V$ from the other set. If $E_U$ encodes the table by exponents with multiplicity, then

$$
2E_U(X)=U(X)^2-U(X^2).
$$

The square counts ordered pairs. Removing the diagonal leaves each unordered pair twice. Put $D=U-V$ and $Q=U+V$. The two tables agree precisely when

$$
D(X^2)=D(X)Q(X).
$$

For different sets $D$ is nonzero. Since $Q(0)>0$, comparing the first nonzero exponents on both sides gives $2h=h$. Thus $D(0)\ne0$ and the smallest elements differ. The same comparison at the high end gives $\deg D=\deg Q=d$.

At $X=1$ write $D(X)=(X-1)^r H(X)$ with $H(1)\ne0$ and $r\ge1$. Cancel $(X-1)^r$ before substituting 1. This gives $2^r=Q(1)=2n$. In particular, **knowing just the minimum in addition to the whole table always removes the ambiguity**. For $n\ge3$, one can also find all answers without knowing the minimum. Try $b+c$ among positions 3 through $n$, where $a<b<c$ are the smallest three. Only sums involving $a$ can be smaller than $b+c$. The first two entries $p,q$ give $2a=p+q-(b+c)$. Once $a$ is known, subtract the sums among the numbers already found. The least remaining sum pairs $a$ with the least missing number. Reject any missing copy, repeated element or nonintegral minimum. This is the independent `recover` algorithm. For $n=2$ simply split the single total.

### Constructing both sides in SK

Reuse [the exchange step](power_twins.md) with positive shifts $h$. It sends $(U,V)$ to $(U+X^h V,V+X^h U)$. Starting from $(1,0)$ gives

$$
D=\prod_h(1-X^h),\qquad Q=\prod_h(1+X^h).
$$

Each factor satisfies the required identity. Choosing shifts $1,2,4,\ldots,2^{r-1}$ makes all subset sums distinct, with $2^{r-1}$ entries on each side. The powers here supply witnesses for all sizes. The inverse search imposes no digit representation.

**Do not cancel common elements.** For shifts 1, 2, 3 the raw sides are $[0,3,4,5]$ and $[1,2,3,6]$. Both tables are $[3,4,5,7,8,9]$. Removing 3 from each side leaves the same difference $D$ but changes $Q$. The new tables are $[4,5,9]$ and $[3,7,8]$, although the totals and the sums of squares still agree.

### Why symmetry is forced for eight

Every root of $D$ is nonzero and remains a root after squaring. Its forward orbit is finite, so it is a root of unity. Conjugation therefore pairs each root with its inverse, preserving multiplicities. Thus $D^*(X)=X^dD(1/X)$ is a scalar multiple of $D$. Comparing at 1 after removing the zero of order $r$ gives $D^*=(-1)^rD$. Reversing the polynomial identity gives $Q^*=Q$.

For even $r$ both originals are symmetric about $d/2$. For odd $r$ each is the reflection of the other. The mean before translation is known because the sum of the table is $(n-1)$ times the sum of the original. Hence in the odd case a fixed original has at most one alternative. For eight, $r=4$, so every member of an ambiguous family is symmetric. A valid asymmetric eight has a unique inverse from its **full** table.

## Five readings and three gaps

Write a symmetric set as

```text
a, b, c, d, m−d, m−c, m−b, m−a         a < b < c < d < m−d.
```

Exactly four sums equal $m$. Reflection pairs the other 24 sums about $m$, so positions 13 through 16 all read $m$. Put $p=a+b$, $q=a+c$, $y=c-b=q-p$. The three distances of interest are

$$
B=b-a,\qquad U=d-c,\qquad V=m-d-c,\qquad U<V.
$$

They satisfy $m=p+2y+B+U+V$. The **twelve sums below** $m$ have the following description, with all repetitions retained.

| Which entries | Values |
| --- | --- |
| Three fixed entries | $p,\ q,\ m-y$ |
| Three per gap $g$ in $[B,U,V]$ | $q+g,\ m-g,\ m-y-g$ |

To check it, the six pairs within the lower half give $p,q,q+U,q+B,m-y-V,m-V$. The other six are $m$ minus each of the six positive distances in the lower half. These give $m-B,m-y-B,q+V,m-y,m-y-U,m-U$.

Write the three gaps in sorted order $i\le j\le z$. The table depends only on their sizes. Its first two entries are $p,q$. Its next two are $r=q+i$ and $t=q+j$. Indeed $m-y-g$ equals $q$ plus the other two gaps, so even its smallest possibility exceeds $q+j$. The other terms are larger still. Thus the sorted gaps can be **read back** exactly.

$$
i=r-q,\qquad j=t-q,\qquad z=m+p-r-t.
$$

Try each **distinct** gap as $B$. Put the remaining two in increasing order $U<V$, rejecting equality. Recover

$$
a=(p-B)/2,\quad b=p-a,\quad c=q-a,\quad d=q+U-a.
$$

Reject nonintegral $a$ and, for natural numbers, negative $a$. These tests suffice on promised inputs. In fact $b-a=B$, $c-b=y$, $d-c=U$ and $m-2d=V-U>0$. Each choice gives the same table by the formula above. Different choices of $B$ give different minima. On untrusted data first check $0<p<q<r\le t<m$, $j\le z$, the existence of a valid branch, and the whole table if supplied. The SK branches take **valid readings** as their input contract. They do not certify arbitrary tables.

### Why four readings can never suffice uniformly

Restrict all eight numbers to $[0,N]$. Choose any integer $m$ between $\lceil N/2\rceil$ and $N$. Choose four distinct nonnegative integers strictly below $m/2$, then reflect them in $m/2$. This gives at least a constant times $N^5$ different sets for large $N$. Each table comes from at most three. Four answers to entry queries, even if the next position depends on earlier answers, have at most $(2N+1)^4$ possible transcripts for a deterministic algorithm. This cannot distinguish all tables. The argument concerns exact recovery of the **table** under the symmetry promise. Even 28 answers may fail to identify the original set.

### The first three-way ambiguity and all its sizes

Translate a family until the smallest element across its three originals is zero. Its joint diameter is now $m$. All three choices work exactly when $i<j<z$, the gaps have the same parity as $p$, and $z\le p$. Normalization forces $p=z$. Write

$$
i=1+s,\quad j=i+2+2u,\quad z=j+2+2v,\quad y=1+w
$$

with $s,u,v,w\ge0$. Then $m=16+4s+6u+4v+2w$. Conversely each such quadruple gives exactly one normalized table with three originals. The five readings recover the parameters uniquely. The first instance, at 16, has $p,q,r,t=5,6,7,9$.

```text
0  5  6  7   9  10  11  16
1  4  5  6  10  11  12  15
2  3  4  7   9  12  13  14
```

The three rows have equal sums of first, second and third powers, while their fourth powers separate them. More generally the order $r$ of $D$ at 1 gives agreement of the first $r-1$ power sums and disagreement at $r$ by applying $X\,d/dX$ repeatedly.

At diameter $16+2h$ the number of normalized tables with three originals is the coefficient of $X^h$ in

$$
\frac{1}{(1-X)(1-X^2)^2(1-X^3)}.
$$

The two factors of weight 2 are separate choices. This lets the [earlier stream for counting representations](forward_steps.py) count tables without generating a single row.

## Closed programs

Brackets without commas denote [SK abstraction](clock_bit.py). Lists with commas expand by `Cons` and `Nil`. Use [Scott lists and Fold](partitions.py), [Church numbers and Plus](natural_numbers.py), [truncated Sub](divisor_levels.py), [the boolean Le](circle_order.py), [quotient and remainder Div](number_division.py) and [Allow, Unit and At](forward_steps.py). `N` is successor. In `Pick` the argument `b` is the **gap** $B$. The quotient `a` is the minimum and the remainder `h` selects the empty list on an odd difference.

```text
Scan := [g w] w ([x l] Fold ([y u] Cons (Plus x y) u) (g g l) l) Nil
Deck := Scan Scan
Gaps := [m p q r t f] f (Sub r q) (Sub t q) (Sub (Plus m p) (Plus r t))
ReadGaps := [m p q r t] Gaps m p q r t ([i j z] [i,j,z])
Mirror := [m p q u a] [a, Sub p a, Sub q a, Sub (Plus q u) a,
  Sub m (Sub (Plus q u) a), Sub m (Sub q a), Sub m (Sub p a), Sub m a]
Pick := [m p q b u v] Le (N u) v
  (Le b p (Div (Sub p b) 2 ([a h] h (K Nil) (Mirror m p q u a))) Nil) Nil
First  := [m p q r t] Gaps m p q r t ([i j z] Pick m p q i j z)
Second := [m p q r t] Gaps m p q r t ([i j z] Pick m p q j i z)
Third  := [m p q r t] Gaps m p q r t ([i j z] Pick m p q z i j)
Low := [m p q i j z] [p, q, Sub (Plus m p) q,
  Plus q i, Sub m i, Sub (Sub (Plus m p) q) i,
  Plus q j, Sub m j, Sub (Sub (Plus m p) q) j,
  Plus q z, Sub m z, Sub (Sub (Plus m p) q) z]
Reflect := [m w] Fold ([x l] Cons x (Cons (Sub (Plus m m) x) l)) [m,m,m,m] w
Expand := [m p q r t] Reflect m (Gaps m p q r t (Low m p q))
Triples := Allow 3 (Allow 2 (Allow 2 (Allow 1 Unit)))
```

`Deck` pairs a head with its tail, then visits the tail. It produces a list in traversal order. `Expand` builds the table in reflected pairs from the five readings. Compare them after sorting. Neither term needs sorting inside SK. The host supplies the five readings at the indicated positions, collects the three branch outputs, discards empty lists and coalesces identical originals. It never discards equal pair sums. For the raw construction `Deck (Make shifts K Cons Nil)` and `Deck (Make shifts (S K) Cons Nil)` read the two sides using [Make](power_twins.py). The stream `Triples` needs only a coefficient reader.

## Exactly six readings decide uniqueness without a symmetry promise

The input is a **valid sorted table** formed from eight distinct natural numbers, including zero as an allowed value. One query reads one entry at a chosen position, counting from 1. The goal is only to decide whether there are at least two originals. Even if the next query can depend on earlier values, the exact deterministic worst-case cost is **six**.

**Upper bound.** Read positions 13 and 16. Equality means at least four pairs give the same sum. Such pairs cannot share an element, so they use up all eight elements and pair them by reflection. Conversely symmetry gives equality at these positions. If the readings differ, the polynomial proof forces uniqueness. If they agree, read the first four values and use the gap decoder. This also recovers the full table in the symmetric case. With unequal middle readings it gives a uniqueness verdict, without reconstructing the unknown row.

The symmetry test matters. For 0 through 7 and for the row obtained by replacing 7 with 8, the readings at 1, 2, 3, 4 and 14 agree. The last sum changes from 13 to 14.

**Lower bound by a finite certificate.** Start with the table of $[2,10,20,26,32,38,48,56]$. Its other two originals are $[0,12,22,28,30,36,46,58]$ and $[3,9,19,27,31,39,49,55]$. For **every** choice of five positions, there exists another table with exactly one original that agrees at those positions. The witness can depend on which five positions were read. We do not need a single rival matching all 28.

Run the following Python block from `research/`. The independent `recover` algorithm above searches over all integers. A rival with a unique integer inverse that is nonnegative is also unique over natural numbers. The bounded families supply witnesses only. Their bounds impose no restriction on possible inverses.

```python
from itertools import combinations, product
from math import comb
from pair_sums import deck, recover

base = (2, 10, 20, 26, 32, 38, 48, 56)
table = deck(base)
answers = recover(table, 8)
assert len(answers) == 3 and all(row[0] >= 0 for row in answers)
covered = set()

def compare(row):
    assert row[0] >= 0 and all(x < y for x, y in zip(row, row[1:]))
    other = deck(row)
    same = [i for i in range(28) if table[i] == other[i]]
    if len(same) >= 5 and recover(other, 8) == [row]:
        covered.update(combinations(same, 5))

for shifts in product((-1, 0, 1), repeat=8):
    compare(tuple(x + d for x, d in zip(base, shifts)))
print(len(covered))
for half in combinations(range(29), 4):
    compare(half + tuple(58 - x for x in reversed(half)))
print(len(covered))
assert len(covered) == comb(28, 5) == 98280
```

The first family covers 97,888 choices. The second fills the remaining 392. To see why this rules out adaptive strategies, run such a strategy on the fixed ambiguous table. If it stops within five queries, extend the positions read to any five distinct positions. The corresponding unique rival would have led to exactly the same answers, the same next queries and the same verdict, a contradiction. This finite verification proves a lower bound for arbitrary ranges of input values because the task must work on these particular instances too.

### The six readings as one SK decision

Here `u,v` denote the entries at 13 and 16. `K` selects the first branch and `0 = K I` the second. A repeated gap leaves just one possible first gap value because the remaining gaps must differ. With three distinct gaps, at least two must pass the parity and size test. This avoids constructing or comparing the rows.

```text
Fits := [p b] Le b p (Div (Sub p b) 2 ([a h] h (K 0) K)) 0
TwoOf := [a b c] a (b K c) (b c 0)
Many := [p i j z] Le (N i) j
  (Le (N j) z (TwoOf (Fits p i) (Fits p j) (Fits p z)) 0) 0
Amb := [p q r t u v] Le v u (Gaps u p q r t (Many p)) 0
```

`Amb 5 6 7 9 16 16 1 0` gives 1. `Amb 1 2 3 3 7 7 1 0` gives 0, as does `Amb 1 2 3 3 7 8 1 0`. The last call can ignore all four small sums. Even the open term `Amb p q r t 7 8 1 0` reduces to 0 with all four variables untouched. The input is promised valid, so testing `v ≤ u` suffices. `Amb` assumes nonnegative originals. For signed originals one would drop the lower bound and change the representation.

## Checks and limits

Run `python3 -B research/pair_sums.py` and `node research/check_symbols.js`. The proof that five queries can fail without symmetry has its own executable block above. The formulas and programs were designed by hand. The search finds the originals and groups actual tables by multiplicity. The arguments above are mathematical proofs outside the evaluator.

* The independent multiset inverse tests every set of sizes 3 through 7 in $[0,11]$ and size 8 in $[0,16]$, in all 27,533 sets. It also checks a signed example and an impossible table.
* For each $m$ from 7 through 32, form all symmetric nonnegative sets and group by the **full** table. The 12,376 sets give 8,181 tables with one answer, 1,748 with two and 233 with three. Each group agrees with the gap decoder. After normalization the counts for diameters 16, 18, …, 32 are 1, 1, 3, 4, 7, 9, 14, 17, 24.
* Two reduction engines check the table, gaps and all three branches for three examples, including a tied reading. They check forward sums from the six distinct answers, four compositions with `Make` and nine stream coefficients. The bound is 500,000 contractions per observation. Exhaustion means unknown. The browser also compares the SK expansion and forward tables against direct integer sums in the JavaScript test.

[Try the three examples](https://tertiozhang.github.io/algebra-in-sk/#numbers/pair-sums) · [English lesson](../book/en/natural-numbers.md#can-five-numbers-tell-us-all-28-sums) · [中文教材](../book/zh/natural-numbers.md#五个数能告诉我们全部-28-个和吗) · [Source](pair_sums.py)
