"""Exact moment order and uniform precision for counts of multiples."""
from itertools import product
from math import comb,factorial

from analyze import fmt
from clock_bit import abstract
from natural_numbers import app,numeral
from sk_engine import reduce_both


def valuation(x,p):
    assert x
    v=0
    while x%p==0:
        v+=1
        x//=p
    return v


def bounds(p,a,b):
    q=p**a
    d=q-1+(b-1)*(q-q//p)
    return d,max(b,1+valuation(factorial(d),p))


def differences(q,d):
    row=[int(i%q==0) for i in range(d+1)]
    for _ in range(d+1):
        yield row[0]
        row=[y-x for x,y in zip(row,row[1:])]


def polynomial(p,a,b):
    # Lift the answer by p^(L-b) before converting falling powers to powers.
    d,L=bounds(p,a,b)
    modulus=p**L
    result=[0]*(d+1)
    falling=[1]
    for j,c in enumerate(differences(p**a,d)):
        f=factorial(j)
        power=p**valuation(f,p)
        assert c*p**(L-b)%power==0
        scale=c*p**(L-b)//power*pow(f//power,-1,modulus)
        for k,h in enumerate(falling):
            result[k]=(result[k]+scale*h)%modulus
        falling=[x-j*y for x,y in zip([0]+falling,falling+[0])]
    return result


def witness(d):
    return [(-1)**(d-i)*comb(d,i) for i in range(d+1)]


def synthesize():
    # One shared coefficient per power. Test residues 0,2,1,3 in that order.
    # On even inputs several coefficients are indistinguishable.
    rows=[tuple(pow(x,k,4) for k in range(4)) for x in (0,2,1,3)]
    def fill(partial):
        for row,goal in zip(rows,(2,0,0,0)):
            residual=(goal-sum(c*x for c,x in zip(partial,row)))%4
            if residual not in reachable[row,len(partial)]:return
        if len(partial)==4:
            yield partial
            return
        for c in range(4):yield from fill(partial+(c,))
    reachable={}
    for row in rows:
        reachable[row,4]={0}
        for k in reversed(range(4)):
            reachable[row,k]={(i*row[k]+r)%4 for i in range(4) for r in reachable[row,k+1]}
    return sorted(fill(()),key=lambda row:(sum(x!=0 for x in row),sum(row),row))


START=abstract("abcd","a")
TURN=abstract("uabcd",app("u","b","c","d","a"))
TWO=abstract("u",app(TURN,(TURN,"u")))
MARKERS=("even","badA","odd","badB")


def compile_choice(coeffs):
    # Input k is the k-th power sum, with a zero coefficient omitting that input.
    term="u"
    variables=[]
    for i in reversed(range(len(coeffs))):
        c=coeffs[i]
        if not c:continue
        name="m"+str(i)
        variables.insert(0,name)
        turn=abstract("r",app(numeral(c),TURN,"r")) if c>2 else (TURN if c==1 else TWO)
        term=app(name,turn,term)
    return abstract(variables+["u"],term)


BEST=synthesize()[0]
ACTION=compile_choice(BEST)
CHECK=abstract("nrt",app(ACTION,"n","r","t",START))


def read(n,s,t):
    return reduce_both(app(CHECK,numeral(n),numeral(s),numeral(t),*MARKERS),20000)


def terms():
    return dict(check=fmt(CHECK).upper())


def verify():
    assert BEST==(2,1,0,1)
    brute={v for v in product(range(4),repeat=4)
           if all(sum(c*x**j for j,c in enumerate(v))%4==2*(x==0) for x in range(4))}
    assert set(synthesize())==brute
    print("all cubic forms",synthesize())
    cases=0
    for p in (2,3,5,7):
        for a,b in product(range(1,4),range(1,5)):
            if p**a*b>160:continue
            q=p**a
            d,L=bounds(p,a,b)
            coeffs=polynomial(p,a,b)
            cs=list(differences(q,d+q))
            assert valuation(cs[d],p)==b-1
            assert all(c%p**b==0 for c in cs[d+1:])
            for x in range(d+q+1):
                assert sum(c*x**j for j,c in enumerate(coeffs))%p**L==p**(L-b)*(x%q==0)
            row=witness(d)
            assert sum(row[::q])==cs[d]
            for j in range(d+3):
                moment=sum(c*i**j for i,c in enumerate(row))
                if j<d:assert moment==0
                if j==d:assert moment==factorial(j)
                assert moment%factorial(d)==0
            cases+=1
    print("moment certificates",cases)
    states=list(product(range(4),repeat=3))
    out={(n,s,t):read(n,s,t)[0] for n,s,t in states}
    for n,s,t in states:
        assert out[n,s,t]==MARKERS[(2*n+s+t)%4]
    for x in range(4):
        # A symbolic suffix and four free slots give a reusable one-entry proof.
        term=app(ACTION,numeral(1),numeral(x),numeral(x**3),"u",*"abcd")
        assert reduce_both(term,20000)[0]==app("u",*("cdab" if x==0 else "abcd"))
        assert out[1,x,x**3%4]==("odd" if x==0 else "even")
    for x,y in product(states,repeat=2):
        v=tuple((a+b)%4 for a,b in zip(x,y))
        assert out[v]==MARKERS[(MARKERS.index(out[x])+MARKERS.index(out[y]))%4]
    print("SK states",len(out),"composition checks",len(out)**2)


if __name__=="__main__":
    verify()
