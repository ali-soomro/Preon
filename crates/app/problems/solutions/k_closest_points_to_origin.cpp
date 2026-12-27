// K Closest Points to Origin
//
// Each point is [x, y]. Return the k points that are nearest to [0, 0], in any order.
// Distance is measured in a straight line. There's never a tie for the last place.
//
// [[1, 3], [-2, 2]] and 1 -> [[-2, 2]]
//
// https://leetcode.com/problems/k-closest-points-to-origin
// Press Cmd+B to run the tests, which are in tests/test_k_closest_points_to_origin.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

vector<vector<int>> closest(vector<vector<int>>& points, int k) {
    auto far = [](const vector<int>& p) { return p[0] * p[0] + p[1] * p[1]; };
    sort(points.begin(), points.end(), [&](auto& a, auto& b) { return far(a) < far(b); });
    points.resize(k);
    return points;
}
