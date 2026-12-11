"""Pick's theorem as measurements of an edge walk, and the role of topology."""
from itertools import combinations, product
from math import gcd

from analyze import fmt
from clock_bit import abstract
from harmonic import HALF
from natural_numbers import B, I, K, PLUS, app, numeral
from number_steps import P, ZERO
from partitions import number, reduce_both
from rational_paths import PAIR
from strong_divisibility import GCD

# A walk takes an edge operation and an initial value. Closing uses the first vertex.
END = abstract("apfz", app("f", "p", "a", "z"))
VIA = abstract("qhapfz", app("f", "p", "q", app("h", "a", "q", "f", "z")))
LOOP = abstract("ahfz", app("h", "a", "a", "f", "z"))
JOIN = abstract("uvfz", app("u", "f", app("v", "f", "z")))
DIST = abstract("ab", app(PLUS, app("a", P, "b"), app("b", P, "a")))


def edge(measure):
    end_point = abstract("cd", app(PLUS, measure, "z"))
    start_point = abstract("ab", ("q", end_point))
    return abstract("pqz", ("p", start_point))


POS = edge(app(B, "a", "d"))
NEG = edge(app(B, "b", "c"))
RIM = edge(app(GCD, app(DIST, "a", "c"), app(DIST, "b", "d")))
READ = abstract("wf", app("f", app(DIST, app("w", POS, ZERO), app("w", NEG, ZERO)),
                          app("w", RIM, ZERO)))
# For positive scale n: 2I = n² D + 2 - (n B + 2h), where D is twice the area.
two = numeral(2)
available = app(PLUS, app(B, "n", app(B, "n", "d")), two)
deduct = app(PLUS, app(B, "n", "b"), app(B, two, "h"))
INSIDE = abstract("hdbn", (HALF, app(deduct, P, available)))
TOTAL = abstract("hdbn", app(PLUS, app(B, "n", "b"), app(INSIDE, "h", "d", "b", "n")))

BEND = abstract("abc", app(app(B, two, "b"), P, app(PLUS, "a", "c")))

TRIANGLE = (((0,0), (3,0), (0,2)),)
SLANT = (((0,0), (2,1), (1,2)),)
NOTCH = (((0,0), (3,0), (3,1), (1,1), (1,3), (0,3)),)
STRIP = (((0,0), (7,0), (7,1), (0,1)),)
FRAME = (((0,0), (3,0), (3,3), (0,3)), ((1,1), (1,2), (2,2), (2,1)))
EAR = (((0,0), (4,0), (4,2), (1,2), (0,3)),)
EXAMPLES = (("Right triangle", TRIANGLE), ("Slanted triangle", SLANT),
            ("L-shaped region", NOTCH), ("Narrow rectangle", STRIP), ("Square frame", FRAME),
            ("Pentagon with a triangular ear", EAR))


def edges(ring):
    return zip(ring, ring[1:]+ring[:1])


def measures(rings):
    signed = boundary = 0
    for ring in rings:
        for (a,b),(c,d) in edges(ring):
            signed += a*d-b*c
            boundary += gcd(abs(a-c),abs(b-d))
    return abs(signed), boundary


def point(p):
    return app(PAIR, *(numeral(n) for n in p))


def walk(rings):
    paths = []
    for ring in rings:
        path = END
        for vertex in reversed(ring[1:]):
            path = app(VIA, point(vertex), path)
        paths.append(app(LOOP, point(ring[0]), path))
    result = paths[0]
    for path in paths[1:]:
        result = app(JOIN, result, path)
    return result


def lattice_counts(rings, n):
    """Direct integer ray-crossing test, with an explicit segment-boundary test."""
    scaled = [[(n*x,n*y) for x,y in ring] for ring in rings]
    segments = [edge for ring in scaled for edge in edges(ring)]
    xs, ys = zip(*(v for ring in scaled for v in ring))
    inside = rim = 0
    for x,y in product(range(min(xs),max(xs)+1),range(min(ys),max(ys)+1)):
        crossed = False
        for (a,b),(c,d) in segments:
            cross = (c-a)*(y-b)-(d-b)*(x-a)
            if cross == 0 and min(a,c)<=x<=max(a,c) and min(b,d)<=y<=max(b,d):
                rim += 1
                break
            if (b>y) != (d>y) and (cross>0) == (d>b):
                crossed = not crossed
        else:
            inside += crossed
    return inside, rim


def audit_shapes():
    grid = tuple(product(range(5), repeat=2))
    triangles = 0
    def check(rings, scales):
        d,b = measures(rings)
        chi = 2-len(rings)
        counts = []
        for n in scales:
            i,r = lattice_counts(rings,n)
            assert r == n*b and 2*i == n*n*d-n*b+2*chi
            counts.append(i+r)
        assert counts[2]-2*counts[1]+counts[0] == d
    for tri in combinations(grid,3):
        if measures((tri,))[0]:
            check((tri,), (1,2,3))
            triangles += 1
    for _, rings in EXAMPLES:
        for shape in (rings, tuple(tuple(reversed(row)) for row in rings),
                      tuple(tuple((x-7,y+3) for x,y in row) for row in rings)):
            check(shape, range(1,6))
    two_holes = (((0,0),(5,0),(5,3),(0,3)), FRAME[1], tuple((x+2,y) for x,y in FRAME[1]))
    check(two_holes, range(1,5))
    assert lattice_counts(STRIP,1) == lattice_counts(FRAME,1) == (0,16)
    assert measures(STRIP)[0] == 14 and measures(FRAME)[0] == 16
    assert [sum(lattice_counts(EAR,n)) for n in (1,2,3)] == [16,48,97]
    assert [sum(lattice_counts(FRAME,n)) for n in (1,2,3)] == [16,48,96]
    print("Nondegenerate triangles at three scales:", triangles)
    for label, rings in EXAMPLES:
        print(label, "double area / boundary / first three closed counts:", *measures(rings),
              [sum(lattice_counts(rings,n)) for n in (1,2,3)])


def audit_reeve():
    for h in range(1,33):
        for n, expected in ((1,4), (2,h+9)):
            # In nT: x,y >= z/h, x+y <= n+z/h, 0 <= z <= nh.
            found = sum(h*x>=z and h*y>=z and h*(x+y)<=n*h+z
                        for x,y,z in product(range(n+1),range(n+1),range(n*h+1)))
            assert found == expected
    print("Reeve tetrahedra checked at two scales:", 32)


def read(t):
    out, steps = reduce_both(app(t,"f","x"))
    return number(out), steps


def audit_sk():
    costs = []
    for label, rings in EXAMPLES:
        w = walk(rings)
        d,b = measures(rings)
        for select, expected in ((K,d), (ZERO,b)):
            value, steps = read(app(READ,w,select))
            assert value == expected, (label,value,expected)
            costs.append(steps)
        for n in (1,2,3):
            i,r = lattice_counts(rings,n)
            for op, expected in ((INSIDE,i),(TOTAL,i+r)):
                value, steps = read(app(op, *(numeral(x) for x in (len(rings)-1,d,b,n))))
                assert value == expected
                costs.append(steps)
        totals = [sum(lattice_counts(rings,n)) for n in (1,2,3)]
        value, steps = read(app(BEND, *(numeral(v) for v in totals)))
        assert value == d
        costs.append(steps)
    # Compose the geometric and arithmetic terms without reading their intermediate values.
    unit = walk((((0,0),(1,0),(0,1)),))
    sample = abstract("db", app(TOTAL, ZERO, "d", "b", two))
    value, steps = read(app(READ,unit,sample))
    assert value == 6
    costs.append(steps)
    print("Two-reducer observations and maximum steps:", len(costs), max(costs))


def build():
    ops = dict(end=END, via=VIA, loop=LOOP, join=JOIN, read=READ, inside=INSIDE, total=TOTAL, bend=BEND)
    return dict(terms={k:fmt(t).upper() for k,t in ops.items()},
                examples=[dict(label=label,rings=rings) for label,rings in EXAMPLES])


if __name__ == "__main__":
    audit_shapes()
    audit_reeve()
    audit_sk()
