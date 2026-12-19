# One step for many patterns of prime summands

[Experiment](shared_step.py) · [First example](../book/en/primes.md#shared-step) · [Earlier result with variable step](goldbach_words.md)

Fix integers $B\ge3$ and $m\ge1$. At a large even $N$ ask which primes $p\le B$ have $N-p$ prime. Call this set $V_B(N)$. The empty set says nothing about larger summands.

**Theorem.** There is one even step $D>B$ with the following property. Choose any odd prime $p\le B$ and any subset $S$ of at most two positions in $\{0,\ldots,m-1\}$. Infinitely many positive even starts $A$ give

$$V_B(A+iD)=
\begin{cases}
\{p\}& i\in S,\\
\varnothing & i\notin S.
\end{cases}$$

The step is chosen **before** the prime and the positions. Both marked positions use the same prime. The starts may differ. In particular the marked numbers really have least summand $p$, even though we prescribe only a finite part of each set of decompositions.

There is a stronger size statement. For some finite $R=R(B,m)$ every set of $R$ distinct integers has a positive pairwise difference that works as $D$. Thus the good steps have bounded gaps, and every positive integer $u$ has a good multiple at most $(R-1)u$. The proof gives no practical small value of $R$.

## The prime gaps needed

Put $H=m+1$. For $1\le h\le H$ say that $D$ passes test $h$ if $D$ is even, $D>B$, and there are infinitely many primes $Q$ with the following properties.

* $Q$ and $Q+hD$ are consecutive primes.
* For all integers $|t|\le H$ and $|e|\le B$, the number $Q+tD+e$ is composite except at $(t,e)=(0,0),(h,0)$.

The test asks for empty neighborhoods as well as a gap. Different tests may use different primes. Suppose one step passes them all. Add two spare positions $m,m+1$, extending $S$ to exactly two positions $a<b$ by using spare positions if needed. Take $h=b-a$ and set

$$A=Q+p-aD.$$

This is even and arbitrarily large. For any candidate prime $q\le B$,

$$A+iD-q=Q+(i-a)D+(p-q).$$

The only prime outcomes are at $i=a,b$ with $q=p$. Ignoring the spare positions gives exactly the requested sets. This also handles an entirely empty pattern.

## Why each test succeeds on some difference

We use the Maynard–Tao theorem for affine linear forms as stated on [page 1 of Banks, Freiberg and Turnage-Butterbaugh](https://arxiv.org/pdf/1311.7003#page=1). There is a fixed $k$ such that an admissible family of $k$ distinct forms with a common positive slope and distinct intercepts contains at least two primes for infinitely many arguments. Admissible means that no prime divides the product for every argument. We adapt the construction in their proof of Theorem 1. For the related difference-set result without the extra neighborhoods see [Goswami on de Polignac numbers](https://arxiv.org/abs/2406.02243v3). We make no priority claim.

Fix $h$. Start with a sufficiently large finite set of distinct integers. We will find a difference in it that passes test $h$.

### 1. Remove accidental coincidences

Choose an even integer $M>B$ divisible by every prime at most $k$. Retain a large subset in one residue class modulo $M$. Thin that subset to $x_1<\cdots<x_k$ such that no three retained numbers $x<y<z$ satisfy

$$a(z-x)=b(y-x),\qquad 1\le a<b\le 2H.$$

This takes only a bounded starting size. Scan in increasing order, accepting a point unless it completes such a triple. If fewer than $k$ have been accepted, at most $\binom{k-1}{2}\binom{2H}{2}$ rejected values are possible, since two accepted points and the coefficients specify the rejected value. Thus $M(k+\binom{k-1}{2}\binom{2H}{2})$ initial integers suffice.

Protect the offsets $h x_s$ for all $s$. For **every** pair $x_i<x_j$ put $D=x_j-x_i$. None of the offsets

$$h x_i+tD+e,\qquad |t|\le H,\quad |e|\le B$$

is protected except the intended endpoints. Indeed, equality to $h x_s$ forces $e=0$ modulo $M$, hence $e=0$. If $s$ differs from $i,j$, the three coordinates would be an affine copy of $0,h,t$. Sorting these integer parameters gives a span at most $2H$, precisely a forbidden ratio.

This is why simply spacing the points far apart would fail. With points $0,6,12$ and $h=1$, the pair $0,6$ has another protected point at $t=2$.

### 2. Force all unprotected neighbors to be composite

Write $\Delta=x_k-x_1$. In the integer interval

$$[h x_1-H\Delta-B,\ h x_k+H\Delta+B]$$

take every unprotected offset $v$. Assign it a different prime $r_v$ larger than the interval length and impose $n=-v\bmod r_v$. The Chinese remainder theorem gives $n=n_0+Lu$ with $L$ the product of these primes. For all sufficiently large $u$ every unprotected value $n+v$ is composite. Its assigned prime divides none of the protected values.

The $k$ forms $Lu+n_0+h x_s$ are admissible. For a prime dividing $L$, all forms are nonzero modulo that prime. For another prime at most $k$ all forbidden argument residues coincide because the $x_s$ agree modulo $M$. For a larger prime outside $L$, at most $k$ residues are forbidden. A common translation of $u$ makes all intercepts positive if needed.

### 3. Choose the pair after applying the prime theorem

For infinitely many $u$, at least two protected values are prime. Choose two successive ones among the prime values for each such $u$. A fixed pair $i,j$ recurs infinitely often. They are consecutive primes even among **all** integers, since the intervening unprotected values have been excluded. With $Q=n+h x_i$ and $D=x_j-x_i$ the neighborhoods in the test all lie in the chosen interval, and step 1 kept every unwanted offset out of the protected set. Thus $D$ passes test $h$.

## Why the same step works for every distance

Suppose a large set had no difference passing every test. Color each pair by one failed test for its positive difference. The finite Ramsey theorem gives a subset large enough for the preceding proof with all pairs the same color. Applying that proof to the color $h$ gives a difference that passes the very test it was assigned to fail. This proves the assertion about $R$. For the finite coloring principle see [Banks, *Consecutive primes and IP sets*, `2](https://arxiv.org/abs/2403.10637).

To see bounded gaps, take a maximal set of nonnegative integers containing zero with no good difference. Adding points greedily must stop before its size reaches $R$. If its maximum is $C$, every $n>C$ has a good difference $n-a$ for some member $a$, hence a good step in $[n-C,n]$. Applying the difference result to $0,u,\ldots,(R-1)u$ gives the multiple bound.

## Finite experiment and limits

For $B=5,m=4$ there are $1+2(4+6)=21$ requests. Require even starts above 10 and positive even steps. Minimize the largest number needed to exhibit **one** example of every request with one common step. The optimum is 336, with unique optimal step 14.

| Pattern | Start | Pattern | Start | Pattern | Start |
|---|---:|---|---:|---|---:|
| 0000 | 250 | 0003 | 278 | 0005 | 192 |
| 0030 | 54 | 0033 | 124 | 0050 | 150 |
| 0055 | 294 | 0300 | 96 | 0303 | 68 |
| 0330 | 138 | 0500 | 122 | 0505 | 220 |
| 0550 | 38 | 3000 | 236 | 3003 | 40 |
| 3030 | 82 | 3300 | 26 | 5000 | 178 |
| 5005 | 136 | 5050 | 108 | 5500 | 262 |

Here 0 means neither succeeds. A double success is a separate value, excluded everywhere. For example, 16 admits both 3 and 5. Checking only the first successful summand would lose that distinction.

Run `python3 -B research/shared_step.py --full`. The host indexes the possible starts for each symbol and intersects shifted sets for a proposed step. Each request needs a distinct start, giving a lower bound on the necessary endpoint. A separate direct scan of every permitted start and step through 334 finds no solution, and through 336 it returns just 14. All 163 even numbers from 12 through 336 are checked by two separate SK calls, one per candidate, using [First](goldbach_words.py) with singleton lists. The host supplies the trial primes and decodes Church numerals on fresh arguments. A budget failure interrupts verification and does not certify an empty set.

Step 2 fails even for a hit of 3 followed by an empty slot when $B=5$. The two tests share the identical complement $N-3=(N+2)-5$. Step 14 has a different limitation. Three adjacent hits with the same label would require primes $Q,Q+14,Q+28$. Exactly one is divisible by 3, and all exceed 3 in this experiment.

The finite optimum does **not** establish infinite repetition for step 14. Conversely the proof does not predict the finite optimum. Its prime theorem, congruence construction and Ramsey argument are external mathematics. Asking for three consecutive marked positions with the same label at a fixed step would already require infinitely many triples of primes $Q,Q+D,Q+2D$ for that one step. The two-prime selection above gives no such guarantee.
