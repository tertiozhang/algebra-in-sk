# When can prime-factor observations survive adding one?

[Code](prime_successor.py) · [First example](../book/en/natural-numbers.md#prime-successor) · [The 32 states](prime_memory.md) · [SK remainder](number_remainder.py)

A product has at least two factors from 2 and 3, counting repetitions, exactly when **4, 6 or 9 divides it**. Read a stream of prime factors and three states suffice. Read a stream of increments and exactly **36** states are necessary. Keep the same three states for multiplication but replace 3 by a large prime $p>2$ and the second number becomes $4p^2$.

Below we derive an exact test, the largest possible finite increase for fixed prime labels, and a way to classify all questions on one multiplication table at once. All proofs are external mathematics. We chose the representations and reduced SK terms to check their behavior.

## What is being minimized?

The input is a positive integer $n$. Fix a finite set $P$ of primes. An observation is any finite-valued function

$$
f(n)=F\big((v_p(n))_{p\in P}\big)
$$

where $v_p$ counts copies of $p$. All other primes are invisible. This restriction matters. For example, keeping the residue modulo 5 of every prime factor also uses a finite table, but factors outside a fixed list can change the answer.

A deterministic state after reading $n$ must give the correct observation now and after any number of future increments. Extra hidden states are allowed. Starting at 1, how many reachable states suffice? When a finite answer exists, the same optimum also supports addition and multiplication of two encoded numbers. We charge states, excluding program length, factorization and time. A comparison with prime input assumes the factor stream is supplied.

## The exact answer, with no finite-table hypothesis

For each $p$, let $t_p$ be the least nonnegative $j$ such that

$$
F(e)=F(e+\mathbf{1}_p)\quad\text{whenever }e_p\ge j.
$$

This must hold for **every** choice of the other exponents. Set $t_p=\infty$ if no such $j$ exists.

* If all cutoffs are finite, the coarsest possible identification is equality modulo $D=\prod_{p\in P}p^{t_p}$. The machine needs exactly $D$ states.
* If any cutoff is infinite, no two distinct positive integers may share a state.

**Upper bound.** Truncate each exponent at its cutoff. This leaves the output unchanged by repeated use of the defining equality. The resulting vector is determined by $\gcd(n,D)$, so residues modulo $D$ suffice, including for sums and products. The empty product gives one state. This gcd description belongs to the classical theory of $r$-even functions, see [Tóth and Haukkanen](https://arxiv.org/abs/1009.5281) and [Tóth, `3](https://ltoth.ttk.pte.hu/Ramanujan07.pdf#page=26). We give the argument for the exact cost here without a claim of priority.

**Necessity even with a transient.** If $a<b$ share a state, then $f(a+i)=f(b+i)$ for all $i\ge0$. Thus $m=b-a$ is an eventual period. Any two sufficiently large integers congruent modulo $m$ have the same output.

Fix $p\in P$ and any exponent vector $e$ with $a'=e_p\ge v_p(m)$. Construct arbitrarily large $u,w$ congruent modulo $m$ with profiles $e,e+\mathbf{1}_p$. Use the following simultaneous congruences.

* Modulo $p^{a'+2}$ take $u\equiv p^{a'}$ and $w\equiv p^{a'+1}$. These agree modulo the $p$-part of $m$.
* For each other $q\in P$, take both congruent to $q^{e_q}$ modulo $q^{\max(e_q+1,v_q(m))}$.
* For every $q\mid m$ outside $P$, take both congruent to 1 modulo $q^{v_q(m)}$.

The moduli for distinct primes are coprime. The Chinese remainder theorem gives both integers with exactly the required exponents. Their outputs agree. Therefore $t_p\le v_p(m)$ for every $p$, so every eventual period is a multiple of $D$ in the finite case. An infinite cutoff precludes even one collision. This also shows why a short irregular beginning cannot help.

**If there is no hidden memory**, so $f(n)$ itself must determine $f(n+1)$, only a constant or parity up to relabeling works. Choose $B>2$ divisible by every watched prime. Both $B-1$ and $B+1$ have the all-zero profile. Their equal states force $D\mid 2$. Conversely parity and constants update directly.

## From the SK table to every possible observation

Let $Q$ be the reachable states from 1 and $M_p$ the commuting action of multiplying by $p$. Unlisted primes act as identity. For each $p$ compute

$$
Q \supseteq M_p Q \supseteq M_p^2 Q \supseteq \cdots
$$

Stop at the first equality. The $j$th set consists **exactly** of the states obtainable with at least $j$ copies of $p$. One direction appends these copies, the other moves them to the end using commutativity. So $t_p$ is the first index at which every edge $s\to M_p s$ starting in that set preserves the output label. Failure on the stable image implies an infinite cutoff. Cycles of hidden states can be harmless.

Connect $s$ to $M_p s$ by an undirected edge only for $s$ in the stable image **of this particular $p$**. Do this for all $p$. An output admits finite successor memory exactly when it is constant on each connected component. With $c$ components there are $2^c$ Boolean questions. Each multiplier respects the components, since it commutes with every $M_p$ and maps each stable image into itself. The component count describes which questions survive. It need not be the successor state count.

In [the earlier five-prime example](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-memory), the four odd-prime actions are permutations, so all their edges are included. The action of 2 fixes its stable image. This leaves two components, distinguished by the presence of 2. Of $2^{32}$ possible Boolean questions, exactly four admit finite successor memory. They are the two constants, even and odd. The original all-flags question is among those excluded.

## The sharp finite maximum and its equality case

Fix nonempty $P$ and $k\ge2$ reachable multiplication states. Each image chain shrinks strictly at most $k-1$ times. Thus **if finite** the successor cost divides

$$
D_{\max}=\left(\prod_{p\in P}p\right)^{k-1}.
$$

One counter attains the maximum. Count the total number of watched factors with repetitions, stopping at $k-1$. Answer yes only at the last state. Every exponent has cutoff $k-1$ by setting the others to zero. The $k$ multiplication states are necessary as well. For two different counts append just enough copies of any watched prime to bring the larger count to the last state.

In fact every maximizer looks like this, allowing arbitrary labels on the earlier states. Equality forces **each** transformation to shrink its image $k-1$ times. Its functional graph therefore has one fixed point and a path of length $k-1$ entering it, using all states. Number the path $0,\ldots,k-1$. A map commuting with this shift is determined by the image $j$ of 0 and sends $i$ to $\min(i+j,k-1)$. Only $j=1$ has the required depth. All watched primes therefore act identically. Reachability forces the initial state to be 0. The last two labels must differ, and that suffices.

For $P=\{2,3\}$ and $k=3$ the maximum is 36. There are two ways to place the remaining two named states after the initial state and four binary labelings with unequal last labels. This predicts exactly **eight** labeled maximizers before enumeration.

## A gap below the maximum

A tempting converse would allow every divisor of $D_{\max}$. Take five multiplication states and the primes 2 and 3. **1296 is attainable but 432 is impossible.** In fact the least multiplication memory for a question of exact successor period 432 is six.

Here is the obstruction. As soon as **one** exponent has cutoff $k-1$, its action is the full shift above, and its last two labels differ. Every other prime must shift by some $j$. The identity gives cutoff zero. For $j>0$ the cutoff is exactly

$$
\left\lceil\frac{k-1}{j}\right\rceil.
$$

After that many applications the image is the last state. One application earlier the image still contains the penultimate state, where the output must change.

Since $432=2^4\,3^3$, fewer than five states cannot work. On five states, 2 must be the full shift. Shifts of 3 by 0, 1, 2, 3 or 4 positions give cutoffs 0, 4, 2, 2 or 1. None gives 3. The two different ways to get cutoff 2 are worth keeping separate. They give the same least period 144.

Add one state off the chain. This commuting table starts at 0, with yes only at 4.

| Current | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Multiply by 2 | 1 | 2 | 3 | 4 | 4 | 3 |
| Multiply by 3 | 5 | 3 | 4 | 4 | 4 | 3 |

Four 2s or three 3s send every state to 4. One fewer of either starting at 0 reaches 3. Thus the cutoffs are exactly 4 and 3. This proves sufficiency and the lower bound concerns **any** observation of that period in this model. For a direct arithmetic version the yes inputs are the multiples of at least one of $16,12,18,27$. In the columns indexed by $v_3=0,1,2,\ge3$, the required minimum $v_2$ is respectively $4,2,1,0$.

There is a short independent period certificate. In one turn the only adjacent yes pairs start at 80 and 351. Indeed, 12 and 18 share a factor with every divisor on the list. Only 16 and 27 are coprime, giving the two orientations modulo 432. Of these starts only 80 gives “yes, yes, no, no, yes” since 84 passes and 355 fails. A shift preserving every answer must carry that unique start to itself modulo 432.

## Two SK uses of the same stack of K's

Write $I=S\,K\,K$, $H_0=I$, $H_{j+1}=K\,H_j$. Start the multiplication counter at $H_{k-1}$. Each watched factor sends $q$ to $q\,I$, dropping one K until $I\,I\to^* I$. Other factors leave the term unchanged. For $k=3$, read $q\,K\,I$. The result is $I$ for zero or one watched factor and $K\,I$ for two or more.

For successor put $W_r=H_{D-1-r}$. Applying $W_r$ to $W_0$ advances one position, including $I\,W_0\to^* W_0$ at the end. This is the [existing remainder construction](https://tertiozhang.github.io/algebra-in-sk/#numbers/remainder). To read any labels $b_r$, apply the wheel state to the arguments $K^r b_r$ in descending order of $r$ from $D-1$ to 0. Here $K^r$ means wrapping $r$ times. The state discards the earlier arguments and its selected value discards all later ones. This explicit readout can be large. The state bound does not measure its size.

## Reproduce

Run `python3 -B research/prime_successor.py`. The two reduction paths compare normal forms and contraction counts. Exhausted budgets are not negative answers.

* Recover 160 edges on a free consumer from the five earlier SK actions. Compute two components without iterating over all $2^{32}$ labelings.
* Compare 36 counter readings and 36 SK wheel readings with the divisibility test. Check that all 36 cyclic rotations of the answer word differ. For multiples of 9 alone, also replay nine wheel edges and Church remainder on nine successors, 81 sums and 81 products on fresh symbols.
* With the five-state action of 2 fixed to a full shift, test all 3,125 maps for 3. Five commute. Replay both six-state rows for 432 on the terms $H_0,\ldots,H_5$ with the same delayed readout. Compare all 64 binary labels with numerical shifts up to 432.
* A separate six-state table toggles on 2 and counts 3 up to two. Of 64 binary labelings, 56 have no finite successor machine. Two have period 1, two period 3 and four period 9.
* Of $27^2$ ordered pairs of maps on three named states, 141 commute everywhere. Starting at state 0 gives 626 labelings in total when only reachable states are labeled. Eight reach 36. For each case independently try shifts 1 through 36 on the first 1,000 positive inputs. All match the graph test. This prefix check is finite evidence. The period proof above covers arbitrary inputs.
