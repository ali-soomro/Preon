// Tests for combination_sum.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../combination_sum.cpp"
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
    vector<int> numbers = {2, 3, 6, 7};
    assert(preon_test::groups(combinations(numbers, 7)) == vector<vector<int>>{{2, 2, 3}, {7}});
}

void test_several() {
    vector<int> numbers = {2, 3, 5};
    assert(preon_test::groups(combinations(numbers, 8)) == vector<vector<int>>{{2, 2, 2, 2}, {2, 3, 3}, {3, 5}});
}

void test_impossible() {
    vector<int> numbers = {2};
    assert(preon_test::groups(combinations(numbers, 1)) == vector<vector<int>>{});
}

void test_same_one_again() {
    vector<int> numbers = {1};
    assert(preon_test::groups(combinations(numbers, 3)) == vector<vector<int>>{{1, 1, 1}});
}

void test_not_in_order() {
    vector<int> numbers = {5, 2, 3};
    assert(preon_test::groups(combinations(numbers, 5)) == vector<vector<int>>{{2, 3}, {5}});
}

void test_small_one_comes_last() {
    vector<int> numbers = {3, 5, 2};
    assert(preon_test::groups(combinations(numbers, 5)) == vector<vector<int>>{{2, 3}, {5}});
}

void test_exactly_one_number() {
    vector<int> numbers = {4, 9};
    assert(preon_test::groups(combinations(numbers, 4)) == vector<vector<int>>{{4}});
}

void test_all_too_big() {
    vector<int> numbers = {5, 6};
    assert(preon_test::groups(combinations(numbers, 4)) == vector<vector<int>>{});
}

void test_two_kinds() {
    vector<int> numbers = {3, 4};
    assert(preon_test::groups(combinations(numbers, 12)) == vector<vector<int>>{{3, 3, 3, 3}, {4, 4, 4}});
}

void test_random_1() {
    vector<int> numbers = {4, 5};
    assert(preon_test::groups(combinations(numbers, 5)) == vector<vector<int>>{{5}});
}

void test_random_2() {
    vector<int> numbers = {7, 4, 6, 3};
    assert(preon_test::groups(combinations(numbers, 8)) == vector<vector<int>>{{4, 4}});
}

void test_random_3() {
    vector<int> numbers = {4, 2, 6};
    assert(preon_test::groups(combinations(numbers, 5)) == vector<vector<int>>{});
}

void test_random_4() {
    vector<int> numbers = {3, 7};
    assert(preon_test::groups(combinations(numbers, 5)) == vector<vector<int>>{});
}

void test_random_5() {
    vector<int> numbers = {7, 9, 4, 8};
    assert(preon_test::groups(combinations(numbers, 5)) == vector<vector<int>>{});
}

void test_random_6() {
    vector<int> numbers = {7, 5};
    assert(preon_test::groups(combinations(numbers, 12)) == vector<vector<int>>{{5, 7}});
}

void test_random_7() {
    vector<int> numbers = {3, 2, 7, 4};
    assert(preon_test::groups(combinations(numbers, 9)) == vector<vector<int>>{{2, 2, 2, 3}, {2, 3, 4}, {2, 7}, {3, 3, 3}});
}

void test_random_8() {
    vector<int> numbers = {8, 3};
    assert(preon_test::groups(combinations(numbers, 7)) == vector<vector<int>>{});
}

void test_random_9() {
    vector<int> numbers = {3, 6, 5, 4};
    assert(preon_test::groups(combinations(numbers, 6)) == vector<vector<int>>{{3, 3}, {6}});
}

void test_random_10() {
    vector<int> numbers = {3, 5};
    assert(preon_test::groups(combinations(numbers, 8)) == vector<vector<int>>{{3, 5}});
}

void test_random_11() {
    vector<int> numbers = {8, 6, 7, 4};
    assert(preon_test::groups(combinations(numbers, 7)) == vector<vector<int>>{{7}});
}

void test_random_12() {
    vector<int> numbers = {8, 4};
    assert(preon_test::groups(combinations(numbers, 4)) == vector<vector<int>>{{4}});
}

void test_random_13() {
    vector<int> numbers = {3, 7};
    assert(preon_test::groups(combinations(numbers, 14)) == vector<vector<int>>{{7, 7}});
}

void test_random_14() {
    vector<int> numbers = {4, 3, 2};
    assert(preon_test::groups(combinations(numbers, 14)) == vector<vector<int>>{{2, 2, 2, 2, 2, 2, 2}, {2, 2, 2, 2, 2, 4}, {2, 2, 2, 2, 3, 3}, {2, 2, 2, 4, 4}, {2, 2, 3, 3, 4}, {2, 3, 3, 3, 3}, {2, 4, 4, 4}, {3, 3, 4, 4}});
}

void test_random_15() {
    vector<int> numbers = {6, 5, 2};
    assert(preon_test::groups(combinations(numbers, 13)) == vector<vector<int>>{{2, 2, 2, 2, 5}, {2, 5, 6}});
}

void test_random_16() {
    vector<int> numbers = {7, 3, 8};
    assert(preon_test::groups(combinations(numbers, 9)) == vector<vector<int>>{{3, 3, 3}});
}

void test_random_17() {
    vector<int> numbers = {7, 3, 5};
    assert(preon_test::groups(combinations(numbers, 8)) == vector<vector<int>>{{3, 5}});
}

void test_random_18() {
    vector<int> numbers = {4, 2, 8, 5};
    assert(preon_test::groups(combinations(numbers, 13)) == vector<vector<int>>{{2, 2, 2, 2, 5}, {2, 2, 4, 5}, {4, 4, 5}, {5, 8}});
}

void test_random_19() {
    vector<int> numbers = {4, 6};
    assert(preon_test::groups(combinations(numbers, 10)) == vector<vector<int>>{{4, 6}});
}

void test_random_20() {
    vector<int> numbers = {2, 7, 9, 5};
    assert(preon_test::groups(combinations(numbers, 8)) == vector<vector<int>>{{2, 2, 2, 2}});
}

void test_every_call_starts_fresh() {
    vector<int> numbers = {2};
    assert(preon_test::groups(combinations(numbers, 1)) == vector<vector<int>>{});
    vector<int> numbers2 = {4, 3, 2};
    assert(preon_test::groups(combinations(numbers2, 14)) == vector<vector<int>>{{2, 2, 2, 2, 2, 2, 2}, {2, 2, 2, 2, 2, 4}, {2, 2, 2, 2, 3, 3}, {2, 2, 2, 4, 4}, {2, 2, 3, 3, 4}, {2, 3, 3, 3, 3}, {2, 4, 4, 4}, {3, 3, 4, 4}});
    vector<int> numbers3 = {1};
    assert(preon_test::groups(combinations(numbers3, 3)) == vector<vector<int>>{{1, 1, 1}});
    vector<int> numbers4 = {4, 2, 8, 5};
    assert(preon_test::groups(combinations(numbers4, 13)) == vector<vector<int>>{{2, 2, 2, 2, 5}, {2, 2, 4, 5}, {4, 4, 5}, {5, 8}});
    vector<int> numbers5 = {4, 9};
    assert(preon_test::groups(combinations(numbers5, 4)) == vector<vector<int>>{{4}});
    vector<int> numbers6 = {2};
    assert(preon_test::groups(combinations(numbers6, 1)) == vector<vector<int>>{});
    vector<int> numbers7 = {4, 3, 2};
    assert(preon_test::groups(combinations(numbers7, 14)) == vector<vector<int>>{{2, 2, 2, 2, 2, 2, 2}, {2, 2, 2, 2, 2, 4}, {2, 2, 2, 2, 3, 3}, {2, 2, 2, 4, 4}, {2, 2, 3, 3, 4}, {2, 3, 3, 3, 3}, {2, 4, 4, 4}, {3, 3, 4, 4}});
}
