# What survives when a polynomial table gains one digit?

[Try the root lifts](https://tertiozhang.github.io/algebra-in-sk/#numbers/root-lifts) · [Worked examples](../book/en/natural-numbers.md#how-can-the-same-remainder-table-continue) · [Code](root_lifts.py)

Let p be prime, k≥1 and `m=p^k`. A polynomial in this note has integer coefficients. A polynomial function modulo m is its table of remainders at all residue classes. Equality at this level means equality of the entire table. Two integer polynomials with the same table may define different functions modulo pm.

## Two readings determine the children of one root

Suppose `F(a)≡0 mod m`. The candidates above a are `a+tm` for `0≤t<p`. Define `u=F(a)/m mod p` and `v=F(a+m)/m mod p`. By expanding ordinary powers, `F(a+tm)=F(a)+tm F′(a) mod pm`, since pm divides m². After division by m the candidate digits form the affine function `u+t(v−u) mod p`. In particular, the two readings give the derivative modulo p as their difference.

* If `v−u` is nonzero modulo p, the unique digit is `−u/(v−u) mod p`.
* If `v=u=0`, all p lift.
* If `v=u≠0`, none lift.

These are the one-step rules behind Hensel lifting. If the derivative is nonzero then it stays nonzero along this branch, so induction gives a compatible root at every higher modulus. For `F(x)=x²+1`, 2 modulo 5 lifts to 7 modulo 25 and then to 57 modulo 125. The compatible sequence gives a 5-adic root. The integer equation `x²+1=0` has no solution. [Conrad, *Hensel's Lemma*, §2](https://kconrad.math.uconn.edu/blurbs/gradnumthy/hensel.pdf)

Two point readings are necessary in the worst case for the local task when the input is an unknown polynomial and the only queries are digits at candidates. After a single query at digit `t₀`, the zero polynomial and `X−a−t₀m` both answer zero. The former accepts all children, the latter accepts only `t₀`. Access to the coefficients provides extra information.

## The possible next digits of an entire table

Fix one representative F of the known lower table. Every alternative is `F+H` for a polynomial H whose values are all divisible by m. The possible changes in the next digit are `h(x)=H(x)/m mod p`. Let μ be the first j for which `p^(k+1)` divides `j!`. Then

```text
h(x) = Σ dⱼ binom(x,j) mod p,     0 ≤ j < μ.
```

The μ coefficients dⱼ can be chosen independently. Equivalently, the first μ readings `h(0),…,h(μ−1)` can be chosen independently and determine the rest. There are exactly `p^μ` continuations of each table. This is a classical result on polynomial functions over residue rings. Frisch and Krenn give the falling-factorial criterion in Fact 2.2 and the count in Corollary 2.4, with references to earlier work. [Frisch and Krenn, §2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4707142/) · [Kempner, *Polynomials and Their Residue Systems*](https://www.jstor.org/stable/1988893)

**Proof and construction.** Put `(x)ⱼ=x(x−1)⋯(x−j+1)` and `(x)₀=1`. These monic polynomials have successive degrees and form an integer basis. Write `H=Σ cⱼ(x)ⱼ`. The j-th forward difference at 0 is `cⱼ j!`, because `(x)ⱼ=j! binom(x,j)` and differencing shifts the lower index of the binomial coefficient down by one. Thus m divides every `cⱼ j!` whenever it divides every value of H. The converse follows immediately from the binomial expansion, since the binomial polynomials have integer values on all integers.

Write `w=v_p(j!)`, the number of factors p in j!. If w≥k+1, the term disappears from h. Otherwise, to realize a desired coefficient dⱼ in h choose

```text
cⱼ = p^(k−w) · (dⱼ · inverse(j! / p^w modulo p) mod p).
```

The binomial evaluation matrix on inputs 0 through μ−1 is lower triangular with ones on its diagonal. Its inverse takes forward differences of the observed values at 0. This gives the stated freedom, uniqueness of the next table, and a concrete integer polynomial witness for every choice. The class of all integer polynomials allows arbitrary degrees. For the zero lower table, imposing degree at most D restricts the count to `p^min(D+1,μ)`. Given an arbitrary table at the new modulus, membership can be checked by comparing its values with the interpolation over a full residue system.

A point query for a higher remainder has at most p possible answers once the old remainder at that input is known. Fewer than μ such queries have fewer than `p^μ` leaves in a decision tree, even with adaptive choices. The first μ points attain the resulting worst-case bound for identifying a *promised polynomial continuation*. Verification of that promise for an arbitrary input table is a different task.

## From 8 to 16

For p=2 and k=3, 5! has three factors of 2 and 6! has four. Thus μ=6. For the all-zero lower table let `h(x)=H(x)/8 mod 2`. The digit 1 means output 8 modulo 16 and a stopped root. The sixth forward difference vanishes modulo 2. In the expansion of the sixth difference only indices 0, 2, 4, 6 have odd binomial coefficients, hence

```text
h(x+6) = h(x) + h(x+2) + h(x+4) mod 2.
```

Set x=0 and x=1 to recover the two missing readings. Applying the same relation at x and x+2 gives `h(x+8)=h(x)`. Inputs a and a+8 always agree, so the two children of each old root survive together or stop together. The four even positions have even parity, and so do the four odd positions. Conversely, these two independent constraints describe exactly the 64 realizable eight-position masks. Of the 256 masks that choose all-or-none at each position, 192 fail. A single stopped position is impossible. The example `(x)₅` stops positions 5 and 7. Its first five digits match the zero polynomial and its sixth differs. Its degree five is minimal for those six readings by the forward-difference criterion.

The two readings in the local rule concern one fixed polynomial at a single root. The six independent readings in the global rule identify one of the polynomial continuations of an entire fixed table. A fixed integer polynomial determines its own continuation uniquely.

## Which representations of x²−1 preserve which roots?

Keep the entire table of F(x)=x²−1 modulo 8 fixed. Its four roots are 1, 3, 5 and 7. Each root's two children survive together or stop together modulo 16. For F itself the stop digits in that order are (0,1,1,0). Replacing F by F+H changes those digits by adding the four values of H/8 modulo 2. This counts distinct sets of surviving old roots.

* Among monic quadratic representatives, H has degree at most one. The two binomial columns of degrees zero and one both read (1,1,1,1) on odd inputs. Thus there are two survival patterns.
* Allowing arbitrary quadratics adds the column (0,1,0,1). Degree three gives that same column again. Both degree bounds allow four patterns.
* Degree four adds (0,0,1,1). The three independent columns span all eight even-parity patterns. Degree five duplicates the fourth-degree column on odd inputs, and higher degrees add no new next digits by the bound μ=6.

For instance x²−1 and x²+7 have the same table modulo 8. In the former, the old roots 1 and 7 survive. In the latter, 3 and 5 survive. The falling-factorial construction above realizes every correction used in the count.

## What runs in SK

`Lift` receives a prime p, a positive prime power m, a modular inverse table, a function F and a root a. It evaluates F at the two inputs in SK, computes both quotient digits and returns a choice of all, one or no children. The implemented function inputs return natural numbers. For a signed polynomial, a nonnegative representative at the queried points congruent modulo pm gives the same digits. The caller supplies a valid modulus and root. `Complete` takes six Boolean selectors and returns a table that accepts an eight-place selector. It constructs the two forced entries using XOR. Python computes general interpolation coefficients and polynomial witnesses. The proofs use ordinary mathematics outside the reducer.

Run `python3 -B research/root_lifts.py`. Direct substitution checks 6,502 root nodes of polynomials through degree three with coefficients from −2 to 2, for p=2,3,5 and k=1,2,3. Interpolation checks every prefix for (p,k)=(2,1),(2,2),(2,3),(2,4),(3,1) and every input modulo the corresponding higher power. A separate enumeration using products of consecutive integers classifies all 256 masks for 8 to 16. Two SK reducers replay 605 observations within a 500,000-step budget, with a maximum of 20,299 steps.
