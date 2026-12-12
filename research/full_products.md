# How many gcds does a product of k-full numbers need?

[Try the SK programs](https://tertiozhang.github.io/algebra-in-sk/#numbers/full-products) · [First lesson](../book/en/natural-numbers.md#can-we-multiply-a-square-and-a-cube-without-factoring-again) · [Search and checks](full_products.py)

Suppose the input numbers are already written as products of powers. We want the **same unique form** for their product, without factoring it. A single gcd can test a whole group of factors at once. How few such tests suffice?

| Minimum multiplicity $k$ | Test every pair of extra slots | Group by unordered pairs | Minimum in the fixed subset model |
| --- | ---: | ---: | ---: |
| 2 | 1 | 1 | **1** |
| 3 | 4 | 3 | **3** |
| 4 | 9 | 6 | **5** |
| 5 | 16 | 10 | **9** |

The program synthesizes the grouped tests and the integer powers that combine their answers. The lower bounds apply even when a test chooses different subsets on the two sides. The main step is a cost-preserving translation to multiplication of polynomials with a particular basis and a restriction on the allowed sums. We use known arithmetic and bilinear complexity results, give the proofs needed here and make no claim of priority.

## The representation

Fix $k\ge2$. A positive integer is $k$-full when every prime dividing it occurs at least $k$ times. This includes 1. Write

$$
V(x)=x_0^k x_1^{k+1}\cdots x_{k-1}^{2k-1}.
$$

We require the product $x_1\cdots x_{k-1}$ to be squarefree. A prime may occur in **one** extra slot, with multiplicity one. It may also occur in $x_0$, with any multiplicity. This classical representation appears in [Ivić and Shiu, The distribution of powerful integers, equation (1.1)](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-26/issue-4/The-distribution-of-powerful-integers/10.1215/ijm/1256046597.pdf#page=1).

For a prime exponent $e=kq+r$ with $0\le r<k$, put $q$ copies into slot 0 if $r=0$. Otherwise put one copy into slot $r$ and $q-1$ copies into slot 0. This is possible since $e\ge k$ for every present prime. Taking the exponent modulo $k$ forces that choice. Thus valid tuples are in bijection with positive $k$-full integers. Equality is componentwise, and the product derived below is associative and commutative with unit $(1,\ldots,1)$ by uniqueness.

At $k=2$, $72=3^2 2^3$ and $216=1^2 6^3$. If $g=\gcd(b,d)$ then

$$
(a,b)\star(c,d)=(acg^3,(b/g)(d/g)).
$$

Both cubic factors contribute a copy of $g$, giving $g^6=(g^3)^2$. In the example $g=2$ and the product is $(24,3)$, worth $24^2 3^3=15552$. Naively multiplying the two slots independently gives $(3,12)$ with the same value and an invalid second slot.

## Exactly what a test can do

Choose a fixed list of pairs of subsets $S,T$ of $\{1,\dots,k-1\}$ in advance. Each test returns one positive integer

$$
G_{S,T}=\gcd\left(\prod_{i\in S}x_i,\prod_{j\in T}y_j\right).
$$

After the tests the inputs and answers may be combined by a fixed straight-line program using multiplication and exact division. An answer may be reused. We count tests, allowing arbitrary fixed integer exponents in recombination. There is no branching on values, prime factorization, extraction of roots or new gcd applied to a previous answer. Each selected slot is used once on its own side of a test. These bounds say nothing about a model allowing such additional operations or the shortest SK expression.

### What must be corrected?

Start from the provisional products $x_h y_h$ in every slot. A prime present in just one operand's extra slots already has the right place. The only interaction is when it appears in slot $i>0$ on the left and $j>0$ on the right. Write

$$
w_0=0,\qquad w_i=k+i\ (i>0),\qquad r=(i+j)\bmod k,\qquad c=(w_i+w_j-w_r)/k.
$$

Here $w_0$ measures the absence of an extra slot. Each copy in the **base** slot still has weight $k$. The vector of required corrections to the exponents of this prime in the provisional products is

$$
C_{ij}=(c,\delta_1,\ldots,\delta_{k-1}),\qquad
\delta_h=[r=h]-[i=h]-[j=h].
$$

The carry $c$ is 1, 3 or 2 according as $i+j$ is below, equal to or above $k$. The middle case sends everything to the base. This is the special exponent set $\{0,k,k+1,\ldots\}$ of the earlier [carry construction](semigroup_carries.md). Here the task is to perform it on **all primes simultaneously**.

A probe contributes one copy of the prime exactly on the rectangle $S\times T$. Each test thus has an integer recombination vector $v_\ell$. A list of tests works if and only if

$$
C_{ij}=\sum_\ell [i\in S_\ell][j\in T_\ell]v_\ell
\quad (1\le i,j<k).
$$

Necessity follows by taking prime valuations. Multiplication and exact division add and subtract the valuations. Inputs with the other operand equal to the identity force each original slot to contribute to its matching output, with exponent one there and zero elsewhere. Now test a single common prime. Conversely these identities correct every prime in parallel. Form each numerator first, then divide by the product of the required denominator factors. Every resulting exponent is nonnegative, so the divisions are exact.

### From a universal construction to a smaller search

Singleton tests give the diagonal collisions. To handle both orientations of an off-diagonal pair $i,j$, use the same subset $\{i,j\}$ on both sides, then divide by the two singletons. Both orientations have identical corrections. This uses $(k-1)k/2$ gcds in all.

For a smaller plan, `synthesize` searches equal subsets on the two sides. We store only the cells $i\le j$. Let $D$ be the rational row space of the target corrections, of dimension $k-1$ as shown below. If $s$ independent probe rows span a space containing $D$, their images modulo $D$ span only $s-(k-1)$ dimensions. First select that many independent directions **after eliminating the target rows**. Discard every probe whose image lies outside their span. Abandon a branch if fewer than $s$ probes remain. The final solve uses exact fractions and accepts only integral recombination vectors.

The mathematical lower bounds supply the target sizes. The subset lists and integer weights are computed by the program. With the specified ordering it visits 1, 1, 3 and 4 projected selections, respectively, before finding the plans below. These are outer search counts. No claim about overall runtime or completeness for arbitrary integer lattices depends on them.

For each column below take the gcd of products over the indicated subset on **both** sides. A row gives the signed powers of the gcd answers to multiply into $x_h y_h$. Adjacent digits in a column label denote a set of slot indices.

```text
k = 2      1
base       3
slot 1    -2

k = 3      1    2   12
base      -2   -1    3
slot 1    -1    2   -1
slot 2     2   -1   -1

k = 4      1    3   12   13   23
base      -3   -3    1    3    2
slot 1     0    0   -1   -1    1
slot 2     2    2   -1    0   -1
slot 3     0    0    1   -1   -1

k = 5      2    3    4   13   14   24   34  124 1234
base      -1    2   -1   -2    2    1   -1   -2    3
slot 1    -1    2   -1   -1    0    2    0   -1    0
slot 2    -1   -2   -2    1    1    0    2    0   -1
slot 3     0   -1    2    0   -1   -1    0    2   -1
slot 4     2    0    1    1   -1   -1   -1    0    0
```

At $k=4$ there is no singleton test for slot 2. When the prime 2 occurs in slot 2 on both sides, only columns 12 and 23 return 2. Their weights add to $(3,0,-2,0)$. The two provisional copies in slot 2 disappear, replaced by three copies in slot 0. This gives $2^6\cdot2^6=8^4$.

## Why polynomial multiplication appears

Put $f_k(X)=1+X+\cdots+X^{k-1}$ and work in $R=\mathbb Z[X]/(f_k)$. Use the prefix basis

$$
P_i=1+X+\cdots+X^{i-1},\qquad 1\le i<k.
$$

It is an integer basis because consecutive differences recover the monomials. We show that the minimum number of grouped gcds is exactly the minimum number of products of **subset sums of coefficients in this basis**, followed by integer linear recombination, needed for multiplication in $R$.

Use $H_m=(X^m-1-m(X-1))/(X-1)^2$. This is an integer polynomial with coefficients $m-1,m-2,\ldots,1$ in ascending order. Map a correction vector to

$$
L(c,\delta)=cH_k+\sum_{h=1}^{k-1}\delta_h H_{k+h}\pmod{f_k}.
$$

**Claim.** $L(C_{ij})=P_i P_j$.

The weights balance, $kc+\sum_h(k+h)\delta_h=0$. In the numerator defining $L$ all the linear terms therefore cancel. The difference between $(X^{w_i}-1)(X^{w_j}-1)$ and the remaining numerator is

$$
X^{w_r}(X^{kc}-1)-c(X^k-1)
=(X^k-1)\left(X^{w_r}\sum_{a=0}^{c-1}X^{ka}-c\right).
$$

The parenthesis vanishes at 1. The difference is divisible by $(X-1)^2 f_k$. Cancel the two factors of $X-1$ **in the polynomial ring** before taking the quotient. Each $(X^{w_i}-1)/(X-1)$ then reduces to $P_i$ because $X^k=1$ in $R$. This proves the claim.

The balanced integer vectors form a lattice of rank $k-1$. On this lattice $L$ is onto, since $C_{1j}$ maps to $P_1 P_j=P_j$. It is also injective by equal ranks and absence of torsion. Its inverse sends $P_j$ to $C_{1j}$. This proves the dimension assertion used by the search.

Apply $L$ to the rectangle identities and extend bilinearly. For arbitrary inputs $u=\sum u_i P_i$ and $v=\sum v_j P_j$ we get

$$
uv=\sum_\ell\left(\sum_{i\in S_\ell}u_i\right)
             \left(\sum_{j\in T_\ell}v_j\right)L(v_\ell).
$$

The map $L$ is defined on all integer vectors, so individual recombination vectors do not have to be balanced. Conversely, given any such subset formula for multiplication, lift each output coefficient in $R$ by the integer inverse just constructed. Evaluating at $P_i,P_j$ gives the required correction identities. The translation preserves the number of products exactly. It is valid for every $k\ge2$.

### A complete translation with three slots

Take $k=3$. Write $P=1+X$. The relation $1+X+X^2=0$ gives $P^2=P-1$. Set $A=ac$, $B=bd$ and $D=(a+b)(c+d)$. Then

$$
(a+bP)(c+dP)=(A-B)+(D-A)P.
$$

The three scalar products use the subsets $\{1\}$, $\{2\}$ and $\{1,2\}$. Lift the constant coefficient by $C_{11}=(1,-2,1)$ and the coefficient of $P$ by $C_{12}=(3,-1,-1)$. The contributions of $A,B,D$ are respectively

$$
C_{11}-C_{12}=(-2,-1,2),\qquad -C_{11}=(-1,2,-1),\qquad C_{12}=(3,-1,-1).
$$

These are precisely the three columns of the $k=3$ table. A subtraction in the polynomial calculation turns into an exact division when the coefficients are used as exponents.

## Lower bounds

Every integer formula survives reduction modulo any prime. Even allowing arbitrary linear forms after reduction, each query can supply at most one scalar product of a left linear form with a right linear form. Lower bounds in this more generous model still apply to the original tests.

### Every prime power k needs at least 2k − 3 tests

Let $k=p^a$ for a prime $p$ and $d=k-1$. Modulo $p$, $X^k-1=(X-1)^k$, so the algebra becomes $\mathbb F_p[t]/(t^d)$ with $t=X-1$. Multiplication by an element with constant coefficient 1 is invertible, by a finite geometric series.

The left linear forms of any algorithm separate inputs, since multiplying by 1 recovers the input. Their restrictions to the zero-constant subspace must span its dual. Pick $d-1$ independent restrictions. Solve for an input with constant coefficient 1 on which these $d-1$ forms vanish. The remaining products have to realize an invertible map of the right input, of rank $d$. Each contributes rank at most one, so at least $(d-1)+d=2k-3$ queries are necessary. This proves optimality for 2, 3 and 4.

### Why eight cannot suffice at k = 5

Modulo 2 the polynomial $1+X+X^2+X^3+X^4$ is irreducible. It has no binary root, and a root of the only irreducible binary quadratic has order 3, incompatible with order 5. Thus the algebra is the field of 16 elements. Its bilinear multiplication rank 9 is known. See [Chudnovsky and Chudnovsky](https://www.sciencedirect.com/science/article/pii/0885064X8890012X) and [Ballet et al., Remark 9.3](https://arxiv.org/pdf/1906.07456#page=37). Here is a short proof of the obstruction to eight products.

Suppose eight suffice, padding with zero products if necessary. Write the field product as $\sum_{\ell=1}^8 a_\ell(u)b_\ell(v)z_\ell$. For each nonzero $u$, at least four $a_\ell(u)$ must be nonzero, since multiplication by $u$ has rank four. The same holds for the right forms. For each nonzero linear functional $\lambda$ on the output, at least four of the $\lambda(z_\ell)$ must be nonzero. Indeed $(u,v)\mapsto\lambda(uv)$ is a nondegenerate bilinear form, because nonzero $u$ multiplies onto the entire field.

We now have three four-dimensional binary linear codes of length eight, each with minimum nonzero weight at least four. Here weight counts the ones in a vector. Every such code has the following properties.

1. The weights of its 15 nonzero words sum to at most 64 and to a multiple of 8. Each coordinate contributes either zero or eight ones. The lower bound is 60, so the sum is 64.
2. All weights are even. Otherwise parity is a nonzero linear functional, giving eight odd words, each of weight at least five. This would require a sum of at least 68.
3. Weight six is impossible. For a weight-six word $w$, restrict the code to the two coordinates outside its support. The kernel has dimension at least two. Choose a word $z$ there other than 0 and $w$. Then the two nonzero words $z$ and $z+w$ have weights adding to six, impossible.
4. The sum 64 therefore requires one word of weight eight. This is the all-ones word.

Choose inputs giving the all-ones word on the left and right. Both are nonzero, yet their product is $\sum z_\ell$. Every linear functional on this sum vanishes by even parity of the third code. The product would be zero, a contradiction. The nine integer queries above therefore attain the true minimum in our model.

## SK execution and checks

The term `Times` for $k=2$ is given with its [input and output readings](../book/en/natural-numbers.md#can-we-multiply-a-square-and-a-cube-without-factoring-again). For all four values of $k$, `compile_plan` emits three closed terms. Encode a vector by giving its entries to a selector. To recover an entry, give the vector the corresponding projection. Equality means that all projections give equal Church numbers on fresh test symbols.

* `ask_all` maps two vectors to a vector of gcd results, using [Euclid](euclid.py) and ordinary Church multiplication.
* `finish` takes the same inputs and the gcd vector. Positive weights multiply factors into the numerator, negative ones into the denominator. [DivMod](number_division.py) selects the quotient. Exactness was proved above.
* `join` composes both terms. The normal-order tree reducer may duplicate an argument. The staged test reads the gcd vector once and re-encodes the results. This is an explicit host operation. The direct test feeds the original expression through without that intervention.

```sh
python3 -B research/full_products.py
node research/check_symbols.js
```

The Python run checks the conversion in both directions on all basis products for $k=2,\ldots,16$. It verifies every correction coefficient at $k=2,\ldots,5$, including reversed inputs, and explicitly checks the small binary multiplication tables. Formula discovery uses rational elimination. Only integral coefficients pass. For each $k$, an independent search for all valid tuples up to value 10,000 finds 185, 51, 25 and 16 tuples respectively. All 37,707 ordered products agree with direct factorization. An extra example places a different prime in every simultaneous collision and reuses primes in the base.

Two SK reducers check 584 observations, with a maximum of 115,715 contractions under a 500,000 limit. This includes all 54 ordered slot placements of the prime 2 at the four sizes, one direct wrap at each size, and five direct two-slot products. The English page replays the staged programs. Its JavaScript tests cover the same 54 placements and the direct product of 72 and 216. The visual example follows one prime at a time. The proof is what ensures the formula handles arbitrary mixtures of primes.

### A query is not a reduction step

A separate reading of $(2,6)\star(3,6)=(1296,1)$ first reached Python's recursion limit while traversing a large Church numeral. This is an interpreter limit. With a deeper traversal stack the two direct projections took 154,065 and 4,184 contractions. Staging the one gcd took 584 contractions followed by 7,734 and 738. These total 158,249 versus 9,056 under this reducer. Both programs use one mathematical gcd query. The totals omit host re-encoding, memory and wall time and do not establish a general speed ratio.

```sh
PYTHONPATH=research python3 -B - <<'PY'
import sys
from full_products import GCD, MUL, PUT, K, I, app, numeral, run_number, vector
sys.setrecursionlimit(6000)
raw = app(MUL, vector((2, 6)), vector((3, 6)))
g, cost = run_number(app(GCD, numeral(6), numeral(6)))
staged = app(PUT, *(numeral(t) for t in (2, 6, 3, 6, g)))
print(g, cost)
for program in (raw, staged):
    print([run_number((program, selector)) for selector in (K, (K, I))])
PY
```
