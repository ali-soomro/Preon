// Triangle
//
// Each row of the triangle has one number more than the one above. Go from the top to
// the bottom row. From position i you can go to position i or i + 1 of the next row.
// Return the smallest sum you can get on the way.
//
// https://leetcode.com/problems/triangle
// Press Cmd+B to run the tests, which are in tests/test_triangle.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int smallest_from(vector<vector<int>>& triangle, int row, int i) {
    if (row == triangle.size()) return 0;
    return triangle[row][i] + min(smallest_from(triangle, row + 1, i), smallest_from(triangle, row + 1, i + 1));
}

int smallest_path(vector<vector<int>>& triangle) {
    return smallest_from(triangle, 0, 0);
}
