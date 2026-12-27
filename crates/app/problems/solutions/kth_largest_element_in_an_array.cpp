// Kth Largest Element in an Array
//
// Return the k-th biggest number, where 1 means the biggest. Equal numbers each count.
// Try it without putting the whole list in order. Some numbers are nearly as big as
// their type allows, so mind overflow along the way. The result always fits.
//
// [3, 2, 1, 5, 6, 4] and 2 -> 5
//
// https://leetcode.com/problems/kth-largest-element-in-an-array
// Press Cmd+B to run the tests, which are in tests/test_kth_largest_element_in_an_array.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int kth_largest(vector<int>& numbers, int k) {
    // The k biggest so far, with the smallest of them on top.
    priority_queue<int, vector<int>, greater<int>> biggest;
    for (int n : numbers) {
        biggest.push(n);
        if (biggest.size() > k) biggest.pop();
    }
    return biggest.top();
}
