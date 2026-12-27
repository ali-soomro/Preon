// Tests for permutations.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../permutations.cpp"
#include <cassert>

namespace preon_test {

template <class T> T sorted(T items) {
    sort(items.begin(), items.end());
    return items;
}

}  // namespace preon_test

void test_example() {
    vector<int> numbers = {1, 2, 3};
    assert(preon_test::sorted(permutations(numbers)) == vector<vector<int>>{{1, 2, 3}, {1, 3, 2}, {2, 1, 3}, {2, 3, 1}, {3, 1, 2}, {3, 2, 1}});
}

void test_two_numbers() {
    vector<int> numbers = {0, 1};
    assert(preon_test::sorted(permutations(numbers)) == vector<vector<int>>{{0, 1}, {1, 0}});
}

void test_one_number() {
    vector<int> numbers = {1};
    assert(preon_test::sorted(permutations(numbers)) == vector<vector<int>>{{1}});
}

void test_six_numbers() {
    vector<int> numbers = {1, 2, 3, 4, 5, 6};
    auto found = preon_test::sorted(permutations(numbers));
    assert(found.size() == 720);
    assert(unique(found.begin(), found.end()) == found.end());
}

void test_negative_numbers() {
    vector<int> numbers = {-1, 1};
    assert(preon_test::sorted(permutations(numbers)) == vector<vector<int>>{{-1, 1}, {1, -1}});
}

void test_five_numbers() {
    vector<int> numbers = {5, 3, 8, 1, 9};
    auto found = preon_test::sorted(permutations(numbers));
    assert(found.size() == 120);
    assert(unique(found.begin(), found.end()) == found.end());
}

void test_random_1() {
    vector<int> numbers = {-7, -9, 4};
    assert(preon_test::sorted(permutations(numbers)) == vector<vector<int>>{{-9, -7, 4}, {-9, 4, -7}, {-7, -9, 4}, {-7, 4, -9}, {4, -9, -7}, {4, -7, -9}});
}

void test_random_2() {
    vector<int> numbers = {-5, -3};
    assert(preon_test::sorted(permutations(numbers)) == vector<vector<int>>{{-5, -3}, {-3, -5}});
}

void test_random_3() {
    vector<int> numbers = {-9, 3, -6};
    assert(preon_test::sorted(permutations(numbers)) == vector<vector<int>>{{-9, -6, 3}, {-9, 3, -6}, {-6, -9, 3}, {-6, 3, -9}, {3, -9, -6}, {3, -6, -9}});
}

void test_random_4() {
    vector<int> numbers = {-9, 0, -3};
    assert(preon_test::sorted(permutations(numbers)) == vector<vector<int>>{{-9, -3, 0}, {-9, 0, -3}, {-3, -9, 0}, {-3, 0, -9}, {0, -9, -3}, {0, -3, -9}});
}

void test_random_5() {
    vector<int> numbers = {-6, -3, 9};
    assert(preon_test::sorted(permutations(numbers)) == vector<vector<int>>{{-6, -3, 9}, {-6, 9, -3}, {-3, -6, 9}, {-3, 9, -6}, {9, -6, -3}, {9, -3, -6}});
}

void test_random_6() {
    vector<int> numbers = {-9, 7};
    assert(preon_test::sorted(permutations(numbers)) == vector<vector<int>>{{-9, 7}, {7, -9}});
}

void test_random_7() {
    vector<int> numbers = {7, -1, 6};
    assert(preon_test::sorted(permutations(numbers)) == vector<vector<int>>{{-1, 6, 7}, {-1, 7, 6}, {6, -1, 7}, {6, 7, -1}, {7, -1, 6}, {7, 6, -1}});
}

void test_random_8() {
    vector<int> numbers = {6, -2, 1};
    assert(preon_test::sorted(permutations(numbers)) == vector<vector<int>>{{-2, 1, 6}, {-2, 6, 1}, {1, -2, 6}, {1, 6, -2}, {6, -2, 1}, {6, 1, -2}});
}

void test_random_9() {
    vector<int> numbers = {8, -1};
    assert(preon_test::sorted(permutations(numbers)) == vector<vector<int>>{{-1, 8}, {8, -1}});
}

void test_random_10() {
    vector<int> numbers = {-1, 8};
    assert(preon_test::sorted(permutations(numbers)) == vector<vector<int>>{{-1, 8}, {8, -1}});
}

void test_random_11() {
    vector<int> numbers = {2, -9};
    assert(preon_test::sorted(permutations(numbers)) == vector<vector<int>>{{-9, 2}, {2, -9}});
}

void test_random_12() {
    vector<int> numbers = {7, -4, 4};
    assert(preon_test::sorted(permutations(numbers)) == vector<vector<int>>{{-4, 4, 7}, {-4, 7, 4}, {4, -4, 7}, {4, 7, -4}, {7, -4, 4}, {7, 4, -4}});
}

void test_random_13() {
    vector<int> numbers = {-9, 1, 4};
    assert(preon_test::sorted(permutations(numbers)) == vector<vector<int>>{{-9, 1, 4}, {-9, 4, 1}, {1, -9, 4}, {1, 4, -9}, {4, -9, 1}, {4, 1, -9}});
}

void test_random_14() {
    vector<int> numbers = {-5, -9};
    assert(preon_test::sorted(permutations(numbers)) == vector<vector<int>>{{-9, -5}, {-5, -9}});
}

void test_random_15() {
    vector<int> numbers = {3, -6};
    assert(preon_test::sorted(permutations(numbers)) == vector<vector<int>>{{-6, 3}, {3, -6}});
}

void test_random_16() {
    vector<int> numbers = {-2, -5, 4};
    assert(preon_test::sorted(permutations(numbers)) == vector<vector<int>>{{-5, -2, 4}, {-5, 4, -2}, {-2, -5, 4}, {-2, 4, -5}, {4, -5, -2}, {4, -2, -5}});
}

void test_random_17() {
    vector<int> numbers = {-3, 7};
    assert(preon_test::sorted(permutations(numbers)) == vector<vector<int>>{{-3, 7}, {7, -3}});
}

void test_random_18() {
    vector<int> numbers = {-8, -7};
    assert(preon_test::sorted(permutations(numbers)) == vector<vector<int>>{{-8, -7}, {-7, -8}});
}

void test_random_19() {
    vector<int> numbers = {7, 5, -6};
    assert(preon_test::sorted(permutations(numbers)) == vector<vector<int>>{{-6, 5, 7}, {-6, 7, 5}, {5, -6, 7}, {5, 7, -6}, {7, -6, 5}, {7, 5, -6}});
}

void test_random_20() {
    vector<int> numbers = {7, -3, -7};
    assert(preon_test::sorted(permutations(numbers)) == vector<vector<int>>{{-7, -3, 7}, {-7, 7, -3}, {-3, -7, 7}, {-3, 7, -7}, {7, -7, -3}, {7, -3, -7}});
}

void test_every_call_starts_fresh() {
    vector<int> numbers = {1};
    assert(preon_test::sorted(permutations(numbers)) == vector<vector<int>>{{1}});
    vector<int> numbers2 = {7, -3, -7};
    assert(preon_test::sorted(permutations(numbers2)) == vector<vector<int>>{{-7, -3, 7}, {-7, 7, -3}, {-3, -7, 7}, {-3, 7, -7}, {7, -7, -3}, {7, -3, -7}});
    vector<int> numbers3 = {0, 1};
    assert(preon_test::sorted(permutations(numbers3)) == vector<vector<int>>{{0, 1}, {1, 0}});
    vector<int> numbers4 = {7, 5, -6};
    assert(preon_test::sorted(permutations(numbers4)) == vector<vector<int>>{{-6, 5, 7}, {-6, 7, 5}, {5, -6, 7}, {5, 7, -6}, {7, -6, 5}, {7, 5, -6}});
    vector<int> numbers5 = {-1, 1};
    assert(preon_test::sorted(permutations(numbers5)) == vector<vector<int>>{{-1, 1}, {1, -1}});
    vector<int> numbers6 = {1};
    assert(preon_test::sorted(permutations(numbers6)) == vector<vector<int>>{{1}});
    vector<int> numbers7 = {7, -3, -7};
    assert(preon_test::sorted(permutations(numbers7)) == vector<vector<int>>{{-7, -3, 7}, {-7, 7, -3}, {-3, -7, 7}, {-3, 7, -7}, {7, -7, -3}, {7, -3, -7}});
}
