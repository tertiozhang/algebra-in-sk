"""Sound one-sided inverse propagation for word equations on a free input."""
from equation_terms import Free, Unknown


def word(t):
    letters = []
    while isinstance(t,tuple):
        f,t = t
        if not isinstance(f,Unknown):
            return None,None
        letters.append(f.name)
    return (tuple(letters),t) if isinstance(t,Free) else (None,None)


def identities(eqs):
    """Return names forced to act as identity, never forced to BE the SK tree I."""
    pairs = []
    for lhs,rhs in eqs:
        a,x = word(lhs)
        b,y = word(rhs)
        if x is not None and x == y:
            pairs.extend(((a,b),(b,a)))
    from identity_words import simplify

    right,left = set(),set()
    while True:
        before = len(right)+len(left)
        fixed = right & left
        # Word = input constraints can force a whole overlapping block
        # to be the identity. Always keep that block intact until split.
        relators = [a for a,b in pairs if fixed.issuperset(b)]
        reduced = simplify(relators+[(a,) for a in fixed])
        for relator in reduced:
            right.add(relator[0])
            left.add(relator[-1])
        for a,b in pairs:
            active = [x for x in a if x not in fixed]
            if active and right.issuperset(b):
                right.add(active[0])
            if active and left.issuperset(b):
                left.add(active[-1])
        if len(right)+len(left)==before:
            return fixed


def filter_units(eqs,domains,stats,check):
    """A refuted identity rules out all completions. Keep every unknown."""
    fixed = sorted(identities(eqs))
    p = Free("input")
    law = ((Unknown("op"),p),p)
    verdicts = {}
    survivors = 1
    for name in fixed:
        kept = []
        for f in domains[name]:
            if f not in verdicts:
                verdicts[f] = check(law,{"op":f})[0]
            if verdicts[f] != "refuted":
                kept.append(f)
        domains[name] = kept
    for domain in domains.values():
        survivors *= len(domain)
    cut = stats["product"]-survivors
    stats["excluded"] += cut
    stats.update(forced_identities=fixed,unit_cut=cut,unit_tests=len(verdicts),
                 unit_unknown=sum(x=="unknown" for x in verdicts.values()))
    return survivors


def head_loop(t, budget):
    """Return a repeated function prefix and step count, or None (inconclusive).

    Simplifying arguments first can expose a cycle obscured by wrappers.
    Each checkpoint is followed by an actual head contraction.
    """
    from analyze import next_sk
    from equation_holes import rigid, spine
    from paradox import S, K, app
    from synthesize import trace, trim

    seen = {}
    spent = 0
    while spent < budget and trim(t):
        h,args = spine(t)
        if h not in (S,K) or rigid(h,args):
            return None
        tail = len(args)-(3 if h == S else 2)
        # A prior redex gives a proof only if no intervening head step
        # has used any of the arguments originally following that redex.
        seen = {r:k for r,k in seen.items() if k <= tail}
        for i in range(len(args)-1,tail-1,-1):
            path = trace(args[i],min(8,budget-spent))
            spent += len(path)-1
            # Keep a stubborn argument intact. An eight-step probe
            # without an early stop still counts against this check.
            if len(path) <= 8:
                args[i] = path[-1]
            if spent >= budget:
                return None
        r = app(h,*reversed(args[tail:]))
        if not trim(r):
            return None
        if r in seen:
            return r,spent
        seen[r] = tail
        t = app(next(next_sk(r)),*reversed(args[:tail]))
        spent += 1
    return None


def residual_word(eq, fixed):
    (a,x),(b,y) = map(word,eq)
    if x is None or x!=y:
        return None
    a,b = (tuple(t for t in side if t not in fixed) for side in (a,b))
    if a and b:
        return None
    return a or b
