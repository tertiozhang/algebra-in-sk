# What cyclic window sums determine

Take $n\ge1$ labelled positions on a circle and a nonempty collection of widths $1\le k\le n$. A report gives all $n$ sums $Y^k_i=\sum_{j=0}^{k-1}x_{i+j}$ for each measured width. Indices wrap modulo $n$. Entries and readings are nonnegative integers, including zero. Circles are equal when their values agree at the same labelled positions. The **fiber** of a set of readings is the set of all circles producing them.

## Which changes can all the windows miss?

Sliding a window one place cancels its overlap:

$$Y^k_{i+1}-Y^k_i=x_{i+k}-x_i.$$

Consequently the difference between two solutions is invariant under every step $k$. Write $d=\gcd(n,k_1,\ldots,k_r)$. These steps and their reverses connect precisely the positions congruent modulo $d$. Every reachable step is a multiple of $d$, and Bézout's identity expresses $d$ as a combination of the widths and $n$. Thus the invisible change is periodic with period dividing $d$. A window of width $k$ sees each residue class $k/d$ times. Exactly the $d$-periodic changes whose offsets sum to zero are invisible.

Over the rationals this gives kernel dimension $d-1$. In the single-width case the matrix is circulant. Ingleton's general rank theorem gives the same dimension using the common polynomial factor of $1+z+\cdots+z^{k-1}$ and $z^n-1$. Here the adjacent-difference argument also constructs the solutions over the nonnegative integers. [A. W. Ingleton, *The Rank of Circulant Matrices*](https://doi.org/10.1112/jlms/s1-31.4.445)

## Recovering the shape from readings alone

For a compatible report, the normalized base is $b_i=x_i-\min_{j\equiv i\pmod d}x_j$. It is the same for every solution. To compute it without any $x_i$, take a closed walk starting at $i$ that visits the entire residue class. A forward step from $j$ to $j+k$ supplies the difference $v-u$, where $u=Y^k_j$ and $v=Y^k_{j+1}$. A reverse step exchanges the two readings.

Start the height at zero and update $h\leftarrow\max(0,h+v-u)$. After each step the height equals the value at the current position minus the smallest value seen along the walk. Indeed, adding $v-u$ changes the current value, and clipping at zero installs a new minimum exactly when needed. Returning to the start gives $b_i$. The same route translated around the circle recovers every coordinate. If one width generates the whole component, take one lap. Otherwise traverse a spanning tree out and back. Forward steps suffice to discover the tree because on a finite circle repetitions of a step can realize its inverse. The route visits at most $2(n/d-1)$ edges on a tree. These bounds count arithmetic updates per starting position.

All solutions now have the form

$$x_i=b_i+t_{i\bmod d},\qquad t_j\ge0,\qquad \sum_{j=0}^{d-1}t_j=m.$$

For any supplied width $k$, subtract the base sum of one window from its reading. The result must be $(k/d)m$. On arbitrary input the algorithm takes a tentative nonnegative integer quotient, checks that each class has base minimum zero, and **replays every supplied reading at every position** against its base sum plus $(k/d)m$. Failure of any check proves that the reports cannot arise from a natural circle, since every compatible input yields precisely the reconstructed base and quota. Conversely, when every check succeeds, every split of $m$ gives a genuine solution. For instance at width two on three positions the reports $(1,1,1)$ pass the adjacent-difference condition yet require entries of $1/2$. On four positions the reports $(0,1,0,1)$ have an integer implied total, but already contradict the cyclic differences. The replay rejects both.

Writing $m$ units in a row with $d-1$ dividers gives exactly $\binom{m+d-1}{d-1}$ circles. A particular nonempty fiber is a singleton precisely when $d=1$ or $m=0$. The observation scheme is injective on all natural circles precisely when $d=1$. When $d>1$, allocating a positive unit to different classes gives a counterexample. The normalized base need not itself be a solution.

## Predicting the value of a new window

For a proposed width $\ell=qd+s$ with $0\le s<d$, first sum the base entries in that window. Let $L$ be this sum plus $qm$. If $s=0$, the reading is fixed at $L$. Otherwise it is $L+z$, where $z$ is the total offset assigned to the $s$ consecutive classes the window sees once more than the others. Every integer from $L$ to $L+m$ occurs. The number of compatible circles giving $L+z$ for $0\le z\le m$ is

$$\binom{z+s-1}{s-1}\binom{m-z+d-s-1}{d-s-1}.$$

The two factors count independent splits inside and outside those $s$ classes. This also proves that a complete report of a new width is determined for every input precisely when $d$ divides that width. For a specific compatible input, zero quota also determines every reading. Appending an entire new report replaces $d$ by $\gcd(d,\ell)$ and requires checking the new readings.

For six places with pair sums all 3, the family is $(a,3-a,a,3-a,a,3-a)$ with $0\le a\le3$. A single triple sum at the first position is $3+a$, so it identifies the whole circle. For another example, width-three sums all 6 give three offsets with sum 6, hence 28 possible circles. Measuring the next two cups (at any fixed start) gives $z=0,\ldots,6$, leaving respectively 1, 2, 3, 4, 5, 6 or 7 possible circles. Their counts add to 28.

It can take three widths to guarantee unique recovery. On 30 positions all filled with one, the width pairs $(6,10),(6,15),(10,15)$ leave 3, 10 and 126 circles respectively. Combining all three fixes every entry. The corresponding gcds are 2, 3, 5 and 1.

## SK operations and independent checks

The [textbook](../book/en/natural-numbers.md#can-sums-reveal-the-numbers-around-a-circle) defines the field selectors, clipped hop, walk assembly, quota and total number of circles. A compiled walk is a closed SK function from the whole report to one base entry. Each `Edge` takes **readers** of two fields and a previous computation as arguments. Only the circle size and the measured widths determine these readers. The following terms compute the new lower endpoint and conditional count. `M` multiplies Church naturals, `Le` tests weak order, and `Ways m h` counts splits into $h+1$ parts. For a nonzero remainder the caller supplies $u=s-1$ and $v=d-s-1$.

```text
Low := [bmq] A b (M q m)
Slice := [muvz] Le z m (M (Ways z u) (Ways (Sub m z) v)) 0
Refine := [muvlx] Le l x (Slice m u v (Sub x l)) 0
Low 0 3 1 ↝ 3
Refine 3 0 0 3 4 ↝ 1
Refine 3 0 0 3 7 ↝ 0
Refine 6 1 0 0 2 ↝ 3
```

The host supplies the geometry, chooses the walk, packages Church numerals into lists and schedules the observations. The browser runs SK for every base height, base sum, candidate quota, equality replay, solution count and nontrivial conditional count. It checks the zero-minimum condition and handles the exactly-divisible prediction branch directly. The number of primitive SK reductions can exceed the number of arithmetic operations by a large factor.

Run `python3 -B research/window_fibers.py`. The construction and proofs were derived by hand. The reference search exhausts all labelled circles of a given total and groups them by their actual measurements. The total is fixed by any whole report since $\sum_iY_i^k=k\sum_i x_i$.

- For $1\le n\le6$, all circles of total at most 4, all single widths and all pairs of distinct widths, compare the actual members of all 6,654 fibers with the offset construction. For each fiber compare predicted counts for every width at the first position against the enumerated members.
- Independently test feasibility on 1,252 unrestricted single-width report vectors with readings 0 through 3, for $n\le4$. For $n=2,3$ also test all 2,268 paired report vectors with readings 0 through 2. Such a bound on the readings bounds every hidden entry, making these finite image checks exhaustive.
- Two SK reducers complete 183 observations of ten sample reports and conditional-count cases, with a peak of 6,434 steps and a per-observation limit of 500,000. The finite runs corroborate the formulas. The general classification follows from the difference and replay arguments above. No priority claim is made.

[Edit the readings in the English demonstration](https://tertiozhang.github.io/algebra-in-sk/#numbers/window-fibers) · [Executable experiment](window_fibers.py)
