"""Replay the first calculation in each lesson of both editions of Book One."""
from itertools import product
from pathlib import Path
import re

from analyze import next_sk
from check_synthesis import upper
from clock_bit import I, K, S, app, occurs
from transfer.terms import step


BOOK = Path(__file__).resolve().parents[1] / "book"


def bind(names, term):
    """Use Lesson 5 without eta. A string binds letters, a sequence binds whole names."""
    for name in reversed(names):
        if term == name:
            term = I
        elif not occurs(name, term):
            term = K, term
        else:
            term = app(S, bind((name,), term[0]), bind((name,), term[1]))
    return term


def cell(u, v):
    return app(S, app(S, I, (K, u)), (K, v))


L, R = K, (S, K)
J = bind("pq", cell(("p", L), ("q", R)))
B = app(S, (K, S), K)
N = cell(R, L)
W = bind("x", cell(L, cell(R, ("x", "x"))))
A = bind("mnfx", app("m", "f", app("n", "f", "x")))
TWO = app(S, B, I)
EIGHT = app(B, TWO, (TWO, TWO))
TURN = bind("p", cell(("p", R), (N, ("p", L))))
NAMES = dict(S=S, K=K, L=L, R=R, I=I, J=J, N=N, B=B, W=W, M=(W, W), A=A, F=TURN)
NAMES.update({"0": (K, I), "1": I, "2": TWO, "4": (TWO, TWO), "8": EIGHT})


def parse(source):
    """Single-letter names, parentheses, pairs and one splice per grouping."""
    tokens = list(reversed(source.replace(" ", "")))

    def expect(symbol):
        if not tokens or tokens.pop() != symbol:
            raise ValueError(f"Expected {symbol} in {source}")

    def atom():
        name = tokens.pop()
        if name == "(":
            result = expr()
            expect(")")
            return result
        if name == "C":
            expect("[")
            left = expr()
            expect(",")
            right = expr()
            expect("]")
            return cell(left, right)
        if name in "abfgmnpquvwxyz":
            return name
        return NAMES[name]

    def application():
        value = atom()
        while tokens and tokens[-1] not in ",])⋆":
            value = value, atom()
        return value

    def expr():
        left = application()
        if tokens and tokens[-1] == "⋆":
            tokens.pop()
            return app(J, left, application())
        return left

    result = expr()
    assert not tokens, source
    return result


def replay(source, target, limit=3000):
    """Stop at the printed target, which can itself contain redexes."""
    term, goal = parse(source), parse(target)
    other = upper(term)
    for n in range(limit + 1):
        if term == goal:
            return n
        if n == limit:
            break
        term, other = next(next_sk(term), None), step(other)
        assert term is not None and upper(term) == other, (source, target, n)
    raise RuntimeError(f"Unknown beyond {limit} steps: {source} to {target}")


def check(block):
    counts = []
    for line in block.splitlines():
        parts = re.split(r" (→\*?) ", line)
        assert len(parts) >= 3, line
        for i in range(1, len(parts), 2):
            n = replay(parts[i - 1], parts[i + 1])
            assert parts[i] == "→*" or n == 1, line
            counts.append(n)
    return counts


def openings():
    paths = [sorted((BOOK / lang).glob("[0-9][0-9]-*.md")) for lang in ("zh", "en")]
    assert len(paths[0]) == 8 and [p.name for p in paths[0]] == [p.name for p in paths[1]]
    for zh, en in zip(*paths):
        blocks = [p.read_text(encoding="utf-8").split("```text\n", 1)[1].split("\n```", 1)[0]
                  for p in (zh, en)]
        assert blocks[0] == blocks[1], zh.name
        print(zh.name, check(blocks[0]))


def state_audit():
    """Compare the proof with all maps and starts on at most five states."""
    minima = {}
    for size in range(1, 6):
        profiles = set()
        for mapping in product(range(size), repeat=size):
            for start in range(size):
                path = []
                state = start
                while state not in path:
                    path.append(state)
                    state = mapping[state]
                tail = path.index(state)
                profiles.add((tail, len(path) - tail))
        assert profiles == {(a, b) for a in range(size) for b in range(1, size - a + 1)}
        for tail, period in profiles:
            # Canonical names record only the order of first visits.
            path = list(range(tail + period))
            while len(path) <= 16:
                path.append(path[-period])
            for n in range(1, 17):
                for m in range(n):
                    if path[m] != path[n]:
                        minima.setdefault((m, n), size)

    for n in range(1, 17):
        for m in range(n):
            d = next(k for k in range(2, n - m + 2) if (n - m) % k)
            assert minima[m, n] == min(m + 2, d)
    print("Pairs through 16:", len(minima), "minimum for 2 and 8:", minima[2, 8])


def main():
    # Recursion must keep a whole name atomic, including shared prefixes.
    assert bind(("left", "left2"), ("left", "left2")) == bind("xy", ("x", "y"))
    assert bind(("var:k",), ("var:k", "k")) == bind("x", ("x", K))
    assert bind(("a0",), ("a0", "a")) == bind("x", ("x", "a"))
    openings()
    # Check the unfolding with a free symbol before putting W in its place.
    replay("W x", "C[L,C[R,x x]]")
    replay("C[L,C[R,x]] R R", "x")
    replay("A m n f x", "m f (n f x)")
    replay("B m n f x", "m (n f) x")
    replay("A 2 0 f x", "f (f x)")
    replay("B 2 0 f x", "x")
    for side in ("L", "R"):
        for count in ("2", "8"):
            replay(f"{count} N {side}", side)
    replay("F p", "C[p R,p L R L]")
    replay("F C[u,v]", "C[v,u R L]")
    cycle = ["LL", "LR", "RR", "RL"]
    for card, following in zip(cycle, cycle[1:] + cycle[:1]):
        replay(f"F C[{card[0]},{card[1]}]", f"C[{following[0]},{following[1]}]")
    print("Two and eight turns:", replay("2 F C[L,L]", "C[R,R]"),
          replay("8 F C[L,L]", "C[L,L]"))
    state_audit()


if __name__ == "__main__":
    main()
