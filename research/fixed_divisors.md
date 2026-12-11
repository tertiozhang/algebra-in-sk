# What divides every value of a polynomial?

For a polynomial $f$ with integer coefficients, its fixed divisor $D(f)$ is the nonnegative gcd of its values on all integers. Set $D(0)=0$. For $f(x)=x(x-1)(x-2)$ the answer is 6. One of any three consecutive integers is divisible by 3 and one is even. At $x=3$ the product is exactly 6. Adding 2 to this polynomial changes the answer to 2.

## Reading a finite window

Write $\Delta f(x)=f(x+1)-f(x)$. Differences lower the degree, so $\Delta^{d+1}f=0$ for $\deg f\le d$. Expanding gives a linear relation among $d+2$ consecutive values. The first and last coefficients are units ($\pm1$). Each end value is therefore an integer combination of the other $d+1$. A common divisor of any $d+1$ consecutive values propagates in both directions. This proves

$$D(f)=\gcd\big(f(s),\ldots,f(s+d)\big)$$

for every integer $s$. The same argument gives the same gcd on nonnegative inputs. This is the univariate case of Hensel's fixed-divisor theorem. [Hensel's original publication](https://ci.nii.ac.jp/ncid/BA78647615) · [Prasad, Rajkumar and Reddy, Theorem 2.1](https://www.numdam.org/item/10.5802/cml.54.pdf)

If $a_d$ is the coefficient of $x^d$, then $\Delta^d f(s)=d!a_d$. In this relation the coefficient of $f(s+d)$ is 1, so the final observation can be replaced by $d!a_d$. In particular every monic polynomial of degree $d$ has $D(f)\mid d!$. For $d\ge1$, every positive divisor $q$ of $d!$ occurs. Take $f(x)=x(x-1)\cdots(x-d+1)+q$. Its first $d$ values are $q$, and its next value is $d!+q$.

### Which windows work?

Suppose the rule must simply take the gcd of values at $d+1$ distinct chosen integers $a_0<\cdots<a_d$, $d\ge1$. Consecutive windows are the only ones that work for every monic polynomial of degree $d$. If there is a gap, use $G(x)=\prod_{i=1}^d(x-a_i)$. Its sampled gcd is $\prod_{i=1}^d(a_i-a_0)>d!$, since $a_i-a_0\ge i$ with a strict inequality somewhere. Its true fixed divisor divides $d!$. For example the values of $(x-1)(x-3)$ at $0,1,3$ are $3,0,0$, but its value at 2 is $-1$. With other readouts, one can recover a polynomial by interpolation at any $d+1$ distinct integers.

### Can adaptive questions save a query?

Give a deterministic algorithm the exact degree $d\ge2$ and the promise that the leading coefficient is 1. Its only access to $f$ is to choose an integer and receive the exact value there. In the worst case exactly $d$ queries are necessary and sufficient. The known-leading formula gives the upper bound. For the lower bound run the algorithm on $P(x)=x(x-1)\cdots(x-d+1)$, whose fixed divisor is $d!$. Suppose it returns after $r<d$ queries at $a_1,\ldots,a_r$. Form

$$H(x)=\prod_{i=1}^r(x-a_i),\qquad Q(x)=P(x)+H(x).$$

Use $H=1$ for an empty query list. The polynomial $Q$ is again monic of degree $d$. It gives the same answers, hence the same successive queries and the same output. Yet $D(H)$ divides $r!<d!$. At some integer $H$ fails divisibility by $d!$, and so does $Q$. The two correct outputs differ. Repeated or negative queries are allowed. The degree-one and degree-zero monic cases both have fixed divisor 1 with no queries. A particular computation may stop as soon as its gcd reaches 1.

### Two well-chosen values for a particular polynomial

For each nonzero $f$, fix any integer $a$ with $v=f(a)\ne0$. There exists an integer $b$ with $\gcd(f(a),f(b))=D(f)$, in every degree. For a prime $p$ appearing more often in $|v|$ than in $D(f)$, let $e$ be its exponent in $D(f)$. Some $b_p$ satisfies $p^{e+1}\nmid f(b_p)$, by the definition of the gcd. Choose $b\equiv b_p\pmod{p^{e+1}}$ simultaneously by the Chinese remainder theorem. The moduli are coprime. Polynomial evaluation respects each congruence, so the gcd with $v$ retains exactly the required exponents. If there are no such primes, $b=a$ works. [Bhargava's general fixed-divisor theory](https://collaborate.princeton.edu/en/publications/generalized-factorials-and-fixed-divisors-over-subsets-of-a-dedek/) · [The two-value result in the survey, p. 35](https://www.numdam.org/item/10.5802/cml.54.pdf)

For $f(x)=x^2+5x+12$, the fixed divisor is 2. Starting from $f(0)=12$, pairing it with $f(1)=18$ gives gcd 6, while $f(-1)=8$ gives gcd 4. The pair $f(0)=12,\ f(2)=26$ gives 2. No single value has magnitude 2. A pair realizing the answer may depend on the whole polynomial. The query lower bound asks how much information an algorithm needs to determine the answer for an unknown input.

## Reading coefficients instead

Let $(t)_0=1$ and $(t)_k=t(t-1)\cdots(t-k+1)$. These monic polynomials of successive degrees give an integer basis by successive subtraction of the highest term. Write $f(s+t)=\sum_{k=0}^d b_k(t)_k$. For every integer $t$, $(t)_k/k!=\binom tk$ is integral. For negative $t$ it equals $(-1)^k\binom{k-t-1}{k}$. Thus every value is an integer combination of $k!b_k$. Conversely $\Delta^k f(s)=k!b_k$ by the binomial difference identity, so each weighted coefficient is an integer combination of values. Consequently

$$D(f)=\gcd_{0\le k\le d} (k!b_k).$$

The value-only lower bound assumes the algorithm cannot read these coefficients. This second representation makes a different calculation possible for the same invariant.

## Executable scope

The program supplies three closed SK operators. One consumes a degree bound and an evaluator on signed integers. A second consumes an exact monic degree and the same kind of evaluator. The third consumes a finite list of signed falling-factorial coefficients. The first two start at a supplied integer. Only the coefficient evaluator uses Horner nesting. The value probes can accept any SK evaluator meeting the stated polynomial promise. Integers use pairs with equality by difference, and gcd results are Church numerals observed on two fresh symbols. For the zero polynomial the bound 0 is sufficient. Declaring a degree bound of 1 for $x(x-1)$ gives a spurious zero when starting at 0. The terms rely on the caller's degree information.

A separate finite test uses an ordinary-power representation. For a nonzero polynomial, find a nonzero value $v$ and test all residues modulo $|v|$. Congruent inputs have congruent outputs, and the fixed divisor divides $v$. This gives an independent exact reference for each polynomial in the finite audit. The proofs above justify unbounded degrees and inputs. The two elementary sharpness arguments are supplied without a priority claim. [Experiment](fixed_divisors.py) · [Symbol definitions and worked reductions](../book/en/natural-numbers.md#what-divides-every-value-of-a-polynomial) · [Interactive examples](https://tertiozhang.github.io/algebra-in-sk/#numbers/fixed-divisors)
