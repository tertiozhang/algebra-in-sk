# From a product identity to an executable divisibility proof

[Proof generator](prime_transport.py) · [Kernel](sk_evidence.py) · [Two power proofs](prime_proof.md) · [Examples supplying the shapes](prime_checksum.md)

The numbers 30 and 6,480 have the same prime divisors. Replace 2, 3, 5 throughout their factorizations by arbitrary positive integers $a,b,c$. Now compare

$$
a(bc)\qquad\text{and}\qquad a^4(b^4 c).
$$

The same statement holds. It does not require the substitutions to be prime, unequal or coprime. We can synthesize an SK function taking evidence that a prime divides one expression and returning evidence that it divides the other.

## An exact test for the whole language

Use nonempty binary products of variables, with repetitions and arbitrary parentheses. Let $V(t)$ be the set of names occurring in t. For all positive integer substitutions and all primes p,

$$
p\mid X\ \Longrightarrow\ p\mid Y
\quad\text{holds universally iff}\quad V(X)\subseteq V(Y).
$$

**Necessity.** If a name occurs in X but is missing in Y, give it value 2, all others 3 and choose the prime 2. This one countermodel refutes every such candidate. The argument does not cover extra operations like addition or constants with prescribed factors.

**Sufficiency.** Split the source using the prime product law until reaching a variable. Follow a path from an occurrence of that variable in the target to the root, carrying divisibility upwards. Every split requires plans for **both** children. Having reached an identical subtree we can use the identity proof directly. This construction proves a conditional result for any binary operation and predicate D satisfying the three premises below. In particular no rearrangement of the product tree needs associativity or commutativity.

## Which expressions are checked?

Write Q for the [continuation form of prime divisibility](prime_proof.md#reading-the-premise). Write L and R for

$$
L=\forall x\,v.\ D(x)\to D(x*v),\qquad
R=\forall x\,v.\ D(v)\to D(x*v).
$$

Each output is checked at the type

$$
\forall\text{ object variables}.\ Q\to L\to R\to D(X)\to D(Y).
$$

The variables in the formula are formal factors. The SK computation receives proofs. For example the program taking $a*b$ to $b*a$ has this behavior, with harmless extra applications of I suppressed.

```text
transfer q l r d = q r l d
```

If q finds a proof for a, use r since a is on the right of the target. For b use l. The generator composes proofs with $B=S(KS)K$ and lifts application under shared arguments by S. The same small checker used for powers checks the entire result from S, K, application and quantifier rules. Host functions that select paths, identify shapes or build compositions are outside that kernel.

The inputs are built from the 21 earlier prime–composite pairs and one larger collision, giving 44 directions. A host factors the small integers and verifies the prescribed factors of the large example, then renames each distinct prime to a fresh object variable. A factor of exponent e is a right-nested product of e copies. The blocks are joined in increasing order of the original labels, again right-nested. Fresh names such as `fa` and `fb` avoid the binders of imported proofs. This verifies a family of implications about the resulting expression shapes. It does not prove the completeness of the underlying census or the arithmetic factorizations.

## How much does reusing a lemma save?

The direct generator walks the product trees. The second generator invokes the two already checked [power theorems](prime_proof.md) at repeated blocks. Both return fully expanded SK terms. The third makes local choices between proofs of **the same type** by counting leaves, also trying the direct embedding into a repeated target. All three use the same factor orders.

| Construction | Total S and K leaves | Total open contractions |
|---|---:|---:|
| Direct | 46,281 | 41,905 |
| Use the power proofs at every eligible block | 34,042 | 31,642 |
| Choose locally by leaf count | 32,861 | 31,704 |

Reusing powers everywhere shortens 27 proofs and lengthens 17. It reduces open contraction counts on 43 of 44 inputs. Picking the shorter complete program from the first two methods for each theorem costs 33,314 leaves. Local choices improve further. The shortest total here costs 62 more contractions than unconditional reuse.

Leaf counts include each inlined lemma at every occurrence. They omit types, annotations, search, and checking time. Contractions use ordinary leftmost outermost SK reduction on fresh `q l r d` inputs to full normal form, so the operators supplied as premises remain opaque. This is neither a global search for minimal proofs nor a timing claim. The sample is derived from a known family. It does not estimate performance on unrelated theorems.

## Reproduce

Run `python3 -B research/prime_transport.py`. It replays all three strategies with both reduction paths. It also supplies left-only and right-only projections as computational probes for the power route and follows the resulting injections. Those projections by themselves do not prove Q. On the 900 ordered pairs of right-nested words over two letters of lengths 1 to 4, the generator checks 692 proofs and rejects 208 missing-factor cases. A separate negative test presents an identity proof at the type of a false implication and checks that the kernel rejects it.
