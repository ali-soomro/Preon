// Word Ladder
//
// Get from the first word to the last by changing one letter at a time. Every word on
// the way, and the last one, must be in the list. Return how many words the shortest
// route has, counting both ends, or 0 if there isn't one.
//
// "hit" to "cog" with ["hot", "dot", "dog", "lot", "log", "cog"] -> 5: hit, hot, dot,
// dog, cog
//
// https://leetcode.com/problems/word-ladder
// Press Cmd+B to run the tests, which are in tests/test_word_ladder.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

bool one_apart(const string& a, const string& b) {
    int different = 0;
    for (int i = 0; i < a.size(); i++) different += a[i] != b[i];
    return different == 1;
}

int ladder(string begin, string end, vector<string>& words) {
    unordered_set<string> left(words.begin(), words.end());
    vector<string> now = {begin};
    left.erase(begin);
    for (int count = 1; !now.empty(); count++) {
        vector<string> next;
        for (string& word : now) {
            if (word == end) return count;
            for (auto other = left.begin(); other != left.end();) {
                if (one_apart(word, *other)) {
                    next.push_back(*other);
                    other = left.erase(other);
                } else {
                    other++;
                }
            }
        }
        now = next;
    }
    return 0;
}
