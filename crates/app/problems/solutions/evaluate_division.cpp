// Evaluate Division
//
// Each equation ["a", "b"] with its result 2.0 means that a / b = 2. Answer each
// question ["c", "d"] with the value of c / d, which can follow from several
// equations. The answer is -1 if it can't be worked out, or if a letter isn't in any
// equation.
//
// a / b = 2 and b / c = 3 -> a / c is 6, and b / a is 0.5
//
// https://leetcode.com/problems/evaluate-division
// Press Cmd+B to run the tests, which are in tests/test_evaluate_division.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

vector<double> divide(vector<vector<string>>& equations, vector<double>& results, vector<vector<string>>& questions) {
    unordered_map<string, vector<pair<string, double>>> near;
    for (int i = 0; i < equations.size(); i++) {
        string a = equations[i][0], b = equations[i][1];
        near[a].push_back({b, results[i]});
        near[b].push_back({a, 1 / results[i]});
    }
    vector<double> answers;
    for (auto& question : questions) {
        string from = question[0], to = question[1];
        // How many times bigger than each letter `from` is.
        unordered_map<string, double> found;
        vector<string> waiting;
        if (near.count(from)) {
            found[from] = 1;
            waiting.push_back(from);
        }
        for (int i = 0; i < waiting.size(); i++) {
            string now = waiting[i];
            for (auto& [next, value] : near[now])
                if (!found.count(next)) {
                    found[next] = found[now] * value;
                    waiting.push_back(next);
                }
        }
        answers.push_back(found.count(to) ? found[to] : -1);
    }
    return answers;
}
