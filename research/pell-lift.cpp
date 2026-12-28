// Feed the output of pell-plan.py on standard input. Keep assertions enabled.
#include<bits/stdc++.h>
using namespace std;
using i64=long long;
using u64=unsigned long long;

using U=uint32_t;
static constexpr int MAX=1000000;
vector<int> primes;
int period(int l){return (l%8==1||l%8==7)?(l-1)/2:l+1;}
int power(int a,int n,int l){
 int b=1;for(;n;n/=2,a=i64(a)*a%l)if(n&1)b=i64(b)*a%l;return b;
}
int trace(i64 e,int l){
 assert(e>0);int u=2,v=6%l;
 for(int i=63-__builtin_clzll(e);i>=0;i--){
  int w=(i64(u)*v+ l-6%l)%l;
  if((e>>i)&1){u=w;v=(i64(v)*v+l-2)%l;}
  else{v=w;u=(i64(u)*u+l-2)%l;}
 }
 return u;
}
struct Poly{
 vector<i64> c;
 int a;
 vector<int> mod(int l) const{
   vector<int> x;for(auto j:c)x.push_back((j%l+l)%l);return x;
 }
};
int horner(int x,const vector<int>&c,int l){
 int y=0;for(auto j:c)y=(i64(y)*x+j)%l;return y;
}
void sieve(){
 vector<bool> p(MAX,true);
 for(int i=2;i<MAX;i++)if(p[i]){primes.push_back(i);for(int j=i*2;j<MAX;j+=i)p[j]=false;}
}
const i64 B0=720720;

void initial(const Poly& f){
 vector<int> cand;
 for(int i=1;i<B0/2;i+=2)if(gcd(i,B0)==1)cand.push_back(i);
 int v=f.a;for(int p:primes){if(p>f.a)break;if(f.a%p==0)v/=p;}
 for(int l:primes)if(l>2 && B0*v%period(l)==0){
   auto c=f.mod(l);
   int y=horner(6,c,l);
   if(y==0)continue;
   int sign=power(y,(l-1)/2,l);
   int n=0;
   for(auto e:cand){
     int x=trace(e,l);
     int a=horner(x,c,l);
     if(a==0||power(a,(l-1)/2,l)==sign)cand[n++]=e;
   }
   cand.resize(n);
   if(n==1)break;
 }
 assert(cand.size()==1&&cand.front()==1);
}
struct Mod{
 const u64 m,recip;
 Mod(int l):m(l),recip(~0ULL/m){}
 U operator()(u64 x)const{
   u64 a=x-(u64)((__uint128_t(x)*recip)>>64)*m;
   return a>=m?a-m:a;
 }
 int chi(int u)const{
   if(!u)return 0;
   u64 t=u,y=1;
   for(int i=m/2;i;i/=2){if(i&1)y=(*this)(y*t);t=(*this)(t*t);}
   return y==1?1:-1;
 }
};
bool isprime(int l){
 if(l<3||l%2==0)return false;
 for(auto p:primes){if(i64(p)*p>l)break;if(l%p==0)return false;}
 return true;
}
int lift(const Poly& f,int q){
 // e = 1 mod B0, e not 0,1 mod q
 vector<int> cand;for(int j=2;j<q;j++)cand.push_back(j);
 int tries=0;
 for(int k=1;i64(k)*q<400000000 && k<=100000;k++){
    int extra=k/gcd(i64(k),B0);
    if(extra>1){
       bool ok=true;
       for(int p:primes){
          if(p>extra)break;
          if(extra%p)continue;
          if(p<=13||p>=q||extra/p%p==0){ok=false;break;}
          extra/=p;
       }
       if(!ok)continue;
    }
    for(int l:{k*q-1,k*q+1,2*k*q+1}){
       if(!isprime(l)||k*q%period(l))continue;
       if(trace(k,l)==2)continue;
       const Mod red(l);
       auto c=f.mod(l);int t=red.chi(horner(6,c,l));if(!t)continue;
       tries++;
       auto good=[&](int z){
          u64 y=1;
          for(int j=1;j<(int)c.size();j++)y=red(y*z+c[j]);
          return red.chi(y)!=-t;
       };
       int n=0;
       if(cand.size()*25>size_t(q)){
          vector<char> alive(q);
          for(int i:cand)alive[i]=1;
          int u=6%l,v=trace(1+k,l),w=trace(k,l);
          int j=1,step=k%q;
          for(int i=1;i<q;i++){
             j+=step;if(j>=q)j-=q;
             if(alive[j]&&good(v))cand[n++]=j;
             U next=red(u64(w)*v+l-u);u=v;v=next;
          }
       }else{
          int inv=power(k%q,q-2,q);
          for(int j:cand){
            int s=i64(j-1)*inv%q;
            if(good(trace(1+k*s,l)))cand[n++]=j;
          }
       }
       cand.resize(n);
       if(!n)return tries;
    }
 }
 cerr<<"failed "<<f.a<<" "<<q<<" rem "<<cand.size()<<endl;
 abort();
}
int main(){
 sieve();int a,d,limit,index=3;
 while(cin>>a>>limit>>d){
   assert(a==index++ && a<=100 && limit>0 && d>0 && d<100);
   double start=(double)clock()/CLOCKS_PER_SEC;
   Poly f;f.a=a;f.c.resize(d+1);
   for(auto&x:f.c)cin>>x;
   assert(cin && f.c.front()==1);
   initial(f);
   int sum=0,maxused=0,largest=0;
   for(int q:primes)if(q>13){
     maxused=max(maxused,lift(f,q));largest=q;
     sum+=31-__builtin_clz(q);
     if(2*sum>3*(limit+1))break;
   }
   assert(2*sum>3*(limit+1) && largest<50000);
   cout<<a<<" "<<limit<<" "<<largest<<" "<<sum<<" "<<maxused<<" "<<(double)clock()/CLOCKS_PER_SEC-start<<endl;
 }
 assert(index==101);
}
