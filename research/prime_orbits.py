"""Decide infinitely many matches of two polynomial prime supports."""
from collections import deque
from dataclasses import dataclass
from math import gcd, lcm, prod

from prime_crosscheck import factors
from prime_polynomials import (ONE, common, integral, plus, quotient, scale,
                               squarefree, times, value)


@dataclass
class Machine:
    # line=None reads the input by +1. Otherwise read prime factors of a*t+b.
    line: tuple | None
    modulus: int
    alphabet: tuple
    edges: dict
    finals: frozenset
    witness: tuple | None   # (prefix, nonempty loop), both over the alphabet

    @property
    def start(self):
        return 0 if self.line is None else 1 % self.modulus

    def read(self, word, start=None):
        x = self.start if start is None else start
        for symbol in word:
            x = self.edges[x][self.alphabet.index(symbol)]
        return x

    def infinite(self):
        return self.witness is not None


def local(p, q, den, primes, t):
    x, y = value(p,t), value(q,t)
    if x%den or y%den:
        return False
    return all((x//den%r == 0) == (y//den%r == 0) for r in primes)


def path(parent, x):
    word = []
    while parent[x] is not None:
        x, r = parent[x]
        word.append(r)
    return tuple(reversed(word))


def reachable(a, b, mod, alphabet, accept, budget):
    m = a*mod
    start = 1 % m
    parent = {start: None}
    todo = deque([start])
    edges, finals, witness = {}, set(), None
    while todo:
        if len(parent) > budget:
            raise RuntimeError("state budget exhausted, unknown")
        x = todo.popleft()
        edges[x] = tuple(x*r % m for r in alphabet)
        for r,y in zip(alphabet, edges[x]):
            if y not in parent:
                parent[y] = x,r
                todo.append(y)
        t, rem = divmod(x-b, a)
        if rem or not accept(t):
            continue
        finals.add(x)
        if witness is None:
            for r in alphabet:
                modulus = m//gcd(x,m)
                if gcd(r,modulus) != 1:
                    continue
                # A return power exists. Bound its computation as well.
                y = x
                for count in range(1, budget+1):
                    y = y*r % m
                    if y == x:
                        break
                else:
                    raise RuntimeError("loop budget exhausted, unknown")
                witness = path(parent,x), (r,)*count
                break
    return Machine((b,a), m, alphabet, edges, frozenset(finals), witness)


def decide(p, q, den=1, budget=50000):
    """Infinitely many positive t with equal supports of p(t)/den and q(t)/den?

    Require nonzero integers. None means finite by the two-root theorem.
    Otherwise return the complete eventual machine, possibly with no cycle
    at an accepting state. Budget exhaustion raises, never rejects.
    """
    p, q = integral(p), integral(q)
    if not p or not q or type(den) is not int or den < 1:
        raise ValueError("nonzero integer polynomials and positive denominator")
    h, j = squarefree(p), squarefree(q)
    g = common(h,j)
    u, v = quotient(h,g), quotient(j,g)
    if len(u)+len(v) > 3:
        return None
    exceptions = tuple(factors(den*gcd(*p)*gcd(*q)))
    mod = den*prod(exceptions)

    def accept(t):
        return local(p, q, den, exceptions, t)

    if u == v == ONE:
        if mod > budget:
            raise RuntimeError("period budget exhausted, unknown")
        good = frozenset(t for t in range(mod) if accept(t))
        witness = (("+",)*min(good), ("+",)*mod) if good else None
        edges = {t: ((t+1)%mod,) for t in range(mod)}
        return Machine(None, mod, ("+",), edges, good, witness)

    (b,a), opposite = (u,q) if v == ONE else (v,p)
    n = sum(c*(-b)**i*a**(len(opposite)-1-i) for i,c in enumerate(opposite))
    assert n != 0
    alphabet = tuple(r for r in factors(abs(n)) if a%r)
    return reachable(a, b, mod, alphabet, accept, budget)


def pair(p, q, budget=50000):
    """Compare the products of neighbors for x/d and y/e."""
    (x,d), (y,e) = p,q
    if d <= 0 or e <= 0:
        raise ValueError("positive denominators required")
    h = lcm(d,e)

    def make(u,j):
        return scale(times(u, plus(u,(j,))), (h//j)**2)

    return decide(make(x,d), make(y,e), h*h, budget)


def minimize(machine):
    """Partition by acceptance and all one-step successor blocks."""
    states = tuple(machine.edges)
    blocks = {x: int(x in machine.finals) for x in states}
    while True:
        names = {}
        refined = {}
        for x in states:
            key = blocks[x], tuple(blocks[y] for y in machine.edges[x])
            refined[x] = names.setdefault(key,len(names))
        if refined == blocks:
            return blocks
        blocks = refined


def replay(machine):
    """Independent longest-path bound on accepted words. No gcd cycle test."""
    assert machine.start in machine.edges
    reached = {machine.start}
    seen = set()
    for _ in range(len(machine.edges)):
        seen.update(reached)
        reached = {y for x in reached for y in machine.edges[x]}
    assert seen == set(machine.edges)
    # All lengths N to 2N-1 together suffice for a graph with N states.
    for _ in range(len(machine.edges)):
        if reached & machine.finals:
            return True
        reached = {y for x in reached for y in machine.edges[x]}
    return False


def audit():
    from itertools import product
    from prime_reverse import names
    from prime_polynomials import T

    # Independently check decisions, including empty alphabets and cases
    # where a single accepted input cannot be repeated.
    tests = periodic = linear = infinite = 0
    for a,b,c,d,e in product((1,2,3),range(-3,4),range(1,5),range(1,5),(1,2)):
        if gcd(a,b)!=1:
            continue
        p = scale(times(T,(b,a)),c)
        for q in (scale(T,d),scale(times(T,(b,a)),d)):
            m = decide(p,q,e)
            assert m is not None
            assert m.infinite() == replay(m)
            infinite += m.infinite()
            if m.infinite():
                word, cycle = m.witness
                x = m.read(word)
                assert x in m.finals and cycle and m.read(cycle,x)==x
            periodic += m.line is None
            linear += m.line is not None
            for t in range(5,61):
                x,y = value(p,t),value(q,t)
                assert x*y
                target = x%e==y%e==0 and names(x//e)==names(y//e)
                if m.line is None:
                    result = t%m.modulus in m.finals
                else:
                    z = value(m.line,t)
                    assert z>0
                    result = names(z) <= set(m.alphabet) and z%m.modulus in m.finals
                assert result == target
                tests += 1
    print(periodic, "periodic,",linear,"single root,",infinite,
          "infinite cases,",tests,"direct checks")

    assert decide((1,0,1),ONE) is None
    once = decide(T,ONE)
    assert once.start in once.finals and not once.infinite()
    for p,q in ((T,T), (T,times(T,(6,1)))):
        try:
            decide(p,q,2,budget=1)
        except RuntimeError:
            continue
        raise AssertionError("budget exhaustion must stay unknown")

    # A one-root match restricted to t=5n+1.
    m = pair(((-2,5,25),2), ((0,10,25),1))
    blocks = minimize(m)
    assert len(m.edges)==80 and len(set(blocks.values()))==4
    for i,j in product(range(10), repeat=2):
        assert (m.read((2,)*i+(3,)*j) in m.finals) == ((i-j)%4==2)
    print("80 residues, 4 behavioral states, prefix and cycle", m.witness)


if __name__ == "__main__":
    audit()
