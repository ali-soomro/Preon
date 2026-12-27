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
    int count = 0, end = 0, far = 0;
    for (int i = 0; i + 1 < jumps.size(); i++) {
        far = max(far, i + jumps[i]);
        if (i == end) {
            count++;
            end = far;
        }
    }
    return count;
}
