// Twin primes and a more general Pell product. See pell-twins.md.
// g++ -std=c++17 -O3 -fopenmp pell-twins.cpp -o pell-twins
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <utility>
#include <string>
#include <vector>
using namespace std;
using Word = uint64_t;
constexpr int limit=232000, shifted=120000, base=55440, step=512;
static_assert(limit<step*step);
vector<int> primes;

void require(bool yes) {
    if (!yes) {
        cerr << "Check failed.\n";
        abort();
    }
}

void sieve() {
    vector<bool> composite(limit+1);
    for (int p=2; p<=limit; p++) if (!composite[p]) {
        primes.push_back(p);
        for (int j=p+p; j<=limit; j+=p) composite[j]=true;
    }
}

bool prime(int n) {
    require(3<=n && n<=800000001);
    for (int p:primes) {
        if (Word(p)*p>Word(n)) return true;
        if (n%p==0) return false;
    }
    abort();
}

int power(Word x, int e, int l) {
    Word y=1;
    for (; e; e/=2, x=x*x%l) if (e&1) y=y*x%l;
    return y;
}

// Return P_n, P_(n+1).
pair<int,int> pell(int n, int l) {
    if (!n) return {0,1};
    auto [a,b]=pell(n/2,l);
    int x=2LL*a*(b+l-a)%l, y=(1LL*a*a+1LL*b*b)%l;
    return n%2 ? make_pair(y,int((2LL*y+x)%l)) : make_pair(x,y);
}

int period(int l) {
    return l%8==1 || l%8==7 ? l-1 : 2*(l+1);
}

void initial() {
    constexpr int T=4*base;
    vector<int> a;
    for (int n=0; n<=T/2; n+=2) a.push_back(n);
    for (int l:primes) if (l>2 && T%period(l)==0) {
        require(pell(T,l)==make_pair(0,1));
        int count=0;
        for (int n:a) {
            int x=pell((n+T-1)%T,l).first, y=pell(n+1,l).first;
            int z=pell((1LL*n*n+T-1)%T,l).first;
            if (power(Word(x)*y%l*z%l,l/2,l)!=l-1) a[count++]=n;
        }
        a.resize(count);
    }
    require(a==vector<int>({0,2,base,2*base-2,2*base}));
    for (int n:a) if (n%6==0) require(n%base==0);
    cout << "Base residues up to reflection:";
    for (int n:a) cout << " " << n;
    cout << endl;
}

// For 0 <= x < 2^64, multiplication by the reciprocal underestimates
// floor(x/m) by at most one. Correct it with one subtraction.
struct Reduce {
    Word m,rec;
    explicit Reduce(int l):m(l),rec(~Word(0)/m) {}
    unsigned operator()(Word x) const {
        Word a=x-Word((__uint128_t(x)*rec)>>64)*m;
        return a>=m ? a-m : a;
    }
    bool negative(Word x) const {
        Word y=1;
        for (int e=m/2; e; e/=2, x=(*this)(x*x))
            if (e&1) y=(*this)(y*x);
        return y==m-1;
    }
};

struct Pair { Word x,p; }; // x+p sqrt(2)
Pair mul(Pair a, Pair b, Reduce red) {
    return {red(a.x*b.x+2*a.p*b.p), red(a.x*b.p+a.p*b.x)};
}

// Decide k | base times the product of all primes from 13 up to but excluding r.
bool available(int k, int r) {
    int n=k/gcd(k,base);
    for (int p:primes) {
        if (p>n) break;
        if (n%p) continue;
        if (p<=11 || p>=r || n/p%p==0) return false;
        n/=p;
    }
    return n==1;
}

struct Stats { int count, largest; };
template<bool plus_two, bool repeated=false>
Stats lift(int r) {
    vector<int> a;
    // j is the residue of n in the zero branch or n-2 in the other.
    for (int j=1; j<=((plus_two || repeated) ? r-1 : r/2); j++)
        if (!repeated || (j!=1 && j!=r-1)) a.push_back(j);
    int count=0, largest=0;
    const Reduce mod_r(r);
    for (int k=2; k<=100000 && 1LL*k*r<=800000000; k+=2) {
        if (!available(k,r)) continue;
        for (int l:{k*r+1,k/2*r-1}) {
            if (l%2==0 || k*r%period(l) || !prime(l)) continue;
            require(pell(k*r,l)==make_pair(0,1));
            auto [u,v]=pell(k,l);
            if (!u) continue; // uninformative test
            ++count;
            largest=max(largest,l);
            const Reduce red(l);
            Pair low[step+1], high[step];
            low[0]=high[0]={1,0};
            low[1]={Word((v+l-u)%l),Word(u)};
            for (int i=2; i<=step; i++) low[i]=mul(low[i-1],low[1],red);
            for (int i=1; i*step<r; i++) high[i]=mul(high[i-1],low[step],red);
            auto at=[&](int h) { return mul(low[h%step],high[h/step],red); };
            int inv=power(k%r,r-2,r);
            require(1LL*inv*k%r==1);
            int left=0;
            for (int j:a) {
                int h=mod_r(Word(j)*inv);
                Pair b=at(h);
                Pair c=at(mod_r(Word(h)*(plus_two ? j+4 : j)));
                // P_(n-1) P_(n+1) = 1+P_n^2 for even n.
                Word z=plus_two ? red(2*b.x+3*b.p) : b.p;
                Word w=plus_two ? red(5*c.x+7*c.p) : (c.x+l-c.p);
                Word f=red(red(1+z*z)*w);
                if constexpr (repeated) {
                    // p=n-1, q=n+1. Exponents p^2 and p^2 q both have constant 1.
                    Pair d=at(mod_r(Word(h)*(j+r-2)));
                    Pair e=at(mod_r(Word(h)*mod_r(Word(j)*(j-1)+r-1)));
                    f=red(red(b.x+l-b.p)*Word(red(w)));
                    f=red(f*red(d.x+d.p));
                    f=red(f*red(e.x+e.p));
#ifdef CHECK_DIRECT
                    int H=k*r;
                    Word p=(Word(k)*h+H-1)%H, q=(p+2)%H;
                    Word u=pell(p,l).first;
                    for (Word t:{p*p%H,p*q%H,p*p%H*q%H})
                        u=u*pell(t,l).first%l;
                    require(u==f);
#endif
                }
                if (!red.negative(f)) a[left++]=j;
            }
            a.resize(left);
            if (a.empty()) return {count,largest};
        }
    }
    cerr << "Unresolved lift at " << r << endl;
    abort();
}

template<bool plus_two, bool repeated=false>
void check(int bound, int digits_required) {
    vector<int> slots;
    for (int r:primes) if (r>11 && r<=bound) slots.push_back(r);
    vector<Stats> result(slots.size());
    // Each row proves one implication conditional on the preceding rows.
    #pragma omp parallel for schedule(dynamic,4)
    for (int i=0; i<int(slots.size()); i++) result[i]=lift<plus_two,repeated>(slots[i]);
    int peak=0,largest=0;
    // Exact base-10^9 limbs of the final modulus, least significant first.
    vector<int> digits={base};
    for (size_t i=0; i<slots.size(); i++) {
        peak=max(peak,result[i].count);
        largest=max(largest,result[i].largest);
        Word carry=0;
        for (int &d:digits) {
            Word t=Word(d)*slots[i]+carry;
            d=t%1000000000;
            carry=t/1000000000;
        }
        if (carry) digits.push_back(carry);
    }
    cout << slots.size() << " lifts, largest trial prime " << largest
         << ", maximum trials in one lift " << peak << "\n";
    int size=9*(digits.size()-1);
    for (int v=digits.back(); v; v/=10) size++;
    require(size>=digits_required);
    cout << "Modulus digits: " << size << endl;
}

// Check small twin pairs independently so that the lift can omit n=+/-1 mod r.
void small_twins() {
    int pairs=0;
    for (int p:primes) if (p>2 && prime(p+2)) {
        ++pairs;
        for (Word v:{p,p+2}) {
            bool done=false;
            for (int l:primes) if (l>2) {
                int H=period(l);
                require(pell(H,l)==make_pair(0,1));
                Word f=1;
                for (Word j:{v,v*p,v*(p+2),v*p*(p+2)})
                    f=f*pell(j%H,l).first%l;
                if (power(f,l/2,l)==l-1) { done=true; break; }
            }
            require(done);
        }
    }
    cout << "Small pairs: " << pairs << endl;
}

int main(int argc, char** argv) {
    sieve();
    if (argc==2 && string(argv[1])=="--powers") {
        // Base n=0 (mod 55440) follows from pell-twins-powers.py.
        cout << "Repeated prime branch" << endl;
        small_twins();
        check<false,true>(limit,100601);
        return 0;
    }
    require(argc==1);
    initial();
    cout << "Zero branch" << endl;
    check<false>(limit,100601);
    cout << "Shifted branch" << endl;
    check<true>(shifted,51001);
}
