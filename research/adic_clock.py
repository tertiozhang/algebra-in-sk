"""Sample the two phase boundaries of the SK orbit, low digit first."""
from fractions import Fraction
from clock_bit import F, T, RUN, PHASE, cell, normal, reduce_one


def samples(first, stored, count):
    # A passive detector recognizes two exact states. It never drives the SK clock.
    states = {cell(p, stored): p for p in (F, T)}
    term = cell(first, stored), RUN
    observed = 0
    for step in range(81 * count):
        if term[1] == RUN and term[0] in states:
            phase = normal((term[0], PHASE))
            assert phase == states[term[0]]
            yield step, int(phase == T)
            observed += 1
            if observed == count:
                return
        term = reduce_one(term)
    raise AssertionError("missing phase boundary")


def periodic_value(bits):
    # x = block + 2^period * x. Only the low digit comes first.
    if not bits or any(b not in (0, 1) for b in bits):
        raise ValueError("expected a nonempty binary period")
    block = sum(b << i for i, b in enumerate(bits))
    return Fraction(block, 1 - (1 << len(bits)))


def verify(phase):
    stream = list(samples(phase, F, 64))
    assert stream == list(samples(phase, T, 64))
    assert stream[2][0] == 81 and stream[0][1] == stream[2][1]
    period = [b for _, b in stream[:2]]
    value = periodic_value(period)
    residue = 0
    print(f"phase={int(phase == T)}  period (low first)={period}  x={value}")
    for i, (step, b) in enumerate(stream):
        assert b == period[i % 2] and step == 81*(i//2) + stream[i%2][0]
        residue |= b << i
        n = i + 1
        assert (residue*value.denominator - value.numerator) % (1 << n) == 0
        if n in (2, 4, 8, 16):
            print(f"  {n:2} bits   {residue:0{n}b}   {residue}")
    return value


if __name__ == "__main__":
    assert periodic_value([1]) == -1 and periodic_value([0]) == 0
    a, b = verify(F), verify(T)
    assert a == 2*b and a+b == -1
