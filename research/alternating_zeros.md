# Two erasers can run a supplied program

[Try the two moves](https://tertiozhang.github.io/algebra-in-sk/#numbers/alternating-zeros) · [Source](alternating_zeros.py) · [Shortest interface](minimal_option.md)

Two fixed closed SK terms each send **every input to the same empty state after two uses**. Alternating them can realize any prescribed finite iteration of any supplied SK program. Even the program travels in the data.

## What was synthesized

We chose the two requirements. Find closed J, E and D such that, with arbitrary free x and f,

```text
J E f     = E
J (D x) f = f x
```

Equality here means SK convertibility, witnessed for accepted equations by a common reduct. No η rule. A certificate on free names survives arbitrary substitution. This lets us reuse it without requiring the substituted terms to normalize.

```sh
python3 -B research/alternating_zeros.py
python3 -B research/synthesize.py J,E,D 'J(E,f)=E' 'J(D(x),f)=f(x)' --body 2 --extra 2 --all --refine-unknown
```

First search short bodies over parameters, S and K, with one or two leaves and at most two parameters beyond the arity. Abstract the parameters and discard identical trees. The resulting 82 × 28 × 50 triples give exactly two solutions.

```text
I  = S K K
E  = K
D  = S (K K) (S (K (S I)) K)    D x z h →* h x
J₁ = S I (K K)                  J₁ t →* t K
J₂ = S I I = Δ                  J₂ t →* t t
```

The two readers agree for the two intended kinds of slot. Outside those slots, `J₁ Δ h →* K` while `J₂ Δ h` has the infinite head computation `Δ Δ h`.

At 64 contractions per side, stopping on the first unknown leaves 432 triples unresolved with ordinary enumeration and 51 with shared holes. [Refinement](equation_holes.md#after-an-inconclusive-check) resolves the whole domain. The adaptive search uses 65 distinct fully instantiated law checks, plus partial reductions and scheduling. Of 114,800 assignments, 114,798 are excluded. One inconclusive check loses an input and one has a divergent head.

**Independent accounting.** For each J, join all surviving E and D choices (82 × 78 checks without refinement). Two triples are certified. Of the 50 undecided triples, 48 lose x in `D x` or f in `J p f` for fresh p, making the second law impossible. Both remaining cases have J = Δ. With E = Δ the first law has an inescapable self-application against a rigid head. With `E = Θ = S (K K) Δ`,

```text
Δ Θ f →* Θ (I Θ) f →* Δ (I Θ) →* Θ (I (I Θ)) →* K (Δ (I (I Θ)))
```

The rigid K head cannot meet Θ's rigid S head. This settles only the chosen grammar. A separate [raw SK search](minimal_option.md) finds a smaller implementation.

## Wider templates

Holding the extra parameter allowance at two and increasing the body size gives the following separate runs. The last row is optional and much slower. Only the first row is exhaustive in its **answers**.

| Body limit | Triples | Instantiated checks | Certified | Unresolved | Shortest certified total |
|---:|---:|---:|---:|---:|---:|
| 2 | 114,800 | 65 | 2 | 0 | 17 |
| 3 | 70,266,300 | 1,591 | 121 | 298 | 15 |
| 4 | 90,947,773,000 | 140,492 | 57,471 | 1,534,640 | 15 |

The last row visits 15,607,612 partial assignments. Counts of complete checks alone would understate the work. Even at four leaves per open body the resulting 4,747 possible constructors omit the D in the unique [twelve-leaf solution](minimal_option.md).

```sh
cd research
python3 -B - <<'PY'
from alternating_zeros import LAWS, candidates, leaves, solve
from minimal_option import D
for b in (2, 3, 4):
    hits, stats, _ = solve("JED", LAWS, bound=b, extra=2, limit=None, refine_unknown=True)
    print(b, stats, min(sum(map(leaves, row.values())) for row in hits))
    assert D not in candidates(1, b, 2)
PY
```

## A construction from either solution

The two-slot construction and its application to iteration were chosen by hand. The brackets below denote elimination of formal parameters by [SK abstraction](clock_bit.py). All other names abbreviate terms.

```text
B        = S (K S) K
Pair     = [a b c] c a b
Z        = Pair E E
L x      = Pair (D x) E
R x      = Pair E (D x)
U f p    = Pair E (J (p K) (B D f))
V f p    = Pair (J (p (K I)) (B D f)) E
```

K selects the first field and K I the second. Each move reads one field and leaves that field empty. The two slot equations give

```text
U f (U g p) = Z               V f (V g p) = Z
U f (L x)   = R (f x)         V g (R x)   = L (g x)
U f Z       = Z               V g Z       = Z
```

The first line holds for arbitrary p, including `Δ Δ`. The outer move consults just the field the inner one left empty. No inspection of the other field is needed. These equations are verified on open terms. The code also checks erasure with divergent maps and input.

## Make both moves fixed

Use J₁ and put the program g in the payload alongside the argument x.

```text
Advance p = p ([g x] Pair g (g x))
Write     = U Advance
Back      = V I
Begin g x = L (Pair g x)
Cycle     = B Back Write
Read p    = J₁ (p K) ([z] z (K I))
RUN n g x = Read (n Cycle (Begin g x))
```

Then `Cycle (Begin g x) = Begin g (g x)`. By induction, for each Church iteration count n, `RUN n g x = n g x`. The 273-leaf driver includes the moves, setup and readout. Its inputs supply the count, program and initial value. Neither the clock nor a halting test follows from the two erasure equations. If g diverges on x, reading the result can diverge too.

With `g m = 2m+1` and zero, seven rounds produce 127 in 4,768 primitive contractions including the output markers. There is no intermediate host decoding. [Shortcut A30](shortcut_rules.md#a30-sample) recognizes literal counts and bypasses the two-slot machinery. Substituting K for a count would be unsound. `K f x` returns f whereas `RUN K f x` reads the cycle operator itself, independently of f.

The familiar background is composition of nilpotent transformations, e.g. [Sullivan on partial maps](https://www.sciencedirect.com/science/article/pii/0021869387900494). Here we explicitly use total actions in a pointed setting, a finite SK implementation and open equations. No historical priority is asserted.
