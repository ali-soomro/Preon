// Jump Game II
//
// You start at the first position. Each number is how far you can jump from there at
// most, to the right. Return the smallest number of jumps to the last position. It can
// always be reached. The list can be very long, so trying every jump from every
// position is too slow.
//
// [2, 3, 1, 1, 4] -> 2, going one step to the 3 and then to the end
//
// https://leetcode.com/problems/jump-game-ii
// Press Cmd+B to run the tests, which are in tests/test_jump_game_ii.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int fewest_jumps(vector<int>& jumps) {
    int size = jumps.size();
    vector<int> best(size, size);
    best[0] = 0;
    for (int i = 0; i < size; i++)
        for (int j = i + 1; j < size && j <= i + jumps[i]; j++) best[j] = min(best[j], best[i] + 1);
    return best[size - 1];
}
