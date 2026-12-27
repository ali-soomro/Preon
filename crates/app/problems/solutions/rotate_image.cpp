// Rotate Image
//
// Turn the square grid a quarter to the right, so that the first row becomes the last
// column. Change the grid itself, without returning anything. Try it without making a
// second grid.
//
// [[1, 2], [3, 4]] becomes [[3, 1], [4, 2]]
//
// https://leetcode.com/problems/rotate-image
// Press Cmd+B to run the tests, which are in tests/test_rotate_image.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

void rotate(vector<vector<int>>& grid) {
    reverse(grid.begin(), grid.end());
    for (int r = 0; r < grid.size(); r++)
        for (int c = 0; c < r; c++) swap(grid[r][c], grid[c][r]);
}
