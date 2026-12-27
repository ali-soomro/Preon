// Binary Search
//
// The numbers are in order and all different. Return the target's position, or -1 if
// it isn't there. Halve what's left to search each time, instead of looking at every
// number. Copying a part counts as looking at everything in it.
//
// [-1, 0, 3, 5, 9, 12] and 9 -> 4
//
// https://leetcode.com/problems/binary-search
// Press Cmd+B to run the tests, which are in tests/test_binary_search.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int search(vector<int>& numbers, int target) {
    int low = 0, high = numbers.size() - 1;
    while (low <= high) {
        int middle = low + (high - low) / 2;
        if (numbers[middle] == target) return middle;
        if (numbers[middle] < target) low = middle + 1;
        else high = middle - 1;
    }
    return -1;
}
