# Returning evidence when an equation is false

[Implementation](sk_verdict.py) · [Matching programs](sk_matching.md) · [Interactive examples](https://tertiozhang.github.io/algebra-in-sk/#numbers/proof-pairs)

The question is equality in the integer polynomial ring with commuting variables. The [first checker](sk_polynomial.md) compared all counts. The [matching search](sk_matching.md) can produce a complete pairing, but what does a failed search tell another program?

## A second kind of certificate

For $(x+y)^2=x^2+y^2$, subtract the right side and expand. The signs are

```text
positive    xx  xy  xy  yy
negative    xx  yy
```

After matching xx the search cannot find xy. Return the monomial with exponents (1,1). A **separate check on the original input** counts its copies, obtaining 2 and 0. This disproves the identity without repeating the search. In the other direction, if all positives were consumed but some negative remains, choose the first remaining negative. Previously removed pairs subtracted exactly one from each sign for the same monomial. Thus either kind of leftover witnesses a real discrepancy.

A coefficient witness refutes formal equality. It need not give explicit numerical values where the two expressions disagree. Over a particular finite ring different formal polynomials can even agree as functions. For $x^2=x$, the program returns the monomial $x^2$ with counts 1 and 0. The numerical example $x=2$ in the interface is supplied separately.

## Two data constructors and three outcomes

```text
Pairing c = [y n] y c
Unequal u = [y n] n u
Validate y n bad a evidence =
    evidence ([c] Check a c y bad)
             ([u] Counts a u ([i j] Equal i j bad n))
Judge = [y n bad a] Validate y n bad a (Produce a)
```

Here a is an SK representation of the difference. The two name-free result constructors are implemented by the [producer](sk_matching.py) in witness mode. `Check` is the pairing checker. `Counts` passes two Church numerals to a continuation by folding the original a with opposite sign handlers. The verifier never accepts a claim just because the search emitted a particular tag.

On inputs from these grammars a valid pairing selects y. A monomial with different counts selects n. An incomplete pairing, an out-of-range position, a wrong match or an accusation against a balanced monomial selects bad. That last answer says nothing about the original law. A reduction exhausting the step or workspace limit is unknown, a separate condition in the engine. Arbitrary untyped programs pretending to be evidence constructors are outside this claim.

## Independent checks

Run `python3 -B research/sk_verdict.py`. The tests include forged claims of both kinds, repeated names, case distinctions between variables and unbalanced counts in either direction. The optional `--cubic` covers the same 1,204 expressions as the [interpolation audit](sk_polynomial.md). Each of the 101,576 positive certificates and 1,348,040 negative certificates was checked inside SK. An independent host pass compared all positive rank lists to the first-match construction and checked every negative exponent vector and both counts against signed occurrences. Judging and the separate evidence readback used 6,082,647,363 contractions together. No raw numerical substitution is part of the SK decision.

The [English panel](https://tertiozhang.github.io/algebra-in-sk/#numbers/proof-pairs) receives closed SK programs and five compiled input expressions, with labels for the displayed pieces. The data export contains no solutions. JavaScript implements the two SK contractions and displays the observations. The six-pair example from the prime proof gives ranks $2,4,0,0,0,0$. Judging takes 12,315 steps, reading the proof for display takes 7,550 more, and replaying just the supplied ranks takes 5,227. The browser counts these actions separately. [Browser regression](check_symbols.js) checks all valid prefixes against the displayed terms and exercises alternate proofs and bad moves.

The verified polynomial identity is one line in the [prime argument](prime_rigidity.md). The proof of the algorithm above is an external induction on finite lists. It does not establish that a general analytic or number-theoretic argument has been reduced to a polynomial identity.
