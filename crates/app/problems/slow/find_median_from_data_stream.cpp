// Find Median from Data Stream
//
// Numbers arrive one at a time. At any moment, find_median must return the middle one
// of all so far when they're put in order. With an even count, it's the average of the
// two in the middle. It must stay quick when there are many numbers.
//
// https://leetcode.com/problems/find-median-from-data-stream
// Press Cmd+B to run the tests, which are in tests/test_find_median_from_data_stream.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

class MedianFinder {
public:
    void add(int number) { items.push_back(number); }
    double find_median() {
        vector<int> sorted = items;
        sort(sorted.begin(), sorted.end());
        int middle = sorted.size() / 2;
        return sorted.size() % 2 ? sorted[middle] : sorted[middle - 1] / 2.0 + sorted[middle] / 2.0;
    }
private:
    vector<int> items;
};
