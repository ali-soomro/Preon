// Product of Array Except Self
//
// For each position, multiply all the other numbers together. Return those products in
// the same order. Don't use division. It must be quick for long lists too. Every
// product fits in a long long.
//
// [1, 2, 3, 4] -> [24, 12, 8, 6]
//
// https://leetcode.com/problems/product-of-array-except-self
// Press Cmd+B to run the tests, which are in tests/test_product_of_array_except_self.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

vector<long long> products(vector<int>& numbers) {
    vector<long long> answer(numbers.size(), 1);
    long long before = 1, after = 1;
    for (int i = 0; i < numbers.size(); i++) {
        answer[i] = before;
        before *= numbers[i];
    }
    for (int i = numbers.size() - 1; i >= 0; i--) {
        answer[i] *= after;
        after *= numbers[i];
    }
    return answer;
}
