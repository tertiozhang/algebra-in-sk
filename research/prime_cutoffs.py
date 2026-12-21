"""Simultaneous local coordinates for divisor sums with a prime cutoff."""
from itertools import product
from math import lcm
from analyze import fmt
from divisor_chains import compile_map
from divisor_lamps import encode, observe


def least(n):
    return next(i for i in range(2,n+1) if n%i==0)


def columns(n, m, inverse=False):
    """Column j represents the image of the row supported only at j."""
    a = [None]+[least(j) for j in range(2,n+1)]
    cols = [{1:1}] if n else []
    for j in range(2,n+1):
        p = a[j-1]
        if inverse:
            q = next((v for v in range(p+1,n+1) if a[v-1]==v), n+1)
            # (X_p - X_q) / (1 + X_p)
            factors = {}
            t,sign = 1,1
            while t*p<=n:
                factors[t*p] = sign
                if t*q<=n:
                    factors[t*q] = -sign
                t *= p
                sign = -sign
        else:
            factors = {i:1 for i in range(p,n+1) if a[i-1]>=p}
        col = {}
        for u,x in cols[j//p-1].items():
            for v,y in factors.items():
                if u*v<=n:
                    col[u*v] = (col.get(u*v,0)+x*y)%m
        cols.append({i:x for i,x in col.items() if x})
    return cols


def apply(cols, x, m):
    y = [0]*len(x)
    for v,col in zip(x,cols):
        for j,w in col.items():
            y[j-1] = (y[j-1]+v*w)%m
    return tuple(y)


def period(n, m):
    r = sum(least(i)==i for i in range(2,n+1))
    ans = 1
    if r<2:
        return ans
    while m>1:
        p = least(m)
        t = 1
        while m%p==0:
            m //= p
            t *= p
        u = r-1
        while u>=p:
            t *= p
            u //= p
        ans *= t
    return ans


def maps(n):
    return tuple(compile_map(columns(n,2,inv)) for inv in (True,False))


def local(n,p):
    return compile_map([{i,i*p} for i in range(1,n+1)])


def build():
    enc,dec = maps(16)
    return {k:fmt(t).upper() for k,t in
            [("encode",enc),("decode",dec),("3",local(16,3)),("5",local(16,5))]}

def sweep(x,p,m):
    return tuple(sum(x[j//t-1] for t in range(1,j+1)
                     if j%t==0 and (t==1 or least(t)>=p))%m
                 for j in range(1,len(x)+1))


def check():
    assert all(sum(least(j)==j for j in range(2,3*p+1)) >=
               2*sum(least(j)==j for j in range(2,p+1))
               for p in range(3,500) if least(p)==p)
    cases = peak = calls = 0
    for n in range(1,31):
        for m in range(2,13):
            a,b = columns(n,m,True),columns(n,m)
            # A witness for the full period, plus verification on every basis row.
            for j in range(n):
                x = tuple(int(i==j) for i in range(n))
                y = apply(a,x,m)
                assert apply(b,y,m)==x
                for p in range(2,n+1):
                    if least(p)==p:
                        z = tuple((v+(y[i//p-1] if i%p==0 else 0))%m
                                  for i,v in enumerate(y,1))
                        assert apply(b,z,m)==sweep(x,p,m)
                y = apply(b,x,m)
                t = 1
                while y!=x and t<period(n,m):
                    y = apply(b,y,m)
                    t += 1
                assert y==x
                if j==1:
                    assert t==period(n,m)
            cases += 1
    for n in (3,4,5,6,8,16):
        a,b = maps(n)
        samples = (product((0,1),repeat=n) if n<=6 else
                   [tuple(int(i==j) for i in range(n)) for j in range(n)]
                   + [(1,)*n,tuple(int(i%3==0) for i in range(n))])
        ops = {p:local(n,p) for p in range(2,n+1) if least(p)==p}
        for x in samples:
            start = a, encode(x)
            for p,op in ops.items():
                result,cost = observe((b,(op,start)))
                assert result==sweep(x,p,2)
                peak = max(peak,cost)
                calls += 1
    print("period cases, SK calls, peak", cases, calls, peak)


if __name__ == "__main__":
    check()
