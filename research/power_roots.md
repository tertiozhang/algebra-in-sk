# Finding 1 by marking perfect powers

[First example](../book/en/primes.md#power-roots) · [Root decoder](step_origins.md) · [How a change of root joins coordinates](step_threshold.md)

Consider the undirected prime-step graph of a finite nonempty divisor-closed
set of distinct positive integers. Keep the vertices and forget the numbers.
A candidate for 1 must give a valid reading of this same graph. The
[decoder](step_origins.py) determines that reading up to renaming primes.

Use the following convention throughout, including at 1.

* $P_k$ marks the integers $a^k$ with $a\ge1$, for a fixed $k\ge2$.
* P marks the union of all these sets. It does not report the exponent.

Write x for the vector of prime exponents in one reference reading.
Thus $P_k(x)$ says that k divides every entry. P says that their gcd
is different from 1, taking the gcd of zeros or the empty vector as 0.

## Two lamps suffice, but the choice matters

**Any fixed finite list of individual exponents fails on some graph.**
Let L be their least common multiple. On the path of powers
$1,p,\ldots,p^L$ both orientations give exactly the same labels.
In fact a valid root r preserves all these labels precisely when every
entry of r is divisible by L. Necessity follows by looking at the
candidate unit. For sufficiency use the cut description below.

**P together with any one $P_k$ for k at least 3 always identifies 1.**
Suppose another valid root r preserves P. Its positive entries must be
at least 2 since r is marked. If $r_i\ge3$, look at the pure power with
exponent $r_i-1$ on axis i. It is marked in the reference reading.
On the box from zero to r the new coordinates are just the decreases
from r, up to permutation and zero entries. Hence this card has an
exponent 1 in the other reading, a contradiction. Every candidate is
therefore made of zeros and twos. A nonzero such vector fails $P_k$
for every k above 2, while 1 always passes. In contrast, adding the
square lamp to P never removes a surviving candidate.

There is no claim of a finite list outperforming a more informative list
of the same tests. The union P ranges over unbounded exponents as the
deck varies. On any one deck its calculation is finite. Neither the
unit nor the graph reveals the numerical names of the primes.

## Exactly what the single lamp P leaves ambiguous

Let $h_i$ be the maximum of coordinate i, and call the axes with $h_i\ge3$
high. For a **valid** nonzero root r let S be its positive coordinates.
The following four tests together characterize preservation of P.

1. All positive coordinates of r equal 2.
2. If any axis is high, S has size two and contains every high axis.
3. For each i in S and j outside S some card has $x_i>0$ and $x_j=h_j$.

4. For each high j and the other member i of S, no card has
   $x_i>0$ and $x_j=h_j$.

In particular three high axes guarantee uniqueness even without the
second lamp.

**Coordinate facts.** In [the cut argument, §1](step_threshold.md), an
old axis i gives a lower contribution $(r_i-x_i)_+$ and an upper
contribution $(x_i-r_i)_+$. Discard identically zero contributions.
Each new coordinate is one such contribution or the sum of one lower
i and one upper j. Joining is forced exactly when i is active and no
card has $x_i>0$ and $x_j=h_j$. In a joined coordinate the upper part
can be positive only when $x_i=0$. Thus the lower part is then exactly
$r_i$. This also completes the fixed-lamp proof above. When all entries
of r are multiples of k, divisibility by k of every new coordinate is
equivalent to divisibility of all the separate contributions, hence of
all original coordinates.

**Necessity.** We already proved test 1. If a lower i joins an upper j
outside S, the new pure power at height 3 exists. It crosses the two
lower cuts of i and the first upper cut of j. In old coordinates it
agrees with r except for $x_i=0$ and $x_j=1$. It switches P, proving
test 3. Now a high j outside S would make the old pure cube on j have
new exponents 3 and one or more twos. This is impossible. For a high j
inside S, its old pure cube has upper contribution 1, so this must
join a lower i and become 3. Any third active axis would leave a 2
beside it, again impossible. This proves tests 2 and 4.

**Sufficiency.** On cards with every exponent at most two, the reading
reflects the active coordinates within the range 0 to 2. The other
coordinates stay unchanged. P here means no entry equals 1. If j
exceeds two it belongs to S. Its upper part must join the other active
axis i. Test 4 forces this join.
Consequently $x_i=0$, the joined exponent is $2+(x_j-2)=x_j$,
and the other active contribution vanishes. All outside coordinates
are unchanged, so the gcd is unchanged. Two high entries on one card
are impossible by the same joining condition.

**A missed case.** Tests 1–3 alone passed the small census below.
They fail on the 12-card rectangle $0\le x_1\le3$, $0\le x_2\le2$.
The root (2,2) is valid under divisor closure, which allows a path to
split into two prime axes. But (3,0) then has positive exponents 1 and
2. Its lamp goes dark. No join took place. This is why test 4 is explicit.

## Sharp minimum deck sizes

Count surviving unit **vertices**, including the true one. Call this
number b. The statements concern P alone.

**No high axis.** If a axes occur positively among the surviving roots,
then $b=2^a$ and there are at least $3^a$ vertices. Indeed there are
no joins at a surviving root. From any card we can raise an active
coordinate to 2 while keeping all others fixed by taking a divisor in
the new numbering. Divisor closure in the reference numbering supplies
0 and 1 as well. Each such axis is therefore an independent full
three-point path factor. Reflect any subset of these axes. Each choice
gives a valid root preserving P, and test 1 rules out anything else.
The full ternary box attains the bound.

**At least one high axis and b ≥ 2.** The minimum number of cards is
exactly $3^b+1$. Each alternative root uses a fixed high axis and a
distinct partner by test 2, so their supports together have b axes.
Within the subdeck with all exponents at most 2, these axes can again
be raised to 2 independently. To see this, lower the corresponding
reflected coordinate to zero in the new reading. No upper part from an
active axis can appear during this lowering: a joined upper part needs
a new value above 2, and a standalone one starts and stays at zero.
All other old entries stay fixed. Thus a box of size $3^b$ is forced,
plus at least one card outside it.

For equality take the full ternary box on b axes and adjoin just the
pure cube on the first axis. Reflect the first axis and any one partner
inside the box. The extra card is a leaf attached at the first pure
square, now the partner's pure square. Give the leaf the partner's
pure cube. This is a valid divisor-closed reading preserving P. Together
with the original these give b choices and the bound excludes more.
For b=2 these are the divisors of 36 together with 8. The other reading
uses the divisors of 36 together with 27.

## Finite checks

From research/ run the following blocks separately with Python. The
first host check compares the structural prediction with actual marks
in each decoded reading. Axes are named, so the census is not up to
graph isomorphism. The ten-card limit is on deck size, not integer value.

```python
from math import gcd
from itertools import product
from step_origins import ideals
from step_threshold import models
def audit(rows):
    h=tuple(map(max,zip(*rows)))
    high={j for j,t in enumerate(h) if t>2}
    def power(s):return gcd(*s)!=1
    candidates=[]
    roots=models(rows)
    for i,alt in roots.items():
        r=rows[i]
        for k in (2,3,4,6):
            assert (gcd(*r)%k==0)==all((gcd(*x)%k==0)==(gcd(*y)%k==0) for x,y in zip(rows,alt))
        S={j for j,v in enumerate(r) if v}
        ok=all(power(x)==power(y) for x,y in zip(rows,alt))
        pred=not S or (all(r[j]==2 for j in S) and
            (not high or (len(S)==2 and high<=S and all(not any(x[i] and x[j]==h[j] for x in rows) for j in high for i in S-{j}))) and
            all(any(x[i] and x[j]==h[j] for x in rows)
               for i in S for j in range(len(h)) if j not in S))
        assert pred==ok,(r,h,ok,rows)
        if ok:candidates.append(r)
    t=len(candidates)
    if high:assert t==1 or len(rows)>=3**t+1
    else:assert t==2**len(set(j for r in candidates for j,x in enumerate(r) if x))
    return len(roots),t
count=roots=amb=0
for n in range(1,11):
    for ideal in ideals(n):
        r,t=audit(sorted(ideal))
        count+=1;roots+=r;amb+=t>1
print(count,roots,amb)
for d in range(2,6):
    rows=list(product(range(3),repeat=d))+[(3,)+(0,)*(d-1)]
    print(len(rows),audit(rows))
for h in ((3,2),(3,3),(3,2,2),(4,3,2)):
    rows=list(product(*(range(a+1) for a in h)))
    print(h,audit(rows))
```

Through ten cards there were 8,028 decks, 10,467 valid rooted readings,
and nine decks with ambiguity under P. The sharp examples of sizes
10, 28, 82 and 244 had 2, 3, 4 and 5 surviving units. The four full
rectangles each had one. Individual exponent tests used k=2,3,4,6.

After correcting test 4, the same audit also checked 3,431 two-axis
decks. Take seven columns with weakly decreasing heights from 8 down
to 1 (repetitions allowed), omitting the all-ones tuple. Include every
point (i,j) starting at zero with j below column i's height. Six decks
retained more than one unit.

The existing SK [gcdThe existing SK [gcd and equality terms](strong_divisibility.py)
implement the lamp for two given exponents. More coordinates use a
fold of gcd. The markers below are free output names.

```python
from strong_divisibility import GCD,EQUAL,app,numeral,I,reduce_both
from math import gcd
from itertools import product
peak=0
for a,b in product(range(7),repeat=2):
    t=app(EQUAL,app(GCD,numeral(a),numeral(b)),I,"off","on")
    res,c=reduce_both(t,500000)
    assert res==("off" if gcd(a,b)==1 else "on"),(a,b,res)
    peak=max(peak,c)
print(peak)
```

Two reducers agreed on all 49 observations, maximum 1,765 contractions
with budget 500,000. The host supplies exponents and decodes candidate
roots. Neither the graph decoder nor the general proof ran inside SK.
