// Search Insert Position
//
// The numbers are in order and all different. Return the target's position, or the
// position where it would have to go to keep them in order. Halve what's left to
// search each time, instead of looking at every number. Copying a part counts as
// looking at everything in it. Some numbers are nearly as big as their type allows, so
// mind overflow along the way. The result always fits.
//
// [1, 3, 5, 6] and 2 -> 1
//
// https://leetcode.com/problems/search-insert-position
// Press Cmd+B to run the tests, which are in tests/test_search_insert_position.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int insert_position(vector<int>& numbers, int target) {
    int low = 0, high = numbers.size();
    while (low < high) {
        int middle = low + (high - low) / 2;
        if (numbers[middle] < target) low = middle + 1;
        else high = middle;
    }
    return low;
}
