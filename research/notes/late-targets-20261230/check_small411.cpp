// Exact finite sweep for M413. Build with c++ -std=c++17 -O3 check_small411.cpp.
// The only external mathematical inputs are the initial ceiling word and 0<u<2b/3.
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>

using UInt = std::uint64_t;

constexpr unsigned prefix=15, steps=256;
constexpr UInt ceiling(unsigned i) { return (24727ULL*i+15600)/15601; }
constexpr UInt three_power(unsigned n) { return n==0 ? 1 : 3*three_power(n-1); }
constexpr UInt modulus=three_power(prefix);
constexpr UInt stride=1ULL<<ceiling(prefix);
constexpr UInt limit=1000000000;
static_assert(ceiling(prefix)-ceiling(prefix-1)==1, "do not split a pair");
static_assert(ceiling(steps)-ceiling(steps-1)==1, "do not split a pair");
static_assert(modulus==14348907 && stride==16777216);

struct Sieve {
    std::array<unsigned,steps+2> R{};
    Sieve() {
        for(unsigned j=1;j<=steps;++j) R[j]=1u<<(ceiling(j)-ceiling(j-1));
    }
    // Pair test at its later phase, before applying 4 and then 2 backwards.
    bool pass(UInt& d, unsigned first, unsigned last) const {
        for(unsigned j=first;j<=last;++j) {
            if(R[j+1]==2 && (d%9==1 || d%9==8)) return false;
            d=(R[j]*d+1)/3;
        }
        return true;
    }
};

int main() {
    const Sieve sieve;
    std::vector<UInt> good;
    UInt bases=0;
    for(UInt v=0;v<modulus;++v) {
        UInt w=v;
        if(!sieve.pass(w,1,prefix)) continue;
        ++bases;
        for(UInt k=(v==0 ? 1 : 0);k*modulus+v<=limit;++k) {
            UInt d=w+k*stride;
            if(sieve.pass(d,prefix+1,steps)) good.push_back(v+k*modulus);
        }
    }
    std::cout<<"base residues "<<bases<<", survivors";
    for(UInt u:good) std::cout<<" "<<u;
    std::cout<<"\n";
    return bases==3176523 && good==std::vector<UInt>{2,3,4,5,56,57,58,59} ? 0 : 1;
}
