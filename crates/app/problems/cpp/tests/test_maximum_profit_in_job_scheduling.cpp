// Tests for maximum_profit_in_job_scheduling.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../maximum_profit_in_job_scheduling.cpp"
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
    vector<int> starts = {1, 2, 3, 3};
    vector<int> ends = {3, 4, 5, 6};
    vector<int> profits = {50, 10, 40, 70};
    assert(best_profit(starts, ends, profits) == 120);
}

void test_several_jobs() {
    vector<int> starts = {1, 2, 3, 4, 6};
    vector<int> ends = {3, 5, 10, 6, 9};
    vector<int> profits = {20, 20, 100, 70, 60};
    assert(best_profit(starts, ends, profits) == 150);
}

void test_all_overlap() {
    vector<int> starts = {1, 1, 1};
    vector<int> ends = {2, 3, 4};
    vector<int> profits = {5, 6, 4};
    assert(best_profit(starts, ends, profits) == 6);
}

void test_not_in_order() {
    vector<int> starts = {5, 1};
    vector<int> ends = {6, 2};
    vector<int> profits = {3, 4};
    assert(best_profit(starts, ends, profits) == 7);
}

void test_one_job() {
    vector<int> starts = {1};
    vector<int> ends = {2};
    vector<int> profits = {9};
    assert(best_profit(starts, ends, profits) == 9);
}

void test_many_jobs() {
    vector<int> starts = preon_test::range(0, 400), ends = preon_test::range(2, 402), profits(400, 1);
    assert(best_profit(starts, ends, profits) == 200);
}

void test_an_early_big_one() {
    vector<int> starts = {1, 1, 5};
    vector<int> ends = {2, 4, 6};
    vector<int> profits = {9, 1, 5};
    assert(best_profit(starts, ends, profits) == 14);
}

void test_one_after_another() {
    vector<int> starts = {1, 2, 3};
    vector<int> ends = {2, 3, 4};
    vector<int> profits = {5, 5, 5};
    assert(best_profit(starts, ends, profits) == 15);
}

void test_one_long_job_is_best() {
    vector<int> starts = {1, 1, 3, 5};
    vector<int> ends = {7, 3, 5, 7};
    vector<int> profits = {20, 6, 6, 6};
    assert(best_profit(starts, ends, profits) == 20);
}

void test_short_ones_are_best() {
    vector<int> starts = {1, 1, 3, 5};
    vector<int> ends = {7, 3, 5, 7};
    vector<int> profits = {17, 6, 6, 6};
    assert(best_profit(starts, ends, profits) == 18);
}

void test_same_times() {
    vector<int> starts = {2, 2, 2};
    vector<int> ends = {4, 4, 4};
    vector<int> profits = {3, 9, 5};
    assert(best_profit(starts, ends, profits) == 9);
}

void test_the_middle_one_is_best() {
    vector<int> starts = {1, 3, 5};
    vector<int> ends = {4, 6, 8};
    vector<int> profits = {3, 10, 4};
    assert(best_profit(starts, ends, profits) == 10);
}

void test_long_breaks() {
    vector<int> starts = {900, 1, 400};
    vector<int> ends = {1000, 5, 500};
    vector<int> profits = {1, 2, 3};
    assert(best_profit(starts, ends, profits) == 6);
}

void test_random_1() {
    vector<int> starts = {11, 14, 9};
    vector<int> ends = {14, 15, 13};
    vector<int> profits = {26, 8, 31};
    assert(best_profit(starts, ends, profits) == 39);
}

void test_random_2() {
    vector<int> starts = {3, 14, 6, 5, 10};
    vector<int> ends = {8, 20, 7, 8, 16};
    vector<int> profits = {13, 16, 14, 28, 15};
    assert(best_profit(starts, ends, profits) == 44);
}

void test_random_3() {
    vector<int> starts = {9, 2, 4, 8, 4};
    vector<int> ends = {10, 4, 6, 13, 7};
    vector<int> profits = {2, 4, 34, 8, 25};
    assert(best_profit(starts, ends, profits) == 46);
}

void test_random_4() {
    vector<int> starts = {9, 5, 14, 1, 7, 8};
    vector<int> ends = {10, 10, 16, 3, 13, 9};
    vector<int> profits = {20, 37, 27, 27, 2, 20};
    assert(best_profit(starts, ends, profits) == 94);
}

void test_random_5() {
    vector<int> starts = {9, 14, 12, 8, 2, 14};
    vector<int> ends = {11, 18, 13, 12, 6, 16};
    vector<int> profits = {20, 7, 13, 1, 19, 23};
    assert(best_profit(starts, ends, profits) == 75);
}

void test_random_6() {
    vector<int> starts = {14, 10, 3, 2, 3};
    vector<int> ends = {17, 12, 8, 5, 9};
    vector<int> profits = {31, 25, 26, 3, 33};
    assert(best_profit(starts, ends, profits) == 89);
}

void test_random_7() {
    vector<int> starts = {11, 10};
    vector<int> ends = {12, 14};
    vector<int> profits = {5, 40};
    assert(best_profit(starts, ends, profits) == 40);
}

void test_random_8() {
    vector<int> starts = {9, 9, 7, 3, 14, 14};
    vector<int> ends = {11, 15, 8, 9, 20, 15};
    vector<int> profits = {22, 15, 39, 27, 5, 12};
    assert(best_profit(starts, ends, profits) == 73);
}

void test_random_9() {
    vector<int> starts = {4, 11, 8, 3, 6};
    vector<int> ends = {7, 12, 11, 4, 10};
    vector<int> profits = {8, 26, 26, 20, 24};
    assert(best_profit(starts, ends, profits) == 80);
}

void test_random_10() {
    vector<int> starts = {12, 12, 4, 2};
    vector<int> ends = {14, 16, 7, 6};
    vector<int> profits = {11, 24, 35, 21};
    assert(best_profit(starts, ends, profits) == 59);
}

void test_random_11() {
    vector<int> starts = {1, 11, 14, 1};
    vector<int> ends = {7, 15, 20, 2};
    vector<int> profits = {9, 11, 27, 24};
    assert(best_profit(starts, ends, profits) == 51);
}

void test_random_12() {
    vector<int> starts = {8, 1};
    vector<int> ends = {13, 6};
    vector<int> profits = {5, 10};
    assert(best_profit(starts, ends, profits) == 15);
}

void test_random_13() {
    vector<int> starts = {3, 3, 6, 6};
    vector<int> ends = {7, 7, 7, 7};
    vector<int> profits = {25, 14, 40, 28};
    assert(best_profit(starts, ends, profits) == 40);
}

void test_random_14() {
    vector<int> starts = {1, 4, 10, 11, 3};
    vector<int> ends = {5, 7, 15, 12, 4};
    vector<int> profits = {35, 12, 30, 11, 35};
    assert(best_profit(starts, ends, profits) == 77);
}

void test_random_15() {
    vector<int> starts = {15, 14, 9, 10, 5, 15};
    vector<int> ends = {21, 19, 13, 14, 7, 17};
    vector<int> profits = {38, 22, 13, 39, 31, 11};
    assert(best_profit(starts, ends, profits) == 108);
}

void test_random_16() {
    vector<int> starts = {5, 6, 11};
    vector<int> ends = {6, 7, 16};
    vector<int> profits = {27, 34, 38};
    assert(best_profit(starts, ends, profits) == 99);
}

void test_random_17() {
    vector<int> starts = {3, 13};
    vector<int> ends = {8, 17};
    vector<int> profits = {23, 6};
    assert(best_profit(starts, ends, profits) == 29);
}

void test_random_18() {
    vector<int> starts = {13, 3, 11, 3};
    vector<int> ends = {19, 7, 15, 6};
    vector<int> profits = {1, 8, 20, 30};
    assert(best_profit(starts, ends, profits) == 50);
}

void test_random_19() {
    vector<int> starts = {11, 8, 11};
    vector<int> ends = {15, 12, 12};
    vector<int> profits = {2, 7, 29};
    assert(best_profit(starts, ends, profits) == 29);
}

void test_random_20() {
    vector<int> starts = {7, 14, 4, 1, 13, 2};
    vector<int> ends = {9, 15, 5, 5, 17, 4};
    vector<int> profits = {34, 17, 3, 23, 10, 33};
    assert(best_profit(starts, ends, profits) == 87);
}

void test_random_21() {
    vector<int> starts = {4, 13, 1, 14};
    vector<int> ends = {7, 19, 2, 16};
    vector<int> profits = {5, 18, 4, 10};
    assert(best_profit(starts, ends, profits) == 27);
}

void test_random_22() {
    vector<int> starts = {7, 13, 9, 11, 4, 14, 11};
    vector<int> ends = {9, 16, 15, 16, 5, 17, 15};
    vector<int> profits = {13, 17, 12, 5, 17, 27, 34};
    assert(best_profit(starts, ends, profits) == 64);
}

void test_random_23() {
    vector<int> starts = {11, 6, 13, 5};
    vector<int> ends = {13, 10, 17, 9};
    vector<int> profits = {4, 22, 35, 30};
    assert(best_profit(starts, ends, profits) == 69);
}

void test_random_24() {
    vector<int> starts = {10, 7};
    vector<int> ends = {14, 12};
    vector<int> profits = {4, 2};
    assert(best_profit(starts, ends, profits) == 4);
}

void test_random_25() {
    vector<int> starts = {10, 8, 5, 1};
    vector<int> ends = {16, 13, 10, 5};
    vector<int> profits = {28, 33, 7, 15};
    assert(best_profit(starts, ends, profits) == 50);
}

void test_every_call_starts_fresh() {
    vector<int> starts = {10, 7};
    vector<int> ends = {14, 12};
    vector<int> profits = {4, 2};
    assert(best_profit(starts, ends, profits) == 4);
    vector<int> starts2 = {1, 2, 3, 4, 6};
    vector<int> ends2 = {3, 5, 10, 6, 9};
    vector<int> profits2 = {20, 20, 100, 70, 60};
    assert(best_profit(starts2, ends2, profits2) == 150);
    vector<int> starts3 = {1, 1, 1};
    vector<int> ends3 = {2, 3, 4};
    vector<int> profits3 = {5, 6, 4};
    assert(best_profit(starts3, ends3, profits3) == 6);
    vector<int> starts4 = {1, 2, 3, 3};
    vector<int> ends4 = {3, 4, 5, 6};
    vector<int> profits4 = {50, 10, 40, 70};
    assert(best_profit(starts4, ends4, profits4) == 120);
    vector<int> starts5 = {5, 1};
    vector<int> ends5 = {6, 2};
    vector<int> profits5 = {3, 4};
    assert(best_profit(starts5, ends5, profits5) == 7);
    vector<int> starts6 = {10, 7};
    vector<int> ends6 = {14, 12};
    vector<int> profits6 = {4, 2};
    assert(best_profit(starts6, ends6, profits6) == 4);
    vector<int> starts7 = {1, 2, 3, 4, 6};
    vector<int> ends7 = {3, 5, 10, 6, 9};
    vector<int> profits7 = {20, 20, 100, 70, 60};
    assert(best_profit(starts7, ends7, profits7) == 150);
}
