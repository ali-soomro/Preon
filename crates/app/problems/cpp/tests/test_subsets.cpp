// Tests for subsets.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../subsets.cpp"
#include <cassert>

namespace preon_test {

// range(2, 5) is {2, 3, 4}.
vector<int> range(int start, int end, int step = 1) {
    vector<int> items;
    for (int i = start; step > 0 ? i < end : i > end; i += step) items.push_back(i);
    return items;
}

// Puts them in order, so that any order of yours is fine.
template <class T> T groups(T answer) {
    for (auto& group : answer) sort(group.begin(), group.end());
    sort(answer.begin(), answer.end());
    return answer;
}

}  // namespace preon_test

void test_example() {
    vector<int> numbers = {1, 2, 3};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {1}, {1, 2}, {1, 2, 3}, {1, 3}, {2}, {2, 3}, {3}});
}

void test_one_number() {
    vector<int> numbers = {0};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {0}});
}

void test_two_numbers() {
    vector<int> numbers = {5, 4};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {4}, {4, 5}, {5}});
}

void test_ten_numbers() {
    vector<int> numbers = preon_test::range(0, 10);
    auto found = preon_test::groups(subsets(numbers));
    assert(found.size() == 1024);
    assert(unique(found.begin(), found.end()) == found.end());
}

void test_negative_numbers() {
    vector<int> numbers = {-1, 1};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {-1}, {-1, 1}, {1}});
}

void test_not_in_order() {
    vector<int> numbers = {3, 1, 2};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {1}, {1, 2}, {1, 2, 3}, {1, 3}, {2}, {2, 3}, {3}});
}

void test_with_a_zero() {
    vector<int> numbers = {0, 5};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {0}, {0, 5}, {5}});
}

void test_four_numbers() {
    vector<int> numbers = {1, 2, 3, 4};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {1}, {1, 2}, {1, 2, 3}, {1, 2, 3, 4}, {1, 2, 4}, {1, 3}, {1, 3, 4}, {1, 4}, {2}, {2, 3}, {2, 3, 4}, {2, 4}, {3}, {3, 4}, {4}});
}

void test_random_1() {
    vector<int> numbers = {-5, -8, 11};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {-8}, {-8, -5}, {-8, -5, 11}, {-8, 11}, {-5}, {-5, 11}, {11}});
}

void test_random_2() {
    vector<int> numbers = {-1, 18};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {-1}, {-1, 18}, {18}});
}

void test_random_3() {
    vector<int> numbers = {20, 17, 6, 18};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {6}, {6, 17}, {6, 17, 18}, {6, 17, 18, 20}, {6, 17, 20}, {6, 18}, {6, 18, 20}, {6, 20}, {17}, {17, 18}, {17, 18, 20}, {17, 20}, {18}, {18, 20}, {20}});
}

void test_random_4() {
    vector<int> numbers = {-9, 7, 19};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {-9}, {-9, 7}, {-9, 7, 19}, {-9, 19}, {7}, {7, 19}, {19}});
}

void test_random_5() {
    vector<int> numbers = {7, 3, 15, -7};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {-7}, {-7, 3}, {-7, 3, 7}, {-7, 3, 7, 15}, {-7, 3, 15}, {-7, 7}, {-7, 7, 15}, {-7, 15}, {3}, {3, 7}, {3, 7, 15}, {3, 15}, {7}, {7, 15}, {15}});
}

void test_random_6() {
    vector<int> numbers = {5};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {5}});
}

void test_random_7() {
    vector<int> numbers = {17, -1, -7};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {-7}, {-7, -1}, {-7, -1, 17}, {-7, 17}, {-1}, {-1, 17}, {17}});
}

void test_random_8() {
    vector<int> numbers = {17};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {17}});
}

void test_random_9() {
    vector<int> numbers = {20, 19};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {19}, {19, 20}, {20}});
}

void test_random_10() {
    vector<int> numbers = {-6, 0};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {-6}, {-6, 0}, {0}});
}

void test_random_11() {
    vector<int> numbers = {5, -4};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {-4}, {-4, 5}, {5}});
}

void test_random_12() {
    vector<int> numbers = {-4};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {-4}});
}

void test_random_13() {
    vector<int> numbers = {-6, 10};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {-6}, {-6, 10}, {10}});
}

void test_random_14() {
    vector<int> numbers = {7};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {7}});
}

void test_random_15() {
    vector<int> numbers = {14, -4};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {-4}, {-4, 14}, {14}});
}

void test_random_16() {
    vector<int> numbers = {-8, -9, 20};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {-9}, {-9, -8}, {-9, -8, 20}, {-9, 20}, {-8}, {-8, 20}, {20}});
}

void test_random_17() {
    vector<int> numbers = {-7, 14, 13, 10};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {-7}, {-7, 10}, {-7, 10, 13}, {-7, 10, 13, 14}, {-7, 10, 14}, {-7, 13}, {-7, 13, 14}, {-7, 14}, {10}, {10, 13}, {10, 13, 14}, {10, 14}, {13}, {13, 14}, {14}});
}

void test_random_18() {
    vector<int> numbers = {10, 13};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {10}, {10, 13}, {13}});
}

void test_random_19() {
    vector<int> numbers = {-4, 1, 17, 2};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {-4}, {-4, 1}, {-4, 1, 2}, {-4, 1, 2, 17}, {-4, 1, 17}, {-4, 2}, {-4, 2, 17}, {-4, 17}, {1}, {1, 2}, {1, 2, 17}, {1, 17}, {2}, {2, 17}, {17}});
}

void test_random_20() {
    vector<int> numbers = {-8, -1, -6};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {-8}, {-8, -6}, {-8, -6, -1}, {-8, -1}, {-6}, {-6, -1}, {-1}});
}

void test_random_21() {
    vector<int> numbers = {18};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {18}});
}

void test_random_22() {
    vector<int> numbers = {12};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {12}});
}

void test_random_23() {
    vector<int> numbers = {0, -5, -7, 19};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {-7}, {-7, -5}, {-7, -5, 0}, {-7, -5, 0, 19}, {-7, -5, 19}, {-7, 0}, {-7, 0, 19}, {-7, 19}, {-5}, {-5, 0}, {-5, 0, 19}, {-5, 19}, {0}, {0, 19}, {19}});
}

void test_random_24() {
    vector<int> numbers = {13, 20};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {13}, {13, 20}, {20}});
}

void test_random_25() {
    vector<int> numbers = {7, 20, 17, 0};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {0}, {0, 7}, {0, 7, 17}, {0, 7, 17, 20}, {0, 7, 20}, {0, 17}, {0, 17, 20}, {0, 20}, {7}, {7, 17}, {7, 17, 20}, {7, 20}, {17}, {17, 20}, {20}});
}

void test_every_call_starts_fresh() {
    vector<int> numbers = {0};
    assert(preon_test::groups(subsets(numbers)) == vector<vector<int>>{{}, {0}});
    vector<int> numbers2 = {7, 20, 17, 0};
    assert(preon_test::groups(subsets(numbers2)) == vector<vector<int>>{{}, {0}, {0, 7}, {0, 7, 17}, {0, 7, 17, 20}, {0, 7, 20}, {0, 17}, {0, 17, 20}, {0, 20}, {7}, {7, 17}, {7, 17, 20}, {7, 20}, {17}, {17, 20}, {20}});
    vector<int> numbers3 = {5};
    assert(preon_test::groups(subsets(numbers3)) == vector<vector<int>>{{}, {5}});
    vector<int> numbers4 = {0, -5, -7, 19};
    assert(preon_test::groups(subsets(numbers4)) == vector<vector<int>>{{}, {-7}, {-7, -5}, {-7, -5, 0}, {-7, -5, 0, 19}, {-7, -5, 19}, {-7, 0}, {-7, 0, 19}, {-7, 19}, {-5}, {-5, 0}, {-5, 0, 19}, {-5, 19}, {0}, {0, 19}, {19}});
    vector<int> numbers5 = {17};
    assert(preon_test::groups(subsets(numbers5)) == vector<vector<int>>{{}, {17}});
    vector<int> numbers6 = {0};
    assert(preon_test::groups(subsets(numbers6)) == vector<vector<int>>{{}, {0}});
    vector<int> numbers7 = {7, 20, 17, 0};
    assert(preon_test::groups(subsets(numbers7)) == vector<vector<int>>{{}, {0}, {0, 7}, {0, 7, 17}, {0, 7, 17, 20}, {0, 7, 20}, {0, 17}, {0, 17, 20}, {0, 20}, {7}, {7, 17}, {7, 17, 20}, {7, 20}, {17}, {17, 20}, {20}});
}
