"""Direct checks of the two signs in pell-thirteen.md. Python 3.10+, assertions on."""
from itertools import product
from math import isqrt

P = [0,1]
for _ in range(105):
    P.append(2*P[-1]+P[-2])

def X(n):
    return (-1 if n<0 and n%2 else 1)*(P[abs(n)+1]-P[abs(n)])

def character(n,p):
    z = pow(n,(p-1)//2,p)
    assert z in (1,p-1)
    return 1 if z==1 else -1

for p in (79,599):
    assert all(p%d for d in range(2,isqrt(p)+1))
assert X(13)==79*599 and P[13]==33461
assert (X(26)-1)%X(13)==P[26]%X(13)==0
table = {}
for j in range(1,105,4):
    eps = 1 if j%8==1 else -1
    n = X((j-13)//2)-eps*P[13]
    if j%13==0:
        assert character(P[j],79)==1 and character(n,79)*character(n,599)==-1
        continue
    key = min(j%13,-j%13)
    answer = (character(P[j],79),-eps*character(n,79)*character(n,599))
    assert answer==table.setdefault(key,answer)
assert table=={1:(1,1),2:(-1,1),3:(1,-1),4:(-1,1),5:(-1,-1),6:(1,1)}
for k in range(6):
    z = pow(2,k,13)
    print(k,min(z,13-z),table[min(z,13-z)])

# Each permitted step acts by symmetric difference with a translate.
def shift(S,k):
    return {(x+k)%6 for x in S}
def step(S,k):
    return S ^ shift(S,k)

pairs = [{a,b} for a in range(6) for b in range(a+1,6) if (b-a)%2==0]
for S in pairs:
    for k in (2,4):
        assert step(S,k) in pairs
    for a,b in product((1,5),repeat=2):
        assert step(step(S,a),b) in pairs
    assert len(S & {1,2,3})%2 or len(S & {3,4})%2
print("Both characters and all same-parity pairs checked.")
