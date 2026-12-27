// Spiral Matrix
//
// Read the grid in a spiral, starting at the top left: along the top, down the right
// side, back along the bottom, up the left side, and so on inwards. Return the values
// in that order.
//
// [[1, 2, 3], [4, 5, 6], [7, 8, 9]] -> [1, 2, 3, 6, 9, 8, 7, 4, 5]
//
// https://leetcode.com/problems/spiral-matrix
// Press Cmd+B to run the tests, which are in tests/test_spiral_matrix.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

vector<int> spiral(vector<vector<int>>& grid) {
    vector<int> answer;
    int top = 0, left = 0, bottom = grid.size() - 1, right = grid[0].size() - 1;
    while (top <= bottom && left <= right) {
        for (int c = left; c <= right; c++) answer.push_back(grid[top][c]);
        top++;
        for (int r = top; r <= bottom; r++) answer.push_back(grid[r][right]);
        right--;
        if (top <= bottom)
            for (int c = right; c >= left; c--) answer.push_back(grid[bottom][c]);
        bottom--;
        if (left <= right)
            for (int r = bottom; r >= top; r--) answer.push_back(grid[r][left]);
        left++;
    }
    return answer;
}
