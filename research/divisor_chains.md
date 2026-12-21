# One change of coordinates turns divisor sums into doubling chains

[SK replay](divisor_chains.py) · [Previous switchboard](divisor_lamps.md) · [Try 16 lamps](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-lamps) · [First calculation](../book/en/primes.md#divisor-chains)

Let Z add the inputs at all positive divisors of each index. On lamps
addition means XOR. The earlier inverse undid the last sweep. Here we
want to keep doing forward sweeps in a different representation.

## The change is its own inverse

Work over any commutative ring with identity. A row is an arithmetic
function on the positive integers. Write $e_j$ for the row supported
at j with value 1. Multiply rows by Dirichlet convolution, so
$e_i e_j=e_{ij}$ and the unit is $e_1$. All identities also hold on
prefixes 1 through N by discarding terms above N.

Write $X=e_2$, $A=\sum_{j\text{ odd}}e_j$ and $U=\sum_{j\ge1}e_j$.
Every positive integer has a unique odd part, so

$$U=A(1-X)^{-1}.$$

Here 1 denotes the convolution unit. Z is multiplication by U.
Multiplication by X shifts entry j to 2j. Define C by leaving every
odd basis element alone and substituting $1-U$ for X:

$$C(e_{2^a u})=e_u(1-U)^a,\qquad u\text{ odd}.$$

This is multiplicative by the basis product rule. It is well defined
even for infinite rows. The first possible output of this basis column
is at index $2^a u$, with coefficient $(-1)^a$, since each factor
$1-U$ starts at 2. Only finitely many columns affect any given entry.
This also justifies the substitution on infinite sums and all truncations.

Now $C(U)=A/(1-C(X))=A/U=1-X$. Both divisions use series with unit
constant term. Consequently $C^2(X)=X$ and C fixes the odd basis,
so **the same C encodes and decodes**. For every row x,

$$C(Zx)=(1-X)C(x),\qquad Z=C L C,$$

where L leaves odd entries unchanged and at every even position n
subtracts the old entry at n/2 from the old entry at n. In parity this
is XOR. Each odd u now starts its own independent chain
$u,2u,4u,\ldots$. The inverse of L sums along the chain from its start.
The same coordinates work for any number of sweeps. The operator C
also preserves convolution products, so a product of rows can be
computed before or after changing coordinates.

For background on the formal series interpretation see
[Cashwell and Everett on formal power series](https://msp.org/pjm/1963/13-1/pjm-v13-n1-p04-p.pdf).
The argument above is direct and makes no priority claim.

## Watching only the upper half of the original board

Observe the **original** lamps, with time 0 the input. The following
schedule reconstructs an arbitrary row of N lamps using exactly N
individual bit readings. At each position $j>N/2$ read times 0 through
$v_2(j)$ inclusive, where $v_2$ counts divisions by 2 before reaching
an odd number. No observation below or at N/2 is needed.

For input position d take the largest k such that $j=2^k d\le N$.
Then $j>N/2$. This pairs d bijectively with a scheduled reading (j,k)
by the inverse $d=j/2^k$. Compute the k-th forward difference of
readings at j starting at time 0. It equals the j-th entry of
$(Z-I)^k x$. Each step now requires a strict multiple. A contribution
from i needs k successive multipliers at least 2, so $i\le d$.
Equality forces all multipliers to be 2 and gives coefficient one.
Subtract earlier contributions in increasing order of d. This argument
works over the same rings as above and uses no division by coefficients.

For eight lamps the schedule is

| Position | Times |
|---|---|
| 5 | 0 |
| 6 | 0, 1 |
| 7 | 0 |
| 8 | 0, 1, 2, 3 |

The third difference at 8 is exactly the old entry at 1. At 6 the
first difference is the sum of the old entries at 1, 2 and 3, so it
reveals 3 once 1 and 2 have been recovered.

Two resource bounds are sharp for arbitrary binary rows. N bit readings
are necessary even adaptively since there are $2^N$ inputs. Every
position above N/2 must be available: a lone press there stays put
forever, indistinguishable from the zero row anywhere else. We do not
claim a minimum last observation time. Waiting for one lamp alone
fails for N at least 3.

## Implementation boundaries

The [program](divisor_chains.py) uses the previous Scott list encoding.
The host specializes C to a fixed length over parity. Odd columns are
singletons. Column 2j is obtained from column j by adding contributions
to strict multiples and cancelling duplicates. The host compiles
the surviving supports into closed SK terms, using the input selectors
as operations. The compiled term accepts any row of that length. There
is no enumeration of input rows during compilation. L is compiled from
the two possible source positions per output. The observation schedule
and its decoder run on the host. The general proof is external.

Run `python3 -B research/divisor_chains.py`. All binary rows of lengths
1 through 6 and all basis rows plus two mixed examples at 8 and 16
give 154 inputs. Two SK reducers check C, its square, L, CZC and CLC
without decoding between composed operations. All 770 observations
finished within 500,000 contractions, maximum 147,771. The host recovers
all 154 inputs from the indicated readings alone.

**Cost check.** For the 16-lamp input with 2, 3 and 4 lit, observing Z
directly used 8,022 contractions. The complete nested CLC expression
used 35,633. L alone on the re-encoded changed row used 7,892, excluding
conversion. These are counts for the current terms and list reader.
Simpler dependencies do not imply a faster single evaluation. This
example gives no wall-clock speedup claim.
