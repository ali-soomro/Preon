// Max Points on a Line
//
// Each point is [x, y], and no two are the same. Return the biggest number of points
// that lie on one straight line. The numbers go up to 100 million, so multiplying two
// of them takes more than an int.
//
// https://leetcode.com/problems/max-points-on-a-line
// Press Cmd+B to run the tests, which are in tests/test_max_points_on_a_line.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int most_on_a_line(vector<vector<int>>& points) {
    int count = points.size(), best = min(count, 2);
    for (int i = 0; i < count; i++)
        for (int j = i + 1; j < count; j++) {
            long long right = points[j][0] - points[i][0], up = points[j][1] - points[i][1];
            int here = 0;
            for (auto& p : points) here += right * (p[1] - points[i][1]) == up * (p[0] - points[i][0]);
            best = max(best, here);
        }
    return best;
}
