// Simplify Path
//
// Shorten the path of a folder. It starts with "/". One dot means the same folder, two
// dots mean one folder up, and several slashes count as one. Other names, even "...",
// are ordinary folders. Going up from the top stays at the top. The answer starts with
// "/" and has no "/" at the end, unless it's just "/".
//
// "/home/user/Documents/../Pictures" -> "/home/user/Pictures"
//
// https://leetcode.com/problems/simplify-path
// Press Cmd+B to run the tests, which are in tests/test_simplify_path.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

string simplify(string path) {
    vector<string> folders;
    string name;
    for (char c : path + "/") {
        if (c != '/') {
            name += c;
            continue;
        }
        if (name == "..") {
            if (!folders.empty()) folders.pop_back();
        } else if (!name.empty() && name != ".") {
            folders.push_back(name);
        }
        name = "";
    }
    string answer;
    for (string& folder : folders) answer += "/" + folder;
    return answer.empty() ? "/" : answer;
}
