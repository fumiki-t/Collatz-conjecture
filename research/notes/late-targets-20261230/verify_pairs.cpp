// Independent check of the M413 sweep. Read the claimed output on stdin.
// Compile as C++17. Rebuild the word from 3^i and solve the two-step equation.
#include <cstdint>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

using Integer = std::int64_t;
constexpr Integer limit = 1000000000;
constexpr unsigned steps = 256;

struct Block {
    unsigned length = 0;
    Integer numerator = 1, modulus = 1;
    std::vector<Integer> outputs;
};

int main() {
    std::vector<int> power{1}, factors;
    for (unsigned i = 1; i <= steps; ++i) {
        auto before = (i == 1 ? 0u : power.size());
        int carry = 0;
        for (auto& bit : power) {
            int value = 3 * bit + carry;
            bit = value & 1;
            carry = value / 2;
        }
        while (carry) {
            power.push_back(carry & 1);
            carry /= 2;
        }
        if (power.size() <= before || power.size() > before + 2) return 2;
        factors.push_back(1 << (power.size() - before));
    }
    // Group 4,2 into one inverse map. For each residue recover a unique
    // correction by 8*output = 9*input + correction. Single steps use 4/3.
    std::vector<Block> blocks;
    unsigned i = 0;
    while (i < steps) {
        unsigned first = i;
        Block block;
        std::vector<bool> paired;
        while (i < steps && i - first < 8) {
            if (factors[i] != 4) return 3;
            bool pair = i + 1 < steps && factors[i+1] == 2;
            paired.push_back(pair);
            i += pair ? 2 : 1;
            block.numerator *= pair ? 8 : 4;
            block.modulus *= pair ? 9 : 3;
        }
        block.length = i - first;
        for (Integer r = 0; r < block.modulus; ++r) {
            Integer value = r;
            for (bool pair : paired) {
                Integer p = pair ? 8 : 4, q = pair ? 9 : 3;
                Integer next = -1;
                for (int c = -5; c <= 5; ++c) {
                    int magnitude = c < 0 ? -c : c;
                    if (pair ? (magnitude == 1 || magnitude == 4) : magnitude > 1) continue;
                    if ((p * value - c) % q == 0) {
                        if (next != -1) return 4;
                        next = (p * value - c) / q;
                    }
                }
                value = next;
                if (value == -1) break;
            }
            block.outputs.push_back(value);
        }
        blocks.push_back(block);
    }
    // Every shift by a modulus preserves the tests and adds the numerator.
    std::vector<Integer> found;
    for (Integer start = 1; start <= limit; ++start) {
        Integer value = start;
        bool accepted = true;
        for (const auto& block : blocks) {
            Integer tail = block.outputs[value % block.modulus];
            if (tail < 0) {accepted = false; break;}
            value = tail + block.numerator * (value / block.modulus);
        }
        if (accepted) found.push_back(start);
    }
    Integer bases = 1;
    for (unsigned j = 0; j < 15; ++j) {
        if (factors[j] != 4) return 5;
        if (j + 1 < 15 && factors[j+1] == 2) {bases *= 7; ++j;}
        else bases *= 3;
    }
    std::ostringstream expected;
    expected << "base residues " << bases << ", survivors";
    for (auto u : found) expected << " " << u;
    std::string claim, extra;
    if (!std::getline(std::cin, claim) || std::getline(std::cin, extra) ||
        claim != expected.str()) {
        std::cerr << "rejected, computed " << expected.str() << "\n";
        return 1;
    }
    std::cout << "accepted " << expected.str() << "\n";
}
