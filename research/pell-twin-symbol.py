"""Exact Jacobi checks for pell-twin-symbol.md. Standard Python 3.10+, assertions on."""
from math import isqrt

def pair(j, m):
    """P_j, P_{j+1} modulo m for any signed j, by binary powering."""
    a,b = 0,1
    for bit in bin(abs(j))[2:]:
        a,b = 2*a*(b-a)%m, (a*a+b*b)%m
        if bit=='1':
            a,b = b,(a+2*b)%m
    if j<0:
        # P_{-h}=(-1)^{h+1} P_h, P_{1-h}=(-1)^h P_{h-1}
        a,b = (-a if j%2==0 else a)%m, ((b-2*a) if j%2==0 else (2*a-b))%m
    return a,b

def jacobi(x,m):
    assert m>0 and m%2==1
    x %= m
    sign = 1
    while x:
        shift = (x&-x).bit_length()-1
        x >>= shift
        if shift%2 and m%8 in (3,5):
            sign = -sign
        if x%4==m%4==3:
            sign = -sign
        x,m = m%x,x
    return sign if m==1 else 0

def parameters(a,c):
    assert a>=1 and c%2==1 and c>0
    t = c<<a
    K = 1 if a==2 else 1<<(a-1)
    n = 3*t
    sign = -1 if a==1 else 1
    A,B = sign*(1-n),sign*(1+n)
    return t,K,n,A,B

def evaluate(k,A,B,repeated):
    # P_k < 4^k, so this modular evaluation is exact.
    i = 2*pair(k,1<<(2*k))[0]
    m = i*i+1
    def symbol(j):
        assert j%4==1
        x,y = pair((j-1)//2,m)
        return jacobi(y+i*x,m)
    a1,b1,ab = symbol(A),symbol(B),symbol(A*B)
    if not repeated:
        return a1*b1*ab
    return (a1*b1*ab, a1*symbol(A*A)*ab*symbol(A*A*B),
            b1*symbol(B*B)*ab*symbol(A*B*B))

def symbols(a,c):
    t,K,n,A,B = parameters(a,c)
    return evaluate(t*K,A,B,True)

def offset(a,c):
    n = 2+3*(c<<a)
    return evaluate(c<<(2*a-1),n-1,-n-1,False)

def rational_sieve():
    S = set(range(0,10080,2))
    for p in (13,19,31,71,73,83,97,127,241,281,673,1259):
        assert all(p%i for i in range(2,isqrt(p)+1))
        u,v = 0,1
        seq = []
        for _ in range(10080):
            seq.append(u)
            u,v = v,(2*v+u)%p
        assert (u,v)==(0,1)
        S = {n for n in S if pow(seq[n-1]*seq[n+1]*seq[(n*n-1)%10080],
                                   (p-1)//2,p)!=p-1}
    assert all(n%3==0 or n%144 in (2,142) for n in S)
    print("Survivors modulo 10080",sorted(S))

def signature(a,c):
    """Record the input to each local reciprocity factor, without evaluating it."""
    t,K,n,A,B = parameters(a,c)
    k = K*t
    sign = -1 if a==1 else 1
    scripts = []
    for j,b,f in [(A,sign,-sign),(B,sign,sign),(A*B,1,0),
                  (A*A,1,-2),(B*B,1,2),(A*A*B,sign,-sign),(A*B*B,sign,sign)]:
        if K==1:
            f = 0
        m,r = divmod(j-b-f*n,k)
        assert r==0 and (K==1 or m%2==0)
        V,W = (b+f*n,2-m),(k,1)
        script = [k%8,m%8]
        if f:
            lam = abs(f)
            delta = 1 if f>0 else -1
            H = K//lam
            eps = 1 if H%3==1 else -1
            u = (H-eps)//3
            for q in (delta*u,3*delta*eps,2*c*lam**2,-3*delta*eps):
                assert (V[0]*W[1]-V[1]*W[0])%2
                script.append(tuple(x%8 for x in (*V,*W,q)))
                V,W = (W[0]-q*V[0],W[1]-q*V[1]),V
        assert V[0]==b and (K==1 or V[1]%2==0)
        script.append(tuple(x%8 for x in (*V,*W)))
        scripts.append(script)
    return scripts

if __name__=="__main__":
    for a in range(1,7):
        print("a =",a,end="   ")
        for c in (1,3,5,7):
            signs = symbols(a,c)
            assert signs==(-1,-1,-1)
            print("---",end=" ")
        print()
    for a in range(1,51):
        for c in range(1,100,2):
            rep = a if a<=4 else 5+(a-5)%2
            assert signature(a,c)==signature(rep,c%8)
    rational_sieve()
    for a in range(4,8):
        for c in (3,9):
            assert offset(a,c)==-1
            print("offset",a,c,"passed")
    # Direct checks for the small twin primes used in the last corollary.
    for p in (3,5):
        q = p+2
        for u in range(5):
            for v in range(5):
                step = p**u*q**v
                if step>=64:
                    continue
                def P(i):
                    return pair(i,1<<(2*i))[0]
                x,r = divmod(P(step)*P(step*p*q),P(step*p)*P(step*q))
                assert not r and isqrt(x)**2!=x
    print("All 80 symbols, 2500 signature comparisons and small-index checks passed.")
