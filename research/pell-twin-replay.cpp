// g++ -O3 -std=c++17 pell-twin-replay.cpp -lgmpxx -lgmp -o twin-replay
// Independent evaluation via exact powers of 1+sqrt(2), then GMP Jacobi.
// Use 64-bit Linux. No long index is used without first reducing its power.
#include <gmpxx.h>
#include <iostream>
#include <stdexcept>
#include <cstdint>
using namespace std;
using Z=mpz_class;
struct Unit {
    Z x,p;
    Unit operator*(const Unit& y)const{
        return {x*y.x+2*p*y.p,x*y.p+p*y.x};
    }
};
Unit power(long n){
    Unit f{1,0}, g{1,1};
    for(;n;n>>=1,g=g*g)if(n&1)f=f*g;
    return f;
}
void check(bool b){if(!b)throw logic_error("verification failed");}
long checked=0;
void test(int a, long c, bool offset){
    long T=(1L<<a)*c, n=(offset?2:0)+3*T;
    long A=n-1,B=n+1;
    if(A%4==3)A=-A;
    if(B%4==3)B=-B;
    long k=T*(a==2?1:1L<<(a-1));
    Unit d=power(k);
    Z root=2*d.p, N=power(2*k).x;
    check(N==root*root+1);
    // alpha^(8k) = 1 modulo X_(2k).
    check((power(4*k).x+1)%N==0 && power(4*k).p%N==0);
    auto G=[&](long j)->Z{
        check((j-1)%4==0);
        long l=((j-1)/2)%(8*k);
        if(l<0)l+=8*k;
        Unit u=power(l);
        return (u.x+(1+root)*u.p)%N;
    };
    for(long w:{1L,A,B}){
        Z value=G(w)*G(w*A)*G(w*B)*G(w*A*B);
        check(mpz_jacobi(value.get_mpz_t(),N.get_mpz_t())==-1);
        ++checked;
        if(offset)break;
    }
}
int main(){
    static_assert(sizeof(long)>=8);
    for(int a=1;a<=6;a++)for(long c:{1,3,5,7})test(a,c,false);
    for(int a=4;a<=7;a++)for(long c:{3,9})test(a,c,true);
    cout<<"Representative product signs checked "<<checked<<"\n";
    for(int a=1;a<=8;a++)for(long c:{9,11,13,15})test(a,c,false);
    for(int a=4;a<=8;a++)for(long c:{15,21})test(a,c,true);
    cout<<"Including additional cases "<<checked<<"\n";
    long count=0;
    for(long n=4;n<=10082;n+=2){
        bool ok=true;
        for(long p:{13,19,31,71,73,83,97,127,241,281,673,1259}){
            auto term=[&](long j)->long{
                long x=1,y=0;
                for(int b=26;b>=0;b--){
                    long u=(x*x+2*y*y)%p,v=2*x*y%p;
                    if((j>>b)&1){x=(u+2*v)%p;y=(u+v)%p;}
                    else{x=u;y=v;}
                }
                return y;
            };
            Z product=term(n-1)*term(n+1)*term(n*n-1);
            if(mpz_kronecker_ui(product.get_mpz_t(),p)==-1){ok=false;break;}
        }
        if(ok){++count;check(n%3==0||n%144==2||n%144==142);}
    }
    check(count==12);
    cout<<"Surviving residue classes "<<count<<"\n";
}
