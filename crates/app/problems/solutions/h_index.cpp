// H-Index
//
// Each number says how often one of a researcher's papers was cited. Return the
// biggest h for which at least h papers were cited at least h times each.
//
// [3, 0, 6, 1, 5] -> 3, because three papers have at least 3 citations
//
// https://leetcode.com/problems/h-index
// Press Cmd+B to run the tests, which are in tests/test_h_index.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int h_index(vector<int>& citations) {
    sort(citations.rbegin(), citations.rend());
    int h = 0;
    while (h < citations.size() && citations[h] > h) h++;
    return h;
}
