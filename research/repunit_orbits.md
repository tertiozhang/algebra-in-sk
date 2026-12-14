# Reading the shorter length from a remainder cycle

[Start with 31](../book/en/natural-numbers.md#how-can-five-ones-and-three-ones-both-mean-31) · [Try it](https://tertiozhang.github.io/algebra-in-sk/#numbers/repunits) · [Code](repunit_orbits.py) · [Log](../研究日志.md#repunit-orbits)

Write $R_b(k)=1+b+\dots+b^{k-1}$ for a string of $k$ ones in base $b$,
with $R_b(0)=0$. Ask when

$$
R_b(m)=R_c(n), \qquad 2\le b<c,\qquad m>n\ge 3.
$$

The smaller base must have the longer string by strict monotonicity.
This is Goormaghtigh's equation. [Nesterenko and Shorey, eqs. (1)–(2)](https://matwbn.icm.edu.pl/ksiazki/aa/aa83/aa8345.pdf#page=1)
give the classic examples $31$ and $8191$.
[Bennett, Garbuz and Marten, Theorem 3](https://personal.math.ubc.ca/~bennett/BeGaMa-PMD-2020.pdf#page=2)
already cover **all** base pairs through $10^5$. Their [Proposition 2.4](https://personal.math.ubc.ca/~bennett/BeGaMa-PMD-2020.pdf#page=5)
attributes the divisibility by $\gcd(b,c)^n$ used below to Makowski and Schinzel.
This reconstruction makes the length constraint visible in a finite orbit.
No priority claim or general classification is intended.

## The same iterator runs both calculations

```text
Append := [b t] N (B t b)
Tick := [b d t] Rem (Append b t) d
Run := [h n] n h 0
```

Use the book's Church numerals, successor `N`, composition `B` and
[remainder](number_remainder.py). On free symbols, the first rule gives

```text
Append b t f x →* f (t (b f) x)
```

The numeral `t` repeats the action `b f`, so we count $bt+1$ actions.
Thus `Run (Append b) k` computes $R_b(k)$ by induction. With positive $d$,
`Run (Tick b d) k` instead returns its residue. Indeed, changing $t$ by a
multiple of $d$ changes $bt+1$ by a multiple of $d$. Each run starts with
a single closed expression. No host code decodes an intermediate numeral.

## Why the cycle entry gives the shorter length

Put $d=c-b$, $g=\gcd(b,c)$. The two bases act identically modulo $d$.
Starting at step zero, form

$$
r_0=0,\qquad r_{i+1}=(br_i+1)\bmod d.
$$

The **entry** is the least index whose value ever returns. The **period**
is the distance from that index to its next occurrence.

**Claim.** If the integers agree and $g>1$, the entry is exactly $n$.
The period divides $m-n$. For $g=1$ the entry is always zero, and the
period still divides $m-n$ for a match.

First, the equation implies $r_m=r_n$. Once a state repeats, its future
repeats deterministically. The first return distance of a state on the cycle
divides every other return distance by division with remainder. When $g=1$,
multiplication by $b$ is invertible modulo $d$, so the orbit starts on the cycle.

For $g>1$ we need to exclude any earlier repeat. Write

$$
dT=R_c(n)-R_b(n)=b^nR_b(m-n),\qquad
T=\sum_{i=1}^{n-1}\sum_{j=0}^{i-1}c^{i-1-j}b^j.
$$

The first summand of $T$ is 1 and all others are multiples of $g$. Also
$R_b(k)\equiv 1\pmod g$ for every positive $k$. For any prime $p\mid g$,
let $v_p$ count the copies of $p$ in a factorization. It follows that

$$
v_p(d)=n v_p(b).
$$

In particular $v_p(d)>v_p(b)$, so $c=b+d$ has the same valuation as $b$,
and $v_p(g)=v_p(b)$. Now if $r_i=r_{i+k}$ for $k>0$, then $d$ divides
$b^i R_b(k)$. This product contains exactly $i v_p(b)$ copies of $p$.
It cannot supply the required $n v_p(b)$ copies before step $n$. This proves
the claim and explains why the first repeated state matters.

**What is lost by keeping only the entry?** Even with no solution, the
entry for $g>1$ is

$$
\max_{p\mid g}\left\lceil\frac{v_p(d)}{v_p(b)}\right\rceil.
$$

The same divisibility argument gives the lower bound. At that index $i$,
$b^i$ supplies the full prime powers in $d$ that share primes with $b$.
Modulo the remaining factor the affine map is a permutation, so zero returns
after some positive $k$. Thus $d\mid b^iR_b(k)$, giving the upper bound.
For a genuine match every ratio must be the same integer, before rounding.
For example bases 4 and 36 give $0,1,5,21,21$ modulo 32. The entry is
3, yet the ratio is $5/2$. This rules out every length pair.

| Bases | Modulus | Entry | Period | What the integers say |
|---|---:|---:|---:|---|
| 2, 5 | 3 | 0 | 2 | Lengths 5 and 3 give 31. The period constrains their difference. |
| 2, 90 | 88 | 3 | 10 | Lengths 13 and 3 give 8191. |
| 2, 10 | 8 | 3 | 1 | Lengths 7 and 3 give 127 and 111, both 7 modulo 8. |

For 2 and 90 the orbit up to the first repeat is

```text
0  1  3  7  15  31  63  39  79  71  55  23  47  7
```

The shorter length must be 3. The longer must be 13, 23, 33, and so on.
Since $90\le2^7$, the three terms of $R_{90}(3)$ fit under $1+2^7+2^{14}$,
hence under $R_2(15)$. Only 13 survives. Exact evaluation verifies it.
For 2 and 10, the same reasoning forces $n=3$ but $63<111<127$ places
the target strictly between consecutive base-two values.

## Searching by the difference of the bases

For $g>1$, put $b=gu$. The valuation identity for every $p\mid g$ gives

$$
d=g^n h,\qquad \gcd(h,g)=1,\qquad \gcd(u,d)=1.
$$

The last equality uses $\gcd(b,d)=g$ and the fact that $g$ divides $d/g$.
Cancelling $g^n$ in the identity for $T$ and reducing modulo $g$ gives
$h\equiv u^n\pmod g$. There is another useful restriction from the last
digit in base $b$.

$$
b\mid R_c(n)-1=cR_c(n-1)
\quad\Longleftrightarrow\quad
u\mid R_c(n-1)
\quad\Longleftrightarrow\quad
u\mid R_d(n-1).
$$

The first equivalence cancels the gcd. For the second, $c=b+d$ is
congruent to $d$ modulo $u$. In particular, for three digits we only
need divisors of $d+1$. At $d=88$, $g=2$, $n=3$, the possible $u$ are
1 and 89 before further checks.

For a base bound $C$, generate $g,n,h$ with $g^nh+g\le C$ and use
divisors $u\le(C-d)/g$. This bounds $n$ without imposing a length cutoff.
Take the least $j$ with $b^j\ge c$. The sum $R_c(n)$ is at most
$R_{b^j}(n)$, which retains just every $j$th power from
$R_b(j(n-1)+1)$. Thus $n<m\le j(n-1)+1$. Test returns within that
interval and compare the full integers at every surviving length.

## Independent checks and limits

Run `python3 -B research/repunit_orbits.py` and `node research/check_symbols.js`.

* **SK.** The three terms are hand-designed and bracket-abstracted, with
  17, 130 and 17 leaves in the order above. Readback requires the normal
  form $f^v(x)$ on fresh symbols. Check all $2\le b\le90$, $0\le k\le13$
  with $R_b(k)\le8191$ (396 values). For $2\le b\le10$, $d$ from 1 to 16
  or 88 and the same lengths, check all 2,142 modular readings. The two
  maxima are 65,721 and 125,983 contractions with a 500,000 cap. Additional
  runs check both sides of the three examples, including base 90 modulo 88.
  The browser checks all displayed choices. No final case was unresolved.
* **Host search, noncoprime bases through 10,000.** Of 19,597,515 pairs,
  the exact power condition leaves 1,667,705. The congruence for $h$
  leaves 1,453,848 and the last digit leaves 7,946. Of these, 1,598
  have a return in range, giving 7,325 integer comparisons. Only
  $(2,90,13,3)$ succeeds. A separate pair-by-pair control verifies the
  candidate set. Each candidate also undergoes direct orbit detection
  and repeated digit extraction. Through base 250 the control starts
  directly from the first recurring index. These counts measure filtering,
  excluding the cost of finding divisors, generating candidates and auditing.
* **Host search, all bases with common value at most $10^{18}$.** Enumerate
  lengths from the largest possible in base two down to 4. For each length,
  values increase strictly with the base. Save all representations of
  length at least 5 to compare against shorter ones. Recognize a three-digit
  representation from $4v-3=(2c+1)^2$. This covers every pair because
  equal lengths in distinct bases cannot agree. The two results are
  $(2,5,5,3)$ and $(2,90,13,3)$. Direct appending including length 3
  gives the same pairs up to $10^7$.

The proofs above are ordinary mathematical arguments. Python generates the
large search spaces and detects repeats. SK computes the displayed numbers
and residues. The two finite search bounds answer different questions.
