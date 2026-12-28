// Tests for ipo.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../ipo.cpp"
#include <cassert>

namespace preon_test {

// range(2, 5) is {2, 3, 4}.
vector<int> range(int start, int end, int step = 1) {
    vector<int> items;
    for (int i = start; step > 0 ? i < end : i > end; i += step) items.push_back(i);
    return items;
}

}  // namespace preon_test

void test_example() {
    vector<int> profits = {1, 2, 3};
    vector<int> needs = {0, 1, 1};
    assert(best_capital(2, 0, profits, needs) == 4);
}

void test_one_leads_to_the_next() {
    vector<int> profits = {1, 2, 3};
    vector<int> needs = {0, 1, 2};
    assert(best_capital(3, 0, profits, needs) == 6);
}

void test_cant_start() {
    vector<int> profits = {5};
    vector<int> needs = {1};
    assert(best_capital(2, 0, profits, needs) == 0);
}

void test_fewer_projects_than_k() {
    vector<int> profits = {1};
    vector<int> needs = {0};
    assert(best_capital(10, 1, profits, needs) == 2);
}

void test_the_best_of_those_you_can_do() {
    vector<int> profits = {1, 5, 9};
    vector<int> needs = {0, 0, 3};
    assert(best_capital(1, 0, profits, needs) == 5);
}

void test_none_allowed() {
    vector<int> profits = {1};
    vector<int> needs = {0};
    assert(best_capital(0, 7, profits, needs) == 7);
}

void test_an_old_one_later() {
    vector<int> profits = {2, 3, 1};
    vector<int> needs = {0, 0, 4};
    assert(best_capital(3, 0, profits, needs) == 6);
}

void test_many_projects() {
    vector<int> profits(400'000, 1), needs = preon_test::range(0, 400'000);
    assert(best_capital(400'000, 0, profits, needs) == 400'000);
}

void test_each_only_once() {
    vector<int> profits = {5, 1};
    vector<int> needs = {0, 0};
    assert(best_capital(3, 0, profits, needs) == 6);
}

void test_exactly_enough() {
    vector<int> profits = {4};
    vector<int> needs = {3};
    assert(best_capital(1, 3, profits, needs) == 7);
}

void test_one_too_little() {
    vector<int> profits = {4};
    vector<int> needs = {3};
    assert(best_capital(1, 2, profits, needs) == 2);
}

void test_the_capital_isnt_used_up() {
    vector<int> profits = {1, 1};
    vector<int> needs = {5, 5};
    assert(best_capital(2, 5, profits, needs) == 7);
}

void test_stuck_halfway() {
    vector<int> profits = {1, 1, 9};
    vector<int> needs = {0, 1, 5};
    assert(best_capital(3, 0, profits, needs) == 2);
}

void test_needs_arent_in_order() {
    vector<int> profits = {9, 1, 4};
    vector<int> needs = {4, 0, 0};
    assert(best_capital(2, 0, profits, needs) == 13);
}

void test_random_1() {
    vector<int> profits = {8, 9, 2, 6, 6, 6};
    vector<int> needs = {9, 8, 14, 1, 12, 14};
    assert(best_capital(2, 4, profits, needs) == 19);
}

void test_random_2() {
    vector<int> profits = {5, 1};
    vector<int> needs = {3, 7};
    assert(best_capital(5, 1, profits, needs) == 1);
}

void test_random_3() {
    vector<int> profits = {9, 9, 7, 8};
    vector<int> needs = {9, 8, 1, 9};
    assert(best_capital(4, 0, profits, needs) == 0);
}

void test_random_4() {
    vector<int> profits = {6, 5, 8, 9, 1};
    vector<int> needs = {11, 5, 0, 11, 1};
    assert(best_capital(5, 1, profits, needs) == 30);
}

void test_random_5() {
    vector<int> profits = {7, 8, 3};
    vector<int> needs = {3, 0, 7};
    assert(best_capital(2, 1, profits, needs) == 16);
}

void test_random_6() {
    vector<int> profits = {5, 1};
    vector<int> needs = {14, 4};
    assert(best_capital(1, 2, profits, needs) == 2);
}

void test_random_7() {
    vector<int> profits = {1, 5, 9, 4};
    vector<int> needs = {14, 1, 1, 4};
    assert(best_capital(2, 1, profits, needs) == 15);
}

void test_random_8() {
    vector<int> profits = {9, 3, 2, 2};
    vector<int> needs = {2, 2, 12, 3};
    assert(best_capital(2, 4, profits, needs) == 16);
}

void test_random_9() {
    vector<int> profits = {6, 6, 4};
    vector<int> needs = {11, 9, 0};
    assert(best_capital(3, 3, profits, needs) == 7);
}

void test_random_10() {
    vector<int> profits = {9, 5, 5, 5};
    vector<int> needs = {4, 7, 7, 13};
    assert(best_capital(2, 2, profits, needs) == 2);
}

void test_random_11() {
    vector<int> profits = {2};
    vector<int> needs = {2};
    assert(best_capital(3, 0, profits, needs) == 0);
}

void test_random_12() {
    vector<int> profits = {8, 6, 3, 2, 4};
    vector<int> needs = {2, 0, 10, 7, 4};
    assert(best_capital(2, 3, profits, needs) == 17);
}

void test_random_13() {
    vector<int> profits = {3, 3};
    vector<int> needs = {1, 10};
    assert(best_capital(1, 3, profits, needs) == 6);
}

void test_random_14() {
    vector<int> profits = {6, 1};
    vector<int> needs = {12, 8};
    assert(best_capital(2, 4, profits, needs) == 4);
}

void test_random_15() {
    vector<int> profits = {5, 1, 6};
    vector<int> needs = {6, 4, 8};
    assert(best_capital(3, 2, profits, needs) == 2);
}

void test_random_16() {
    vector<int> profits = {3};
    vector<int> needs = {13};
    assert(best_capital(5, 4, profits, needs) == 4);
}

void test_random_17() {
    vector<int> profits = {8, 5, 1, 4, 1};
    vector<int> needs = {8, 0, 13, 1, 8};
    assert(best_capital(4, 4, profits, needs) == 22);
}

void test_random_18() {
    vector<int> profits = {8, 2, 9};
    vector<int> needs = {6, 14, 1};
    assert(best_capital(5, 4, profits, needs) == 23);
}

void test_random_19() {
    vector<int> profits = {1, 6};
    vector<int> needs = {14, 8};
    assert(best_capital(2, 1, profits, needs) == 1);
}

void test_random_20() {
    vector<int> profits = {7};
    vector<int> needs = {12};
    assert(best_capital(1, 4, profits, needs) == 4);
}

void test_random_21() {
    vector<int> profits = {5, 3, 9};
    vector<int> needs = {12, 5, 0};
    assert(best_capital(4, 3, profits, needs) == 20);
}

void test_random_22() {
    vector<int> profits = {3, 4};
    vector<int> needs = {5, 13};
    assert(best_capital(5, 0, profits, needs) == 0);
}

void test_random_23() {
    vector<int> profits = {1, 4, 8, 8, 2, 5};
    vector<int> needs = {12, 9, 14, 10, 13, 4};
    assert(best_capital(4, 1, profits, needs) == 1);
}

void test_random_24() {
    vector<int> profits = {7, 6, 6, 1};
    vector<int> needs = {7, 11, 0, 11};
    assert(best_capital(1, 4, profits, needs) == 10);
}

void test_random_25() {
    vector<int> profits = {9};
    vector<int> needs = {2};
    assert(best_capital(5, 1, profits, needs) == 1);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_one_leads_to_the_next, test_cant_start,
                               test_fewer_projects_than_k, test_the_best_of_those_you_can_do,
                               test_none_allowed, test_an_old_one_later, test_each_only_once,
                               test_exactly_enough, test_one_too_little, test_the_capital_isnt_used_up,
                               test_stuck_halfway, test_needs_arent_in_order, test_random_1,
                               test_random_2, test_random_3, test_random_4, test_random_5,
                               test_random_6, test_random_7, test_random_8, test_random_9,
                               test_random_10, test_random_11, test_random_12, test_random_13,
                               test_random_14, test_random_15, test_random_16, test_random_17,
                               test_random_18, test_random_19, test_random_20, test_random_21,
                               test_random_22, test_random_23, test_random_24, test_random_25};
    const int count = sizeof(preon_tests) / sizeof(preon_tests[0]);
    for (int i = 0; i < count; i++) preon_tests[i]();
    for (int i = count; i--;) preon_tests[i]();
}
