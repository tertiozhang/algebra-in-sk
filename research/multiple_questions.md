# Which counts of multiples can we skip?

[Experiment](multiple_questions.py) · [Try four hands](https://tertiozhang.github.io/algebra-in-sk/#numbers/multiple-questions) · [Lesson](../book/en/primes.md#multiple-questions)

Hide a bag of N positive integers in $[1,H]$. N and H are known positive integers. Allow repetitions and forget order. A question names one positive integer d and returns the exact count $M(d)$ of cards divisible by d. Thus $M(1)=N$, and questions above H give zero.

For a **fixed** question list that must recover every possible bag, the unique inclusion-minimal list is

$$
\boxed{\{\,2\le d\le H:2^{\omega(d)-1}\le N\,\}},
$$

where $\omega(d)$ counts **distinct** prime divisors. Every one of these questions is indispensable even if all other questions are available. All remaining questions can be omitted **simultaneously**. For example, with three cards one needs all prime powers and all products of two powers of different primes up to H. Four cards can make questions involving three primes necessary. This concerns the allowed observations, with no claim of optimality among adaptive strategies or other types of queries.

## A single question that nothing else can replace

Let $p_1,\ldots,p_s$ be the primes dividing d. For every subset S of them write the card

$$
d/\prod_{p\in S}p.
$$

Put even subsets in bag A and odd ones in B. Both bags have $m=2^{s-1}$ cards. Any query q that does not divide d has count zero in both. For a proper divisor q of d, there is a prime p whose exponent in q is smaller than in d. Toggling p preserves divisibility by q and switches bags. At d itself the counts are 1 and 0. For larger N pad both bags with the same extra cards.

Divide by **one copy** of each chosen prime here. For example d = 12 gives $A=\{2,12\}$ and $B=\{4,6\}$. Erasing the entire power of 2 would give $\{1,12\}$ and $\{3,4\}$, which also disagree at 6. This is why looking only at squarefree cards misses some necessary questions.

## Why many questions can be dropped together

Knowing that no single question is essential would not by itself justify deleting several. Instead recover omitted counts in order of increasing d.

This time use the full prime-power blocks $P_i=p_i^{v_{p_i}(d)}$. A card passes test i if $P_i$ divides it. Let $L_B$ be the number of cards missing **exactly** the tests indexed by B. Put $t=M(d)$ and $m_C=M(d/\prod_{i\in C}P_i)$. The latter counts cards whose missed tests are a subset of C. For nonempty C these reports are already known because their arguments are smaller. Inclusion-exclusion gives

$$
m_C=\sum_{B\subseteq C}L_B,\qquad
L_B=(-1)^{|B|}t+c_B,\qquad
c_B=\sum_{\emptyset\ne C\subseteq B}(-1)^{|B|-|C|}m_C .
$$

Consequently the exact range from these proper block products alone is

$$
\max_{|B|\ {\rm even}}(-c_B)\ \le t\le\
\min_{|B|\ {\rm odd}} c_B.
$$

Every integer in the interval is attainable for those observations. Use $L_B$ copies of the product of precisely the blocks passed in cell B. This is at most d, and the sum of cell sizes is N. Extra reports outside these block products may narrow the interval.

Increasing t by one needs at least one card in **every odd cell** before the increase. There are $2^{s-1}$ of them. If $N<2^{s-1}$ there cannot be two feasible answers. This recovers each omitted count. Finally work down from H, subtracting the already recovered multiplicities of the strict multiples of d from $M(d)$ to get the number of copies of d. The two passes use opposite orders.

For a particular input the lower and upper bounds agree exactly when at least one even cell and one odd cell are empty. The program evaluates the signed constants by successive subset differences, using $s2^{s-1}$ subtractions for the current d. It never searches through candidate bags to reconstruct an input.

## Exactly how much ambiguity remains if we drop just d?

Here we keep **every** report from 2 through H except d. The full count transform is invertible by the descending pass. Thus two bags having all the same retained reports differ, as vectors of multiplicities, by an integer multiple of $A-B$, the signed vector constructed above. Indeed this vector changes just the missing count by one. The bags for any single answer sheet form a chain of consecutive swaps $B\mapsto A$. This gives a maximum of $1+\lfloor N/m\rfloor$ possible bags, attained by starting with as many copies of B as possible and padding with ones.

Let $G_j=\binom{H+N-jm-1}{N-jm}$ if $N\ge jm$, and zero otherwise. It counts bags of size $N-jm$. In each chain there is a unique first bag containing no complete copy of A. For a chain to have at least $j+1$ elements, its first bag must contain j copies of B. After removing those, we may choose any residual bag except those containing a copy of A, as A and B are disjoint. Thus there are $G_j-G_{j+1}$ answer sheets with at least $j+1$ possible bags. Taking a difference again gives

$$
\#\{\text{answer sheets with exactly k bags}\}=G_{k-1}-2G_k+G_{k+1},\qquad k\ge1.
$$

At $H=30,N=4,d=30$ there are 40,920 bags, 40,918 singleton answers and **one** answer shared by exactly two bags. They are $\{1,6,10,15\}$ and $\{2,3,5,30\}$. One can ask the other 28 questions first and ask about 30 only for that answer. No claim is made that this strategy is best on average. For a second example, at $H=12,N=6,d=12$ there are 9,724 reports identifying a single bag, 1,210 reports admitting two, 76 admitting three and one admitting four.

## Two SK operators

Let $a,b,c$ be the single counts for 2, 3 and 5. Let $u,v,w$ be the pair counts for 6, 15 and 10. Write $x\dotminus y$ for subtraction stopped at zero. Use [Church numerals](natural_numbers.py), [predecessor](number_steps.py) and the [comparison operator](number_choice.py).

```text
Sub x y = y P x
Min x y = Compare x y x x y
Max x y = Compare x y y x x
A = Sub a u        B = Sub b v        C = Sub c w
Low  a b c u v w = Max (Sub w A) (Max (Sub u B) (Sub v C))
High N a b c u v w = Min (Min u v) (Min w (Sub N (Plus A (Plus B C))))
```

The lower bounds come from the three cells passing just one test and the cell passing all three. For instance the cards divisible by 6 and the cards divisible by 10 both lie among the a even cards, so at least $u+w-a$ are divisible by 30. For the upper bound use the three pair counts and the cell passing none. That last cell has size $N-(A+B+C)-t$. The formulas give the whole feasible interval for any **realizable** six counts. No inference from malformed inputs is promised. In particular Low alone determines t on at most three cards.

The two closed programs have 621 and 707 S/K leaves. The host supplies counts as Church numerals. The SK terms receive no original card values. The general list theorem, histogram argument, factorization and reconstruction loop are external mathematics and Python. The three-test endpoint operators are hand-derived and compiled, with no claim of minimal SK size.

## Checks and background

Run `python3 -B research/multiple_questions.py`. It checks the two SK programs on all 493 different reports arising from 1 through 4 cards on the eight possible divisibility patterns, using representatives 1, 2, 3, 5, 6, 10, 15 and 30. It compares both endpoints and every integer between them to independent enumeration. Only the report $(4,2,2,2,1,1,1)$ is ambiguous. The [browser regression](check_symbols.js) repeats the check from the exported terms. A separate enumeration checks every bag through H = 12 for N from 1 through 6, dropping each single question for the histogram and using the simultaneous minimal list for reconstruction. It also checks H = 30 for N = 3, 4 and omission 30. Other checks cover all single-question witnesses through 240 and selected inputs requiring multiple stages of recovery.

For comparison with known combinatorics, encode an integer by the set of all prime powers dividing it. Equal counts on every choice of up to r such labels give a pair of collections with equal low-order incidence counts after cancelling common cards. The minimum size $2^r$ per side for a nonempty [r]-trade is a known result, discussed by [Ghorbani, Kamali, Khosrovshahi and Krotov](https://arxiv.org/pdf/1810.02296#page=1). This also explains the power of two in the uniform bound. The proof above is self-contained and tracks individual divisors, repeated prime powers and the exact distribution for a single omitted count. The literature check was targeted. No priority claim is made.
