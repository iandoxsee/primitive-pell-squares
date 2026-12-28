// Primitive Pell squares with two prime factors and arbitrary exponents.
// See pell-pair-powers.md. The period search follows pell-pairs.cpp.
// g++ -O3 -std=c++17 pell-pair-powers.cpp -o pell-pair-powers
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <vector>
using namespace std;
using Int = int64_t;
using Bits = uint64_t;
constexpr int B = 5040, L = 229, E = 10, limit = 70000000;
vector<int> small, slots, base;
map<int, vector<int>> trials;
Int extra = 0, lifted = 0;

void require(bool ok) {
    if (!ok) {
        cerr << "Verification failed\n";
        exit(1);
    }
}

int power(Int x, int k, int l) {
    Int y = 1;
    for (; k; k /= 2, x = x*x % l)
        if (k & 1) y = y*x % l;
    return y;
}

// P_a and P_(a+1), by doubling.
pair<int,int> pell(Int a, int l) {
    if (!a) return {0,1};
    auto [x,y] = pell(a/2,l);
    int t = 2LL*x*(y+l-x) % l, z = (1LL*x*x+1LL*y*y) % l;
    return a%2 ? make_pair(z,(2*z+t)%l) : make_pair(t,z);
}

bool period(Int n, int l) {
    auto [x,y] = pell(n,l);
    return x == 0 && power(y,l/2,l) == 1;
}

// Search for periods. Every period used is checked explicitly.
void prepare() {
    vector<int> sp(limit+2);
    for (int i=2; i<=limit+1; i++) if (!sp[i]) {
        if (i<=L) {
            small.push_back(i);
            if (B%i) slots.push_back(i);
        }
        for (int j=i; j<=limit+1; j+=i) if (!sp[j]) sp[j]=i;
    }
    require(small.size()==50 && slots.size()==46);
    for (int l=3; l<=limit; l+=2) if (sp[l]==l) {
        int n = (l%8==1 || l%8==7) ? l-1 : l+1;
        int a = n;
        for (int j=n; j>1; j/=sp[j])
            if (a%sp[j]==0 && period(a/sp[j],l)) a/=sp[j];
        if (!period(a,l)) a*=2;
        int k = a/gcd(a,B);
        if (k<=L*L*97) trials[k].push_back(l);
    }
}

// A direct witness for index x^(e+1)*y. With both exponents repeated,
// the product is instead evaluated at an explicit multiplier v.
bool witness(Int x,Int y,Int N,int l,Int v) {
    require(period(N,l));
    Int w=__int128(v)*x%N;
    Int prod=Int(pell(v,l).first)*pell(w,l).first%l;
    prod=prod*pell(__int128(v)*y%N,l).first%l;
    Int wy=__int128(w)*y%N;
    return power(prod*pell(wy,l).first%l,l/2,l)==l-1;
}

bool negative(Int x,Int y,Int N,int l,int e) {
    Int v=1;
    for (int i=0; i<e; i++) v=__int128(v)*x%N;
    return witness(x,y,N,l,v);
}

// Use the first 64 available columns. step=1 starts at 0.
// step=B starts at 1, so table entry i stands for 1+B*i.
vector<Bits> signs(int k, int step) {
    int n=B*k;
    vector<Bits> S(n/step);
    int h=0;
    for (int l:trials[k]) {
        require(period(n,l));
        auto [u,v]=pell(step,l);
        int trace=2LL*(v+l-u)%l;
        int x=step==1 ? 0 : 1, y=step==1 ? 1 : v;
        vector<char> ns;
        if (l<8*int(S.size())) {
            ns.assign(l,1);
            for (int i=0; i<=l/2; i++) ns[Int(i)*i%l]=0;
        }
        for (int j=0; j<int(S.size()); j++) {
            if (ns.empty() ? power(x,l/2,l)==l-1 : ns[x]) S[j]|=Bits(1)<<h;
            int z=(Int(trace)*y+l+(step%2 ? x : -x))%l;
            x=y;
            y=z;
        }
        if (++h==64) break;
    }
    return S;
}

// Try another slot z, checking every possible unit lift there.
// fixed=1 or 2 means that coordinate is a known prime, so it stays put.
bool all_lifts(int x, int y, int k, int e, int fixed=0) {
    for (int z:{11,13,17,19,23,29,31,37,41,43}) if (k%z && (fixed!=1 || x!=z) && (fixed!=2 || y!=z)) {
        Int n=Int(B)*k;
        if (n*z>1000000000) continue;
        vector<int> cols;
        for (int d=1; d<=k; d++) if (k%d==0)
            for (int l:trials[d*z]) cols.push_back(l);
        bool possible=false;
        for (int i=0; i<(fixed==1 ? 1 : z) && !possible; i++) {
            Int a=x+n*i;
            if (a%z==0) continue;
            for (int j=0; j<(fixed==2 ? 1 : z) && !possible; j++) {
                Int b=y+n*j;
                if (b%z==0) continue;
                bool fail=false;
                for (int l:cols) if (negative(a,b,n*z,l,e)) {
                    fail=true;
                    break;
                }
                if (!fail) possible=true;
            }
        }
        if (!possible) {
            lifted++;
            return true;
        }
    }
    return false;
}

// When t>u>z and t,u have incompatible nonempty types,
// both residues at z are forced to be 1 by the earlier pair checks.
bool earlier(int x,int y,int t,int u,int e) {
    Int n=Int(B)*t*u;
    for (int z:slots) if (z<u && z<=97) {
        auto lift = [&](Int a) {
            while (a%z!=1) a+=n;
            return a;
        };
        Int a=lift(x), b=lift(y);
        for (int l:trials[t*u*z]) if (negative(a,b,n*z,l,e)) {
            extra++;
            return true;
        }
    }
    return false;
}

// Both primes <=229. Cover e=0,...,27, plus every case with
// both exponents at least 2 and v<64.
void small_pairs() {
    int count=0;
    for (int p:small) for (int q:small) if (p!=q) {
        auto check = [&](int e,int v) {
            for (int l:small) if (l>2) {
                int N=(l%8==1 || l%8==7) ? l-1 : 2*(l+1);
                if (v ? witness(p,q,N,l,v) : negative(p,q,N,l,e)) {
                    count++;
                    return;
                }
            }
            require(false);
        };
        for (int e=0; e<=27; e++) check(e,0);
        if (p<q)
            for (int i=p; i<64; i*=p)
                for (int v=i*q; v<64; v*=q)
                    check(0,v);
    }
    cout << count << " direct small tests" << endl;
}

// Exactly one prime <=229. No symmetry between the two orientations.
void fixed_primes() {
    for (int p:small) for (int fixed:{1,2}) {
        int b=B;
        if (fixed==1) while (b%p==0) b/=p;
        for (int e=0; e<=(fixed==1 ? 27 : 1); e++) {
            auto clear=[&](int y,int t) {
                int x=p;
                if (fixed==2) swap(x,y);
                for (int l:trials[t]) if (negative(x,y,B*t,l,e)) return true;
                return all_lifts(x,y,t,e,fixed);
            };
            vector<int> candidates;
            for (int y=1; y<B; y+=2) if (gcd(y,B)==1 && !clear(y,1)) {
                require(y%b==1 || y%b==b-1);
                candidates.push_back(y);
            }
            for (int t:slots) if (t!=p)
                for (int v:candidates) for (int y=v; y<B*t; y+=B)
                    if (y%t && y%t!=(v%b==1 ? 1 : t-1))
                        require(clear(y,t));
        }
    }
    cout << "50 fixed primes, extra lifts " << lifted << endl;
}

void initial() {
    auto S=signs(1,1);
    for (int x=1; x<B/2; x++) if (gcd(x,B)==1) base.push_back(x);
    for (int x:base) for (int y:base)
        if (x!=1 && y!=1 && !(x==y && Int(x)*x%B==1)) {
            int v=1;
            for (int e=0; e<=E; e++) {
                int w=Int(v)*x%B;
                if (!(S[v]^S[w]^S[Int(v)*y%B]^S[Int(w)*y%B]))
                    require(all_lifts(x,y,1,e));
                v=w;
            }
        }
    cout << base.size() << " base representatives, cumulative lifts " << lifted << endl;
}

// Arrange the same character vectors in CRT order. A row has
// fixed residue modulo B, with columns indexed by residues modulo t.
void one_slot(int t) {
    int n=B*t;
    auto S=signs(t,1);
    vector<Bits> A(n);
    vector<int> crt(n),idx(t*t);
    for (int j=0; j<n; j++) {
        int at=(j%B)*t+j%t;
        A[at]=S[j];
        crt[at]=j;
    }
    for (int i=0; i<t; i++) for (int j=0; j<t; j++) idx[i*t+j]=i*j%t;
    for (int x:base) for (int a=1; a<t; a++) if (x!=1 || a!=1) {
        int X=crt[x*t+a];
        int v=1;
        for (int e=0; e<=E; e++) {
            int w=Int(v)*X%n;
            Bits f=S[v]^S[w];
            int inv=power(v%t,t-2,t);
            require(v%t*inv%t==1);
            auto perm=idx.data()+a*t;
            auto check=[&](int y) {
                auto s=A.data()+((v%B)*y%B)*t;
                auto d=A.data()+((w%B)*y%B)*t;
                // j runs through the possible values of v*Y mod t.
                for (int j=1; j<t; j++) {
                    if (s[j]^d[perm[j]]^f) continue;
                    int Y=crt[y*t+(j*inv%t)];
                    if (Y==1 || (X==Y && Int(X)*X%n==1)) continue;
                    require(all_lifts(X,Y,t,e));
                }
            };
            if (x==1) for (int y:base) check(y);
            else {
                check(1);
                if (x*x%B==1) check(x);
            }
            v=w;
        }
    }
}

void two_slots(int t,int u) {
    int k=t*u;
    auto S=signs(k,B);
    // Addresses a stand for 1+B*a. Address zero is the identity.
    auto prod=[&](int z,int w) { return (Int(z)*w*B+z+w)%k; };
    int i0=0, j0=0;
    for (int i=u; i<k; i+=u) if ((1+B*i)%t==t-1) i0=i;
    for (int j=t; j<k; j+=t) if ((1+B*j)%u==u-1) j0=j;
    require(i0 && j0);
    auto check = [&](int a,int b) {
        a%=k;
        b%=k;
        int v=0;
        for (int e=0; e<=E; e++) {
            int w=prod(v,a);
            if (!(S[v]^S[w]^S[prod(v,b)]^S[prod(w,b)])) {
                int x=1+B*a, y=1+B*b;
                require(earlier(x,y,t,u,e) || all_lifts(x,y,k,e));
            }
            v=w;
        }
    };
    for (int i=u; i<k; i+=u) if ((1+B*i)%t)
        for (int j=t; j<k; j+=t) if ((1+B*j)%u) {
            check(i,j);
            check(j,i);
            if (i==i0) { check(i,i+j); check(i+j,i); }
            if (j==j0) { check(j,i+j); check(i+j,j); }
        }
}

int main() {
    prepare();
    small_pairs();
    fixed_primes();
    initial();
    for (int t:slots) one_slot(t);
    cout << "46 single slots passed, cumulative lifts " << lifted << endl;
    int count=0;
    for (int t:slots) for (int u:slots) if (u<t) {
        two_slots(t,u);
        count++;
    }
    require(count==1035);
    cout << count << " pairs passed, earlier slots " << extra
         << ", cumulative lifts " << lifted << endl;
}
