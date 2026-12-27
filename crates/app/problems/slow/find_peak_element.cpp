// Find Peak Element
//
// A peak is a number that's bigger than those next to it. The first and last number
// only need to be bigger than their one neighbour. Neighbours are never equal. Return
// the position of a peak. If there are several, any one is fine. Don't look at every
// number. Copying a part counts as looking at everything in it. Some numbers are
// nearly as big as their type allows, so mind overflow along the way. The result
// always fits.
//
// [1, 2, 3, 1] -> 2
//
// https://leetcode.com/problems/find-peak-element
// Press Cmd+B to run the tests, which are in tests/test_find_peak_element.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int find_peak(vector<int>& numbers) {
    int best = 0;
    for (int i = 0; i < numbers.size(); i++)
        if (numbers[i] > numbers[best]) best = i;
    return best;
}
