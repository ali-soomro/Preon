// Sort Colors
//
// The list contains only 0, 1 and 2. Put it in order by changing the list itself,
// without returning anything. Don't use sort or sorted. Can you do it in one pass?
//
// [2, 0, 1] becomes [0, 1, 2]
//
// https://leetcode.com/problems/sort-colors
// Press Cmd+B to run the tests, which are in tests/test_sort_colors.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

void sort_colors(vector<int>& colors) {
    int low = 0, i = 0, high = colors.size() - 1;
    while (i <= high) {
        if (colors[i] == 0) swap(colors[low++], colors[i++]);
        else if (colors[i] == 2) swap(colors[i], colors[high--]);
        else i++;
    }
}
