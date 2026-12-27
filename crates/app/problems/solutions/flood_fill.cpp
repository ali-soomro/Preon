// Flood Fill
//
// The image is a grid of colour numbers. Like the paint bucket in a drawing app, start
// at one pixel and recolour it, together with all pixels of the same old colour that
// are connected to it up, down, left or right. Return the image.
//
// https://leetcode.com/problems/flood-fill
// Press Cmd+B to run the tests, which are in tests/test_flood_fill.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

vector<vector<int>> flood_fill(vector<vector<int>>& image, int row, int column, int color) {
    int old = image[row][column];
    if (old == color) return image;
    vector<pair<int, int>> waiting = {{row, column}};
    while (!waiting.empty()) {
        auto [r, c] = waiting.back();
        waiting.pop_back();
        if (r < 0 || c < 0 || r >= image.size() || c >= image[0].size() || image[r][c] != old) continue;
        image[r][c] = color;
        for (auto [a, b] : {pair{r + 1, c}, {r - 1, c}, {r, c + 1}, {r, c - 1}}) waiting.push_back({a, b});
    }
    return image;
}
