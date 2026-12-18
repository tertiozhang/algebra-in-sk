# Giving a proof to another proof

[Certificate](prime_euclid.py) · [Builder](proof_builder.py) · [Checker](sk_evidence.py) · [Arithmetic execution](prime_witness.md) · [Lesson](../book/en/primes.md#proof-input)

Our [power proof](prime_proof.md) takes a theorem as input. It needs the implication that a prime dividing a product divides at least one factor. Here we derive that input and apply the power proof to it. The checker counts 455 S/K leaves for the product law and 491 for the composition. These figures exclude the annotations and the implementations of the premises.

## Divisibility from subtraction

Work over integers. Write $C(P)$ for closure under subtraction, $\forall i,j.\ P(i)\to P(j)\to P(i-j)$. Define

$$
M(u,v) = \forall P.\ P(u)\to C(P)\to P(v).
$$

In the full predicate interpretation this says $u\mid v$. Any closed set containing u contains zero, negatives and sums by subtraction, hence all integer multiples of u. Conversely choose P to be exactly those multiples. This argument includes zero and both signs. We take p greater than one in the application. The names p and one are fixed parameters interpreted as the given prime and the integer 1.

The proof takes seven premises. The first two contain the number theory.

1. For any x and any subtraction-closed P containing p and x, there is a g satisfying $M(g,p)$, $M(g,x)$ and $P(g)$. In the integers take the gcd. Bézout expresses it as an integer combination of p and x. See the [extended algorithm and its proof](euclid.md).
2. Whenever $M(g,p)$, either $M(p,g)$ or $M(g,1)$. For $p>1$ this is the elementary definition of primality with signed divisors. A positive divisor of p is either p or 1. Neither hypothesis assumes the prime product law.
3. $D(p)$.
4. $C(D)$.
5. For all y, $D(py)$.
6. For all y, $C(t\mapsto D(ty))$.
7. For all y, $D(1y)\to D(y)$.

The last five are elementary for the intended $D(t)$ meaning $p\mid t$. In particular if $iy=pa$ and $jy=pb$, then $(i-j)y=p(a-b)$. The checker has no rule for distribution, multiplication by one or evaluating arithmetic. These facts enter at the interfaces above.

## Follow the evidence

Suppose we have evidence d for $D(xy)$. Use premise 1 with $P(t)=D(ty)$. The seeds are $D(py)$ and d. Premise 6 supplies the step. Now we have $M(g,p)$, $M(g,x)$ and $D(gy)$. Apply premise 2.

* If $M(p,g)$, propagate $D(p)$ to $D(g)$ and then to $D(x)$ using $M(g,x)$. Pass this to the left handler.
* If $M(g,1)$, propagate $D(gy)$ to $D(1y)$ using the same scaled predicate. Premise 7 gives $D(y)$. Pass this to the right handler.

In program notation, `m seed sub` uses evidence m for M. Quantifier annotations are omitted below. Every name on the right is bound here or in the seven inputs.

```text
Q gcd factor base sub initial step unit left right d =
  gcd initial d step ([gp gx gy]
    factor gp
      ([pg] left (gx (pg base sub) sub))
      ([go] right (unit (go gy step))))
```

Disjunctions take two handlers with a common result Z. The existential in premise 1 takes a callback that works for an arbitrary g. The checker returns exactly the universally quantified product formula `PRIME` of [the first proof](prime_proof.py) after the seven inputs. The power theorem can consume it directly. No product-law premise remains in the combined type.

## Boundaries of the check

The builder uses typed bracket abstraction. A temporary proof variable must disappear before checking. The checker now allows a difference as an object expression and generalization after multiple arrow domains. For $A_1\to\cdots\to A_n\to B(v)$, v must be absent from the free variables of **every** $A_i$. Assume the inputs, apply the function, generalize and discharge the inputs. This is the same argument as for a single domain.

Run `python3 -B research/prime_euclid.py`. The two universal types are checked independently of six open power replays. Seven invalid cases cover freshness at both argument positions, malformed generalization depth, a missing prime condition, a wrong target and an unbound proof variable. The Python checker remains outside SK. The integer interpretation of the seven premises is a mathematical argument. Erased object quantifiers do not supply numerical inputs. The [numerical experiment](prime_witness.md) shows precisely what happens when we require an actual quotient.
