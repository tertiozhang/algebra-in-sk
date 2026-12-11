# Even perfect numbers and all equal sums of their proper divisors

A proper divisor of a positive integer $n$ is a positive divisor smaller than $n$. The number is perfect if its proper divisors sum to $n$. We consider positive **even** integers. Among their proper divisors we may choose each card once, including the empty selection. Two selections are equal as sums when their ordinary natural-number totals agree. We keep their actual card sets distinct.

## Recover the prime from the equation

Let $n=hm$, where $h=2^a$, $a\ge1$, and $m$ is odd. Write $\sigma(m)$ for the sum of all positive divisors and $s=\sigma(m)-m$ for the sum of the proper ones. Each divisor of $n$ is uniquely $2^i d$ with $0\le i\le a$ and $d\mid m$, hence $\sigma(n)=(2h-1)\sigma(m)$. Perfection means $\sigma(n)=2n$. Rearranging gives

$$
m=(2h-1)s.
$$

In particular $0<s<m$ and $s$ divides $m$. Thus $s$ itself occurs among the very divisors whose sum is $s$. If $s>1$, the divisor 1 occurs as well and makes that sum larger than $s$. So $s=1$, $m$ is prime and $m=2h-1$. Conversely, for $q=2h-1$ prime, $\sigma(hq)=(2h-1)(q+1)=2hq$. This proves the Euclid–Euler characterization in both directions. Writing $p=a+1$ gives $q=2^p-1$, a Mersenne prime. A composite exponent would factor $2^p-1$ by a geometric sum. A prime exponent alone does not suffice: $2^{11}-1=23\cdot89$. [Euclid, Elements IX.36](https://mathcs.clarku.edu/~djoyce/elements/bookIX/propIX36.html) · [Euler, *De numeris amicibilibus*, E798](https://scholarlycommons.pacific.edu/euler-works/798/)

Thus on the accepted inputs, taking the odd part and sending $q$ to $q(q+1)/2$ are mutually inverse. The test that $(q+1)/2$ is a power of two at least 2, and the primality test for $q$, both matter. For example $q=15$ would construct 120. The two intended rows miss divisors such as 3. The rejection of an odd input by an even-number recognizer says nothing about perfection among odd numbers.

## Count and recover the selections without searching subsets

The proper divisors of $n=hq$ form two rows:

$$
1,2,4,\ldots,2^a \quad\text{(successive powers of two)},\qquad
q,2q,\ldots,2^{a-1}q.
$$

The first row has a unique subset of total $A$ for each $0\le A\le 2h-1=q$. This follows inductively: adding the next power of two adjoins a translated interval starting one past the preceding endpoint. The second row likewise gives each $qB$ once for $0\le B<h$. A selection is therefore exactly a pair $(A,B)$ in this rectangle. Its sum is $A+qB$. The coefficients describe selections of these particular divisors; the SK arithmetic uses Church numerals throughout.

For each $B$, the accessible interval is $[qB,q(B+1)]$. Consecutive intervals share one endpoint and all other pairs are disjoint. Their union is $[0,n]$. For a target $x=qb+r$, $0\le r<q$, emit $(r,b)$ if $b<h$. Also emit $(q,b-1)$ if $r=0$ and $1\le b\le h$. These are all the selections, including the unique empty selection for zero, the unique full deck for $n$ and no selections above $n$.

In particular exactly $h-1$ targets have two answers: $q,2q,\ldots,(h-1)q$. Every other target in the interval has one. The total count including multiplicity is $(n+1)+(h-1)=2h^2$, exactly the number of subsets of the $2a+1$ cards. For $n=28$ the duplicated totals are 7, 14 and 21.

## Cancel everything the two selections share

At a duplicated total $jq$ ($1\le j<h$) the two coordinates are $(0,j)$ and $(q,j-1)$. Put $t=v_2(j)$, the number of times 2 divides $j$. In the second row the powers used by $j$ and $j-1$ above place $t$ agree. At place $t$ the former selects the card $2^tq$ and the latter selects every lower place. The latter also uses the whole first row. Cancelling common cards gives precisely

$$
2^tq=(1+2+\cdots+2^a)+q(1+2+\cdots+2^{t-1}),\qquad 0\le t<a.
$$

Both sums inside parentheses run only over powers of two, and the second is empty when $t=0$. Each equality occurs for $h/2^{t+1}$ duplicated totals because exactly that many $j$ have this exponent. Thus just $a$ disjoint exchanges explain all $h-1$ equal-sum pairs. For 28 the exchanges are $7=1+2+4$ and $14=1+2+4+7$. The two representations of 21 share the card 14, leaving the first exchange.

There is a precise minimality statement for a particular rule language. A rule exchanges two fixed disjoint subsets of these cards with the same sum; a context may keep other cards present, with no repeated card. The $a$ rules suffice by cancellation. At target $2^tq$ there are exactly two representations, and these two share no cards. A sequence of legal rewrites connecting them must at some point move directly between them, with empty common context. Thus each of the $a$ rules is necessary, up to orientation. A parameterized formula or an SK operator can describe the entire family at once. This lower bound counts fixed exchanges in the specified language.

## SK constructions and evidence

`Open` strips factors of two, passing their product and the odd part to an operator supplied as input. `Gate` checks the required shape and the existing primality predicate. `Back` returns the odd factor of an even perfect number. `Build` recovers the scale from the power of two dividing $q+1$, checks the shape, and returns the number. They return `Some` or `None`. For a certified pair $(h,q)$ the term `Ask h q x f z` gives each coordinate pair to a supplied operator $f$, starting with $z$. Changing $f$ gives the count or the coordinates. `Cards` turns the coordinates into the actual selected divisors. `Rule q t` returns the two sides of the exchange at place $t$. The atlas reads coordinates before passing their numerals to `Cards`. On a duplicated total it also reads `Rule` at the exponent of two in the endpoint index. One quotient by $q$ in the mathematical algorithm gives no corresponding bound on elementary SK reductions.

The problem, proof, representation and construction were supplied by mathematical reasoning. Bracket abstraction emits terms using only S, K and application. A natural number is observed by its iterations on two fresh symbols. Ordered card lists are checked entry by entry, with each selection printed in increasing divisor order. The general results follow from the proofs; no literature priority is claimed.

Run `python3 -B research/perfect_divisors.py`. An independent sieve adds each proper divisor to its multiples and compares all 50,000 even inputs through 100,000. It finds 6, 28, 496 and 8128. Direct subset enumeration on those four decks checks 8,744 subsets, all 8,666 requested totals from zero through one past each number, and all 13 exchange types with their exact frequencies. Two SK reducers agree on 220 observations, including construction and recognition of 496 and the composed round trip for 7. The peak is 83,627 steps under a per-observation limit of 500,000.

[Executable terms](perfect_divisors.py) · [Beginner's lesson](../book/en/natural-numbers.md#which-divisors-can-we-add-in-two-different-ways) · [Try the exchanges](https://tertiozhang.github.io/algebra-in-sk/#numbers/perfect-divisors)
