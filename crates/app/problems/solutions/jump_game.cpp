// Jump Game
//
// You start at the first position. Each number is how far you can jump from there at
// most, to the right. Return true if you can get to the last position. The list can be
// very long, so marking every position you can reach from each one is too slow.
//
// [2, 3, 1, 1, 4] -> true, but [3, 2, 1, 0, 4] -> false, because you always end up at
// the 0
//
// https://leetcode.com/problems/jump-game
// Press Cmd+B to run the tests, which are in tests/test_jump_game.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

bool can_reach_end(vector<int>& jumps) {
    int far = 0;
    for (int i = 0; i < jumps.size(); i++) {
        if (i > far) return false;
        far = max(far, i + jumps[i]);
    }
    return true;
}
