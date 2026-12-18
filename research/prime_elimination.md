# Finding an intermediate theorem from three equations

[Prime application](prime_rigidity.md) · [Exact search](prime_elimination.py) · [Formal SK equality](sk_polynomial.md)

Could a search have found equation (4) in the prime proof before we knew what to ask it to verify? We supplied the three equations already obtained by mathematical reasoning and chose the two symbols to remove. The host program searches for the result and a certificate together. Here is why, in a precise sense, it had very little choice.

## Inputs

Write $f=x+1$, $m=lx+1$. Treat the six letters $x,l,v,\dot x,\dot l,\dot v$ as algebraically independent over the rationals. In the motivating proof the dots become scaled derivatives. The search uses no differentiation rules. Its inputs are the vanishing of

$$
\begin{aligned}
 A&=l(l-1)-vf,\\
 B&=\dot v f+v\dot x-(2l-1)\dot l,\\
 T&=(\dot l x+l\dot x)lf-m(\dot l f+l\dot x)-ml.
\end{aligned}
$$

Eliminate $x,\dot x$. No target expression is supplied.

## Search

For each premise multiply by every monomial keeping the expanded product within a total degree bound. Regard the coefficients of each product as one column. Put columns for candidate output monomials last, using only the retained names and a minus sign. Exact rational column reduction records the combination that formed each pivot. A dependency involving only premises has no output. Each dependent output column gives a relation with a new last monomial. Clear denominators and divide out the common integer factor.

| Degree bound | Columns | Rank | Independent outputs |
|---|---:|---:|---:|
| 2 | 17 | 17 | 0 |
| 3 | 50 | 50 | 0 |
| 4 | 133 | 132 | 0 |
| 5 | 322 | 312 | 1 |

The first output factors as $l(l-1)J$ where

$$
J=l(l-1)\dot v-2(l-1)v\dot l+vl^2-v^2.
$$

The program tries division by each name minus 0, 1 or −1, retaining the exact factors. This suggests J. **Stripping a factor conjectures a new goal.** It does not justify dropping that factor.

Now multiply J by an unknown affine expression in **all six** names. Search for a proof of the product through degree four. Of 70 columns the rank is 68, with one independent output. We obtain

$$
\boxed{(x+1)J=((2l-1)\dot l+v)A+l(l-1)B-vT.} \tag{1}
$$

In the application $x+1$ is a nonzero polynomial, so cancellation in an integral domain proves $J=0$. Moving the right side of (4) to the left gives $G=-J$ in the [prime proof](prime_rigidity.md). At an individual point with $x=-1$ cancellation would be invalid. For example $x=-1,l=0,v=1$ and all dots zero give $A=B=T=0$ but $J=-1$.

## Why the search cannot find a lower-degree output

This part is a mathematical argument about all degrees. Let $I=(A,B,T)$ in the polynomial ring in all six letters. Let R denote the subring in the four retained letters. Then

$$
I\cap R=\big(l(l-1)J\big)\quad\text{in }R. \tag{2}
$$

For one inclusion, multiply (1) by v and use $vf=l(l-1)-A$. For the other, temporarily allow division by v. Substitute

$$
x=\frac{l(l-1)}v-1,\qquad
\dot x=\frac{(2l-1)\dot l}{v}-\frac{l(l-1)\dot v}{v^2}.
$$

This fixes R, kills A and B, and takes T to $-l(l-1)J/v^2$ by (1). Thus any element of $I\cap R$ is divisible by $l(l-1)J$ after inverting v. Clear a power of v. Since v does not divide the coefficient of $\dot v$ in the generator, unique factorization gives ordinary divisibility. This proves (2). The least nonzero degree is five even if intermediates may use arbitrarily large degrees.

## Why this particular factor?

Suppose $hH\in I$ for a nonzero affine expression h in all letters and a nonzero $H\in R$ of total degree at most three. Then **H must be a scalar multiple of J and h a scalar multiple of $x+1$**.

Write $h=ax+b\dot x+cl+d\dot l+ev+g\dot v+k$. Under the substitution above, $v^2h$ becomes

$$
W=avl(l-1)+b\big((2l-1)v\dot l-l(l-1)\dot v\big)
 +v^2(cl+d\dot l+ev+g\dot v+k-a).
$$

As in (2), $l(l-1)J$ divides $WH$. J is primitive as a polynomial in $\dot v$. Its constant coefficient vanishes identically at neither $l=0$ nor $l=1$, and its leading coefficient is $l(l-1)$. Being linear, J is irreducible. Also W has degree at most three. If $W=qJ$ for any scalar q, comparing $\dot v$ terms gives $g=0,q=-b$. Comparing $\dot l$ terms then gives $b=d=0$. The remaining expression can vanish only when all the other coefficients of h vanish. Thus W is nonzero and J cannot divide W. So J divides H, forcing proportionality by degree. Finally $l(l-1)$ must divide W. Setting $l=0$ and $l=1$ forces $b=c=d=e=g=0,k=a$. Equation (1) gives the converse.

This proves uniqueness of the target and the affine factor up to scale, **not** uniqueness of the coefficients in a derivation. The statement concerns polynomial combinations of the three premises. Adding new premises or other inference rules changes the question.

## Replay

Run `python3 -B research/prime_elimination.py`. A separate front end compiles the original expressions and discovered coefficients for the [SK checker](sk_polynomial.md). Both identities have 56 signed occurrences. The native engine ran out of workspace trying to normalize a whole certificate. We kept this result unknown and then checked every occurrence plus the explicit end marker. The independent Python reducers can also replay the unsplit programs with `SK_ENGINE=python python3 -B research/prime_elimination.py --whole`.

| Certificate | Sum of row costs | Largest single row | Unsplit SK steps |
|---|---:|---:|---:|
| Degree five | 4,759,021 | 98,890 | 4,420,484 |
| Equation (1) | 3,982,553 | 95,965 | 3,695,400 |

The audit changes each of the four multipliers by 1 in turn and requires rejection. It also omits each premise in turn and finds no degree-four proof with an affine multiplier for J. A second system $y=x^2,z=yx$ gives $z=x^3$ up to sign. The discovery step uses Python rational arithmetic. The SK checks certify the polynomial identities. Nonzero hypotheses, the ideal argument and the number theory are justified separately.
