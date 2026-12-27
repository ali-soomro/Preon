// Permutations
//
// Return every possible order of the numbers, which are all different. The orders can
// come in any sequence.
//
// [1, 2, 3] -> [1, 2, 3], [1, 3, 2], [2, 1, 3] and three more
//
// https://leetcode.com/problems/permutations
// Press Cmd+B to run the tests, which are in tests/test_permutations.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

vector<vector<int>> permutations(vector<int>& numbers) {
    vector<vector<int>> found;
    sort(numbers.begin(), numbers.end());
    do found.push_back(numbers);
    while (next_permutation(numbers.begin(), numbers.end()));
    return found;
}
