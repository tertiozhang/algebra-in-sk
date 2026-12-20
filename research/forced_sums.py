"""What addition facts follow from two prime labels and distribution?"""
from itertools import product
from math import gcd

from clock_bit import K, abstract, app
from sk_engine import reduce_both


def moves(row):
    # Multisets implement commutativity and associativity for free.
    for i, x in enumerate(row):
        for k in (2, 3):
            if x % k == 0:
                yield tuple(sorted(row[:i]+row[i+1:]+(x//k, x-x//k)))
        for j in range(i+1, len(row)):
            if row[j] in (x, 2*x):
                yield tuple(sorted(row[:i]+row[i+1:j]+row[j+1:]+(x+row[j],)))


def proofs(limit):
    for c in range(2, limit+1):
        queue = [(c,)]
        paths = {(c,): [(c,)]}
        for row in queue:
            for nxt in moves(row):
                if nxt not in paths:
                    assert sum(nxt) == c
                    paths[nxt] = [nxt]+paths[row]
                    queue.append(nxt)
                    if len(nxt) == 2 and gcd(*nxt) == 1:
                        yield paths[nxt]


def factors(n):
    out = []
    for p in (2, 3):
        while n % p == 0:
            out.append(p)
            n //= p
    if n > 1:
        out.append(0)  # other
    return tuple(out)

NIL = K
CONS = abstract("ptnc", app("c", "p", "t"))
LABELS = {p: abstract("abc", x) for p, x in zip((2, 3, 0), "abc")}
MISS = abstract("gyn", "n")


def bag(tags, tail=NIL):
    for tag in reversed(tags):
        tail = app(CONS, LABELS[tag], tail)
    return tail


def compile_rules(paths):
    # A trie shares the prefix of 2 and 2·2·2. Only 2 and 3 can occur.
    table = {}
    for path in paths:
        a, b = path[0]
        assert a == 1
        table[factors(b)] = factors(path[-1][0])

    def read(prefix):
        if not any(key[:len(prefix)] == prefix for key in table):
            return K, MISS
        done = MISS
        if prefix in table:
            done = abstract("gyn", ("y", bag(table[prefix], "g")))
        branch = abstract("pt", app("p", read(prefix+(2,)), read(prefix+(3,)), (K, MISS), "t"))
        return abstract("x", app("x", done, branch))

    fallback = app("b", ("r", "a"), (K, (K, MISS)))
    either = abstract("rab", app("a", ("r", "b"), (K, (K, fallback))))
    return either, read(())


def build():
    from analyze import fmt
    paths = list(proofs(18))
    terms = dict(solve=compile_rules(paths), cons=CONS, two=LABELS[2],
                 three=LABELS[3], other=LABELS[0])
    return dict(paths=paths, terms={k: fmt(t).upper() for k, t in terms.items()})


def swap(n):
    a = 1
    for p, q in ((5, 7), (7, 5)):
        while n % p == 0:
            n //= p
            a *= q
    return a*n


def check():
    paths = list(proofs(18))
    assert [path[0] for path in paths] == [(1, 1), (1, 2), (1, 3), (1, 8)]
    assert [len(path)-1 for path in paths] == [1, 1, 3, 5]
    print(*paths, sep="\n")
    term = compile_rules(paths)
    targets = {(): (2,), (2,): (3,), (3,): (2, 2), (2, 2, 2): (3, 3)}
    for x, y in product(range(1, 51), repeat=2):
        assert swap(swap(x)) == x and swap(x*y) == swap(x)*swap(y)
    assert swap(swap(2)+swap(3)) == 7
    costs = []
    for length in range(5):
        for tags in product(LABELS, repeat=length):
            for a, b in (((), tags), (tags, ()), ((2,), tags)):
                call = app(term, bag(a), bag(b), "g", "yes", "no")
                result, steps = reduce_both(call, 5000)
                want = "no"
                key = None if a and b else a+b
                if key in targets:
                    want = ("yes", bag(targets[key], "g"))
                assert result == reduce_both(want, 5000)[0]
                costs.append(steps)
    print("SK cases, peak steps", len(costs), max(costs))


if __name__ == "__main__":
    check()
