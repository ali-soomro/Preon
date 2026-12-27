// Search a 2D Matrix
//
// Every row of the grid is in order, and each row starts with a bigger number than the
// one before ends with. Return true if the target is in the grid. Don't look at every
// number. Copying a part counts as looking at everything in it.
//
// https://leetcode.com/problems/search-a-2d-matrix
// Press Cmd+B to run the tests, which are in tests/test_search_a_2d_matrix.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

bool contains(vector<vector<int>>& grid, int target) {
    for (auto& row : grid)
        for (int n : row)
            if (n == target) return true;
    return false;
}
