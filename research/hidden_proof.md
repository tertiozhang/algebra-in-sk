# Can SK recover the sharp double exponential and its proof?

[Run the search](https://tertiozhang.github.io/algebra-in-sk/#numbers/hidden-proof) · [Source](hidden_proof.py) · [Saved terms and certificate](hidden_proof.json) · [Earlier hand proof](prime_monomials.md#how-far-away-can-the-first-counterexample-be)

We knew the answer before designing this experiment. We withheld the values of the sequence, the recurrence coefficients, the weights in the proof and the coefficients of the closed form. We supplied a family of problems, a translation using prime multiplicities and a grammar for possible proofs. Inside that grammar a closed SK program solves for the bound and its justification together.

## From divisibility to a chain

For $n\ge1$ natural inputs let $G=\prod x_i^2$, $F_0=Gx_1$. For $1\le i<n$, replace the factor $x_i^2$ in $G$ with $x_{i+1}$ to obtain $F_i$. How small can $\max_i x_i$ be if a positive integer $D$ divides every $F_i$ but fails to divide $G$?

The four inputs to the solver are $(A,g,L,R)=(3,2,0,3)$. The goal has exponent $g$ everywhere. Its first modification sets the first exponent to $A$. Each moving modification sets two neighboring exponents to $(L,R)$.

Here is the external number theory. For $g>0$ a zero input makes $G=0$ and rules out failure. Otherwise some prime $p$ occurs more often in $D$ than in $G$. Write $w_i$ for its multiplicity in $x_i$. The extra multiplicity in each premise must be at least one. Define the margins left after paying for that one copy.

$$
E_0(y)=(A-g)y-1,\qquad E(x,y)=Lx+Ry-g(x+y)-1.
$$

Thus $E_0(w_1)$ and every $E(w_i,w_{i+1})$ are nonnegative. Conversely, for any nonnegative integral chain satisfying these inequalities, set $x_i=2^{w_i}$ and $D=2^{g\sum_i w_i+1}$. This realizes a failure. Since every original input satisfies $x_i\ge p^{w_i}\ge2^{w_i}$, we can minimize the largest multiplicity and then exponentiate with base two. **The outer base two is supplied by this argument.**

## What the solver is allowed to propose

Write $W_0=0$, $W_{i+1}=f(W_i)$ with $f(t)=at+b$. The grammar asks for three identities in formal variables $x,y,t,i$.

```text
BASE    y − b                = u E₀(y)
STEP    y − (a t + b)        = v E(x,y) + h (x − t)
FORM    m f(t) + c + r d i   = r (m t + c) + d (i + 1)
```

The last line is the induction step for $m W_i+c=c r^i+d i$. At zero this holds identically. Substituting the invariant on the right cancels $r d i$ on both sides. The independent checker also requires tightness, $E_0(b)=0$ and $E(t,f(t))=0$ identically.

Search slots in order are `u b v h a m r c d`. All range up to four. The six slots `u b v a m r` start at one, the others at zero. There are $4^6\,5^3=512000$ assignments before pruning. Python expands the three identities and groups coefficients by formal monomial, retaining the unknowns. It compiles each test at the earliest slot where the coefficient is determined. The SK iterator `Pick` tries a numeral and passes the remaining choices as a lazy continuation. A failed equality discards an entire suffix of completions.

```text
Pick = [count start try miss] count ([p i] try i (p (Next i))) (K miss) start
```

The solver returns the first passing tuple. It never sees a list of example heights. A second SK program checks the identities in a different way, with all subtractions moved across the equality. For fixed slots each difference is affine in the formal variables. Its value at zero gives the constant and subtracting that value from its value at each unit vector gives every coefficient. This explains why a finite check covers **all** formal inputs here. Changing the grammar to allow nonlinear formal variables would require a different check.

## Read the recovered proof

The first tuple is `(1,1,1,2,2,1,2,1,0)`. It gives $W_{i+1}=2W_i+1$. Put $\Delta_i=w_i-W_i$. The recovered identities say

$$
\Delta_1=E_0(w_1),\qquad
\Delta_{i+1}=\underbrace{w_{i+1}-2w_i-1}_{E(w_i,w_{i+1})}+2\Delta_i.
$$

1. **Necessity.** Each new margin is nonnegative. Starting with the first margin, the equation propagates a nonnegative gap along any chain. Hence $w_i\ge W_i$ at every position.
2. **Attainment.** Substituting $w_i=W_i$ makes every margin zero by the two tightness identities. The bounds increase strictly since $a,b\ge1$. The last bound therefore gives the least possible maximum.
3. **Evaluation.** The recovered invariant is $W_i+1=2^i$. The initial value is one after adding one, and $W_{i+1}+1=2(W_i+1)$. With the prime translation this gives the exact minimum $\boxed{2^{2^n-1}}$.

For $n=3$ the tight chain is $(1,3,7)$, so the inputs are $(2,8,128)$. The target is $2^{22}$ and every premise is $2^{23}$. Taking $D=2^{23}$ works. For margins $(1,2,0)$ the actual chain is $(2,7,15)$ and the final gap is eight. This second computation exercises the proof away from equality.

## What the archive proves and runs

The [archive](hidden_proof.json) contains three closed programs returned by the checked search. They are normalized **inside the SK computation** without a host round trip through the coefficients. Brackets below abbreviate [abstraction](clock_bit.py). `B` multiplies Church numerals by composition, `Cell x y k` evaluates to `k x y`, and `j` folds the remaining margins from left to right.

```text
Weight = [n] n ([t] Add (B a t) b) Zero
Height = [n] (Weight n) Two
Start  = [e] Cell b (B u e)
Move   = [p e] p ([t z] Cell (Add (B a t) b) (Add (B h z) (B v e)))
Trace  = [e j] j (Start e) Move
```

`Weight`, `Height` and `Trace` have 37, 47 and 137 S/K leaves for this result. No minimality claim is made. `Trace` returns the bound and the gap. The 2,797-leaf search with a reader uses 6,413 contractions. Passing the answer directly to the 8,391-leaf checker takes 15,842 contractions including search and yields `yes`. Checking and reporting all nine values takes 17,113. These counts exclude compilation, archive generation and independent replays.

Two further pieces of evidence are generated separately.

- Python instantiates the five polynomial identities. [SK matching](sk_matching.py) produces and checks cancellation instructions for the expanded signed monomials, of lengths 4, 8, 4, 3 and 9. Each rank selects a remaining term of opposite sign.
- The [proof builder](proof_builder.py) specializes a positive index at three predicates and selects premises by type. The [type checker](sk_evidence.py) checks a 182-leaf **conditional** induction term. On symbolic arguments it yields `join (n baseL stepL) (n baseA stepA) (n baseF stepF)`. Here `n` has type $\forall P.\ P(1)\to(\forall j.\ P(j)\to P(j+1))\to P(n)$, so it iterates the step $n-1$ times. The arithmetic programs above use ordinary Church numerals.

The predicates for lower bound, attainment and formula are opaque to this type checker. We still supply their interpretation, the soundness argument connecting the identities to the induction premises, and the prime translation. The experiment automates a proof within a chosen template. A fully internal proof of the divisibility theorem would also need to check those connections.

## Reproduce and challenge the result

```sh
python3 -B research/hidden_proof.py --full
python3 -B research/hidden_proof.py --family 3 2 1 3
python3 -B research/hidden_proof.py --family 4 3 0 4
python3 -B research/hidden_proof.py --family 6 5 0 6 --limit 5
```

The first two variations yield $W_n=n$ and $W_n=(3^n-1)/2$. The last needs a larger bound than four. The input `3 2 0 4` has no certificate in the tested grammar at four. A miss only excludes the indicated search space. Exhausting a reduction budget leaves the answer unknown.

The full host control finds four solutions among 512,000 assignments on the original problem, scaling $m=c$ together from one to four. At bound two the SK answer agrees with independent enumeration on all 256 input quadruples with entries zero through three, including degenerate cases as compiler tests. Three have a certificate. The audit also perturbs each coefficient, truncates each cancellation script and corrupts the induction and height terms. All these changes are rejected.

To check the saved mathematical evidence without rerunning the parameter search, run the following from `research/`. The recorded step count and search limit are metadata.

```python
import json
from hidden_proof import ARCHIVE, replay
assert replay(json.loads(ARCHIVE.read_text()))
```
