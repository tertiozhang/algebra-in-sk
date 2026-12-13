# Building maximum selections without a long divisibility chain

[Try the card hands](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-layers) · [SK and enumeration](divisor_layers.py) · [Chinese notebook](../研究日志.md#divisor-layers)

Take distinct cards from 1 through $N$. A chain of length $r$ consists of $r$ cards in increasing order, each dividing the next. Fix $k\ge1$. How many cards can we keep if no chain has more than $k$ cards? **Which selections reach that bound?**

We give a reversible construction. For $N=16$, $k=2$ it needs only the five [maximum primitive hands](primitive_moves.md) on eight cards. For $N=20480$, $k=10$ a calculation on 264 hands of a forty-card deck counts **1,493,733,384** solutions, each omitting just 20 cards.

## Split off the compulsory cards

Write each positive integer uniquely as $u2^a$ with $u$ odd. The column starting at $u$ contains all such cards up to $N$. Denote its length by $h_u$. A column loses at least $\max(0,h_u-k)$ cards. Summed over the columns these losses equal $\lfloor N/2^k\rfloor$, since the first $h_u-k$ cards of a long column can each be doubled $k$ times. The interval above $\lfloor N/2^k\rfloor$ attains the resulting bound. Each strict step of a divisibility chain at least doubles the card. Thus

$$
|A|_{\max}=N-\lfloor N/2^k\rfloor.
$$

At equality **every column is full to its allowed capacity**. Write $M=\lfloor N/2^{k-1}\rfloor$. Columns with $u>M$ have fewer than $k$ entries and must be taken whole. Every remaining column supplies exactly $k$ cards. These counts alone do not suffice. In 1 to 16, taking 2 and 8 in the first column and 6 and 12 in the second already creates $2\mid6\mid12$.

## The bijection

A hand on $M$ is a maximum subset of 1 through $M$ in which no two distinct members divide one another. For $M=0$ use the empty hand. The case $k=1$ above gives one card $b_u$ per odd $u\le M$. Compare hands **coordinatewise by odd part**, never by their sorted list of numerical values.

**Claim.** Optimal selections on $N$ correspond exactly to weakly increasing sequences of $k$ hands on $M$. If hand $i$ contains $b_{u,i}$ in column $u$, take

$$
c_{u,i}=2^{i-1}b_{u,i},\qquad 1\le i\le k
$$

and include the compulsory cards. Conversely, read each long column in increasing order and divide its $i$-th card by $2^{i-1}$.

*Necessity.* The $i$-th card $c_{u,i}=u2^{a_{u,i}}$ has at least $i-1$ doublings behind it and room for $k-i$ ahead. Hence division produces an integer in $[1,M]$ and the decoded entries are nondecreasing in $i$. If an odd $u$ properly divides another odd $v\le M$ and $a_{u,i}\le a_{v,i}$, concatenate the first $i$ choices in column $u$ with choices $i$ through $k$ in column $v$. This gives $k+1$ cards in a chain. Therefore $a_{u,i}>a_{v,i}$, which is exactly the primitive-hand condition after subtracting $i-1$ from both exponents.

*Sufficiency.* The formula fits below $N$ and puts strictly increasing cards in each long column. Give its $i$-th card rank $i$. In a shorter column give $u2^a$ rank $k-h_u+1+a$, so its last card has rank $k$. Along every proper divisibility relation rank strictly increases:

- Within a column this follows from the order of its cards.
- From long column $u$ to long column $v$, a divisor at rank $i$ has a strictly larger exponent than the card at rank $i$ in $v$, by primitivity. It can divide only a card of higher rank there.
- From a long to a short column, a divisor at rank $i$ has exponent at least $i-1$. A multiple has at least this exponent and its short column adds a positive offset to the rank.
- Between short columns a change of odd part multiplies it by at least three. Thus $h_v<h_u$ and the rank offset strictly increases. The same observation rules out a step from a short column to a long one.

Ranks run from 1 through $k$. This proves the chain bound and completes the inverse construction. In particular **the count depends only on $M$ and $k$**. The discarded low bits of $N$ change compulsory cards only.

## A card as an operation

Even unordered hands work. Sort each column independently. Every pair of old columns related by proper odd divisibility has strictly ordered exponents in each input hand. This persists at every order statistic. For example, the $i$ smallest exponents on the larger-exponent side have partners strictly below their maximum. The sorted rows therefore form legal hands. Sorting may erase information about which cards originally arrived together.

The SK program computes the scaled, sorted column without a separate sorting pass. The [lesson](../book/en/natural-numbers.md#can-two-small-hands-make-one-large-hand) defines its symbols. On a Church list it satisfies

```text
Push x []        = [x]
Push x (y :: ys) = min(x,y) :: Push (2 × max(x,y)) ys
```

If a column represents sorted values $v_1,2v_2,4v_3,\ldots$, comparing $x$ and $v_1$ settles the first position. The carry and all remaining values are now scaled by two. Induction proves the formula for any number of inputs, including ties.

**Why the operations commute even on unsorted tails.** On an empty tail the two insertions give the smaller card and twice the larger. On a tail starting with $z$, both orders emit $\min(x,y,z)$. The two values inserted into the remaining tail are twice the two largest members of the multiset $\{x,y,z\}$. Indeed, the first comparison passes its larger value and the second passes the larger of the new input and the first survivor. The two orders may pass these values in different orders. Apply induction on the length of the original tail.

For one column, equality of compositions on every finite list is exactly equality of input multisets. Commutation proves one direction. For the other, run the two compositions on the empty list and undo the powers of two. For whole hands, equality of the column operations means equality of the multiset **in each column separately**. On eight cards the hands

```text
(4,6,5,7) and (8,3,5,7)
(4,3,5,7) and (8,6,5,7)
```

give identical operations even though they are different pairs. The output on empty columns is $(4,16),(3,12),(5,10),(7,14)$. Add 9, 11, 13, 15. This is the only collision between distinct unordered pairs with repetition here. There are 15 such pairs and 14 results.

## Count without expanding the deck

Fix $M$. Count strict chains of $r$ distinct hands as $d_r$. For each possible last hand, start with weight 1, then repeatedly sum the previous weights at strictly smaller hands. The totals give $d_1,d_2,\ldots$. A weak chain repeats each member of a strict chain a positive number of times. Choosing the $r-1$ gaps at which the hand changes gives

$$
C_M(k)=\sum_{r\ge1}d_r\binom{k-1}{r-1}.
$$

For $M=8$ the coefficients are $5,9,7,2$. Thus $C_8(k)=1^2+2^2+\cdots+(k+1)^2$. To see the squares directly, the first column uses 2, 4 or 8 and the second uses 3 or 6. The only forbidden pairing is 2 with 6. If exactly $c$ initial hands use 2, choose the number using at most 4 and the number using 3 independently from $c$ through $k$. All other columns are fixed. This gives $(k-c+1)^2$ choices.

For $M=40$ the strict counts are

```text
264, 8484, 97456, 563416, 1907480, 4074264,
5670904, 5147411, 2943816, 964584, 138240
```

This counts the large example by evaluating the polynomial at 10. Generating all small hands and testing their pairwise order can still be expensive as $M$ grows.

## Evidence and scope

Run `python3 -B research/divisor_layers.py`. The independent subset audit builds longest chains by testing ordinary divisibility, without using odd parts. It checks 2,097,150 subsets across $1\le N\le20$ and all nontrivial heights through the full height, comparing all 304 optimal outputs over those cases. For $M=40,k=2$ the generator returns 8,748 solutions, matching the polynomial.

The host chooses the columns, enumerates hands, proves the classification, and computes the counts. The program [compiled by bracket abstraction](divisor_layers.py) inserts the actual card numerals. The two reducers check the entire list with fresh observation symbols, with no intermediate decoding. All 155 ordered inputs of one to three hands on eight cards use 59 distinct column inputs after caching. A further 64 paired tests include unsorted tails. The equality proved above concerns finite lists of naturals observed entry by entry. It says nothing about equality on arbitrary untyped SK arguments. Budget exhaustion would remain unknown.

For the classical primitive-set setting see [Liu, Pach and Palincza, pp. 1–3](https://arxiv.org/pdf/1805.06341#page=1). For the general counting framework see [Stanley, *Combinatorial Reciprocity Theorems*, §3](https://math.mit.edu/~rstan/pubs/pubfiles/22.pdf#page=7). The particular reduction to smaller hands and the insertion law are derived here without a priority claim.
