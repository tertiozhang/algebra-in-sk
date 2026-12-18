# One of three pairs

[Checked construction](prime_three.py) · [How many alternatives are necessary?](prime_clauses.md) · [First lesson](../book/en/primes.md#alternatives)

If 6 divides xyz, then 6 divides xy, xz or yz. We construct a typed SK program that takes proof of the premise and three answer handlers. It sends evidence to one handler. Multiple handlers may be correct.

## Inputs

Write $D(u)$ for $6\mid u$. In the general proof D is a fixed predicate. Use $A_w(u)=D(wu)$ with two fixed parameters s and t. For $s=3$ and $t=2$, these read as $2\mid u$ and $3\mid u$. The seven inputs are

1. Two product laws, one each for $A_s,A_t$. Use [the same two-handler encoding as before](prime_proof.md#reading-the-premise).
2. Two maps from $D(u)$ to $A_s(u)$ and $A_t(u)$.
3. Two maps carrying $A_w(u)$ or $A_w(v)$ respectively to $A_w(uv)$ for arbitrary w, u, v.
4. A merge $A_s(u)\to A_t(u)\to D(u)$.

In the integer interpretation, the first two laws follow from primality, the next four from multiplication, and the merge from coprimality. For the last, if $u=2a$ and 3 divides u, then 3 divides a. These facts are supplied as premises. The proof also applies to a product of any two distinct primes, taking the opposite prime as each multiplier. No primality of the variables is assumed.

## Output

After the seven inputs the checker requires

$$
\forall x,y,z,Z.\ (D(xy)\to Z)\to(D(xz)\to Z)\to(D(yz)\to Z)\to D(x(yz))\to Z.
$$

Use the first two projections of the evidence for xyz to locate a factor for each prime. For each location, splitting $x(yz)$ first chooses x or yz. In the latter case a second split chooses y or z. Select the first pair containing both locations in the order xy, xz, yz.

| First location / second | x | y | z |
|---|---|---|---|
| x | xy | xy | xz |
| y | xy | xy | yz |
| z | xz | yz | xz |

For example, from a first proof at z and a second proof at y, extend both to yz. Merge them and invoke the yz handler. If both are at x, extend both to xy.

The generator builds the nine branches by this rule and eliminates all temporary proof variables with [typed bracket abstraction](proof_builder.py). The [checker](sk_evidence.py) checks the entire type and returns a 2,038-leaf pure SK program. Run `python3 -B research/prime_three.py`. The diagnostic evidence contains a pair of paths, one for each prime. Each path records a choice at each split. Both reducers agree on the handler, the ordered extensions of both proofs and the merge in every case, taking 653–984 contractions. Two malformed claims must be rejected. The checker verifies the general conditional derivation. Executing supplied paths is separate from finding a prime factorization.

The same three-way implication fails for 30 on 2, 3 and 5. The [matching theorem](prime_clauses.md) shows that no law with fewer alternatives in that language separates 6 and 30, regardless of product lengths or the number of premises.
