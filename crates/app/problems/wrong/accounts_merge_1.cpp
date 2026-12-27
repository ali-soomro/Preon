// Accounts Merge
//
// Each account is a list: a name, and then email addresses. Two accounts belong to the
// same person if they share an address, also by way of other accounts. The same name
// alone isn't enough. Return one account per person: the name, then all their
// addresses in alphabetical order. The people can be in any order.
//
// https://leetcode.com/problems/accounts-merge
// Press Cmd+B to run the tests, which are in tests/test_accounts_merge.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

#include <set>
unordered_map<string, string> parent, owner;

string first_of(string email) {
    return parent[email] == email ? email : parent[email] = first_of(parent[email]);
}

vector<vector<string>> merge_accounts(vector<vector<string>>& accounts) {
    for (auto& account : accounts)
        for (int j = 1; j < account.size(); j++) {
            if (!parent.count(account[j])) parent[account[j]] = account[j];
            owner[account[j]] = account[0];
            parent[first_of(account[j])] = first_of(account[1]);
        }
    unordered_map<string, set<string>> emails;
    for (auto& account : accounts)
        for (int j = 1; j < account.size(); j++) emails[first_of(account[j])].insert(account[j]);
    vector<vector<string>> answer;
    for (auto& [first, group] : emails) {
        answer.push_back({owner[first]});
        answer.back().insert(answer.back().end(), group.begin(), group.end());
    }
    return answer;
}
