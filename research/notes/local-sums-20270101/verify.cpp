// M692. Forward iteration with an independently computed stopping shortcut.
// No data or code from the record recursion is read.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>

int main() {
    constexpr int small = 1 << 14;
    std::vector<uint64_t> cap(small);
    for (int i = 1; i < small; ++i) {
        uint64_t z = i;
        int steps = 0;
        cap[i] = z;
        while (z != 1) {
            if (++steps > 10000 || z > (UINT64_MAX-1)/3) return 2;
            if (z % 2) z = 3*z + 1;
            z /= 2;
            cap[i] = std::max(cap[i], z);
        }
    }
    for (int m = 5; m <= 27; ++m) {
        int x = 1 << m;
        std::vector<int> counts(2*x/3+2), later(counts);
        int longest = 0, witness = 0, end = 0, late = 0, overdue = 0;
        for (int v = x; v < 2*x; ++v) {
            // A crossing must occur before a repeat among 1,...,v.
            int z = v;
            for (int i = 1; i <= v; ++i) {
                if (z < small && cap[z] <= static_cast<uint64_t>(v)) break;
                if (z & 1) z = z + (z+1)/2;
                else z /= 2;
                if (z <= v) continue;
                if (z % 3 != 2 || z > 3*x) return 3;
                if (i > longest) {
                    longest = i;
                    witness = v;
                    end = z;
                }
                if (i > 7*m) ++overdue;
                else {
                    ++counts[(z-x)/3];
                    if (i > m) {
                        ++later[(z-x)/3];
                        ++late;
                    }
                }
                break;
            }
        }
        auto first = std::max_element(counts.begin(), counts.end());
        int base = x+(2-x%3);
        std::cout << m << ' ' << *first << ' ' << base+3*(first-counts.begin())
                  << ' ' << *std::max_element(later.begin(), later.end())
                  << ' ' << late << ' ' << overdue << ' ' << longest
                  << ' ' << witness << ' ' << end << std::endl;
    }
}
