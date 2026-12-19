# From two divisibilities to an executable quotient

[Lesson](../book/en/primes.md#prime-bridge) · [Run two proofs](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-bridge) · [Code](prime_bridge.py)

Suppose a prime divides both $F(n)$ and $H(n)$. Must it divide $G(n)$? For [products of variables](transfer_library.md), one can trace a prime to a factor. Addition breaks that argument. For example 5 divides $2+3$ without dividing either summand.

Here is a complete test for **one variable**. Take $F,H,G\in\mathbb Z[x]$ with $F,H$ nonzero. Repeat a premise to use just one. Inputs are natural numbers including zero. Every prime divides zero. Write $\operatorname{Int}(\mathbb Z)$ for rational polynomials taking integer values at every integer.

**Claim.** The implication holds for every input and every prime if and only if, for some positive integer $m$, there are $U,V\in\operatorname{Int}(\mathbb Z)$ with

$$UF+VH=G^m.$$

For a **fixed** $m$, such an identity exists exactly when $\gcd(F(n),H(n))$ divides $G(n)^m$ at every input. Here $0\mid z$ means $z=0$. The algorithm below returns the smallest positive $m$ or a counterexample. A prime need only occur once for the implication, whereas the gcd test counts repetitions. That distinction is why a power appears.

## Two traps

1. **Too permissive.** Allow arbitrary rational coefficients with no value check and $(1/2)(2x)=x$ would pass. At $n=1$, the prime 2 disproves the implication.
2. **Too restrictive.** Require integer coefficients and even allowing every positive power can miss a true implication. Put
   $F=x(x^2+x+1)$, $H=x(x^2+x+3)$, $G=x$. Then $T=x(x+1)/2$ takes integer values and
   $$(1+T)F-TH=x.$$
   In fact the gcd is $|x|$. If integer-coefficient multipliers for any $x^m$ existed, cancelling $x$ and reducing coefficients modulo 2 would make $x^2+x+1$ divide $x^{m-1}$ in $\mathbb F_2[x]$. This is impossible because the quadratic has constant coefficient 1 and positive degree.

A case where the power matters is $F=H=2x^2$, $G=x(x+1)$. At 2, the gcd is 8 and neither 6 nor 36 is a multiple of 8. But $G^3=H\cdot x(x+1)^3/2$, with an integer-valued multiplier. Thus the first possible power is 3. This last inference from divisibility of the cube to divisibility of its base uses primality.

## Separating polynomial and arithmetic obstructions

An identity implies the gcd condition by substitution. The gcd condition implies the prime implication by the prime product law. If $G=0$, use $m=1$ and two zero multipliers. Assume below that $G\ne0$.

Let $J$ be the primitive, positive-leading representative of the gcd of $F,H$ over $\mathbb Q[x]$. Write $F=Ja,H=Jb$. Gauss's lemma makes $a,b$ integral. Clear denominators in the extended Euclidean algorithm to get $ua+vb=C$ with $u,v$ integral polynomials and $C$ a positive integer. Any such $C$ works.

**First test.** Starting with $J$, divide out its primitive gcd with $G$ until the remainder is 1 or no common factor remains. Each round removes one copy of the multiplicities supplied by $G$, capped by what is left. Success in $r$ rounds means $r$ is the least nonnegative integer with $J\mid G^r$, and $r\le\deg J$. There is no need for a list of irreducibles.

If a nonconstant $t$ remains, take an integral Bézout combination of $t,G$ equal to $L>0$. Choose $i>0$ with $w=t(i)\ne0$. At $n=i+3|w|Lj$ the integer $t(n)/w$ is 1 modulo $3L$. Among $j=1,\ldots,\deg t+1$ at least one gives a value other than 1, by the polynomial root bound. Its absolute value $d$ exceeds 1 and is coprime to $L$. Then $d$ divides both premise values and is coprime to $G(n)$. Any prime divisor of $d$ is a counterexample. For example $F=H=x^2+1,G=x$ gives $(n,d)=(7,25)$. The output divisor need not be prime.

**Why no smaller power works even pointwise.** If $J(n)$ divides $G(n)^m$ for every sufficiently large natural $n$, divide $G^m=JA+B$ over the rationals with $\deg B<\deg J$ or $B=0$. The distance of $A(n)$ to the nearest integer tends to zero since $B(n)/J(n)\to0$. The coefficients of $A$ have a common denominator, so these distances eventually vanish. Then $B(n)/J(n)$ is an integer tending to zero and $B=0$. Thus $m\ge r$. Set $q=G^r/J\in\mathbb Z[x]$.

## How much more than r?

For each prime power $p^e$ exactly dividing $C$, take all residue classes $n$ modulo $p^e$. Write $v(y)=\min(e,v_p(y))$ with $v(0)=e$. Compute

$$\delta=\min(v(a(n)),v(b(n))),\qquad w=v(q(n)),\qquad z=v(G(n)).$$

* If $\delta>0$ and $z=0$, the residue itself and $p$ disprove the claim.
* Otherwise take the least $k\ge0$ satisfying $w+kz\ge\delta$ in every row. This is the maximum of zero and $\lceil(\delta-w)/z\rceil$ over positive deficits.

The answer is $m=\max(1,r+k)$. In particular $k\le\max_{p^e\parallel C}e$, with the empty maximum taken as zero. Indeed $\gcd(a(n),b(n))\mid C$, so the rows are exactly the divisibility constraints after cancelling $J$. Even if $J(n)=0$ at the chosen representative, infinitely many naturals represent the same row and only finitely many are roots of $J$. Conversely, at those roots both original sides vanish once $J\mid G^m$.

**Pruning.** At depth $j$ reduce modulo $p^j$ and cap all three valuations at $j$. A positive deficit gives a lower bound valid for every descendant. Even when $z=j$ is only a lower bound, the requirement in that case is just $k\ge1$. If $\delta<j$, no refinement can increase the required power. If $w+kz\ge e$ with the current global lower bound, all descendants are already covered. Only the other branches need another digit. This saves probes in favorable cases. The worst case can still visit a full tree.

**Sharp family.** For prime $p$ and $d,a\ge1$, take

$$F=x^d(x+p),\qquad H=p^a x^d,\qquad G=\prod_{i=0}^{p-1}(x+i).$$

Here $J=x^d$, $C=p^a$, $r=d$. Every block of $p$ consecutive integers includes a multiple of $p$, so $m=d+a$ suffices. At $n=p$ if $a=1$, or $n=p^a-p$ otherwise, both $n$ and $G(n)$ have valuation 1, and the gcd has valuation $d+a$. Thus the bound is attained. At each depth only the class $n=-p\bmod p^j$ can require refinement. Along this branch $q$ is a unit and the required extra power increases by one per level. For $(p,d,a)=(2,3,12)$ the answer is 15 after 24 probes, compared with 4,096 final residues. This comparison concerns the decision alone.

## From local choices to an exact identity

Put $Y=G^m/J$. At each $M=p^e\parallel C$ construct two periodic tables $R_M,S_M$ solving $aR_M+bS_M=Y\bmod M$. At a residue use the coefficient with smaller capped valuation, divide by $p^\delta$ and invert the remaining unit modulo $p^{e-\delta}$. Use two zeros if $\delta=e$.

A table of period $M$ has an integer-valued polynomial representative modulo $M$. Let $E$ shift the table forward and $\Delta=E-1$. Then $\Delta^M\equiv E^M-1\equiv0\bmod p$ on periodic tables by the binomial theorem. Hence $\Delta^{eM}$ vanishes modulo $M$. Expanding $E^n=(1+\Delta)^n$ gives the representative
$$\sum_{j=0}^{eM-1}(\Delta^j R_M)(0)\binom{x}{j}.$$
The binomial polynomials are integer-valued even at negative integers. Periodicity gives the congruence for all integers, since the shift on these tables is invertible and its inverse is the finite geometric series in $-\Delta$ modulo $M$.

Combine the representatives coefficientwise in this binomial basis using Chinese remainder weights to obtain $R,S$. Use zero when $C=1$. The polynomial $W=(Y-aR-bS)/C$ takes integer values. Set

$$U=R+uW,\qquad V=S+vW.$$

Then $aU+bV=Y$ exactly. Multiplying by $J$ finishes both directions of the claim. Generating these tables may be expensive even when the decision was cheap. `solve` and `certificate` are separate operations.

**Background.** This is a constructive special case of a known framework. Compare [Brizolis, 1976](https://geodesic.mathdoc.fr/item/JRAM_1976__285_151750/) and [Cahen and Chabert, Theorems 4 and 5](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Cahen-Chabert.pdf#page=6) on the Skolem and strong Skolem properties. For a fixed power, compare the two ideals generated by $(F,H)$ and $(F,H,G^m)$ via their values. The proof here also supplies a power bound, a finite search, and explicit multipliers for these inputs. No claim of priority.

## The SK program

The [three-cell lesson](../book/en/primes.md#prime-bridge) writes `C₀₁₁` for a counter starting at $(0,1,1)$. Generalize it to `C[d]` for any nonempty list of nonnegative seeds. Each tick adds the next cell into each cell simultaneously and leaves the last cell alone. After $n$ ticks the first cell gives $\sum_i d_i\binom ni$ by Pascal's identity. For an integer-valued polynomial the seeds are its successive differences at zero. Split signed seeds into positive and negative parts, using zeros to keep the positions. This works because one can compute a signed multiple by swapping two actions.

`[x]` denotes [bracket abstraction](clock_bit.py). `I, B, Zero, Next` are the lesson's names. `N_m` is the [power witness](prime_proof.md) with `N₁ = K` and `Nₘ₊₁ = S (K (S I)) Nₘ`. `Q` is the [existing quotient step](prime_iterator.md), applied to the target number.

```text
Word     = [n f g] n f
Scale    = [i j w f g z] i (w f g) (j (w g f) z)
Lift[d,e] = [n] Scale (C[d] n) (C[e] n)
Minus    = [a b f g z] a f g (b g f z)
Mix      = [l r h u v] (I h) (l u) (r v)

Cons     = [t z f] f t
Drop     = [t] t K I
Loop     = [g u] u Zero (B Next (g g))
Cancel   = [w] Loop Loop (w I Drop (w Cons I K))
Positive = [w] w Next I Zero

A        = S I (K I)
E        = S (K (S A)) (S (K K) A)
Program  = [n a b] E (Q (Target n)) N_m
                   (Reader (Mix (L n) (R n) Minus (Word a) (Word b)))
```

Here `a,b` are the supplied quotients $F(n)/p,H(n)/p$. Choose `L` for $U$ and `R` for $-V$ because `Minus` already changes the second sign. `Word` repeats its positive letter. `Scale` makes copies with signs preserved or reversed. `Cancel` builds a chain of positive marks ending in K, drops one link per negative mark and counts the remaining links. Saturation at zero is harmless when the total is nonnegative. When both multipliers have nonnegative differences, the final word contains no negative letters and `Positive` is enough.

| Name | Bridge | BridgeCube |
|---|---|---|
| L | Lift[111,000] | Lift[0,0] |
| R | Lift[011,000] | Lift[00000,(0,4,19,27,12)] |
| Target | C[01] | C[022] |
| Reader | Cancel | Positive |
| m | 1 | 3 |

A string of digits denotes one seed per digit. For instance `111` gives $1+n+\binom n2$. The second example uses $V=x(x+1)^3/2$ and the first multiplier is zero. In either case the reader yields $G(n)^m/p$. The iterator takes this to $G(n)/p$ without decoding an intermediate numeral on the host.

**Scope of the proof.** The typed checker validates the 47-leaf `Mix` conditional on two lifts $D(a)\to D(ar)$, $D(b)\to D(bs)$ and closure of $D$ under subtraction. It returns a proof of $D(ar-bs)$ given $D(a)$ and $D(b)$. It also checks the power witness and descent theorem. Python chooses the multipliers, checks integrality by consecutive samples through the degree (Newton expansion), verifies the exact polynomial identity and compiles the actions. For the two examples the [SK matcher](sk_matching.md) independently verifies the identity after clearing denominators. The general existence proof and arithmetic interpretation remain external. The SK programs assume a prime, correct nonnegative input quotients and $G(n)\ge2$. The compiler currently takes nonnegative coefficients for $G$. It neither tests primality nor checks its input promises. The finite decision theorem has no such sign or magnitude restrictions.

## Reproduction

```sh
python3 -B research/prime_bridge.py --full
node research/check_symbols.js
```

The examples and family were chosen by hand. The solver produces the exponent or obstruction, and the certificate routine computes the multipliers. On the two examples, separate SK runs on the literal cleared identities took 37,337 and 81,592 contractions. Changing $U$ to $U+1$ was rejected in 19,249 and 20,090. Another control accepts the rational identity $(1/2)(2x)=x$ but fails the integer-value test.

| Closed program | S/K leaves | Inputs | Result | Contractions including readout |
|---|---:|---|---:|---:|
| Bridge | 1,337 | 4, 42, 46 | 2 | 24,615 |
| BridgeCube | 1,734 | 2, 4, 4 | 3 | 10,433 |

The previous predecessor-based reader ran past 500,000 steps on the first row. At three million it returned 2 in 2,161,709 steps. On the cube at $(n,p)=(3,2)$ the chain reader took 833,627 steps and the positive reader 52,902. With the positive reader, cube examples $(6,2),(7,7)$ still exceeded 500,000. They returned 21 and 8 in 1,706,057 and 1,160,232 steps. Exhaustion means unknown. These figures concern the specified encodings and leftmost outermost strategy, excluding synthesis.

The full grid uses the 13 nonzero polynomials of degree at most two with coefficients in $\{-1,0,1\}$ and positive leading coefficient, their doubles, and $3,4,6,1+3x+3x^2$. Take unordered pairs with repetition and any of the 30 targets or zero. All 14,415 decisions agreed with a control using the same polynomial gcd and Bézout code but trying every exponent up to the bound until success and testing residues modulo $C$ without pruning. Of 8,543 successes, 8,424 had $C\le6$ and were expanded into exact identities. Every negative witness was checked by direct substitution. The browser and Python run the same twelve quotient cases and compare results and step counts. The grid tests the implementation. The proof above covers the unbounded quantifiers.
