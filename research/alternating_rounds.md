# Alternating projections and a one-step shortcut

A [unique sum decomposition](sum_boxes.md) lets us keep either part of a number. Each projection $P$ satisfies $P(P(x))=P(x)$ and $0\le P(x)\le x$. Alternate two projections $P,Q$ on the same finite carrier. Each strict change decreases a natural number, so the sequence eventually stops changing. At that point both maps fix the value. A single unchanged step is insufficient evidence, since the other map may still change the number.

If both maps preserve order, the result must be the greatest common fixed point below or equal to the input. Indeed any such fixed point is a lower bound throughout. Without order preservation, the result can depend on which operation comes first.

## Two kinds of part

Use [Church numerals](natural_numbers.py), [division returning quotient and remainder](number_division.py), and ordinary SK composition.

```text
B       := S (K S) K
Times   := B
Right   := S K
Down    := [d x] Times d (Div x d K)
Rem     := [d x] Div x d Right
Round   := B (Down 3) (Down 4)
Reverse := B (Down 4) (Down 3)
```

For $d>0$, `Down d` takes the largest multiple of $d$ at most $x$, and `Rem d` takes the remainder. They are the two components of the decomposition into multiples and a residue in $[0,d-1]$. Use all naturals or an interval whose size is a multiple of the divisors.

Here the order can matter forever. On 3, taking the remainder modulo 3 first leads to 0. Taking the remainder modulo 2 first leads to 1. Both are fixed by both operations.

```text
3 (B (Rem 2) (Rem 3)) 3  ⇓ 0
3 (B (Rem 3) (Rem 2)) 3  ⇓ 1
```

The leading 3 is a program repeating a round three times. The trailing 3 is the input.

## The exact number of rounds

For $1\le a<b$ write $R_d(x)=d\lfloor x/d\rfloor$, $L=\operatorname{lcm}(a,b)$ and $h=L/b=a/\gcd(a,b)$. One round applies each map once.

$$
(R_a\circ R_b)^h=(R_b\circ R_a)^h=R_L.
$$

The exponent $h$ is the smallest uniform bound for **each** order. All maps here respect translation by $L$, so subtract a multiple of $L$ and work in $[0,L-1]$.

The first application of $R_b$ gives $jb$ with $0\le j<h$. For $1\le j<h$ the value $jb$ cannot be a multiple of $a$, since $L$ is the first common positive multiple. Thus

$$
(j-1)b < jb-a < R_a(jb)<jb.
$$

The next application of $R_b$ therefore lowers the index by exactly one. After at most $h$ applications of $R_b$ we are at zero. This works even if an $R_a$ precedes the first $R_b$. On $L-1$, the first $R_b$ gives $(h-1)b$ in both orders, since $R_a(L-1)=L-a$. The intervening $R_a$ cannot turn a positive index into zero. Both orders require all $h$ rounds on this input.

For 3 and 4 the two trajectories from 11 are

```text
Round     11 → 6 → 3 → 0
Reverse   11 → 8 → 4 → 0
Down 12   11 → 0
```

Each arrow here means one observed operation, possibly many SK contractions. The equality is on natural-number inputs, with outputs compared by their Church readings. It does not add an SK reduction rule or assert equality of raw trees. For a related question about maps of the form $\lfloor \alpha x\rfloor$, see [Lagarias, Murayama and Richman](https://arxiv.org/abs/1611.05513). Their maps omit the final rescaling in $R_d$. We make no priority claim.

## Replay and cost boundary

From `research/` run the following with Python and assertions enabled.

```python
from math import gcd, lcm
from sum_boxes import B, K, RIGHT, TIMES, DIV, abstract, app, numeral, run_number
down = abstract("dx", app(TIMES, "d", app(DIV, "x", "d", K)))
rem = abstract("dx", app(DIV, "x", "d", RIGHT))
for f,a,b,x in ((down,3,4,11),(down,4,3,11),(rem,2,3,3),(rem,3,2,3)):
    op = app(B,(f,numeral(a)),(f,numeral(b)))
    y=x
    for j in (1,2,3):
        y,cost=run_number(app(op,numeral(y)))
        print(a,b,j,y,cost)
    if f==down:
        print('jump',run_number(app(down,numeral(12),numeral(x))))
    else:
        print('direct',run_number(app(numeral(3),op,numeral(x))))
count=0
for b in range(2,33):
    for a in range(1,b):
        L=lcm(a,b)
        k=a//gcd(a,b)
        for d,e in ((a,b),(b,a)):
            for x in range(2*L):
                target=x//L*L
                y=x
                for j in range(k):
                    prev=y
                    y=y//e*e//d*d
                assert y==target
                if x==L-1: assert prev!=target
                count+=1
print(count)
```

The integer loop checks 409,888 combinations of input and order. The SK loop checks the two short trajectories by reading a numeral and supplying a fresh encoding at each boundary. The three steps take 6,009, 4,323 and 3,093 contractions in one order and 6,532, 5,268 and 3,776 in the other. The direct application of `Down 12` takes 6,572. In contrast, the **single unbroken terms** `3 Round 11` and `3 Reverse 11` both exhaust the 500,000-contraction observation limit. Their status under that budget is unknown. The theorem determines the answer independently.

[The engine regression](../native/test_engine.py) also checks the two unbroken observations with larger budgets. In the order $(3,4)$ and $(4,3)$ they reach the free symbol `x` (the reading of zero) after exactly 916,586 and 1,002,421 contractions. Both are still unresolved one step earlier. No numeral is read or re-encoded between rounds.

To try those unbroken terms, append this code to the same run.

```python
from sk_engine import BudgetExhausted
for a,b in ((3,4),(4,3)):
    op = app(B, (down,numeral(a)), (down,numeral(b)))
    for j in (2,3):
        try:
            print(a,b,j,run_number(app(numeral(j),op,numeral(11))))
        except BudgetExhausted as error:
            print(a,b,j,str(error))
```

No general speed claim follows. Computing the least common multiple, checking the input convention, finding the identity and verifying its proof all have costs. The example isolates what happens after the identity is available.

[Research log](../研究日志.md#alternating-rounds)
