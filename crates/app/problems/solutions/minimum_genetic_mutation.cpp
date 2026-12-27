// Minimum Genetic Mutation
//
// A gene is eight letters, each A, C, G or T. One change replaces one letter, and the
// result must be in the bank. Return the fewest changes that turn start into end, or
// -1 if there's no way. The start needn't be in the bank.
//
// https://leetcode.com/problems/minimum-genetic-mutation
// Press Cmd+B to run the tests, which are in tests/test_minimum_genetic_mutation.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int fewest_changes(string start, string end, vector<string>& bank) {
    unordered_map<string, int> steps = {{start, 0}};
    vector<string> waiting = {start};
    for (int i = 0; i < waiting.size(); i++) {
        string gene = waiting[i];
        if (gene == end) return steps[gene];
        for (string& other : bank) {
            int different = 0;
            for (int j = 0; j < gene.size(); j++) different += gene[j] != other[j];
            if (different != 1 || steps.count(other)) continue;
            steps[other] = steps[gene] + 1;
            waiting.push_back(other);
        }
    }
    return -1;
}
