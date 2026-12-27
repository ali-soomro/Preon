// Reverse Bits
//
// Write the number with exactly 32 binary digits, turn those digits around, and return
// the number you get.
//
// 1 -> 2147483648, because the last digit becomes the first
//
// https://leetcode.com/problems/reverse-bits
// Press Cmd+B to run the tests, which are in tests/test_reverse_bits.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

uint32_t reverse_bits(uint32_t number) {
    uint32_t answer = 0;
    for (int i = 0; i < 32; i++) {
        answer = answer << 1 | (number & 1);
        number >>= 1;
    }
    return answer;
}
