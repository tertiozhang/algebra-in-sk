# A prime theorem as an executable SK proof

[Annotated proofs](prime_proof.py) · [Small checker](sk_evidence.py) · [First lesson](../book/en/primes.md#executable-proof) · [Running the same term with no exponent](prime_iterator.md)

Let p be a prime and n a **positive** integer. Then

$$p\mid a^n\quad\Longleftrightarrow\quad p\mid a.$$

Here are two closed SK terms for the two directions. All names below are abbreviations for the displayed expressions. Application associates to the left.

```text
I       = S K K
F       = S I (K I)
Descend = S (K (S F)) (S (K K) F)
Ascend  = I

Descend q n →* n I (q I)
Ascend  n d u →* n d u
```

The first term has 22 S/K leaves. The second has three. The difference is specific to the encoding and argument order. These are not minimality results.

In this experiment **the proof has a type and a computation**. A small Python checker verifies the type derivation on all parameters, then returns the underlying SK expression. Two existing reducers execute it. The ordinary mathematical meanings of multiplication, divisibility and primality are supplied in the interpretation below. There is no built-in arithmetic rule in the checker.

## Reading the premise

Work with an arbitrary binary operation $x*y$ and a fixed unary predicate $D$. Read $D(x)$ as “p divides x” for the intended application. The proof of descent takes an explicit hypothesis Q.

$$
\forall x\,y\, Z.\ (D(x)\to Z)\to(D(y)\to Z)\to D(x*y)\to Z.
$$

Here Z ranges over propositions. A proof q of Q takes two handlers, then evidence about a product. It can produce Z using a proof about either factor. This is a continuation encoding of the prime product law. In the integers it is [Euclid VII.30](https://aleph0.clarku.edu/~djoyce/java/elements/bookVII/propVII30.html). Deriving that law from the elementary definition of prime is **outside this certificate**. The [next certificate](prime_euclid.md) derives Q from a common-divisor principle, the definition of a prime and elementary closure facts. Without a premise such as Q the implication is false. Take $D(x)$ to mean $4\mid x$ and let $a=2,n=2$.

For ascent use just $U_a=\forall v.\ D(v)\to D(a*v)$. In the intended interpretation, $v=pc$ implies $av=p(ac)$ for **any** divisor p.

## Making positive powers into evidence

Define $N(a,b)$ by

$$
\forall P.\ P(a)\to(\forall v.\ P(v)\to P(a*v))\to P(b).
$$

P ranges over unary predicates. Think of a proof n as an iterator. Give it a seed at a and a step for multiplying on the left by a. It builds the result at b. The first power uses zero steps. The third uses two. This differs by one from a numeral counting iterations from zero.

In ordinary full predicate semantics, $N(a,b)$ holds exactly when b is obtained by finitely many such steps starting at a. Every such b belongs to every set containing a and closed under this step, by induction. Conversely choose P to be the set of all these iterates. This interpretation uses external mathematics. The checked derivations use only the displayed type, and do not need associativity.

## Two uses of one iterator

**Descent** proves $\forall a\, b.\ Q\to N(a,b)\to D(b)\to D(a)$. Set $A=D(a)$ and instantiate P with $P(v)=(D(v)\to A)$.

1. The seed is $I:A\to A$.
2. Given $h:D(v)\to A$, use Q at $x=a$, $y=v$, $Z=A$. The expression $q\,I\,h$ has type $D(a*v)\to A$. The left branch already has A. The right branch has h to return it to A.
3. Therefore $q\,I$ is the universal step and $n\,I\,(q\,I)$ has type $D(b)\to A$.

**Ascent** proves $\forall a\, b.\ N(a,b)\to D(a)\to U_a\to D(b)$. Instantiating P with D already gives the required function. Passing n through I suffices.

For example let `n₃ z f →* f (f z)` be the checked power witness for $b=a*(a*a)$. With fresh symbols denoting input proofs, the reducers return

```text
Descend q n₃ d →* q I (q I I) d
Ascend  n₃ d u →* u (u d)
```

These are open normal forms. In the first line d proves $D(b)$, in the second d proves $D(a)$. No particular divisibility evidence or factor choice is invented.

## What the checker trusts

The combinator types and application implement the [Curry–Howard correspondence for combinatory logic](https://plato.stanford.edu/entries/logic-combinatory/). We add a small explicitly annotated fragment with universal quantification over objects, propositions and unary predicates.

* K proves $A\to B\to A$. S proves $(A\to B\to C)\to(A\to B)\to A\to C$. An application must supply exactly the domain of its function.
* Generalization and specialization do not change the erased program. The checker admits no open term assumptions. All inputs including Q occur as arrow domains. Substitutions that risk capture are rejected. Bound names must match literally.
* Two derived type rules are checked explicitly. A function accepting B also accepts a universally quantified A if the supplied instantiations of A yield B. A proof of $A\to B(v)$ can yield $A\to\forall v.B(v)$ only when v is absent from the free variables of A. In ordinary natural deduction one applies the premise to an assumed input, uses universal elimination or introduction and discharges the input. Under erased typing the same function can be used at the resulting interface.
* Types, witnesses and proof annotations carry real information. An unannotated SK string alone does not specify a unique theorem. The checker runs outside SK and is not itself formally verified.

Run `python3 -B research/prime_proof.py`. It checks both universal types, derives positive-power certificates for 1 through 12, specializes the descent theorem and applies it to each witness as another checked proof. It also checks eight invalid claims or certificates, including a captured variable, an illicit generalization, a missing hypothesis and a fabricated axiom. In the uninstantiated calculation `Descend q n` takes 14 leftmost outermost contractions. The proof of the universal types does not depend on the number of replays.
