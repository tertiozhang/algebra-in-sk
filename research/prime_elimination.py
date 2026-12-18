"""Find low-degree eliminants by exact linear algebra. Replay them in pure SK."""
import argparse
import ast
from fractions import Fraction
from itertools import combinations_with_replacement
from math import gcd, lcm

from prime_rigidity import A, B, T
from sk_polynomial import check_identity, check_rows


def accumulate(out, p, c=1):
    for k,v in p.items():
        a = out.get(k,0)+c*v
        if a:
            out[k] = a
        else:
            out.pop(k,None)
    return out


def multiply(p, q):
    out = {}
    for a,x in p.items():
        for b,y in q.items():
            accumulate(out, {tuple(sorted(a+b)): x*y})
    return out


def expand(expr):
    """A host-side search model. The SK checker parses its own inputs."""
    def visit(node):
        if isinstance(node,ast.Name):
            return {(node.id,):1}
        if isinstance(node,ast.Constant) and type(node.value) is int:
            return {():node.value} if node.value else {}
        if isinstance(node,ast.BinOp):
            a,b = visit(node.left),visit(node.right)
            if isinstance(node.op,ast.Mult):
                return multiply(a,b)
            if isinstance(node.op,(ast.Add,ast.Sub)):
                return accumulate(a,b,1 if isinstance(node.op,ast.Add) else -1)
        raise ValueError(expr)
    return visit(ast.parse(expr,mode="eval").body)


def degree(p):
    return max(map(len,p))


def monomials(names, bound):
    for d in range(bound+1):
        yield from combinations_with_replacement(sorted(names),d)


def primitive(v):
    den = lcm(*(a.denominator for a in v.values()))
    scaled = {k:int(den*a) for k,a in v.items()}
    divisor = gcd(*scaled.values())
    return {k:a//divisor for k,a in scaled.items()}


def search(equations, eliminate, factor, bound):
    """Generate a basis of projected dependencies with a nonzero conclusion."""
    polys = [expand(e) for e in equations]
    names = {v for p in polys for m in p for v in m}
    kept = names-set(eliminate)
    if not kept or not set(eliminate)<=names:
        raise ValueError("choose variables to eliminate and to retain")
    pivots, answers = {}, []
    count = 0
    # Put target columns last. Dependencies in the premises alone vanish
    # under projection. A new target dependency introduces a fresh monomial.
    for i,p in enumerate(polys+[expand(factor)]):
        target = i==len(polys)
        for m in monomials(kept if target else names, bound-degree(p)):
            count += 1
            col = multiply(p, {m:-1 if target else 1})
            witness = {(i,m):1}
            while col:
                k = max(col,key=lambda u:(len(u),u))
                if k not in pivots:
                    pivots[k] = col,witness
                    break
                base,steps = pivots[k]
                c = -Fraction(col[k],base[k])
                accumulate(col,base,c)
                accumulate(witness,steps,c)
            else:
                if target:
                    cert = primitive(witness)
                    answers.append(tuple({m:c for (j,m),c in cert.items() if j==h}
                                         for h in range(i+1)))
    return count,len(pivots),answers


EQUATIONS = A, B, T
REMOVE = ("x","dx")


def show(p):
    # Emit only names, 0, 1 and the three operations supported by SK.
    terms = []
    for m,c in sorted(p.items(),key=lambda t:(-len(t[0]),t[0])):
        expr = "*".join(m) or "1"
        for _ in range(abs(c)):
            terms.append(("+" if c>0 else "-")+expr)
    s = "".join(terms)
    return "("+(s[1:] if s.startswith("+") else "0"+s)+")"


def divide_linear(poly,name,a):
    """Exact division by name-a, or None."""
    if not poly:
        raise ValueError("cannot strip factors from zero")
    q, r = {}, poly.copy()
    while r:
        m = max(r,key=lambda t:t.count(name))
        if name not in m:
            return None
        c = r.pop(m)
        j = m.index(name)
        key = m[:j]+m[j+1:]
        accumulate(q,{key:c})
        accumulate(r,{key:a*c})
    return q


def split(poly):
    """Peel off simple factors in single symbols. No polynomial factoring library."""
    if not poly:
        raise ValueError("zero polynomial")
    factors = []
    for name in sorted({v for m in poly for v in m}):
        for a in (0,1,-1):
            while (q:=divide_linear(poly,name,a)) is not None:
                factors.append((name,a))
                poly = q
    return factors,poly


def formula(cert,target):
    lhs = "+".join(show(q)+"*("+p+")" for q,p in zip(cert,EQUATIONS))
    return lhs,show(cert[-1])+"*("+target+")"


def discover():
    for bound in range(2,6):
        columns,rank,answers = search(EQUATIONS,REMOVE,"1",bound)
        print("Degree",bound,columns,rank,len(answers))
        if answers:
            break
    assert bound==5 and len(answers)==1
    raw = answers[0]
    factors,target = split(raw[-1])
    print("Factors",factors,show(target))
    # Ask for any affine multiplier, using all six names.
    columns,rank,answers = search(EQUATIONS,(),show(target),degree(target)+1)
    print("Multiplier search",columns,rank,len(answers))
    assert len(answers)==1
    print("Multipliers",list(map(show,answers[0])))
    return raw, factors, target, answers[0]


def audit(whole=False):
    raw, factors, target, compact = discover()
    # Only now compare with the separately derived formula.
    from prime_rigidity import G
    assert factors == [("l",0),("l",1)]
    assert show(compact[-1])=="(x+1)"
    assert check_identity(show(target),f"0-({G})")[0]
    assert check_identity(show(raw[-1]),"l*(l-1)*"+show(target))[0]
    for cert,h in ((raw,"1"),(compact,show(target))):
        lhs,rhs = formula(cert,h)
        assert expand(lhs)==expand(rhs)
        ok,costs = check_rows(lhs,rhs)
        assert ok and len(costs)==57
        print("Closed polynomial input, signed rows",len(costs)-1,
              "steps including end",sum(costs),"largest call",max(costs))
        if whole:
            valid, cost = check_identity(lhs,rhs)
            assert valid
            print('Whole identity',cost)
        for i in range(len(cert)):
            wrong = list(cert)
            wrong[i] = accumulate(cert[i].copy(),{():1})
            assert not check_rows(*formula(wrong,h))[0]
    # Omit each premise in turn. The same target with the same budget
    # should no longer be reachable, even with an arbitrary affine factor.
    for i in range(len(EQUATIONS)):
        equations = EQUATIONS[:i]+EQUATIONS[i+1:]
        assert not search(equations,(),show(target),4)[2]
    # A fresh system with different variables. No extra factor is needed.
    _,_,answers = search(("y-x*x","z-y*x"),("y",),"1",3)
    assert len(answers)==1
    assert check_identity(show(answers[0][-1]),"x*x*x-z")[0] or \
           check_identity(show(answers[0][-1]),"z-x*x*x")[0]


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--whole",action="store_true",
                        help="also replay each entire identity (use SK_ENGINE=python)")
    audit(parser.parse_args().whole)
