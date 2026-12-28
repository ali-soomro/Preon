// Tests for product_of_array_except_self.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../product_of_array_except_self.cpp"
#include <cassert>

namespace preon_test {

// repeated({1, 2}, 3) is {1, 2, 1, 2, 1, 2}.
template <class T> T repeated(const T& items, int times) {
    T all;
    while (times--) all.insert(all.end(), items.begin(), items.end());
    return all;
}

}  // namespace preon_test

void test_example() {
    vector<int> numbers = {1, 2, 3, 4};
    assert(products(numbers) == vector<long long>{24, 12, 8, 6});
}

void test_one_zero() {
    vector<int> numbers = {-1, 1, 0, -3, 3};
    assert(products(numbers) == vector<long long>{0, 0, 9, 0, 0});
}

void test_two_zeros() {
    vector<int> numbers = {0, 4, 0};
    assert(products(numbers) == vector<long long>{0, 0, 0});
}

void test_two_numbers() {
    vector<int> numbers = {5, 7};
    assert(products(numbers) == vector<long long>{7, 5});
}

void test_long_list() {
    vector<int> numbers = preon_test::repeated(vector<int>{1, -1}, 200'000);
    assert(products(numbers) == preon_test::repeated(vector<long long>{1, -1}, 200'000));
}

void test_very_big_numbers() {
    vector<int> numbers = {1'000'000'007, 1'000'000'009, 3};
    assert(products(numbers) == vector<long long>{3'000'000'027, 3'000'000'021, 1'000'000'016'000'000'063});
}

void test_zero_at_the_end() {
    vector<int> numbers = {2, 3, 0};
    assert(products(numbers) == vector<long long>{0, 0, 6});
}

void test_all_negative() {
    vector<int> numbers = {-1, -2, -3};
    assert(products(numbers) == vector<long long>{6, 3, 2});
}

void test_only_ones() {
    vector<int> numbers = {1, 1, 1};
    assert(products(numbers) == vector<long long>{1, 1, 1});
}

void test_random_1() {
    vector<int> numbers = {0, -5, 3, -3, 1};
    assert(products(numbers) == vector<long long>{45, 0, 0, 0, 0});
}

void test_random_2() {
    vector<int> numbers = {4, -1, 3, 2, 2, 5, -1};
    assert(products(numbers) == vector<long long>{60, -240, 80, 120, 120, 48, -240});
}

void test_random_3() {
    vector<int> numbers = {-3, -5, 3, 2, -4, -1};
    assert(products(numbers) == vector<long long>{-120, -72, 120, 180, -90, -360});
}

void test_random_4() {
    vector<int> numbers = {-1, -4};
    assert(products(numbers) == vector<long long>{-4, -1});
}

void test_random_5() {
    vector<int> numbers = {-4, 4, 6, -2, 2, -4};
    assert(products(numbers) == vector<long long>{384, -384, -256, 768, -768, 384});
}

void test_random_6() {
    vector<int> numbers = {-1, -5, -4, 3, -4, 0, -6};
    assert(products(numbers) == vector<long long>{0, 0, 0, 0, 0, -1440, 0});
}

void test_random_7() {
    vector<int> numbers = {1, 2};
    assert(products(numbers) == vector<long long>{2, 1});
}

void test_random_8() {
    vector<int> numbers = {-1, 1};
    assert(products(numbers) == vector<long long>{1, -1});
}

void test_random_9() {
    vector<int> numbers = {-4, -5, 5, -4, 4, -2};
    assert(products(numbers) == vector<long long>{-800, -640, 640, -800, 800, -1600});
}

void test_random_10() {
    vector<int> numbers = {-2, -6, 3};
    assert(products(numbers) == vector<long long>{-18, -6, 12});
}

void test_random_11() {
    vector<int> numbers = {-3, 4, -2, 1, -1};
    assert(products(numbers) == vector<long long>{8, -6, 12, -24, 24});
}

void test_random_12() {
    vector<int> numbers = {6, -6};
    assert(products(numbers) == vector<long long>{-6, 6});
}

void test_random_13() {
    vector<int> numbers = {-2, -6};
    assert(products(numbers) == vector<long long>{-6, -2});
}

void test_random_14() {
    vector<int> numbers = {4, 0, -6, 4};
    assert(products(numbers) == vector<long long>{0, -96, 0, 0});
}

void test_random_15() {
    vector<int> numbers = {2, 1, 4, 0, 3, 6, -2};
    assert(products(numbers) == vector<long long>{0, 0, 0, -288, 0, 0, 0});
}

void test_random_16() {
    vector<int> numbers = {-4, -2, 4, -4, 2, 5, 2};
    assert(products(numbers) == vector<long long>{640, 1280, -640, 640, -1280, -512, -1280});
}

void test_random_17() {
    vector<int> numbers = {2, -6, -1};
    assert(products(numbers) == vector<long long>{6, -2, -12});
}

void test_random_18() {
    vector<int> numbers = {3, -2, 5, 3};
    assert(products(numbers) == vector<long long>{-30, 45, -18, -30});
}

void test_random_19() {
    vector<int> numbers = {4, 4, 0, 0};
    assert(products(numbers) == vector<long long>{0, 0, 0, 0});
}

void test_random_20() {
    vector<int> numbers = {1, 1, 0, -6, -5, -4};
    assert(products(numbers) == vector<long long>{0, 0, -120, 0, 0, 0});
}

void test_random_21() {
    vector<int> numbers = {1, 5, -5, -3, 0};
    assert(products(numbers) == vector<long long>{0, 0, 0, 0, 75});
}

void test_random_22() {
    vector<int> numbers = {1, 4, -2, -3, 3, -6, -2};
    assert(products(numbers) == vector<long long>{864, 216, -432, -288, 288, -144, -432});
}

void test_random_23() {
    vector<int> numbers = {-3, 0};
    assert(products(numbers) == vector<long long>{0, -3});
}

void test_random_24() {
    vector<int> numbers = {-5, 6};
    assert(products(numbers) == vector<long long>{6, -5});
}

void test_random_25() {
    vector<int> numbers = {3, -4, -1, 6, -6, -3, 3};
    assert(products(numbers) == vector<long long>{1296, -972, -3888, 648, -648, -1296, 1296});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_one_zero, test_two_zeros, test_two_numbers,
                               test_zero_at_the_end, test_all_negative, test_only_ones, test_random_1,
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
