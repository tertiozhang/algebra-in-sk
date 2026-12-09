"""From independent coordinates to all self-maps by serial composition."""
from collections import Counter
from itertools import product

from clock_bit import F, T, NOT, abstract, app, leaves
from first_last import PAIR, normalize
from folds import shortest
from merge_cost import gates


def check():
    swap, twist, merge, _ = gates(2)
    base = dict(s=swap, t=twist, e=merge, d=(0, 0, 3, 3))
    targets = set(product(range(4), repeat=4))
    assert len(shortest(base)) == 36
    sizes = Counter(len(shortest(dict(base, g=f))) for f in targets)
    print("closure sizes for all single additions:", sorted(sizes.items()))
    assert sum(sizes.values()) == 256 and max(sizes) == 180
    flip = (0, 1, 3, 2)
    reset = (0, 1, 2, 2)
    assert len(shortest(dict(base, r=flip))) == 64
    assert len(shortest(dict(base, m=reset))) == 180
    assert shortest(dict(base, r=flip, m=reset)).keys() == targets
    # The two old, irreversible operations are redundant once both gates exist.
    assert shortest(dict(s=swap, t=twist, r=flip, m=reset)).keys() == targets
    print("flip, reset, together:", 64, 180, len(targets))
    return flip, reset


def check_sk(actions):
    points = [normalize(app(PAIR, u, v)) for u, v in product((F, T), repeat=2)]
    assert len(set(points)) == 4
    a, b = ("p", T), ("p", F)
    for chosen, action in zip(((NOT, b), F), actions):
        program = abstract("p", app(PAIR, a, app(a, chosen, b)))
        assert leaves(program) > 0
        for point, target in zip(points, action):
            assert normalize(app(program, point)) == points[target]
    print("two conditional SK gates on four points verified")


if __name__ == "__main__":
    check_sk(check())
