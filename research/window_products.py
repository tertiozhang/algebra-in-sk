"""Anonymous prime counts from products of overlapping blocks."""
from collections import deque
from itertools import combinations, product
from math import gcd
from clock_bit import abstract
from natural_numbers import PLUS, app, numeral
from number_steps import P, ZERO
from sk_engine import reduce_both


def graph(n,a,b):
    g = [[] for _ in range(n+1)]
    for width in (a,b):
        for i in range(n+1-width):
            g[i].append(i+width)
            g[i+width].append(i)
    return g


def paths(g,start,skip=None):
    seen = {start:()}
    queue = deque([start])
    while queue:
        i = queue.popleft()
        for j in g[i]:
            edge = min(i,j),max(i,j)
            if j not in seen and edge!=skip:
                seen[j] = seen[i]+((i,j),)
                queue.append(j)
    return seen


def check_graphs():
    total = erasures = 0
    for a,b in combinations(range(2,17),2):
        m = a+b
        for n in range(1,2*m+1):
            g = graph(n,a,b)
            connected = len(paths(g,0))==n+1
            assert connected==(gcd(a,b)==1 and n>=m-2)
            total += 1
            if not connected:
                # The component indicator gives indistinguishable count rows.
                c = paths(g,0)
                row = [1+int(i+1 in c)-int(i in c) for i in range(n)]
                assert any(v!=1 for v in row)
                assert all(sum(row[i:j])==j-i for i in range(n) for j in g[i] if j>i)
                continue
            d = pow(a,-1,m)
            d = min(d,m-d)
            lengths = [len(paths(g,i)[i+1]) for i in range(n)]
            long = d-1 if n==m-2 else 0
            assert sorted(lengths)==[d]*(n-long)+[m-d]*long
            if m-2<=n<=m+1:
                for i in range(n):
                    for j in g[i]:
                        if j>i:
                            assert (len(paths(g,0,(i,j)))==n+1)==(n>=m-1)
                            erasures += 1
    return total,erasures


def add_all(args):
    out = ZERO
    for x in args:
        out = app(PLUS,x,out)
    return out


def decoder(path):
    names = ['u'+str(i) for i in range(len(path))]
    pos = add_all([x for x,(i,j) in zip(names,path) if i<j])
    neg = add_all([x for x,(i,j) in zip(names,path) if i>j])
    # Church iteration of predecessor. Positive contributions come first.
    return abstract(names,app(neg,P,pos))


def check_sk():
    calls = peak = 0
    for a,b,n in [(2,3,3),(2,3,4),(3,5,6),(3,5,7)]:
        g = graph(n,a,b)
        routes = [paths(g,i)[i+1] for i in range(n)]
        terms = [decoder(r) for r in routes]
        rows = product(range(3),repeat=n) if n<=4 else product(range(2),repeat=n)
        for row in rows:
            for i,(r,t) in enumerate(zip(routes,terms)):
                inputs = [numeral(sum(row[min(u,v):max(u,v)])) for u,v in r]
                out,steps = reduce_both(app(t,*inputs,'f','z'))
                assert out==('z',('f','z'),('f',('f','z')))[row[i]]
                calls += 1
                peak = max(peak,steps)
    return calls,peak


def triple(u,v):
    # Positive counts on both edges come from the middle or from both ends.
    if u and u==v:
        return 0,u,0
    return u,0,v


def check_triples(limit=10000):
    rows = [{} for _ in range(limit+3)]
    for p in range(2,len(rows)):
        if not rows[p]:
            power = p
            while power<len(rows):
                for i in range(power,len(rows),power):
                    rows[i][p] = rows[i].get(p,0)+1
                power *= p
    count = 0
    for n in range(1,limit+1):
        a,b,c = rows[n:n+3]
        for p in a.keys()|b.keys()|c.keys():
            x,y,z = a.get(p,0),b.get(p,0),c.get(p,0)
            assert triple(x+y,y+z)==(x,y,z)
            count += 1
    return count


if __name__=="__main__":
    print("triple columns",check_triples())
    print("graphs and erasures",check_graphs())
    print("SK calls and peak",check_sk())
