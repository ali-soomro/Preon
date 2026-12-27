// Insert Delete GetRandom O(1)
//
// Build a set that can also pick one of its items at random, each with the same
// chance. add and remove return true if they changed anything, and false if the item
// was already there, or wasn't there. All three must be quick, however many items
// there are. pick is only used when there's something to pick.
//
// https://leetcode.com/problems/insert-delete-getrandom-o1
// Press Cmd+B to run the tests, which are in tests/test_insert_delete_getrandom_o1.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

class RandomSet {
public:
    bool add(int x) {
        if (at.count(x)) return false;
        at[x] = items.size();
        items.push_back(x);
        return true;
    }
    bool remove(int x) {
        auto found = at.find(x);
        if (found == at.end()) return false;
        // The last one takes its place.
        items[found->second] = items.back();
        at[items.back()] = found->second;
        items.pop_back();
        at.erase(x);
        return true;
    }
    int pick() { return items[rand() % items.size()]; }
private:
    vector<int> items;
    unordered_map<int, int> at;
};
