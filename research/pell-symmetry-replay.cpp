// Separate experiment for the one-prime conjecture using only crossing counts.
// Build with g++ -O3 -std=c++17 pell-symmetry-replay.cpp -o replay
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#ifdef NDEBUG
#error Assertions required
#endif
using I = std::int64_t;

// Sum floor((a*i+b)/m), i=0,...,n-1. Nonnegative inputs.
I floors(I n,I m,I a,I b=0){
    I total=0;
    while(n){
        total += (n*(n-1)/2)*(a/m) + n*(b/m);
        a%=m;
        b%=m;
        I top=a*n+b;
        if(top<m) break;
        n=top/m;
        b=top%m;
        std::swap(m,a);
    }
    return total;
}

I crossings(I p,I x){
    x%=p;
    return floors(p/2+1,p,2*x)-2*floors(p/2+1,p,x);
}

int signature(I p,I t){
    I d=crossings(p,4*t)-crossings(p,32*t);
    int e=p%8==3 || p%8==5;
    I z=d+2*(p%8==3)-e;
    assert(z%2==0);
    return int((z/2%2+2)%2);
}

I power(I a,I k,I p){
    I y=1;
    while(k){
        if(k&1) y=y*a%p;
        a=a*a%p;
        k/=2;
    }
    return y;
}

int main(){
    constexpr int limit=10000000;
    std::vector<int> spf(limit+1);
    for(int i=2;i<=limit;i++) if(!spf[i]){
        spf[i]=i;
        if(I(i)*i<=limit)
            for(int j=i*i;j<=limit;j+=i) if(!spf[j]) spf[j]=i;
    }
    int primes=0,tests=0,maximum=0;
    I where=0,order=0;
    for(I p=11;p<=limit;p++) if(spf[p]==p){
        primes++;
        if(p<500) for(I t=1;t<p;t++){
            int bit=0;
            for(I j=p/8+1;j<=3*p/8;j++)
                bit^=(1+32*t*j/p+64*t*j/p+128*t*j/p)%2;
            assert(signature(p,t)==bit);
        }
        for(I n=p-1;n>1;){
            I l=spf[n];
            while(n%l==0) n/=l;
            if(l==2 && (p-1)%4) continue;
            I r=l==2?4:l;
            I b=2;
            while(power(b,(p-1)/l,p)==1) b++;
            I c=power(b,(p-1)/r,p);
            assert(power(c,r,p)==1 && power(c,r/l,p)!=1);
            tests++;
            I t=1;
            while(t<p && signature(p,t)==signature(p,c*t%p)) t++;
            if(t==p){
                std::cerr<<"Unexpected symmetry "<<p<<" "<<r<<" "<<c<<"\n";
                return 1;
            }
            if(t>maximum){maximum=int(t);where=p;order=r;}
        }
    }
    std::cout<<"Primes "<<primes<<", subgroup tests "<<tests<<"\n"
             <<"Largest first witness "<<maximum<<" at prime "<<where
             <<", order "<<order<<"\n";
}
