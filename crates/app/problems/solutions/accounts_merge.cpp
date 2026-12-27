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

int first_of(vector<int>& leader, int i) {
    while (leader[i] != i) i = leader[i] = leader[leader[i]];
    return i;
}

vector<vector<string>> merge_accounts(vector<vector<string>>& accounts) {
    vector<int> leader;
    unordered_map<string, int> owner;
    for (int i = 0; i < accounts.size(); i++) {
        leader.push_back(i);
        for (int j = 1; j < accounts[i].size(); j++) {
            int other = owner.try_emplace(accounts[i][j], i).first->second;
            leader[first_of(leader, i)] = first_of(leader, other);
        }
    }
    vector<vector<string>> emails(accounts.size()), answer;
    for (auto& [email, i] : owner) emails[first_of(leader, i)].push_back(email);
    for (int i = 0; i < accounts.size(); i++) {
        if (leader[i] != i) continue;
        sort(emails[i].begin(), emails[i].end());
        emails[i].insert(emails[i].begin(), accounts[i][0]);
        answer.push_back(emails[i]);
    }
    return answer;
}
