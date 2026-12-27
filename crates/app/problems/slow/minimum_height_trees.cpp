// Minimum Height Trees
//
// Nodes 0 to count - 1 are linked so that there's exactly one route between any two.
// You can pick up this tree by any node, which becomes the root. Return the nodes that
// give the lowest height, in any order. There are always one or two. There can be very
// many nodes, so trying each one as the root is too slow.
//
// 4 nodes with [[1, 0], [1, 2], [1, 3]] -> [1]
//
// https://leetcode.com/problems/minimum-height-trees
// Press Cmd+B to run the tests, which are in tests/test_minimum_height_trees.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

vector<int> best_roots(int count, vector<vector<int>>& links) {
    vector<vector<int>> near(count);
    for (auto& link : links) {
        near[link[0]].push_back(link[1]);
        near[link[1]].push_back(link[0]);
    }
    vector<int> best;
    int lowest = INT_MAX;
    for (int root = 0; root < count; root++) {
        vector<int> depth(count, -1), waiting = {root};
        depth[root] = 0;
        for (int i = 0; i < waiting.size(); i++)
            for (int other : near[waiting[i]])
                if (depth[other] < 0) {
                    depth[other] = depth[waiting[i]] + 1;
                    waiting.push_back(other);
                }
        int height = depth[waiting.back()];
        if (height < lowest) best.clear();
        lowest = min(lowest, height);
        if (height == lowest) best.push_back(root);
    }
    return best;
}
