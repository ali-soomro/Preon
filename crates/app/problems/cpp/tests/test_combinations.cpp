// Tests for combinations.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../combinations.cpp"
#include <cassert>

namespace preon_test {

// Puts them in order, so that any order of yours is fine.
template <class T> T groups(T answer) {
    for (auto& group : answer) sort(group.begin(), group.end());
    sort(answer.begin(), answer.end());
    return answer;
}

}  // namespace preon_test

void test_example() {
    assert(preon_test::groups(combinations(4, 2)) == vector<vector<int>>{{1, 2}, {1, 3}, {1, 4}, {2, 3}, {2, 4}, {3, 4}});
}

void test_only_one() {
    assert(preon_test::groups(combinations(1, 1)) == vector<vector<int>>{{1}});
}

void test_all_of_them() {
    assert(preon_test::groups(combinations(3, 3)) == vector<vector<int>>{{1, 2, 3}});
}

void test_one_at_a_time() {
    assert(preon_test::groups(combinations(3, 1)) == vector<vector<int>>{{1}, {2}, {3}});
}

void test_ten_and_five() {
    auto found = preon_test::groups(combinations(10, 5));
    assert(found.size() == 252);
    assert(unique(found.begin(), found.end()) == found.end() && "some choices are there twice");
}

void test_two_and_one() {
    assert(preon_test::groups(combinations(2, 1)) == vector<vector<int>>{{1}, {2}});
}

void test_all_but_one() {
    assert(preon_test::groups(combinations(4, 3)) == vector<vector<int>>{{1, 2, 3}, {1, 2, 4}, {1, 3, 4}, {2, 3, 4}});
}

void test_twelve_and_two() {
    auto found = preon_test::groups(combinations(12, 2));
    assert(found.size() == 66);
    assert(unique(found.begin(), found.end()) == found.end() && "some choices are there twice");
    for (auto& pair : found) assert(pair.size() == 2 && 1 <= pair[0] && pair[0] < pair[1] && pair[1] <= 12);
}

void test_random_1() {
    assert(preon_test::groups(combinations(9, 8)) == vector<vector<int>>{{1, 2, 3, 4, 5, 6, 7, 8}, {1, 2, 3, 4, 5, 6, 7, 9}, {1, 2, 3, 4, 5, 6, 8, 9}, {1, 2, 3, 4, 5, 7, 8, 9}, {1, 2, 3, 4, 6, 7, 8, 9}, {1, 2, 3, 5, 6, 7, 8, 9}, {1, 2, 4, 5, 6, 7, 8, 9}, {1, 3, 4, 5, 6, 7, 8, 9}, {2, 3, 4, 5, 6, 7, 8, 9}});
}

void test_random_2() {
    assert(preon_test::groups(combinations(6, 1)) == vector<vector<int>>{{1}, {2}, {3}, {4}, {5}, {6}});
}

void test_random_3() {
    assert(preon_test::groups(combinations(2, 2)) == vector<vector<int>>{{1, 2}});
}

void test_random_4() {
    assert(preon_test::groups(combinations(7, 5)) == vector<vector<int>>{{1, 2, 3, 4, 5}, {1, 2, 3, 4, 6}, {1, 2, 3, 4, 7}, {1, 2, 3, 5, 6}, {1, 2, 3, 5, 7}, {1, 2, 3, 6, 7}, {1, 2, 4, 5, 6}, {1, 2, 4, 5, 7}, {1, 2, 4, 6, 7}, {1, 2, 5, 6, 7}, {1, 3, 4, 5, 6}, {1, 3, 4, 5, 7}, {1, 3, 4, 6, 7}, {1, 3, 5, 6, 7}, {1, 4, 5, 6, 7}, {2, 3, 4, 5, 6}, {2, 3, 4, 5, 7}, {2, 3, 4, 6, 7}, {2, 3, 5, 6, 7}, {2, 4, 5, 6, 7}, {3, 4, 5, 6, 7}});
}

void test_random_5() {
    assert(preon_test::groups(combinations(8, 2)) == vector<vector<int>>{{1, 2}, {1, 3}, {1, 4}, {1, 5}, {1, 6}, {1, 7}, {1, 8}, {2, 3}, {2, 4}, {2, 5}, {2, 6}, {2, 7}, {2, 8}, {3, 4}, {3, 5}, {3, 6}, {3, 7}, {3, 8}, {4, 5}, {4, 6}, {4, 7}, {4, 8}, {5, 6}, {5, 7}, {5, 8}, {6, 7}, {6, 8}, {7, 8}});
}

void test_random_6() {
    assert(preon_test::groups(combinations(5, 3)) == vector<vector<int>>{{1, 2, 3}, {1, 2, 4}, {1, 2, 5}, {1, 3, 4}, {1, 3, 5}, {1, 4, 5}, {2, 3, 4}, {2, 3, 5}, {2, 4, 5}, {3, 4, 5}});
}

void test_random_7() {
    assert(preon_test::groups(combinations(7, 6)) == vector<vector<int>>{{1, 2, 3, 4, 5, 6}, {1, 2, 3, 4, 5, 7}, {1, 2, 3, 4, 6, 7}, {1, 2, 3, 5, 6, 7}, {1, 2, 4, 5, 6, 7}, {1, 3, 4, 5, 6, 7}, {2, 3, 4, 5, 6, 7}});
}

void test_random_8() {
    assert(preon_test::groups(combinations(3, 2)) == vector<vector<int>>{{1, 2}, {1, 3}, {2, 3}});
}

void test_random_9() {
    assert(preon_test::groups(combinations(6, 4)) == vector<vector<int>>{{1, 2, 3, 4}, {1, 2, 3, 5}, {1, 2, 3, 6}, {1, 2, 4, 5}, {1, 2, 4, 6}, {1, 2, 5, 6}, {1, 3, 4, 5}, {1, 3, 4, 6}, {1, 3, 5, 6}, {1, 4, 5, 6}, {2, 3, 4, 5}, {2, 3, 4, 6}, {2, 3, 5, 6}, {2, 4, 5, 6}, {3, 4, 5, 6}});
}

void test_random_10() {
    assert(preon_test::groups(combinations(4, 4)) == vector<vector<int>>{{1, 2, 3, 4}});
}

void test_random_11() {
    assert(preon_test::groups(combinations(8, 1)) == vector<vector<int>>{{1}, {2}, {3}, {4}, {5}, {6}, {7}, {8}});
}

void test_random_12() {
    assert(preon_test::groups(combinations(8, 8)) == vector<vector<int>>{{1, 2, 3, 4, 5, 6, 7, 8}});
}

void test_random_13() {
    assert(preon_test::groups(combinations(6, 5)) == vector<vector<int>>{{1, 2, 3, 4, 5}, {1, 2, 3, 4, 6}, {1, 2, 3, 5, 6}, {1, 2, 4, 5, 6}, {1, 3, 4, 5, 6}, {2, 3, 4, 5, 6}});
}

void test_random_14() {
    assert(preon_test::groups(combinations(7, 7)) == vector<vector<int>>{{1, 2, 3, 4, 5, 6, 7}});
}

void test_random_15() {
    assert(preon_test::groups(combinations(9, 9)) == vector<vector<int>>{{1, 2, 3, 4, 5, 6, 7, 8, 9}});
}

void test_random_16() {
    assert(preon_test::groups(combinations(4, 1)) == vector<vector<int>>{{1}, {2}, {3}, {4}});
}

void test_random_17() {
    assert(preon_test::groups(combinations(6, 3)) == vector<vector<int>>{{1, 2, 3}, {1, 2, 4}, {1, 2, 5}, {1, 2, 6}, {1, 3, 4}, {1, 3, 5}, {1, 3, 6}, {1, 4, 5}, {1, 4, 6}, {1, 5, 6}, {2, 3, 4}, {2, 3, 5}, {2, 3, 6}, {2, 4, 5}, {2, 4, 6}, {2, 5, 6}, {3, 4, 5}, {3, 4, 6}, {3, 5, 6}, {4, 5, 6}});
}

void test_random_18() {
    assert(preon_test::groups(combinations(5, 4)) == vector<vector<int>>{{1, 2, 3, 4}, {1, 2, 3, 5}, {1, 2, 4, 5}, {1, 3, 4, 5}, {2, 3, 4, 5}});
}

void test_random_19() {
    assert(preon_test::groups(combinations(6, 6)) == vector<vector<int>>{{1, 2, 3, 4, 5, 6}});
}

void test_random_20() {
    assert(preon_test::groups(combinations(7, 1)) == vector<vector<int>>{{1}, {2}, {3}, {4}, {5}, {6}, {7}});
}

void test_every_call_starts_fresh() {
    assert(preon_test::groups(combinations(1, 1)) == vector<vector<int>>{{1}});
    assert(preon_test::groups(combinations(5, 3)) == vector<vector<int>>{{1, 2, 3}, {1, 2, 4}, {1, 2, 5}, {1, 3, 4}, {1, 3, 5}, {1, 4, 5}, {2, 3, 4}, {2, 3, 5}, {2, 4, 5}, {3, 4, 5}});
    assert(preon_test::groups(combinations(3, 3)) == vector<vector<int>>{{1, 2, 3}});
    assert(preon_test::groups(combinations(8, 1)) == vector<vector<int>>{{1}, {2}, {3}, {4}, {5}, {6}, {7}, {8}});
    assert(preon_test::groups(combinations(2, 2)) == vector<vector<int>>{{1, 2}});
    assert(preon_test::groups(combinations(1, 1)) == vector<vector<int>>{{1}});
    assert(preon_test::groups(combinations(5, 3)) == vector<vector<int>>{{1, 2, 3}, {1, 2, 4}, {1, 2, 5}, {1, 3, 4}, {1, 3, 5}, {1, 4, 5}, {2, 3, 4}, {2, 3, 5}, {2, 4, 5}, {3, 4, 5}});
}
