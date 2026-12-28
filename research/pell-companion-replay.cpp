// Separate replay of the small-v congruences. Compile as C++17 with assertions.
#include<bits/stdc++.h>
using namespace std;
using L=long long;
int X(int n,int p){
  L a=1,b=0,c=1,d=1;
  while(n){
    if(n&1){L r=(a*c+2*b*d)%p; b=(a*d+b*c)%p;a=r;}
    L z=(c*c+2*d*d)%p;d=(2*c*d)%p;c=z;n>>=1;
  }
  return a;
}
int jac(int a, int m){
  int s=1;
  while(a){
    while(a%2==0){a/=2;if(m%8==3||m%8==5)s=-s;}
    if(m%4==3&&a%4==3)s=-s;
    swap(a,m);a%=m;
  }
  return m==1?s:0;
}
int period(int p){return p%8==1?(p-1)/2:p%8==7?p-1:2*(p+1);}
int main(){
#ifdef NDEBUG
#error Assertions required
#endif
 vector<bool>s(40000001,true);s[0]=s[1]=false;
 for(int i=2;i<=6324;i++)if(s[i])for(int j=i*i;j<=40000000;j+=i)s[j]=false;
 for(int v=1;v<=63;v++){
  int M=v==16?13860:27720;
  vector<int>C;for(int i=1;i<55440;i+=2)if(i%M!=1&&(v%2||i%M!=M-1))C.push_back(i);
  for(int p=3;p<200000&&!C.empty();p+=2)if(s[p]&&(55440*v)%period(p)==0){
    int x=jac(X(v,p),p);if(!x)continue;
    int n=0;for(int i:C)if(jac(X(i*v,p),p)!=-x)C[n++]=i;
    C.resize(n);
  }
  assert(C.empty());double lg=log((double)M);
  for(int r=13;r<=900;r+=2)if(s[r]){
    vector<bool>ok(r,true);int rem=r-1;
    for(int k=2;k<5000&&rem;k+=2){
      int ext=k/gcd(M,k);
      for(int h=13;h<r&&ext>1;h+=2)if(s[h]&&ext%h==0)ext/=h;
      if(ext!=1)continue;
      for(int y:{k*r,r<=63?k*r*r:0})if(y)for(int p:{y-1,y+1,2*y+1}){
        if(!s[p]||(v*k*r)%period(p))continue;
        int x=jac(X(v,p),p);if(!x)continue;
        int d=0;
        for(int t=1;t<r;t++){
          d=(d+k)%r;if(!ok[d])continue;
          if(jac(X(v*(1+k*t),p),p)==-x){ok[d]=false;rem--;}
        }
      }
    }
    assert(rem==0);
    lg+=log((double)r);
  }
  assert(lg>800);if(v==16)cout<<"minimum log modulus "<<lg<<endl;
 }
 cout<<"all passed"<<endl;
}
