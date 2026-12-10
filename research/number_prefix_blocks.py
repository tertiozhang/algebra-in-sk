"""Minimum prefix difference for (z b) c without expanding the b^n entries."""
from dataclasses import dataclass
from itertools import accumulate, product

from natural_numbers import B, I, NEXT, PLUS, app, numeral
from number_nested import TWO
from number_prefixes import minimum, witness as explicit_witness
from number_profiles import combine, stream, weighted
from number_towers import cutoff, towers
from transfer.terms import size


@dataclass(frozen=True)
class Stop:
    # If relative, the exact minimum is the full-read difference plus offset.
    # This form is only used after proving that the minimum is strictly negative.
    relative: bool
    offset: int
    recipe: tuple
    scanned: int

    @property
    def loss(self):
        return self.relative or self.offset < 0

    def expand(self, delta, b, c, limit=100000):
        """Decode a small certificate for tests only. Digits start at the units."""
        m = b**len(delta)
        if m > limit:
            raise OverflowError("Certificate too large to display")
        digits = []
        for cmd, arg in self.recipe:
            if cmd == "repeat":
                digits *= arg
            elif cmd == "append":
                digits.extend(arg)
            else:
                assert cmd == "fill"
                digits.extend([arg]*(m-len(digits)))
        assert len(digits) == m
        cost = self.offset
        if self.relative:
            # Full cost of each inner position's copies, a geometric sum.
            numerator = c**m-1
            cost += sum(x*(numerator//(c**(b**(len(delta)-i))-1))
                        for i, x in enumerate(delta))
        return cost, weighted(digits, c)+1


def compressed(delta, b, c):
    """Return an exact symbolic minimum and the earliest stop attaining it."""
    assert delta and b >= 2 and c >= 2
    start = weighted(delta, b)
    bound = max(abs(start), sum(map(abs, delta)))
    levels = [0, *accumulate(reversed(delta[1:]))]
    recipe = [("append", (0,))]
    length = 1
    carry = negative = positive = scanned = 0
    for edge in levels:
        # The second copy starts by reading the connector at position length.
        if c*carry + edge == 0:
            if recipe[-1][0] == "repeat":
                recipe[-1] = "repeat", recipe[-1][1]*b
            else:
                recipe.append(("repeat", b))
            negative *= b
            positive *= b
        else:
            digits = []
            for r in range(length, length*b):
                x, level = r, 0
                while x % b == 0:
                    x //= b
                    level += 1
                carry = c*carry + levels[level]
                scanned += 1
                digits.append(c-1 if carry < 0 else 0)
                negative += min(0, carry)
                positive += max(0, carry)
                if abs(carry) > bound:
                    recipe.extend([("append", tuple(digits)), ("fill", digits[-1])])
                    if carry < 0:
                        return Stop(True, -(c-1)*positive, tuple(recipe), scanned)
                    return Stop(False, start+(c-1)*negative, tuple(recipe), scanned)
            recipe.append(("append", tuple(digits)))
        length *= b
    return Stop(False, start+(c-1)*negative, tuple(recipe), scanned)


def safe(delta, limit=100000):
    """All positive arithmetic contexts, at any stop. Only earlier layers expand."""
    if min(accumulate(delta)) < 0:
        return False
    last = next((x for x in reversed(delta) if x), 0)
    if last <= 0:
        return last == 0
    for bases in towers(cutoff(delta)):
        if len(bases) < 2:
            if bases and minimum(delta, bases)[0] < 0:
                return False
            continue
        row = delta
        for b in bases[:-2]:
            if len(row) >= limit.bit_length() or b**len(row) > limit:
                raise OverflowError("Unknown: earlier profile exceeds limit")
            row = combine(None, row, (0,)*b)
        if compressed(row, *bases[-2:]).loss:
            return False
    return True


def examples():
    three = numeral(3)
    j3 = I, (I, I)
    j4 = I, j3
    j6 = I, (I, j4)
    tail = app(PLUS, app(B, I, j3), (I, (I, (TWO, I))))
    x = app(PLUS, app(B, I, j6), app(PLUS, (three, I), app(B, I, app(B, I, I))))
    y = app(PLUS, (I, (TWO, (I, (TWO, I)))), tail)
    z = app(PLUS, (three, j4), tail)
    return x, y, z


def check_terms():
    triple = examples()
    assert all(size(t) == 84 for t in triple)
    assert [tuple(stream(t)) for t in triple] == [(31, 31, 14), (48, 25, 15), (49, 25, 15)]
    for p in (0, 1):
        terms = [(NEXT, t) if p else t for t in triple]
        rows = [list(accumulate(stream(app(t, TWO, TWO), 1200000))) for t in terms]
        assert all(len(row) == 2**(2**(3+p)) for row in rows)
        for i, a in enumerate((17, 18), 1):
            delta = (0,)*p + (a, -6, 1)
            cost, stop = compressed(delta, 2, 2).expand(delta, 2, 2)
            assert (cost, stop) == ((-3*2**p, (16*len(rows[0])+1)//17) if a == 17
                                    else (10*2**p-12, 241))
            assert min((v-u, k) for k, (u, v) in enumerate(zip(rows[0], rows[i]), 1)) == (cost, stop)
            assert safe(delta) == (a == 18 and p == 1)
            print("successors, a, stop, costs", p, a, stop, rows[0][stop-1], rows[i][stop-1])
        assert tuple(row[-1] for row in rows) == ((1171414, 1171414, 1171671) if p
                                                  else (4556, 4556, 4557))


def audit():
    tests = relative = 0
    for n in range(1, 6):
        for delta in product((-3, -1, 0, 2, 5), repeat=n):
            assert safe(delta) == (explicit_witness(delta) is None)
            for b, c in product((2, 3, 4), (2, 3, 5)):
                result = compressed(delta, b, c)
                expected = minimum(delta, (b, c))
                assert result.expand(delta, b, c) == expected
                assert result.loss == (expected[0] < 0)
                cap = max(abs(weighted(delta, b)), sum(map(abs, delta)))
                assert result.scanned <= 3*((2*cap).bit_length()+1)
                relative += result.relative
                tests += 1
    assert (tests, relative) == (35145, 17359)
    print("explicit comparisons, relative forms", tests, relative)
    check_terms()
    delta = (0,)*1021 + (17, -6, 1)
    assert cutoff(delta) == 6
    assert [w for w in towers(6) if len(w) > 1] == [(2, 2)]
    assert all(minimum(delta, w)[0] >= 0 for w in towers(6) if len(w) < 2)
    result = compressed(delta, 2, 2)
    assert result.loss and not result.relative and result.offset == -3*2**1021
    assert result.recipe == compressed((17, -6, 1), 2, 2).recipe + (("repeat", 2**1021),)
    neighbor = (0,)*1021 + (18, -6, 1)
    assert not safe(delta) and safe(neighbor)
    assert compressed(neighbor, 2, 2).offset == 10*2**1021-12
    try:
        safe((400, -27, 1), limit=7)
    except OverflowError:
        pass
    else:
        raise AssertionError("A third layer beyond the limit must remain unknown")
    assert safe((400, -27, 1)) == (explicit_witness((400, -27, 1)) is None)
    print("large case", result.scanned, "explicit entries,", len(result.recipe), "instructions")
    for sign in (-1, 1):
        d = (0,)*1023 + (sign,)
        r = compressed(d, 2, 2)
        assert r.loss == (sign < 0) and r.scanned < 1100
    try:
        minimum(delta, (2, 2))
    except OverflowError:
        pass
    else:
        raise AssertionError("Expected the explicit method to exceed its size limit")


if __name__ == "__main__":
    audit()
