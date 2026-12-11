# Which lattice points can be visible together?

Fix the observer at the origin. An integer point is visible if its open line segment from the origin contains no integer point. All counts below use positive coordinates and exclude the axes. For $(x,y)$ write $d=\gcd(x,y)$ and $(u,v)=(x/d,y/d)$. Every integer point along this ray is an integer multiple of $(u,v)$: if $t(u,v)$ is integral, Bézout's identity gives $t=t(hu+kv)\in\mathbb Z$ for suitable integers $h,k$. There are therefore exactly $d-1$ intermediate points. Visibility means $d=1$.

## Counting directions without checking every point

Let $C(a,b)$ count visible points in $[1,a]\times[1,b]$. Every point has one unique description as a primitive direction multiplied by its gcd. Grouping by that multiplier gives

$$ab=\sum_{d=1}^{\min(a,b)} C(\lfloor a/d\rfloor,\lfloor b/d\rfloor).$$

Isolate $d=1$ to obtain a recurrence on smaller rectangles. For a given $d$, let $u=\lfloor a/d\rfloor,\ v=\lfloor b/d\rfloor$. Both quotients stay constant through $\min(\lfloor a/u\rfloor,\lfloor b/v\rfloor)$. The program computes that rectangle once, multiplies by its number of repetitions, and memoizes it for other calls. For squares, nested quotients of $n$ remain quotients of $n$. On a million-by-million square it evaluates 1,999 distinct subproblems and obtains **607,927,104,783** visible points. The audit independently counts by the totient identity $C(n,n)=2\sum_{j=1}^n\varphi(j)-1$ for $n\ge1$, using $\varphi(1)=1$. This counts the points below the diagonal row by row, reflects them, and includes $(1,1)$ once.

The limiting fraction of visible points is $6/\pi^2$. For primes up to a fixed bound $L$, exactly one of the $p^2$ residue pairs is forbidden for each prime. The Chinese remainder theorem combines these independent choices, giving density $\prod_{p\le L}(1-p^{-2})$ in growing origin-anchored squares. The extra fraction lost to larger common prime factors is bounded above by $\sum_{m>L}\lfloor n/m\rfloor^2/n^2\le\sum_{m>L}m^{-2}$. This tends to zero as $L$ grows. Euler's product and the value $\zeta(2)=\pi^2/6$ give the result. Such a global density allows arbitrarily large completely hidden squares at suitable locations. [Baake, Moody and Pleasants on visible lattice points](https://arxiv.org/abs/math/9906132)

## Deciding an exact finite pattern

Choose finite disjoint sets of offsets $H$ (required visible) and $D$ (required hidden). Other points are unrestricted. Translate the drawing initially so its offsets have nonnegative coordinates. There exists a positive integer anchor $(X,Y)$ realizing every requirement **if and only if** $H$ misses at least one residue pair modulo every prime $p$. Only primes with $p^2\le |H|$ can obstruct an instance. Testing all integers $m$ from 2 through $\lfloor\sqrt{|H|}\rfloor$ gives the same decision: covering every pair modulo a composite would cover every pair modulo each of its prime factors. This is the finite-pattern form of lattice admissibility. [Pleasants and Huck on finite patches](https://arxiv.org/abs/1112.1629) · [Huck and Baake, Theorem 4](https://arxiv.org/abs/1402.2202)

**Necessity.** If $H$ covers every pair modulo $p$, one of its offsets is $(-X,-Y)\bmod p$ for any anchor. That point has both coordinates divisible by $p$.

**A finite construction.** For every prime $p\le |H|$, choose residues for $(X,Y)$ avoiding all forbidden pairs $(-i,-j)$ from $H$. The criterion guarantees an available choice, including for $p^2>|H|$. For each dark offset $(i,j)$ not already blocked by these choices, reserve a distinct fresh prime $q$ exceeding $|H|$ and every coordinate span of the pattern. Prescribe $(X,Y)=(-i,-j)\bmod q$. No required light has the same pair of residues modulo $q$.

Use the Chinese remainder theorem on the horizontal prescriptions and fix a positive $X$. For a light at $(i,j)$ the only primes that could hide it now divide the particular positive integer $X+i$. Factor those finitely many integers. At a previously reserved prime the joint choices are already safe. At any remaining prime $p>|H|$, at most $|H|$ vertical residues are forbidden, so choose another one. Apply the Chinese remainder theorem to all the vertical prescriptions. Every light is now visible and every dark has a reserved common divisor. Adding the vertical modulus repeatedly to $Y$ gives infinitely many exact occurrences. This construction proves existence and can give large coordinates. It does not minimize the anchor.

## What can and cannot occur

* In a $2\times2$ square all four parity pairs occur. Four visible cells are impossible. All the other 15 patterns occur. The four points above anchor $(14,20)$ have gcds 2, 5, 7 and 3, in row order. This is a completely hidden square. With an empty $H$ the same construction produces completely hidden squares of every finite size.
* In a $3\times3$ square the parity classes contain $4,2,2,1$ cells. Covering all four classes excludes $(2^4-1)(2^2-1)^2(2^1-1)=135$ masks. To cover all nine pairs modulo 3 one must already have used all four parity classes. Larger primes cannot obstruct. Thus exactly $512-135=377$ exact patterns occur.
* Checking parity alone fails for general shapes. The nine offsets $(2i,2j)$ with $0\le i,j<3$ use only even-even offsets but cover all nine pairs modulo 3. They cannot all be visible. Removing any one of them leaves an admissible light pattern, even if the removed cell is required to be hidden.

The cutoff $\sqrt{|H|}$ can be attained at **every** prime. For a chosen $p$ let $M$ be the product of the smaller primes (empty product 1). Use the $p^2$ offsets $(Mi,Mj)$ with $0\le i,j<p$. For any smaller prime all offsets give the same residue pair. Multiplication by $M$ is invertible mod $p$, so every pair mod $p$ occurs exactly once. Larger primes have too many pairs to cover. Removing any one cell removes the only obstruction. Thus no fixed finite collection of small primes decides all finite patterns.

## Executable scope

The SK terms accept Church numerals as coordinates and a finite list of coordinate pairs as the light pattern. The list is folded into a predicate on residue pairs. One light excludes its own pair, and the resulting predicate selects true for pairs still missing. Two bounded existential iterations check for a surviving pair. An outer SK term obtains the length from the list and decides all required moduli. The negated offset used for the actual anchor is a bijection on pairs, so testing for an unused pair needs no signed numbers. Truth selectors are observed by applying them to one and zero. The blocker count is read as a Church numeral. Hidden offsets can be omitted from the SK decision because the construction proves that every disjoint finite set of them can be imposed.

The host constructs the CRT placement and computes the large rectangle counts. The atlas uses small anchors found in a bounded search for easier reduction. At each anchor the SK visibility and intermediate-point terms independently read every displayed cell. General theorems are proved above, and finite checks exercise the implementations. [Experiment](visible_patches.py) · [Worked SK definitions](../book/en/natural-numbers.md#which-points-can-you-see-from-the-origin) · [Choose a pattern](https://tertiozhang.github.io/algebra-in-sk/#numbers/visible-patches)
