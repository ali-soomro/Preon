// Candy
//
// Children stand in a row, each with a rating. Everyone gets at least one sweet, and a
// child with a higher rating than the one next to them gets more sweets than that
// neighbour. Return the smallest number of sweets you need. There can be very many
// children. Some numbers are nearly as big as their type allows, so mind overflow
// along the way. The result always fits.
//
// [1, 0, 2] -> 5, handing out 2, 1 and 2
//
// https://leetcode.com/problems/candy
// Press Cmd+B to run the tests, which are in tests/test_candy.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int fewest_sweets(vector<int>& ratings) {
    int size = ratings.size(), total = 0;
    vector<int> sweets(size, 1);
    for (bool changed = true; changed;) {
        changed = false;
        for (int i = 0; i < size; i++)
            for (int j : {i - 1, i + 1})
                if (j >= 0 && j < size && ratings[i] > ratings[j] && sweets[i] <= sweets[j]) {
                    sweets[i] = sweets[j] + 1;
                    changed = true;
                }
    }
    for (int count : sweets) total += count;
    return total;
}
