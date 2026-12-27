// Summary Ranges
//
// The numbers are in order and all different. Describe them as briefly as you can:
// write "2->5" for numbers that follow each other, from the first to the last, and
// just "7" for one on its own. Return the texts in order. The numbers can be as small
// and as big as fits in 32 bits.
//
// [0, 1, 2, 4, 5, 7] -> ["0->2", "4->5", "7"]
//
// https://leetcode.com/problems/summary-ranges
// Press Cmd+B to run the tests, which are in tests/test_summary_ranges.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

vector<string> describe(vector<int>& numbers) {
    vector<string> answer;
    int size = numbers.size();
    for (int i = 0; i < size; i++) {
        int start = numbers[i];
        while (i + 1 < size && numbers[i + 1] == numbers[i] + 1) i++;
        answer.push_back(to_string(start) + (numbers[i] == start ? "" : "->" + to_string(numbers[i])));
    }
    return answer;
}
