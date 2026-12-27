// Unique Paths
//
// A robot is in the top left corner of a grid and can only move right or down. Return
// how many different ways there are to the bottom right corner. Working out the same
// thing again and again is too slow. The number always fits in a long long.
//
// 2 rows and 3 columns -> 3
//
// https://leetcode.com/problems/unique-paths
// Press Cmd+B to run the tests, which are in tests/test_unique_paths.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

long long paths(int rows, int columns) {
    vector<long long> row(columns, 1);
    for (int r = 1; r < rows; r++)
        for (int c = 1; c < columns; c++) row[c] += row[c - 1];
    return row.back();
}
