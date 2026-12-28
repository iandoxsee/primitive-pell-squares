// Segmented sieve for primitive Pell factors. Arguments: exclusive stop, optional start.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <omp.h>
using namespace std;
using U=uint32_t;
using L=uint64_t;
struct Trial{
 U q, period;
 vector<int8_t> chi,pell;
 Trial(U p):q(p), chi(p,-1){
    chi[0]=0;
    for(U i=1;i<p;i++)chi[i*i%p]=1;
    U x=0,y=1;
    do{pell.push_back(chi[x]);U t=(2*y+x)%p;x=y;y=t;}while(x!=0||y!=1);
    period=pell.size();
 }
};
struct Entry{
 U rem;
 uint16_t factors[9];
 uint8_t size;
};
int main(int argc,char**argv){
 L stop=argc>1?atoll(argv[1]):10000001, start=argc>2?atoll(argv[2]):3;
 assert(start>=3 && stop>start && stop<=(1ULL<<32));
 vector<U> primes;
 vector<Trial> tests;
 for(U p=2;p<=65535;p++){
    bool prime=true;
    for(auto q:primes){if(q*q>p)break;if(p%q==0){prime=false;break;}}
    if(prime){primes.push_back(p);if(p>2&&p<2000)tests.emplace_back(p);}
 }
 double begin=omp_get_wtime();
 L count=0,errors=0; U peak=0;
 const L N=16384;
 #pragma omp parallel for schedule(dynamic,4) reduction(+:count,errors) reduction(max:peak)
 for(L lo=start;lo<stop;lo+=N){
   const U len=min(stop-lo,N);Entry a[N];
   for(U j=0;j<len;j++){a[j].size=0;a[j].rem=lo+j;}
   for(U p:primes){
     if(L(p)*p>=lo+len)break;
     for(U j=(p-lo%p)%p;j<len;j+=p){
       auto& t=a[j];t.factors[t.size++]=p;
       do{t.rem/=p;}while(t.rem%p==0);
     }
   }
   for(U j=0;j<len;j++){
     U m=lo+j;
     if(m==7 || m==30)continue;
     auto& t=a[j];
     U divs[512];divs[0]=m;U h=1,other=1,p=1;
     for(int i=0;i<t.size+(t.rem>1);i++){
       other*=p;p=i<t.size?t.factors[i]:t.rem;
       for(U k=0;k<h;k++)divs[k+h]=divs[k]/p;
       h*=2;
     }
     bool left=false,right=h==2||((p-1)%other && (p+1)%other);
     for(auto &test:tests){
        int prod=1;
        for(U i=0;i<h && prod;i++)prod*=test.pell[divs[i]%test.period];
        if(!prod)continue;
        if(h==2&&p==2)prod*=test.chi[2];
        if(prod==-1)left=true;
        if(!right&&prod*test.chi[p%test.q]==-1)right=true;
        if(left&&right){peak=max(peak,test.q);break;}
     }
     if(left&&right)count++;
     else{errors++;printf("unresolved %u %u %u\n",m,left,right);fflush(stdout);}
   }
   if((lo-start)%(N*4096)==0){printf("block %llu at %.2f sec\n",(unsigned long long)lo,omp_get_wtime()-begin);fflush(stdout);}
 }
 printf("[%llu,%llu) passed %llu unresolved %llu largest %u time %.2f\n",(unsigned long long)start,(unsigned long long)stop,(unsigned long long)count,(unsigned long long)errors,peak,omp_get_wtime()-begin);
 return errors!=0;
}
