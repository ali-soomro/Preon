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

int smallest_path(vector<vector<int>>& triangle) {
    vector<int> below = triangle.back();
    for (int row = triangle.size() - 2; row >= 0; row--)
        for (int i = 0; i <= row; i++) below[i] = triangle[row][i] + min(below[i], below[i + 1]);
    return below[0];
}
