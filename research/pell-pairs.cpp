// Exact two-prime test for primitive Pell squares. See pell-pairs.md.
// g++ -O3 -std=c++17 pell-pairs.cpp -o pell-pairs
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <vector>
using namespace std;
using Int = int64_t;
using Bits = uint64_t;
constexpr int B = 5040, L = 211, limit = 70000000;
vector<int> small, slots, base, diagonal;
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
    require(small.size()==47 && slots.size()==43);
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

// A negative character is a witness. A zero gives no information.
// If N is nonzero, the arguments have been reduced modulo N.
bool negative(Int x, Int y, Int N, int l) {
    if (N) require(period(N,l));
    Int xy = N ? Int((__int128(x)*y)%N) : x*y;
    Int prod = Int(pell(x,l).first)*pell(y,l).first % l;
    return power(prod*pell(xy,l).first % l,l/2,l)==l-1;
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
// In the small-prime calculation x is an exact prime, not a residue.
bool all_lifts(int x, int y, int k, bool fixed=false) {
    for (int z:{11,13,17,19,23,29,31,37,41,43}) if (k%z && (!fixed || x!=z)) {
        Int n=Int(B)*k;
        if (n*z>1000000000) continue;
        vector<int> cols;
        for (int d=1; d<=k; d++) if (k%d==0)
            for (int l:trials[d*z]) cols.push_back(l);
        bool possible=false;
        for (int i=0; i<(fixed ? 1 : z) && !possible; i++) {
            Int a=x+n*i;
            if (a%z==0) continue;
            for (int j=0; j<z && !possible; j++) {
                Int b=y+n*j;
                if (b%z==0) continue;
                bool fail=false;
                for (int l:cols) if (negative(a,b,n*z,l)) {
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

void fixed_primes() {
    for (int p:small) {
        for (int q:small) if (q>p) {
            bool found=false;
            for (int l:small) if (l>2 && negative(p,q,0,l)) {
                found=true;
                break;
            }
            require(found);
        }
        auto rule_out = [&](int q,int k) {
            for (int l:trials[k]) if (negative(p,q,B*k,l)) return;
            require(all_lifts(p,q,k,true));
        };
        for (int q=3; q<B; q+=2)
            if (gcd(q,B)==1 && (p==2 || q!=B-1)) rule_out(q,1);
        for (int t:slots)
            for (int q=B+1; q<B*t; q+=B) if (q%t) rule_out(q,t);
    }
    cout << "47 fixed primes passed, extra lifts " << lifted << endl;
}

void initial() {
    auto S=signs(1,1);
    for (int x=1; x<B/2; x++) if (gcd(x,B)==1) {
        base.push_back(x);
        if (Int(x)*x%B==1) diagonal.push_back(x);
        for (int y:base) if (y!=1 && !(x==y && Int(x)*x%B==1))
            require(S[x]^S[y]^S[Int(x)*y%B]);
    }
    cout << base.size() << " base representatives, " << diagonal.size()
         << " involutions including identity\n";
}

void one_slot(int t) {
    int n=B*t;
    auto S=signs(t,1);
    auto check = [&](int i,int j) {
        if (i==j && Int(i)*i%n==1) return;
        if (!(S[i]^S[j]^S[Int(i)*j%n])) require(all_lifts(i,j,t));
    };
    // The second coordinate is 1 modulo B. Ignore values 1 modulo n.
    for (int x:base) for (int i=x; i<n; i+=B) if (i%t && i!=1)
        for (int j=B+1; j<n; j+=B) if (j%t) check(i,j);
    // The base residues are the same nonidentity involution.
    for (int x:diagonal) if (x!=1)
        for (int i=x; i<n; i+=B) if (i%t)
            for (int j=x; j<=i; j+=B) if (j%t) check(i,j);
}

// When t>u>z and t,u have incompatible nonempty types,
// both residues at z are forced to be 1 by the earlier pair checks.
bool earlier(int x,int y,int t,int u) {
    Int n=Int(B)*t*u;
    for (int z:slots) if (z<u && z<=97) {
        auto lift = [&](Int a) {
            while (a%z!=1) a+=n;
            return a;
        };
        Int a=lift(x), b=lift(y);
        for (int l:trials[t*u*z]) if (negative(a,b,n*z,l)) {
            extra++;
            return true;
        }
    }
    return false;
}

void two_slots(int t,int u) {
    int k=t*u;
    auto S=signs(k,B);
    auto check = [&](int a,int b) {
        a%=k;
        b%=k;
        if (S[a]^S[b]^S[(Int(a)*b*B+a+b)%k]) return;
        int x=1+B*a, y=1+B*b;
        require(earlier(x,y,t,u) || all_lifts(x,y,k));
    };
    int i0=0, j0=0;
    for (int i=u; i<k; i+=u) if ((1+B*i)%t==t-1) i0=i;
    for (int j=t; j<k; j+=t) if ((1+B*j)%u==u-1) j0=j;
    require(i0 && j0);
    for (int i=u; i<k; i+=u) if ((1+B*i)%t)
        for (int j=t; j<k; j+=t) if ((1+B*j)%u) {
            check(i,j);
            if (i==i0) check(i,i+j);
            if (j==j0) check(j,i+j);
        }
}

int main() {
    prepare();
    fixed_primes();
    initial();
    for (int t:slots) one_slot(t);
    cout << "43 single slots passed, cumulative lifts " << lifted << endl;
    int count=0;
    for (int t:slots) for (int u:slots) if (u<t) {
        two_slots(t,u);
        count++;
    }
    require(count==903);
    cout << count << " pairs passed, earlier slots " << extra
         << ", cumulative lifts " << lifted << endl;
}
