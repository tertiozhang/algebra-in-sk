# Triangle paths and the memory needed to predict a count

[Interactive example](https://tertiozhang.github.io/algebra-in-sk/#numbers/triangle-paths) · [Lesson with SK definitions](../book/en/natural-numbers.md#why-can-a-longer-perimeter-give-fewer-triangles) · [Source](triangle_paths.py) · [中文记录](../研究日志.md#triangle-paths)

Write $T_n$ for the number of unordered triples of positive integer side lengths with perimeter $n$ satisfying the strict triangle inequality. The counts at 9, 10 and 11 are 3, 2 and 4. The drop and the rise have different causes. A path ends when the shorter sides coincide. A path begins when the longer sides coincide.

This particular count lets us compare three notions of memory.

| Task | Exact minimum | Assumptions |
| --- | ---: | --- |
| Predict the next complete count | 2 readings | Unknown starting perimeter at least 3, arbitrary prediction rule |
| Predict the next residue modulo a fixed $m\ge2$ | 8 readings | Unknown starting perimeter, only consecutive residues available |
| Generate the entire count sequence by a fixed homogeneous linear update | 9 scalar coordinates | Rational linear state and linear output, no free constant or external clock |

The middle statement holds even if the start is required to be arbitrarily late. Eight residues also identify the start modulo $12m$. Below we give a general version for weighted sums. These are claims about observations or linear coordinates. They place no lower bound on the number of SK leaves, reduction steps or bits of storage.

## From three moves to one closed program

For $1\le a\le b\le c<a+b$, set $r=b-a$, $d=c-b$, $e=a+b-c$. Then

$$
(a,b,c)=r(0,1,1)+d(1,1,2)+e(1,1,1),\qquad n=2r+4d+3e.
$$

Each vector increases just one of the three parameters by one. The inequalities become $r,d\ge0$ and $e\ge1$. This gives a bijection, including cases with equal sides. Use a fixed order R, D, E, so permutations of moves introduce no duplicates. The intermediate objects before E need not be triangles.

This reconstruction uses a classical enumeration. See the [parameterization in Ekhad and Zeilberger’s note](https://sites.math.rutgers.edu/~zeilberg/mamarim/mamarimPDF/TriIntSides.pdf) and [Hirschhorn’s partition bijection and nearest-integer formula](https://web.maths.unsw.edu.au/~mikeh/webpapers/paper74.pdf).

Let $U$ admit R alone, $V$ admit R then D, and $T$ require a final positive number of E moves. Start $U_0$ at the origin, $U_1$ empty, $V_{-4},\ldots,V_{-1}$ empty, and $T_0,T_1,T_2$ empty. If $\oplus$ concatenates lists and the moves act on each member, for $n\ge0$ we have

$$
U_{n+2}=R U_n,\qquad
V_n=U_n\oplus D V_{n-4},\qquad
T_{n+3}=E(V_n\oplus T_n).
$$

The two alternatives for V separate zero and positive uses of D. For T they separate exactly one E from at least two. Induction proves both completeness and absence of duplicates. `Run` keeps two U entries, four V entries and three T entries, shifting all three rows at each iteration. The perimeter itself is the Church numeral applying this same transition. All choices of n share one program.

- `Triangles` supplies list concatenation and three lifted transformations of triples. A triple is itself a function accepting a reader.
- `Count` supplies addition and three identities. The same update now computes the cardinalities directly.
- Substituting the constant-zero operation for R or D in that count keeps only $a=b$ or $b=c$, respectively.

For the linear-state bound, take the $9\times9$ matrix $H_{ij}=T_{i+j}$ for $0\le i,j\le8$ with T now denoting counts. Its determinant is 1 by exact elimination on the following 17 values.

```text
0 0 0 1 0 1 1 2 1 3 2 4 3 5 4 7 5
```

If $T_n=u A^n v$ for a fixed matrix of dimension h, then H factors through h coordinates, with rows $u A^i$ and columns $A^j v$. Hence $h\ge9$. The count update above attains nine. This restriction matters when we later allow a constant 1 in a predictor.

## Match both neighbors of an even perimeter

An even-perimeter triangle has even positive $e=a+b-c=n-2c$. Thus $e\ge2$ and $a\ge2$. Both of the following changes preserve strictness and the ordering.

$$
(a-1,b,c)\quad\longleftarrow\quad(a,b,c)\quad\longrightarrow\quad(a,b,c+1).
$$

The left image consists of all triangles one perimeter earlier with $a<b$. To invert, increase the smallest side. The right image consists of all triangles one perimeter later with $b<c$. To invert, shorten the longest side.

We tried the other choices too. Within the family “change the same ranked side by one and sort again”, only these two rules work injectively for all even perimeters. A single collision refutes each rival.

| Move | Inputs | Common output |
| --- | --- | --- |
| Shorten middle | (2,4,4), (3,3,4) | (2,3,4) |
| Shorten longest | (3,4,5), (4,4,4) | (3,4,4) |
| Lengthen shortest | (2,4,4), (3,3,4) | (3,4,4) |
| Lengthen middle | (4,4,6), (4,5,5) | (4,5,6) |

Read the arrows as undirected links and walk in order of increasing perimeter. Each path starts at an odd perimeter with $b=c$ and ends at an odd perimeter with $a=b$. From an odd vertex, a pair of steps increases the shortest and then the longest side. This preserves the middle side and the difference between the extreme sides at odd vertices.

More precisely, for each odd $q\ge1$ and $d\ge0$ there is a path

$$
\left(q+\lceil k/2\rceil,\ q+d,\ q+d+\lfloor k/2\rfloor\right),
\qquad k=0,\ldots,2d.
$$

Here d is the *total gap at odd vertices*, local to this path formula. Its perimeter interval runs from $3q+2d$ to $3q+4d$. At an odd vertex the inverse is $q=a+b-c$, $d=c-a$, $k=2(c-b)$. At an even vertex use its left neighbor and increase k by one. This proves uniqueness, including a single isolated vertex for odd equilateral triangles. The changes in counts now follow by counting path starts and ends.

## Why two exact counts suffice

Put $A_j=T_{2j+3}$, with $A_j=0$ for negative j. Adding (1,1,1) sends the odd layer $2j+3$ bijectively to the even layer $2j+6$, because every even triangle can spare one copy of E. Thus $T_{2j+6}=A_j$ for $j\ge0$.

For odd perimeter, write $e=2h+1$. Then $A_j$ counts solutions to $r+2d+3h=j$. We have $A_0=A_1=1$, then strict increase. Adding one R injects each layer into the next. Every $j\ge2$ can also be made from 2s and 3s alone.

- An odd start $2j+3$ gives $(A_j,A_{j-1})$. The first two pairs are (1,0) and (1,1). Thereafter the first entry is strictly larger and identifies j.
- An even start of 4 gives (0,1). Even starts $2j+6$ give $(A_j,A_{j+2})$. These increase within the pair, and the second entry identifies j.

One reading fails, for example $T_9=T_{12}=3$ but the next counts are 2 and 5. If we include perimeters below 3, the answer changes. Starts 2 and 4 both give (0,1), followed by 0 and 1 respectively. The first three starts give distinct triples beginning with zero, distinct also from (0,1,1) at 4. Three readings suffice in that convention.

## Eight residues are necessary and sufficient

Let a window be eight consecutive counts reduced modulo a fixed integer $m\ge2$. The ordinary generating series, directly from the three moves, is

$$
F(X)=\sum_{n\ge0}T_n X^n=\frac{X^3}{(1-X^2)(1-X^3)(1-X^4)}.
$$

Divide the denominator by $1-X$. The resulting polynomial is

$$
Q(X)=1+X-X^3-2X^4-X^5+X^7+X^8.
$$

Now $QF=X^3/(1-X)$ has coefficient 1 everywhere from degree 3 onwards. Reading the coefficient at $n+8$ gives the following rule for a window $(x,y,z,b,c,d,e,f)$ in chronological order.

$$
T_{n+8}\equiv 1+b+2c+d-x-y-f\pmod m.
$$

The third and seventh readings carry zero coefficients. We measure the length of the consecutive window, not the number of nonzero coefficients. The closed term `Predict` takes $t=m-1$ and the eight entries. It uses the existing [SK remainder](number_remainder.py) on $1+b+2c+d+t(x+y+f)$ with divisor $t+1$. No negative numeral or start index is needed.

For parity, the windows starting at 19 and 20 agree for seven steps. Their eighth entries differ.

| Start | First seven | Eighth | Ninth |
| --- | --- | --- | --- |
| 19 | 0 0 0 0 0 0 0 | 0 | 1 |
| 20 | 0 0 0 0 0 0 0 | 1 | 0 |

At every modulus the same example occurs at $12m-5$ and $12m-4$. The two windows overlap. The runs of zeros and the period follow from the next two arguments.

### A rule for any finite list of weights

Fix positive integer weights $w_1,\ldots,w_s$ with $s\ge1$, total $L=\sum_i w_i$, and a shift $0\le c<L$. Let $f_n$ count the nonnegative integer tuples satisfying $c+\sum_i w_i x_i=n$. Equal weights still have separate coordinates. Given the weights, shift and modulus $m\ge2$, but no absolute index, **the shortest consecutive window that always predicts the next residue has length $L-1$**. No linearity assumption on the predictor is required.

**Upper bound.** Write $D(X)=\prod_i(1-X^{w_i})$ and $Q=D/(1-X)$. Then $Q$ has degree $L-1$, constant 1, and leading coefficient $\pm1$. The series for f is $X^c/D$. Multiplying by Q gives coefficient 1 at every degree $n\ge L-1$. Consequently

$$
f_n=1-\sum_{j=1}^{L-1}Q_j f_{n-j}.
$$

This integer identity works modulo every m. For $L=1$ it is just the constant 1, requiring no observations.

**Lower bound.** Extend the initial state to indices $c-L+1,\ldots,c$ with $L-1$ zeros and a final 1. This agrees with the initial nonnegative terms. From the following index on, the homogeneous recurrence from D computes exactly the sequence, since all coefficients of $D\sum f_nX^n$ after degree c vanish. The state of L consecutive terms advances bijectively modulo m. The coefficient on the oldest term is a unit $\pm1$, so one can reconstruct the previous state. A bijection of a finite set is periodic from the start. Thus the block of $L-1$ zeros followed by 1 recurs arbitrarily late at nonnegative positions.

For $L\ge2$, the two consecutive windows of length $L-2$ inside this block agree, yet one is followed by 0 and the other by 1. This defeats any shorter predictor too. Notice the role of modular observation. Exact integer states need not return.

The triangle case has weights 2, 4, 3 and shift 3. Hence the eight zeros preceding the 1 start at index $-5$ in the extended sequence. The result concerns this single shifted numerator. Extra restrictions on multiplicities, several starting contributions or a different observation require their own analysis.

### The least period is exactly 12m

First, $A_{j+3}-A_j=\lfloor(j+3)/2\rfloor+1$ for $j\ge-3$. Remove one part of size 3 whenever possible. The remaining solutions use only 1 and 2. Adding two successive identities gives $A_{j+6}-A_j=j+6$. Returning to the original perimeters gives

$$
T_{n+12}-T_n=\frac{n+3(n\bmod 2)}2+3.
$$

This also recovers the classical nearest-integer formula by checking the first twelve values and using the same difference for $[n+3(n\bmod 2)]^2/48$. Iterating k times yields

$$
T_{n+12k}-T_n=k\frac{n+3(n\bmod 2)}2+3k^2.
$$

In particular $12m$ is a period modulo m. For necessity, if P is a period, then $(1-X^P)F(X)$ is a polynomial modulo m by cancellation of the tail. See also [Kwong, Theorem 2.1](https://www.fq.math.ca/Scanned/27-5/kwong.pdf). The denominator divides $X^3(1-X^P)$ and is coprime to X because its constant is 1. Thus each of $1-X^2,1-X^3,1-X^4$ divides $1-X^P$. Reducing exponents modulo each weight shows that P is a multiple of 12, even over a composite modulus. Write $P=12k$. Comparing the difference formula at 0 and 2 forces $m\mid k$. This proves minimality.

Equal eight-term windows force identical futures by the predictor. In a purely periodic sequence, this makes their separation a period, so the windows identify the starting position modulo $12m$. Conversely the period repeats each window. The extended recurrence is reversible, so the initial zero block returns at the stated nonnegative positions.

## Reproduction and boundaries

Run `python3 -B research/triangle_paths.py` and `node research/check_symbols.js` from the repository root.

- The host compares direct sorted triples, path intervals and the nearest-integer formula through perimeter 300, covering 191250 triangles. It finds the four collisions by trying ranks through even perimeter 30.
- For moduli 2 through 100, the 60588 windows across their respective cycles distinguish the positions within each cycle. The program also checks the recurrence for 1260 choices of weights and shifts, using up to four weights from 1 through 5 and the first 80 terms, then checking the backwards extension.
- Two SK reducers agree step by step for 26 lists and 26 counts at perimeters 0 through 25, 24 endpoint counts and 420 forecasts covering all positions for moduli 2 through 8. The peak is 35217 steps under a 500000-step limit. Exceeding it would leave an unknown observation. Numerals act on fresh symbols. Triple lists are consumed completely and sorted only for comparison.
- The browser tests compare the 136 displayed triangle positions and all 420 residue windows with direct enumeration. The browser computes the path links and geometry. Closed SK expressions compute the lists, counts and forecasts.

The move system and representation were chosen by hand, and the program searches for counterexamples to the alternative matching rules. The general deductions, including the memory bounds, are external mathematics. They are presented as reproducible deductions without a claim of priority.
