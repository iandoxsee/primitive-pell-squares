// Independent replay using exact powers in Z[sqrt(2)] and GMP Jacobi.
// g++ -O2 -std=c++17 pell-eight-replay.cpp -lgmpxx -lgmp -o eight
#include <cstdlib>
#include <gmpxx.h>
#include <iostream>
#include <stdexcept>
using Z = mpz_class;
struct Unit {
    Z x, p;
    Unit operator*(const Unit& other) const {
        return {x*other.x + 2*p*other.p, x*other.p + p*other.x};
    }
};
Unit power(long n) {
    Unit u{1,0}, v{1,1};
    while (n>0) {
        if (n&1) u = u*v;
        n >>= 1;
        if (n) v = v*v;
    }
    return u;
}
void check(const Z& x, const Z& M, bool negative) {
    if (mpz_jacobi(x.get_mpz_t(), M.get_mpz_t()) != (negative ? -1 : 1))
        throw std::logic_error("Jacobi sign mismatch");
}
int main() {
    int count = 0;
    for (int a=2; a<=10; ++a) {
        long k = 1L<<(2*a-2);
        Unit z = power(k);
        Z M = power(2*k).x;
        for (long x=-16; x<=16; ++x) {
            // At a=2 invert x = t + 4*binom(t,2) modulo eight.
            long t = ((a>2 ? x : x-2*x*(x-1))%8 + 8)%8;
            long j = 1+(1L<<a)*x;
            Unit l = power(std::abs(j-1)/2), g = power(std::abs(j));
            Z odd = l.x+(j<0 ? -1 : 1)*(1+2*z.p)*l.p;
            Z even = g.x+2*z.x*g.p-1; // Use the positive index here.
            bool neg = t==3 || t==5;
            bool neg2 = a==2 ? (t==5 || t==7) : a==3 ? (t==1 || t==7) : neg;
            check(odd, M, neg);
            check(even, M, neg2);
            count += 2;
        }
        std::cout << "Through level " << a << " checked " << count << " signs\n";
    }
}
