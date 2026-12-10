# A clock is also a filter

[Try the clocks](https://tertiozhang.github.io/algebra-in-sk/#numbers/clocks) · [Beginner lesson](../book/en/natural-numbers.md#when-do-two-clocks-ring-together) · [Implementation](clock_meet.py)

A schedule is either empty or the set of natural times t satisfying t ≡ a (mod m), with m ≥ 1 and 0 ≤ a < m. Two schedules are equal when they contain exactly the same ticks. This determines a nonempty clock uniquely. Its first two ticks are a and a+m. An SK term represents a clock by handing these parameters a and m to a success handler, or by returning the empty alternative. We read each natural number by applying it to f and x. We make no claim about equality of arbitrary SK programs.

```text
Clock := [amhz] h a m
Never := 0
All   := Clock 0 1

Clock 1 4 h z →* h 1 4
Never h z     →* z
All h z       →* h 0 1
```

The same term K I represents the numeral zero and the empty schedule here. A start of zero is still a successful reading. For example, Clock 0 1 contains every tick.

## A closed operation on schedules

Use [Euclid](euclid.md), [DivMod](number_division.py), [Rem](number_remainder.py), [predecessor P](number_steps.py), addition A and multiplication B. Brackets compile away by [SK abstraction](clock_bit.py).

```text
Delta  := [nab] A (B (P n) a) b
Finish := [hzamluqr] r (K z) (h (A a (B m (Rem (B u q) l))) (B m l))
Use    := [hzamncduv] DivMod c d (Finish h z a m (DivMod n d K) u)
Align  := [hzambn] Euclid m n (Use h z a m n (Delta n a b))
                              (Use h z a m n (Delta n b a))
Open   := [yhzam] y (Align h z a m) z
Meet   := [xyhz] x (Open y h z) z
```

If either schedule is empty, Meet returns the empty alternative. Otherwise let the inputs be Clock a m and Clock b n. The first rings at t = a + mk for k ≥ 0. We need mk ≡ b−a (mod n).

Write d = gcd(m,n) and l = n/d. [The generalized Chinese remainder theorem](https://math.colorado.edu/~kearnes/Teaching/Courses/S26/crt.pdf#page=1) predicts a solution exactly when d divides b−a, with period lcm(m,n). Here is how the term realizes the construction entirely on natural numbers.

1. Euclid selects one of two handlers and passes d,u,v. In the first branch mu−nv = d. In the other nv−mu = d. Thus mu is congruent to d or −d modulo n.
2. Delta n a b = (n−1)a+b represents b−a modulo n. Reversing a and b represents a−b. Align chooses the order to match the sign of mu. Let c be the chosen value. Since d divides n, d divides c exactly when it divides b−a.
3. Use divides c by d. If the remainder is positive, iterating K z returns z. No solution was possible since d divides both m and n. With zero remainder let q = c/d. Both signs now give muq ≡ b−a (mod n). The coefficient v can be discarded.
4. Two solutions for k differ by a multiple of l because m/d and n/d are coprime. Conversely adding l to k preserves the congruence. Hence k₀ = uq mod l is the least nonnegative solution. Finish returns a + mk₀ and ml. The first lies in [0,ml) and the second is lcm(m,n). This includes l = 1.

For (a,m) = (1,4) and (b,n) = (3,6), Euclid returns 6−4 = 2. We use c = 16, q = 8, l = 3, u = 1, so k₀ = 2. The result is Clock 9 12. Changing b to 2 gives c = 11 and a nonzero remainder modulo 2.

## A faithful representation by SK actions

The operation computes set intersection. Thus it respects schedule equality, is commutative, associative and idempotent, has identity All and has absorbing element Never. Including Never is necessary for closure. The clocks for odd and even ticks have no common time.

For any schedule X, let F(X) = Meet X, leaving one input open. Compare these actions on all schedules. The SK combinator B composes them.

```text
B (F X) (F Y) Z →* Meet X (Meet Y Z)
                 ≡ Meet (Meet X Y) Z
F X All          ≡ X
```

The first arrow uses only the composition rule for B, with F expanded. The symbol ≡ denotes equality of schedules. The second line gives a recovery operation. If F X and F Y agree on all inputs, applying each to All proves X ≡ Y. The set of these filters under composition therefore represents the entire meet semilattice without identifying different schedules. The actions take schedules as inputs, so their composition uses B. We do not assert that arbitrary untyped applications of one filter to another implement intersection.

## What was tested

The constructors, algorithm and proofs were chosen by hand. Run `python3 -B research/clock_meet.py`. Clock, Delta, Meet and the reader have 26, 61, 2,719 and 96 S/K leaves. Two normal-order reducers check 121 ordered pairs from the ten clocks of periods 1–4 and Never, six further ordered pairs, and six triples read in both forms. The intermediate result stays in SK. A separate Python oracle lists times within one common period.

Run `node research/check_symbols.js`. It checks the same small carrier, all 24 choices of starts for periods 4 and 6 and the six triples. JavaScript computes the reference answers by enumerating two product periods. The page reads the SK result before illustrating ticks 0–23. A blank finite window alone cannot establish impossibility. Each SK observation has a 500,000-contraction limit. Exceeding it is unknown, distinct from Never. Correctness for arbitrary positive periods follows from the proof above.
