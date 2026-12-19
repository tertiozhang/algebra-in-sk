"""Bound the largest denominator in three-term representations of 4/p."""
from math import gcd, isqrt

from analyze import fmt
from clock_bit import abstract
from euclid import decode
from natural_numbers import I, NEXT, PLUS, TIMES, app, numeral
from prime_cover import small_primes
from sk_engine import reduce_both


# a=u+1, b=v+1. Expand 4ab-a-b as 4uv+3(u+v)+2.
def add(x,y):
    return app(PLUS,x,y)


def mul(x,y):
    return app(TIMES,x,y)


def raw(u,v):
    d = add(mul(numeral(4),mul(u,v)),add(mul(numeral(3),add(u,v)),numeral(2)))
    return d,mul((NEXT,u),(NEXT,v))


BUILD = abstract("uvc",app("c",*raw("u","v")))
READ = abstract("fxcdw",app("c",app("d","f","x"),app("w","f","x")))


def synth(a,b):
    t = app(BUILD,numeral(a-1),numeral(b-1),app(READ,"f","x","pair"))
    ((label,d),w),steps = reduce_both(t)
    assert label=="pair"
    return decode(d),decode(w),steps


def triple(a,b):
    w = a*b
    d = 4*w-a-b
    h = gcd(w,d)
    p = d//h
    return p,(w//h,a*p,b*p)


def direct(p):
    # 1/x < 4/p <= 3/x, then 1/y < 4/p - 1/x <= 2/y.
    out = set()
    for x in range(p//4+1,3*p//4+1):
        m,n = 4*x-p,p*x
        for y in range(max(x,n//m+1),2*n//m+1):
            z,r = divmod(n*y,m*y-n)
            if not r and z>=y:
                out.add((x,y,z))
    return out


def ceiling(b):
    return 4*b*b-6*b+1


def table(cap):
    primes = set(small_primes(ceiling(cap)))
    buckets = {}
    for b in range(2,cap+1):
        for a in range(1,b):
            p,v = triple(a,b)
            if p in primes and p>4*b-1:
                buckets.setdefault(p,[]).append(v)
    return buckets


def band(p):
    m = (3+isqrt(4*p+5))//4
    return m + (ceiling(m)<p)


def width(m):
    r = 0
    while True:
        b = m+r+1
        if (max(4*b-1,2*b*b-5*b+1)>ceiling(m-1) or
                4*(r+1)*r>=8*m-2):
            return r
        r += 1


def predicted(m,j):
    a,b = m-1-j,m+j
    p = ceiling(m)-4*j*(j+1)
    return p,(a*b,a*p,b*p)


def terms():
    return {name:fmt(t).upper() for name,t in (
        ("build",BUILD),("read",READ),("one",I),("next",NEXT),("zero",numeral(0)))}


def verify():
    # Compare actual SK readings to independent integer arithmetic.
    count = 0
    for b in range(2,17):
        for a in range(1,b):
            d,w,_ = synth(a,b)
            assert (d,w)==(4*a*b-a-b,a*b)
            count += 1
    print("SK pairs",count)
    data = table(1000)
    total = small = near = 0
    for p in small_primes(500):
        if p<11:
            continue
        full = direct(p)
        total += len(full)
        filtered = {v for v in full if v[2]<=p*(p//4)}
        small += len(filtered)
        assert filtered==set(data.get(p,[]))
    print("direct",total,"inside the bound",small)
    assert (total,small)==(3071,131)
    widths = {m:width(m) for m in range(4,1001)}
    for p,rows in data.items():
        m = band(p)
        assert ceiling(m-1)<p<=ceiling(m)
        assert len({z for x,y,z in rows})==len(rows)
        for x,y,z in rows:
            assert x<=y<=z and 4*x*y*z==p*(x*y+x*z+y*z)
            assert z>=m*p
        if m>=4:
            stop = min(m+widths[m],1000)
            inside = [v for v in rows if v[2]<=stop*p]
            expected = [v for j in range(stop-m+1) for q,v in [predicted(m,j)] if q==p]
            assert inside==expected
            near += len(inside)
    # Also check the converse when there was no entry in the table.
    for p in small_primes(ceiling(1000)):
        m = band(p)
        if m<4:
            continue
        for j in range(min(widths[m],1000-m)+1):
            if 4*j*(j+1)>ceiling(m)-p:
                break
            if 4*j*(j+1)==ceiling(m)-p:
                assert data[p][0]==predicted(m,j)[1]
    print("primes, representations, near the boundary",len(data),sum(map(len,data.values())),near)
    assert (len(data),sum(map(len,data.values())),near)==(57738,92271,5434)


if __name__ == "__main__":
    verify()
