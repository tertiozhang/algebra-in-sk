# How many idempotent residues distinguish the prime-power factors?

Fix a positive integer $n$. Read a residue by its canonical representative in $0,\ldots,n-1$. An idempotent satisfies $e^2\equiv e\pmod n$. Multiplying by such a residue acts as a projection on the entire ring. We ask exactly which factors one or several of these projections can distinguish.

## From a residue to its factors, and back

Write $n=\prod_{i=1}^r q_i$ with $q_i=p_i^{v_{p_i}(n)}$ and the primes distinct. Since $e$ and $e-1$ are coprime, $n\mid e(e-1)$ precisely when each **whole** $q_i$ divides one of them. The products of the two groups are

$$a=\gcd(n,e),\qquad b=\gcd(n,e-1),\qquad ab=n.$$

Conversely, for each ordered coprime factorization $n=ab$, the Chinese remainder theorem gives one residue that is zero modulo $a$ and one modulo $b$. Multiplying $a$ by its inverse modulo $b$ gives a representative when $b>1$. When $b=1$ take zero. There are $2^r$ residues, including one when $n=1$. An idempotent other than 0 or 1 gives two proper factors immediately. It can leave either of them composite. Testing modulo the primes alone is insufficient, as $2^2\not\equiv2\pmod4$ shows. The idempotent lattice is classical. [Isham and Monroe, *Arithmetic of idempotents in Z/mZ*](https://arxiv.org/abs/2005.05248)

## Exactly which factors a family can separate

Give each $q_i$ its sequence of remainders, zero or one, under $k$ chosen idempotents. At a current group with product $b$, a new idempotent $e$ sends $\gcd(b,e)$ to the zero group and $b/\gcd(b,e)$ to the one group. Induction shows that the nonempty final groups have products precisely over the $q_i$ with the same sequence. The value 1 denotes an empty product.

There is also an algebraic interpretation. Allow composition using multiplication (intersection), the complement $1-e$, and constants 0 and 1. On any one group these expressions have a single local answer. Conversely, for any occupied sequence, multiply one literal per probe, choosing $e$ for a one and $1-e$ for a zero. This expression selects exactly that group. Union can be expressed by complementing the intersection of the complements. Thus if there are $s$ occupied sequences, these probes generate exactly $2^s$ distinct idempotents. The empty product and the single residue modulo 1 obey the same formula ($s=0$ for $n=1$).

For $r\ge1$, separating all $r$ prime powers requires $2^k\ge r$. It suffices to assign them distinct sequences, then use the coprime construction on the two group products in each column. The minimum is $\lceil\log_2 r\rceil$, including zero probes for one prime power. For $n=1$ there is nothing to separate. More precisely, the number of **ordered** separating $k$-tuples is the number of injections from the $r$ labeled prime powers into the $2^k$ sequences. Every column specifies a unique residue by the Chinese remainder theorem. The count is zero for $r>2^k$ and otherwise $(2^k)!/(2^k-r)!$. This bound measures information from the zero/one group splits or their Boolean combinations. Constructing a prescribed separating family assumes access to the factors.

For example the two residues 36 and 190 modulo 210 separate $2,3,5,7$ in that order into groups $00,01,10,11$. The two residues 36 and 36 leave group products $6,1,1,35$ and generate only four idempotents. No Boolean expression using just that probe can separate 2 from 3. The nontrivial repeated probe also fails to separate 5 from 7.

## Implementation and verification

The construction was chosen from the proofs. Bracket abstraction compiles its names to closed SK terms. `Make a b` intersects two existing SK clocks, with phases zero and $1\bmod b$ and positive periods $a,b$. The intersection is empty if the periods are not coprime. `Split n x` takes $d=\gcd(n,x)$, computes $v=n/d$, and checks whether $v$ divides the predecessor of $x$. For $x=0$ we always have $v=1$, so saturating the predecessor at zero is correct. Both operators pass two naturals to a supplied success handler or select a supplied fallback. `Fork e f` takes a certified idempotent and a receiving operator. Applying it to a group sends its two children to the receiver. Nesting one such operator inside another applies a whole family. The atlas reads the group products after each probe and supplies them as numeral inputs to the next `Fork`.

Run `python3 -B research/idempotent_splits.py`. Direct squaring on all 28,920 residues for moduli 1 through 240 checks the construction against 1,363 ordered divisor pairs. On six selected moduli, including a prime power and numbers with repeated prime factors, all 5,643 ordered families of lengths zero through three agree with the independently calculated groups and the injection count. For all 256 ordered pairs of idempotents modulo 210, closure under actual multiplication and complement gives exactly the predicted size.

At the original 500,000-step limit, two reducers agree on 255 observations, including a raw nested two-probe term at modulus 30. The longest of those takes 221,019 steps. The fused round trip from factors $(3,5)$ through `Make` and directly into `Split` is unresolved at that limit. Replaying this single term from the start with a limit of 700,000 gives $(3,5)$ in 684,485 contractions. This brings the completed count to 256. The first attempt adds 500,000 contractions to the replay cost. Its two stages separately return $(6,15)$ and $(3,5)$. The fused cases $(1,1),(2,3),(3,2)$ complete. Numerals are compared by iteration on two fresh symbols and lists are read in signature order. The general assertions follow from the proofs. No literature priority is claimed.

[Executable experiment](idempotent_splits.py) · [Beginner's lesson](../book/en/natural-numbers.md#which-residues-can-tell-factors-apart) · [Interactive probes](https://tertiozhang.github.io/algebra-in-sk/#numbers/idempotent-splits)
