// M692. Compute the first strict crossing by jumping between known records.
// Only even starts need storage. All 3*v+1 expressions fit in signed int.
#include <algorithm>
#include <iostream>
#include <vector>

struct Jump { int next, length; };

int main() {
    std::vector<Jump> even(1 << 27);
    for (int m = 0; m <= 27; ++m) {
        int x = 1 << m;
        std::vector<int> all(2*x/3+3), slow(all);
        int largest = 0, parent = 0, largest_slow = 0, late = 0, overdue = 0;
        int longest = 0, witness = 0, end = 0;
        for (int v = x; v < 2*x; ++v) {
            int n = v, t = 0;
            do {
                if (n % 2) {
                    n = (3*n+1)/2;
                    ++t;
                } else if (n == v) {
                    n /= 2;
                    ++t;
                } else {
                    const Jump a = even[n/2];
                    if (!a.next) break;
                    n = a.next;
                    t += a.length;
                }
            } while (n < v);
            if (n <= v) continue;
            if (!(v % 2)) even[v/2] = {n, t};
            if (t > longest) {
                longest = t;
                witness = v;
                end = n;
            }
            if (t > 7*m) {
                ++overdue;
                continue;
            }
            int idx = n/3-x/3;
            int value = ++all[idx];
            if (value > largest || (value == largest && n < parent)) {
                largest = value;
                parent = n;
            }
            if (t > m) {
                ++late;
                largest_slow = std::max(largest_slow, ++slow[idx]);
            }
        }
        if (m >= 5)
            std::cout << m << ' ' << largest << ' ' << parent << ' ' << largest_slow
                      << ' ' << late << ' ' << overdue << ' ' << longest
                      << ' ' << witness << ' ' << end << std::endl;
    }
}
