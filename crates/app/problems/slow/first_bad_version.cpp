// First Bad Version
//
// Versions are numbered 1 to n. From one version on, all of them are bad.
// is_bad(version) tells you whether one is. Return the first bad version, asking as
// few times as you can. Some numbers are nearly as big as their type allows, so mind
// overflow along the way. The result always fits.
//
// n = 5 with 4 and 5 bad -> 4
//
// https://leetcode.com/problems/first-bad-version
// Press Cmd+B to run the tests, which are in tests/test_first_bad_version.cpp.

#include <algorithm>
#include <climits>
#include <functional>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int first_bad(int n, function<bool(int)> is_bad) {
    for (int version = 1; ; version++)
        if (is_bad(version)) return version;
}
