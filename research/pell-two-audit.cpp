// C++17. All checks use the recurrence and
// Jacobi symbols with odd denominators, with no trial-prime assumption.
// Compile with g++ -std=c++17 -O2 pell-two-audit.cpp -o audit

#include <cassert>
#include <iostream>
#include <numeric>
#include <utility>
#include <vector>
#ifdef NDEBUG
#error Assertions must be enabled
#endif

using namespace std;
using Z = long long;
struct R { Z x,y; }; // x+y sqrt(2)
R mul(R a,R b,Z m){
    return {(a.x*b.x+2*a.y*b.y)%m,(a.x*b.y+a.y*b.x)%m};
}
R unit(Z n,Z m){
    assert(m>1 && m<=40000000 && (m&1));
    R a{1,0},b{1,1};
    while(n) { if(n&1)a=mul(a,b,m); b=mul(b,b,m); n/=2; }
    return a;
}
int jac(Z x,Z m){
    assert(m>1 && m%2==1);
    int sign=1;
    while(x) {
        while(x%2==0) {
            if(m%8==3 || m%8==5) sign=-sign;
            x/=2;
        }
        if(x%4==3 && m%4==3) sign=-sign;
        swap(x,m); x%=m;
    }
    return m==1?sign:0;
}
bool usable(Z T,Z d){
    R a=unit(T,d);
    return a.y==0 && jac(a.x,d)==1;
}
void finite(){
    int cases=0;
    for(int q=65;q<1024;q+=2) for(int v=64;v<q;v++){
        int d=3;
        for(;d<=157;d+=2){
            if(jac(unit(v,d).x,d)*jac(unit(q*v,d).x,d)==-1) break;
        }
        assert(d<=157);
        cases++;
    }
    cout<<"General quotients "<<cases<<endl;
}
vector<Z> start(Z v){
    const Z B=55440;
    Z M=v==16?13860:27720;
    vector<Z> left;
    for(Z j=1;j<B;j+=2)
        if(j%M!=1 && (v%2 || j%M!=M-1))left.push_back(j);
    for(Z d=3;d<200000 && !left.empty();d+=2) {
        if(!usable(v*B,d)) continue;
        int a=jac(unit(v,d).x,d);
        if(!a)continue;
        vector<Z> keep;
        for(Z j:left) if(a*jac(unit(v*j,d).x,d)!=-1)keep.push_back(j);
        left.swap(keep);
    }
    assert(left.empty());
    return {M};
}
Z residue(const vector<Z>&M,Z k){
    Z r=1;
    for(auto d:M)r=r*d%k;
    return r;
}
void lift(Z r,Z v,vector<Z> &M) {
    assert(gcd(r,residue(M,r))==1);
    vector<bool> alive(r,true);
    int todo=r-1;
    for(Z k=2;k<5000 && todo;k+=2){
        if(residue(M,k)!=0)continue;
        for(Z y:{k*r,(r<=63?k*r*r:0)})if(y)for(Z d:{y-1,y+1,2*y+1}){
            if(!usable(v*k*r,d))continue;
            R a=unit(v,d),b=unit(v*k,d);
            int s=jac(a.x,d);
            if(!s)continue;
            for(Z t=1;t<r;t++) {
                a=mul(a,b,d);
                Z j=k*t%r;
                assert(j>0);
                if(alive[j] && s*jac(a.x,d)==-1) {
                    alive[j]=false;
                    todo--;
                }
            }
        }
    }
    assert(todo==0); M.push_back(r);
}
int main(){
    finite();
    int steps=0;
    for(Z v=1;v<=63;v++){
        vector<Z> M=start(v);
        int uses=0;
        for(Z r=13;r<=900;r+=2)
            if(gcd(r,residue(M,r))==1) {lift(r,v,M);uses++;}
        int bits=0;
        for(auto d:M)while(d>1){d/=2;bits++;}
        assert(bits>=1000); // e^620+1 < 2^1000
        steps+=uses;
    }
    cout<<"All 63 initial tests and "<<steps<<" lifting stages passed."<<endl;
}
