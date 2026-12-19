# A quotient from a product of quotients

[Code](prime_monomials.py) · [Try the SK program](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-monomials) · [Lesson](../book/en/primes.md#prime-monomials) · [Previous affine problem](prime_affine.md)

If $d$ divides $x^2$ and $y^2$, it divides $xy$. In fact, given just $a=x^2/d$ and $b=y^2/d$, we can compute $xy/d=\sqrt{ab}$. No polynomials $U,V$ can satisfy $Ux^2+Vy^2=xy$ as a formal identity. Which input patterns admit such a root calculation? How far can the two proofs diverge?

## Three questions

Use $s\ge1$ monomials $F_i=X^{a_i}$ and a target $G=X^b$ in $n\ge1$ variables. All coefficients are one. All exponents and inputs are natural numbers including zero, and $x^0=1$ even at zero. A positive integer divides zero.

1. **Prime implication.** At every input, must a prime dividing every $F_i$ divide $G$?
2. **Pointwise power $D$.** What is the least positive $k$ for which every positive common divisor of the values $F_i$ divides $G^k$ at every input?
3. **Formal power $P$.** What is the least positive $k$ with $\sum_i U_iF_i=G^k$ as a polynomial identity, with integer-coefficient $U_i$?

A row is eligible if every variable in it occurs in the target. If no row is eligible, put 1 at variables in the target and 2 elsewhere. Every premise is even and the target is 1. All three tests fail, regardless of the power. If there is an eligible row, the prime implication follows from the prime product law. A constant premise 1 gives $D=P=1$. These cases include constant targets. The rest of this note assumes eligibility and no constant premise.

**Formal test.** The target monomial must occur somewhere in the expansion on the left. Thus at least one $a_i$ must be at most $kb$ coordinatewise, and the remaining exponents then supply its multiplier. Even allowing rational coefficients gives the same result. Equivalently,

$$P=\left\lceil\min_{i\text{ eligible}}\max_{j:b_j>0}\frac{a_{ij}}{b_j}\right\rceil.$$

**Pointwise test.** Instead of demanding one row below $kb$, allow a weighted average of rows. With rational nonnegative weights $\lambda_i$ summing to 1, define

$$\tau=\min_{\lambda}\max_{j:b_j>0}\frac{\sum_i\lambda_i a_{ij}}{b_j},\qquad D=\lceil\tau\rceil.$$

Only eligible rows participate in the minimum. The inequality $\sum_i\lambda_i a_i\le kb$ puts $kb$ in the convex hull of the rows plus the nonnegative orthant. This is the standard Newton polyhedron test for integral closure of a monomial ideal. See [Computing rational powers of monomial ideals, Lemma 2.5](https://arxiv.org/pdf/2101.10462#page=3) and the references there. We derive the arithmetic reading, two checkable witnesses and the SK computation below. We make no priority claim.

## Two certificates for the same threshold

**Upper bound.** Clear denominators of the weights. This gives counts $c_i\ge0$ with $r=\sum_i c_i>0$. For $k\ge\tau$ the slack vector $h=rkb-\sum_i c_i a_i$ has nonnegative integer entries. The identity

$$G^{kr}=X^h\prod_i F_i^{c_i}$$

has an immediate consequence. If $d$ divides every premise value, $d^r$ divides the right side. The prime exponents on the left imply $d\mid G^k$, including the trivial case $G=0$. More usefully, the identity gives the quotient itself.

$$\frac{G^k}{d}=\sqrt[r]{X^h\prod_i(F_i/d)^{c_i}}.$$

The root is exact, even for composite $d$. When $h=0$, the premise quotients alone suffice. Otherwise the program also uses variables with positive slack. The counts optimize the real threshold, which need not minimize the length of a certificate for its rounded value.

**Lower bound.** Find nonnegative integer weights $w_j$ with $b\cdot w>0$ and

$$\min_i a_i\cdot w=\tau(b\cdot w).$$

Assign $x_j=2^{w_j}$. The common divisor $2^{\min_i a_i\cdot w}$ refutes every positive integer $k<\tau$. One input excludes all those powers. Verifying the counts and these weights needs only dot products.

**Why the witnesses always exist.** Keep the eligible rows and positive target columns. Write $M_{ij}=a_{ij}/b_j$. Solve the pair

$$\max_{u\ge0,\ M^\mathsf{T}u\le1}\sum_i u_i
\quad=\quad
\min_{v\ge0,\ Mv\ge1}\sum_j v_j.$$

The left feasible set is bounded since each retained row has a positive entry. The right is feasible by scaling the all-ones vector. By [linear programming duality](https://ocw.mit.edu/courses/6-854j-advanced-algorithms-fall-2005/99eac3e02c1e1c317f20ef3cad4f6a28_dualitynotes.pdf#page=4), the common optimum is $1/\tau$. To see the scaling, normalize $u$ to sum to one. Conversely divide any distribution by its maximum column load. Apply the dual solution in the original coordinates using $w_j=v_j/b_j$, then clear denominators. The minimum load on the dual side is exactly 1 before clearing, since otherwise one could scale down. Set each omitted coordinate to $\lceil\tau(b\cdot w)\rceil$ so ineligible rows cannot lower the minimum.

Both optima can be taken at rational vertices. At a vertex with $q$ positive entries, there must be $q$ independent tight constraints after restricting to the support. Otherwise a small two-sided displacement in the null space contradicts extremality. The solver enumerates those square systems and uses exact fractions. It does not enumerate possible inputs, search up to a chosen denominator, or rely on floating-point tolerances. The number of candidate bases can still be exponential.

## A sharp bound and a different cost

An optimal vertex has at most $\min(n,s)$ positive entries. Some row has weight at least $1/\min(n,s)$. Its nonnegative exponents alone are bounded by $\min(n,s)Db$. Therefore

$$D\le P\le\min(n,s)D.$$

For $F_i=x_i^{nt}$, $G=x_1\cdots x_n$, $t\ge1$, all weights equal to $1/n$ suffice. Setting all inputs to 2 forces $D\ge t$. A single row requires $P=nt$. Thus the factor is sharp, including at $D=1$. Duplicating rows or adding unused variables gives rectangular examples.

There is another independent cost. Take $F_1=x^r,F_2=y^r,G=x^{r-1}y$, with $r\ge2$. Then $D=1,P=2$, but the only possible weights at the first power are $((r-1)/r,1/r)$ because the exponent sums force equality. Any product certificate above uses at least $r$ copies. Even in two variables there is no bound on this copy count in terms of $D,P$ alone.

**How much root extraction is necessary?** Restrict programs to the two quotients, 1, multiplication and exact positive-integer roots. Write $M_r(a,b)=\sqrt[r]{a^{r-1}b}$. Under the promised inputs,

$$M_{uv}(a,b)=M_u(a,M_v(a,b)).$$

When $r=uv$, the intermediate value is $x^{r-u}y^u/d$. It is integral because its $v$-th power is the integer $a^{v-1}b$ and a rational with integral positive power is integral. Repeating this argument along a factorization permits the use of prime root orders only.

The smallest possible **largest** root order in this language is the largest prime divisor of $r$. For each prime $p\mid r$, use $x=1,y=2,d=1$. Both inputs have exponents of 2 divisible by $p$. Multiplication and exact roots whose orders are coprime to $p$ preserve that property. The desired answer 2 violates it. This bound is specific to the restricted language. It is not a lower bound on arbitrary SK programs.

## How far away can the first counterexample be?

Fix $n$ variables. Put $G=\prod_{i=1}^n x_i^2$, take $F_0=Gx_1$ and, for $1\le i<n$, replace the factor $x_i^2$ in $G$ by $x_{i+1}$ to obtain $F_i$. No exponent exceeds three. For $n=2$ these are $x^3y^2,y^3$ and target $x^2y^2$. The prime implication holds, and $F_0$ divides $G^2$ formally.

If a common divisor fails to divide $G$, all inputs are positive and some prime has greater multiplicity in every premise than in $G$. Write $w_i$ for its multiplicity in $x_i$. The conditions become

$$w_1>0,\qquad w_{i+1}>2w_i.$$

Hence $w_i\ge2^i-1$. Conversely, taking $x_i=2^{2^i-1}$ makes each premise have exactly one more factor of 2 than the target. The smallest possible maximum input for a counterexample is **exactly** $2^{2^n-1}$. In particular $D=P=2$. At $n=5$ the least maximum input is 2,147,483,648. The witness vector is only $(1,3,7,15,31)$.

The solver also returns the reverse vector as copy counts on the first five instances. This has a direct explanation for every $n$. Weight the excesses $w_1,w_2-2w_1,\ldots,w_n-2w_{n-1}$ by $2^n-1,2^{n-1}-1,\ldots,1$. Their sum telescopes to $\sum_i w_i$. With $L=\sum_{i=1}^n(2^i-1)$ the average excess is $(\sum_i w_i)/L$ and the target multiplicity is $2\sum_i w_i$. Thus $\tau=1+1/(2L)$, with equality witnessed by the increasing vector. The real threshold can lie extremely close to one while its ceiling remains two.

## A uniform SK root reader

Application associates to the left. Brackets denote [standard abstraction](clock_bit.py). The numerals are Church iterators. Compare outputs by reducing on two distinct free symbols `f,x` and counting applications of `f`. All input promises are external.

```text
I      = S K K
B      = S (K S) K
Zero   = K I
Next   = S B
Add    = B S (B B)
Cell   = [x t f] f x t
Tail   = [t] t Zero
Seed   = Cell I Zero
Step   = [j t] t ([a b] Cell (B (Next j) a) (Add a (B j b)))
Gap    = [r j] r (Step j) Seed Zero
Run    = [g r j] Gap r j (Cell j) (g g r (Next j))
Root   = [r n] n Tail (Run Run r Zero) K
Mix    = [h a b] Root (Next h) (B (h a) b)
Tower  = [h a b] h (Mix I a) b
```

Fix a block index $j$. `Step j` sends $(a,b)$ to $((j+1)a,a+jb)$. Starting at $(1,0)$, after $r$ updates the pair is $((j+1)^r,(j+1)^r-j^r)$ by induction. The seed uses $0^0=1$. `Gap` reads the second entry. All updates use just addition and multiplication.

With $r\ge1$, `Run Run r j` offers $(j+1)^r-j^r$ copies of $j$ before continuing at $j+1$. The stream itself has no final block. Under leftmost outermost evaluation, each demanded finite prefix is available after finitely many reductions because every gap is positive. The total length before block $j$ is $j^r$. Skipping $n$ cells and reading the next head computes $\lfloor\sqrt[r]n\rfloor$, including $n=0$. Order zero is outside the contract.

In `Mix` the input $h=r-1$ is a numeral used in two ways. `Next h` gives the root order, while `h a` computes $a^h$. The same closed 443-leaf program therefore handles all the two-row examples without being given $x,y$ or $d$. `Root` has 417 leaves. `Tower` has 452 and uses $h$ repetitions of `Mix I a` for order $2^h$.

For the general case `compile_quotient` constructs a closed term from the solver's counts and slack. Its argument order is all premise quotients followed by all input variables. Zero exponents are omitted from the body. On promised inputs it computes $G^D/d$ without an intermediate host readout. The compiler uses the same root routine even when the order is one. It does not test the promises. For example, on arbitrary $a=2,b=11$ a single fourth root gives $\lfloor\sqrt[4]{88}\rfloor=3$, while two successive rounded square roots give $\lfloor\sqrt{2\lfloor\sqrt{22}\rfloor}\rfloor=2$. These inputs do not arise from two fourth powers with a common divisor.

The large-counterexample example also has a short SK representation. Set `Tick = [w] Next (Add w w)`, `W n = n Tick Zero`. Then `W n` represents $2^n-1$, and `(W n) Two` represents $2^{2^n-1}$ by Church application. Tests read the whole latter numeral only through $n=3$. For $1\le n\le8$ they also apply it to `K u` and `v` and obtain `u`. This tests positivity only. The derivation, not that probe, establishes the full value.

## When can the original inputs be forgotten?

Fix a power $k\ge D$. We want the target quotient $G^k/d$ from the ordered list of premise quotients $q_i=F_i/d$ alone, for every natural input and every positive common divisor. **This is possible exactly when $kb$ lies in the affine hull of the eligible exponent rows.** Equivalently there are rational numbers $\lambda_i$ on those rows with

$$\sum_i\lambda_i=1,\qquad \sum_i\lambda_i a_i=kb.$$

The new freedom is that coefficients may be negative. Nonnegative weights suffice in the no-slack case. The affine test decides a different question from pointwise divisibility. We already assume the latter.

**Recovery.** If any eligible quotient is zero, some variable occurring in $G$ is zero, so return zero. Otherwise all variables needed by $G$ are positive, since every positive target coordinate occurs in an eligible row by the displayed equality. Write the weights as $c_i/r$ with signed integers $c_i$ and positive integer $r$. Then

$$(G^k/d)^r=\prod_i q_i^{c_i}.$$

Move negative exponents to the denominator. Division is exact because $k\ge D$. Take the exact root. This constructs a function of the quotients alone, including when some ineligible rows vanish.

**Ambiguity.** If $kb$ lies outside the affine hull, rational linear elimination gives an integer vector $w$ and an integer $c$ such that $a_i\cdot w=c$ on every eligible row, but $kb\cdot w\ne c$. Indeed take a functional zero on all differences from one eligible row and nonzero on the difference from that row to $kb$, and clear denominators. Discard coordinates outside the target.

Set variables outside the target to zero in both inputs, so ineligible rows give zero in both. On the target coordinates choose powers of two with exponents $M$ in the first input and $M+w_j$ in the second. Use divisors $2^z$ and $2^{z+c}$ with $z=\max(0,-c)$. Choose $M$ large enough to make all exponents nonnegative and the divisors valid. Each nonconstant eligible monomial grows in exponent with $M$. If a constant row occurs then $c=z=0$. The change in exponent of each eligible quotient is $c-c=0$. But the target quotient changes by a factor $2^{kb\cdot w-c}\ne1$. The two lists agree and the answers disagree. No function on those lists can succeed on both.

For example, from $x^2/d$ alone one cannot recover $x^3/d$. Both $(x,d)=(1,1)$ and $(2,4)$ supply 1 but require 1 and 2. With premises $x,x^2$ instead, write $a=x/d,b=x^2/d$. The coefficients $-1,2$ sum to one and give $-1+2\cdot2=3$. The answer is $b^2/a$ for $a>0$ and zero otherwise. The following replay from `research/` uses the [existing SK division operator](number_division.py). The Church numeral `a` itself guards the zero case, so the program never requests division by zero.

```python
from prime_monomials import B, K, ZERO, abstract, app, numeral, read
from number_division import DIV

quot = app(DIV, app(B, "b", "b"), "a", K)
recover = abstract("ab", app("a", (K, quot), ZERO))
for x in range(6):
    for d in range(1,7):
        if x%d == 0:
            a,b = x//d,x*x//d
            result,steps = read(app(recover,numeral(a),numeral(b)))
            assert result*d == x**3
            print(x,d,a,b,result,steps)
```

The example checks 16 promised calls, including six with zero. For $a=2,b=8$ it returns 32 in 2,251 contractions. This snippet implements this particular recovery rule. The general compiler above uses the nonnegative weights and slack, and does not search for signed recovery formulas.

## Reproduction and boundaries

```sh
python3 -B research/prime_monomials.py --full
node research/check_symbols.js
```

The argument and the uniform operators were designed by hand. Python finds rational weights, obstructions and powers, then emits SK terms. Pure SK implements the root and the quotient computation. The unbounded number-theoretic and convex arguments are external. The experiment does not claim automated discovery or a first proof of an integral closure theorem.

| Variables | Premises | Each exponent | Systems | Finite powers | $D<P$ | Box underestimates $D$ |
|---:|---:|---|---:|---:|---:|---:|
| 2 | 2 | 0 through 4 | 8,125 | 6,145 | 82 | 12 |
| 3 | 3 | 0 through 2 | 98,658 | 66,102 | 672 | 12 |

Take unordered rows with repetition and any target from the same pool. The direct control tests the gcd at every input from $\{0,1,2,4,8\}^n$. For a zero gcd it requires target zero. It tries positive powers up to the exponent bound, enough for every eligible target. The box is deliberately incomplete. For example $y^2,x^4y$ appear to imply $x^3y$ for all common divisors in that box. At $(2,16)$ both premises are 256 but the target is 128. Full checks include the two exponent certificates, substitution at the returned counterexample, the direct monomial test and the sharp inequality. The grids exercise the implementation without replacing the proof.

The expanded run checks `Root` at orders 1 through 6 and inputs 0 through 64, three gap values per order, six compiled instances including a zero input, and eight browser examples. The two browser inputs at each order are $(x,y,d)=(2,4,2^{r-1})$ and $(2,6,2^r)$. The browser independently checks their outputs and contraction counts.

| Order 8, supplied quotients | Single root | Three square roots | Result |
|---|---:|---:|---:|
| 1, 256 | 16,390 | 36,194 | 2 |
| 2, 512 | 3,245,624 | 784,222 | 4 |

Counts use the same leftmost outermost tree convention including readout. The second row was unknown at 500,000 steps and resolved at five million. Neither strategy dominates on these inputs.
