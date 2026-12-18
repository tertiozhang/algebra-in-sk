# When must two words of SK actions agree?

[Interactive examples](https://tertiozhang.github.io/algebra-in-sk/#numbers/identity-words) · [Algorithm and SK witness compiler](identity_words.py) · [Underlying equality](action_monoids.md) · [Bounded search](equation_holes.md#identity-actions)

Each letter denotes an unknown closed SK term used as a unary action. Read ABC as `A (B (C p))`. The empty word ε returns the input p. Suppose we are given finitely many equations of the form **word = ε**. For *any* two words u and v we can decide whether `u p = v p` holds for every solution, with p a free input and equality by ordinary SK conversion.

A positive answer comes with deletions. A negative answer comes with a finite construction of closed SK terms meeting every hypothesis, plus an input that separates the proposed words. The same construction witnesses **all** unequal residuals at once. The conclusion is specific to these laws and this equality convention. General SK equivalence remains outside the scope of the procedure.

## Run it

```sh
python3 -B research/identity_words.py A,B,C 'A(B(x))=x' 'B(C(x))=x' --query 'B(x)=x'
python3 -B research/identity_words.py A,B,C 'A(B(x))=x' 'A(C(x))=x' --query 'B(x)=C(x)' --terms
python3 -B research/identity_words.py A,B,C,D 'A(B(C(x)))=x' 'B(C(D(x)))=x' --query 'C(B(x))=x'
```

1. AB and BC both restore the input. B has both inverses, so B acts as identity. A and C then act as identity too.
2. AB and AC both restore the input. The procedure gives B and C different stack tags. A removes either tag. The two assumptions reduce to x in 28 and 26 contractions even for free x. B and C disagree on the empty stack.
3. ABC and BCD force the **whole block** BC to act as identity, together with A and D. CB need not be identity. No split into separate B and C is justified.

The command shares the [equation parser](equation_terms.py). A name is a whole symbol. Lowercase k is distinct from K. The formal input may differ between equations, but each comparison must use the same free input on both sides. A head letter cannot be a bare combinator, and additional arguments or free side parameters take a problem outside this fragment.

## Simplify the assumptions

Regard every word in the list as an allowed deletion. Ignore duplicates and empty words.

* **Containment.** If v occurs in a longer word u v w and both are deletions, keep v and replace the longer rule by u w.
* **Overlap.** If u z and z v are deletions, with all three pieces nonempty, replace the two rules by u, z and v. The shared block z has both a left and a right inverse. [Only the identity action can have both](action_monoids.md#why-two-sided-inverses-are-restrictive). This argument uses both original equations, and the replacements imply them in return.
* **Self-overlap.** If u z and z v are the same word, it suffices to keep u and z. The original assumption follows immediately, hence v is forced as well. For example ABAB reduces to the single rule AB.

The sum of squared rule lengths decreases strictly, including for self-overlaps. At termination no one rule contains another and no two occurrences overlap, including two occurrences of the same rule. Deleting any two available occurrences therefore commutes. Length decreases, so induction gives a unique final word under these rules. Equality of final words proves the query.

## Why different remainders always give a counterexample

We need to restore an arbitrary input, even one which never normalizes. It is not enough to simulate cancellation on an externally maintained string. Here is a direct SK implementation.

Use one stack constructor per letter and a separate empty stack. For letters numbered 1 through d the definitions are

```text
Pushᵢ t = [h₁ … h_d e] hᵢ t
Nil     = [h₁ … h_d e] e
```

The bracket notation compiles to S and K. For a letter a, build the following action.

1. If a alone is a deletion, use I. If no deletion starts with a, push a.
2. Otherwise look for a deletion a v with v at the top of the stack. Use a finite tree of case distinctions on successive tags. No alternative can extend an already completed match, by absence of containment.
3. On a match, return the remaining tail **without inspecting it**. On failure, including reaching Nil too early, push a onto the original, unmodified stack. The original pointer is an ordinary SK argument copied by abstraction.

**Open hypotheses.** Consider a reduced rule w, applied from right to left to arbitrary p. Every nonempty proper suffix s of w builds precisely the stack of letters of s above p. Indeed, a successful deletion inside s would be containment. Reading far enough to inspect p while still testing a possible rule would mean that s is a prefix of that rule, a forbidden overlap. Thus the test fails within the known letters and pushes. At the first letter of w the test succeeds exactly at the boundary and returns p untouched. This proves all reduced rules on a free input. Since each simplification was reversible, the original assumptions follow too. The program explicitly replays those assumptions.

**Separation.** On Nil, each operation prepends one letter to an already irreducible stack. The only possible new deletion begins at that letter. Removing it leaves a suffix of the old stack, already irreducible. Induction proves that the final stack spells the unique residual word. Distinct finite stacks can be distinguished by applying tag selectors until the first mismatch. They cannot be SK-convertible. Hence different residuals disprove necessity.

In particular a list of return laws together with any number of required distinctions between word actions has a simultaneous solution exactly when **each pair has different residuals**. A single witness machine meets them all. The method does not search to a program-length bound. Printing or replaying a large instance can still exceed local resources.

## Finite versus infinite behavior

If a solution generates only finitely many **actions on a free input**, every letter in a return law is invertible in that finite monoid. Thus each acts as identity. If instead a reduced rule of length at least two remains, the constructed solution has infinitely many actions. Its last letter b cannot start a rule, by absence of overlaps. It pushes unconditionally, so successive powers give distinct stacks on Nil. See [natural numbers with the same predecessor](tower_numbers.md) for the effect of changing the push operation. Requiring identities only on a selected finite carrier changes the problem.

## Evidence and background

```sh
python3 -B research/identity_words.py
```

Take pairs with replacement of nonempty words over two letters through length four and three letters through length three. The 1,245 presentations reduce to 154 machines counted within the respective alphabets. The test replays 2,490 original equations on free inputs. For 6,505 probes it compares all possible deletion orders, a single-pass reducer and direct observations of the SK stack. Longer examples check partial matches that fail inside a rule. The browser checks all five displayed machines and all nonempty probes through four letters in their respective alphabets.

These hypotheses are the form used in **special monoid presentations**. Overlaps and invertible pieces are classical. See [Nyberg-Brodda, *On the Word Problem for Special Monoids*, `1.2 and Lemma 2.1](https://arxiv.org/pdf/2011.09466#page=6). An abstract presentation can have nontrivial units. Here the question is implication in closed SK actions with a literal identity on a fresh input. Triviality of the units in that target justifies the extra deletions. The explicit SK machine establishes the converse for this target. This is a reconstruction and derivation within the project, without a claim of first discovery.
