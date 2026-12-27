// LRU Cache
//
// Build a store with limited space. When it's full and a new key is added, the one
// that hasn't been used for the longest time is removed. Both get and put count as
// using a key. get returns -1 for a key that isn't there. Both must be quick, however
// much is stored.
//
// https://leetcode.com/problems/lru-cache
// Press Cmd+B to run the tests, which are in tests/test_lru_cache.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

class LRUCache {
public:
    LRUCache(int capacity) : capacity(capacity) {}
    int get(int key) {
        for (int i = 0; i < items.size(); i++)
            if (items[i].first == key) {
                auto item = items[i];
                items.erase(items.begin() + i);
                items.push_back(item);
                return item.second;
            }
        return -1;
    }
    void put(int key, int value) {
        for (int i = 0; i < items.size(); i++)
            if (items[i].first == key) {
                items.erase(items.begin() + i);
                break;
            }
        items.push_back({key, value});
        if (items.size() > capacity) items.erase(items.begin());
    }
private:
    int capacity;
    vector<pair<int, int>> items;
};
