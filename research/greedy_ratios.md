# How many pairs make a greedy integer skip inevitable?

[Interactive examples](https://tertiozhang.github.io/algebra-in-sk/#numbers/greedy-ratios) · [SK definitions](../book/en/natural-numbers.md#why-does-36-get-skipped-twice) · [Experiment](greedy_ratios.py) · [Chinese notebook](../研究日志.md#greedy-ratios)

Process the positive integers in increasing order. Skip $n$ if there are two previously kept numbers $a<b<n$ with $b^2=an$. Call such a pair a **witness**. The ratio $b/a=n/b$ can be rational. Restricting it to integers produces exactly the same greedy set, but can remove almost every witness.

| Target | Exponents in order of increasing prime | All pairs before checking order | Earlier pairs | Earlier pairs with integer ratio |
|---|---|---:|---|---:|
| 32 | 5 | 3 | (2, 8), (8, 16) | 2 |
| 36 | 2, 2 | 4 | (1, 6), (16, 24) | 1 |
| 288 | 5, 2 | 6 | (2, 24), (8, 48), (162, 216) | 2 |
| 800 | 5, 2 | 6 | (2, 40), (8, 80) | 2 |
| 900 | 2, 2, 2 | 8 | (1, 30), (16, 120), (81, 270), (625, 750) | 1 |

The exponent criterion comes from [Rankin's construction](https://doi.org/10.1017/S0080454100017726). See also [McNew, proof of Theorem 1.4](https://arxiv.org/pdf/1310.2277#page=6). Below we reconstruct it, then ask about the number of proofs of a skip. We give direct arguments for these counts without claiming priority. They concern this greedy procedure. There is no claim of maximum density among progression-free sets.

## Deciding and constructing a witness

Let $A$ contain the nonnegative integers whose ternary digits are all 0 or 1. Let $G$ contain the positive integers whose prime exponents all belong to $A$. In particular $1\in G$.

If $x,z,y\in A$ and $x+z=2y$, then both sides are carry-free in base three. At every place the two digits on the left must equal the digit of $y$. Thus $x=y=z$. Applying this at each prime shows that three members of $G$ satisfying $b^2=an$ must all be equal.

For any exponent $e$, split it as $e=u+2v$. The ternary places marked 1 give the ones of $u$, and the places marked 2 give the ones of $v$. In particular $u,v,u+v\in A$. Do this separately at each prime of $n$, and form

$$
a=\prod_p p^{u_p},\qquad r=\prod_p p^{v_p},\qquad b=ar.
$$

Then $n=ar^2$ and $a,b\in G$. If $n\notin G$, at least one digit 2 occurs and $r>1$ is an integer. Thus the pair is earlier than $n$. Induction on $n$ now identifies both greedy outputs with $G$. For $n\in G$ the construction returns $a=b=n$, $r=1$, which is a tie and never grounds for a skip.

For 32, the ternary expansion of 5 is 12, hence $u=3,v=1$. This gives $(8,16)$. The alternative $(2,8)$ shows why the digit split cannot be used to claim a least starting point or uniqueness.

## One digit at a time

First count every ordered pair $a,b\in G$ with $b^2=an$, leaving the comparison $b<n$ for later. For a prime with exponent $e$ in $n$, let $L(e)$ consist of the local pairs $(x,y)\in A^2$ satisfying $2y-x=e$. Write $C(e)=|L(e)|$.

For the last digits of $x,y$, the difference twice the second minus the first can only be $0,1,2,-1$. Removing the last digit gives the full recursion.

| Target exponent | Last digits of $(x,y)$ | Remaining target |
|---|---|---|
| $3k$ | $(0,0)$ | $k$ |
| $3k+1$ | $(1,1)$ | $k$ |
| $3k+2$ | $(0,1)$ | $k$ |
| $3k+2$ | $(1,0)$ | $k+1$ |

At $e=0$ the forced zero digits give only $(0,0)$, so primes missing from $n$ cannot appear in either member of the pair. For $e>0$ the remaining target decreases strictly. If $e<3^w$, after $w$ digits the remaining target is at most 1, hence $w+1$ digits suffice for both entries. This follows by iterating the ceiling of division by three. The two branches at digit 2 are disjoint. The count before comparing sizes is therefore

$$
H(n)=\prod_{p\mid n} C(e_p),\qquad
C(0)=1,\qquad C(3k)=C(3k+1)=C(k),\quad C(3k+2)=C(k)+C(k+1).
$$

For a left-to-right computation store the pair $(u,v)=(C(k),C(k+1))$. Start at $(1,1)$ and apply the action of each new digit.

$$
0:(u,v)\mapsto(u,u),\qquad
1:(u,v)\mapsto(u,u+v),\qquad
2:(u,v)\mapsto(u+v,v).
$$

For example the exponent 5 acts as digits 1 then 2, sending $(1,1)$ to $(1,2)$ to $(3,2)$. The left entry gives three local pairs. This calculation never constructs them.

**Sharp bound.** With $F_1=F_2=1$ and $F_{j+2}=F_{j+1}+F_j$,

$$
\max_{0\le e<3^w} C(e)=F_{w+2}.
$$

After sorting the two entries, the smaller new entry is at most the previous maximum and the larger is at most the previous sum. This gives the bound by induction, including leading zeros. Alternate digits 1 and 2, ending in 2. Each step replaces the smaller entry by the sum, and the last sum is the left entry. This attains the bound for every positive width. Width zero is immediate.

## Counting just the earlier integer ratios

A ratio is integral exactly when $y\le e$ at **each** prime. Let $U(e)$ count local pairs with $y\le e$ and $V(e)$ count those with $y<e$. For target $3k$ or $3k+1$ the same last digit occurs in $y$ as in the target. Removing it preserves the comparison. Thus $U$ and $V$ both take their values at $k$.

At $3k+2$ a tie is impossible. In the first branch $y=3y'+1$, so we need $y'\le k$ at target $k$. In the second $y=3y'$, so we need $y'<k+1$ at target $k+1$. This gives

$$
U(3k+2)=V(3k+2)=U(k)+V(k+1).
$$

Keep $(x,y,z)=(U(k),V(k),V(k+1))$ starting at $(1,0,0)$. Reading one more digit gives

$$
0:(x,y,y),\qquad 1:(x,y,x+z),\qquad 2:(x+z,x+z,z).
$$

This is the three-slot SK reader in the lesson. Multiply the first slots. This allows $n/b=1$ as well. If the target is kept, there is only the tie, so return zero. Otherwise there is no tie and the product counts exactly the earlier integer-ratio witnesses. No comparison between different primes is needed. Applying the same test to rational ratios would lose $(16,24)$ for 36 because the ratio $3/2$ has negative exponent at 2.

## Integer ratios can miss almost all witnesses

For $n=U^2$ with $U>1$ squarefree and having $k$ prime divisors, each exponent is 2. Here $L(2)$ consists of $(0,1)$ and $(4,3)$. Mark the primes choosing the second pair, and let $d$ be their product. All $2^k$ pairs have the form

$$
(a,b)=(d^4,Ud^2),\qquad d\mid U.
$$

The common ratio is $U/d^2$. Exactly one of $d$ and $U/d$ gives $d^2<U$ because $U$ is not a square. Thus precisely $2^{k-1}$ pairs are earlier, and squarefreeness makes only $d=1$ give an integer ratio. For 900 the four choices are $1,2,3,5$.

## The bases can change the count by an unbounded amount

Every local pair contributes a power $p^{e-y}$ to the ratio $n/b$. The signs can disagree at different primes. For the exponent vector $(5,2)$ the possible ratios for $2^5q^2$ are the products of one member of $\{2,4,1/16\}$ and one member of $\{q,1/q\}$. Changing $q$ from 3 to 5 moves $4/q$ from above 1 to below 1. This explains the extra pair $(162,216)$ for 288.

For $d\ge2$ fix $e=3^d-1$, let $s=e/2$ and consider $n=2^e q^2$ with $q$ an odd prime. The possible shifts $e-y$ at 2 are precisely

$$
\{s\}\ \cup\ \{-(3^j+1)/2:0\le j<d\}.
$$

At $d=1$ they are $1,-1$. In the first branch for digit 2, a previous shift $t$ becomes $3t+1$. In the second branch the remaining target is $3^{d-1}$, which has only the equal pair, giving shift $-1$. This proves the list by induction. Each shift fixes $y$, hence $x$ as well.

The possible ratios are $2^t q$ and $2^t/q$ for those shifts $t$. There are $2(d+1)$ pairs before checking order.

- For $q=3$ the positive shift gives two witnesses. Among negative shifts only $-1$ gives a witness, with ratio $3/2$. The total is three.
- For any prime $q>2^s$, every shift gives exactly one witness, since $|t|\le s$. The total is $d+1$.

The ordered prime exponents agree within each comparison while the gap $d-2$ is unbounded. Consequently exponents alone decide whether to skip and give the full count $H$, yet cannot determine how many pairs occur earlier. The comparison can be done exactly with integers by testing $b<n$.

## The SK interface and the evidence

The host factors the input and encodes each exponent as a word taking three actions and a seed. The [lesson](../book/en/natural-numbers.md#why-does-36-get-skipped-twice) expands the definitions. The digit split and the counting actions are human constructions. Bracket abstraction compiles them to closed SK terms. No target values are stored in the reader.

- `T Keep` returns 1 for membership in $G$ and 0 otherwise. `T First`, `T Ratio` and `Middle T` return $a,r,b$ from the digit split. Cubing the running value and optionally multiplying by the prime appends one ternary digit to its exponent.
- `T Count` reads the same exponent words as updates to two counts, then multiplies the local results. This reads $H(n)$, including ties and reverse order. `Strict T` uses the three-slot reader and the membership test to count earlier integer-ratio witnesses. The general proofs, full enumeration of pairs and the numerical comparison for rational ratios are outside SK.
- SK numerals are compared by applying them to fresh symbols and counting iterations. The pair of reducers agrees on the result and number of contractions. No minimum SK length or reduction cost is asserted.

Run `python3 -B research/greedy_ratios.py` from the project root.

1. Two literal greedy procedures agree through 4,096, keeping 2,954 numbers. All 1,336 earlier pairs match the digit recursion, including 118 with noninteger ratio. The largest number of witnesses in this range is four.
2. An independent enumeration of both exponent strings through eight places checks all local pairs for $0\le e<3^7$. Maxima through ten places agree with the Fibonacci formula. The family checks cover squarefree squares through ten primes, the near base for $2\le d\le8$ and distant primes 17, 8209 and 1099511627791 for $d=2,3,4$ respectively.
3. Six SK observations for 1 through 128, 288, 800 and 900, plus two single-exponent counts for each of 729 exponents, give 2,244 checks. The largest uses 52,000 contractions within a budget of 500,000. No observation remained unknown. The [browser checks](check_symbols.js) replay all 131 targets and compare with an independent integer-ratio procedure.
