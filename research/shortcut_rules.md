# Automatic SK shortcuts

The [index](shortcuts.md) lists 66 ideas. Five have executable guards in
[shortcut_rules.py](shortcut_rules.py). Each one recognizes a particular
calculation **and its readout**. No numerical answer cache is involved.

## Try it

From the repository root, using the optional C extension if built, or Python otherwise,

```sh
PYTHONPATH=research python3 -B - <<'PY'
from lyndon import word
from natural_numbers import app, numeral
from shuffle_probe import ODD, PROBE, RECOVER
from sk_engine import try_reduce

probe = app(PROBE, word("KS"), word("S" + "KS"*8 + "K"))
term = app(RECOVER, numeral(3), (ODD, probe), "f", "x")
r = try_reduce(term, shortcuts=True)
print(r.status, r.value, r.steps, r.rules)  # ok x 43456 ('A01',)
PY
```

Here `x` is the readout of zero. The three queries recover 8 modulo 8.
Raw reduction takes 571,756 steps and reports `unknown` at the default
500,000-step limit. Both runs agree at a sufficient limit.

[try_reduce](sk_engine.py) reports rule IDs in `.rules`, including on
budget exhaustion. `reduce_both(term, shortcuts=True)` keeps the strict
`(value, steps)` API. Steps and retry budgets apply to the **rewritten** SK
term. Guard evaluation and construction are Python work. Leave the option
off (the default) when measuring original paths, peaks or step counts.
Boolean batches and Metal are unchanged.

## What can be substituted?

The planner visits the input tree once, outermost first. It rewrites disjoint
matches, visits shared nodes once by identity and skips known closed constants.
A copied operator can match by structure. Recognition uses the constructors in
the linked experiments and free atoms as readout symbols. No attempt is made
to normalize arbitrary inputs to discover a match. A miss preserves the
original subtree unless a descendant matches. New redexes created during
reduction are outside this pass.

| ID | Recognized calculation | Replacement and conditions |
|---|---|---|
| [A01](shuffle_probe.md) | Parity of `Probe L w` at r copies, or `Recover h` using that parity oracle | Use `Fast L w` for a Lyndon factor L and a word w. Direct r must be a positive power of two. Positive recovery depth h uses only such queries. Keep exact counts untouched. |
| [A03](lyndon.md) | `Read … (Act w tail)` | Use `Push w tail` for a Lyndon word longer than one letter and a recognized finite stack. |
| [A04](lyndon.md#two-different-universal-tests) | `Read … (Push u (Push v tail))` | Push the concatenation once. Require nonempty words and u < v on canonical stacks, or uv < v on other recognized stacks. |
| [A30](alternating_zeros.md) | `Run n g x` or `Run n g x f v` with a pair of free readout symbols at the end | For exact iteration numerals n, drop Run. All three remaining arguments stay in SK. |
| [A05](alternating_rounds.md#the-exact-number-of-rounds) | h iterations of `Down a` after `Down b` on x | For distinct positive a,b and h ≥ min(a,b)/gcd(a,b), round once to a multiple of lcm(a,b). Emit encoded zero directly if the multiple exceeds x. |

Recognized stacks consist of nonempty word cells ending in `Nil` or
`Act w Nil`. Canonical means nonincreasing Lyndon factors. For example,
u = K and v = KK allow fusion on a canonical stack but the single block
[KKK] breaks the equality. For A01, L = w = K and r = 3 would give the
wrong parity. The guards protect both cases. These are equalities at the
specified observations. They do not license unrestricted replacement of
function terms.

To extend `RULES`, link the proof and domain in the index, provide a
recognizer returning an SK term or `None`, then add positive and boundary
controls to [check_shortcuts.py](check_shortcuts.py). Both evaluators see the
same planned term, so checking the plan separately against raw reduction matters.

## Reproduce the comparison

```sh
make -C native
SK_ENGINE=native python3 -B research/check_shortcuts.py
SK_ENGINE=native python3 -B research/check_shortcuts.py --bench
```

The audit compares 464 observations to raw reduction and independent expected
values, including 234 matches and 202 controls. Additional checks cover
partial applications, shared syntax, deep terms, exhaustion and retry.
This finite test supplements the mathematical arguments linked above.

Local C CPU run, 2026-12-16. One warm-up pair then 21 timed pairs in
alternating order, with equal normal forms checked each time. Each median
includes the call to `try_reduce` with a 1,500,000-step budget. The automatic
column includes lookup, guard checks and substitution. Input construction,
module startup and result comparison are outside the timer.

| Case | ID | Raw steps | Planned steps | Raw ms | Automatic ms | Raw / automatic |
|---|---|---:|---:|---:|---:|---:|
| Recover m=5 | A01 | 153,450 | 28,280 | 2.2609 | 0.4047 | 5.59× |
| Recover m=8 | A01 | 571,756 | 43,456 | 8.1344 | 0.5895 | 13.80× |
| Whole word | A03 | 4,866 | 2,343 | 0.0791 | 0.0586 | 1.35× |
| Two pushes | A04 | 1,623 | 1,043 | 0.0428 | 0.0432 | 0.99× |
| Three rounds, a=3, b=4, x=12 | A05 | 1,068,638 | 7,004 | 15.0341 | 0.0966 | 155.66× |
| Direct r=3 | miss | 3,784 | 3,784 | 0.0778 | 0.0890 | 0.87× |

For x=12 the replacement still evaluates `Down 12 12`. The large gain
does not depend on the zero shortcut. For the two pushes, fewer SK steps
barely offset the planner cost. A miss adds about 11 microseconds here.
Timings depend on the workload and machine.

### A30 sample

For [two alternating moves](alternating_zeros.md), replacing `RUN n g x` by `n g x` on literal counts costs a syntax check. At 512 rounds with free g and x the two normalizations used 206,680 and 2,557 primitive contractions (2.0165 and 0.0965 ms). With successor, zero and two output markers the figures were 209,243 and 5,120 (2.8572 and 0.1200 ms). These are local C medians of 21 warm runs of `--bench`, including lookup on the automatic side. A missed match in the same run cost 0.0895 vs 0.0763 ms. A30 is opt-in. Shortcut steps count the replacement term's SK execution, excluding the original derivation.
