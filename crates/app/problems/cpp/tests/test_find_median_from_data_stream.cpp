// Tests for find_median_from_data_stream.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../find_median_from_data_stream.cpp"
#include <cassert>

void test_example() {
    MedianFinder finder;
    finder.add(1);
    finder.add(2);
    assert(finder.find_median() == 1.5);
    finder.add(3);
    assert(finder.find_median() == 2.0);
}

void test_not_in_order() {
    MedianFinder finder;
    finder.add(5);
    assert(finder.find_median() == 5.0);
    finder.add(15);
    assert(finder.find_median() == 10.0);
    finder.add(1);
    assert(finder.find_median() == 5.0);
    finder.add(3);
    assert(finder.find_median() == 4.0);
}

void test_equal_numbers() {
    MedianFinder finder;
    for (int n : vector<int>{2, 2, 2, 2}) {
        finder.add(n);
    }
    assert(finder.find_median() == 2.0);
}

void test_negative_numbers() {
    MedianFinder finder;
    for (int n : vector<int>{-1, -2, -3}) {
        finder.add(n);
    }
    assert(finder.find_median() == -2.0);
}

void test_quick() {
    MedianFinder finder;
    for (int i = 0; i < 100'000; i++) {
        finder.add(i * 7919LL % 100'000);
        finder.find_median();
    }
    assert(finder.find_median() == 49'999.5);
}

void test_without_asking_in_between() {
    MedianFinder finder;
    for (int n : vector<int>{5, 3, 0}) {
        finder.add(n);
    }
    assert(finder.find_median() == 3.0);
}

void test_one_number() {
    MedianFinder finder;
    finder.add(-7);
    assert(finder.find_median() == -7.0);
}

void test_asking_twice() {
    MedianFinder finder;
    finder.add(4);
    finder.add(9);
    assert(finder.find_median() == 6.5);
    assert(finder.find_median() == 6.5);
    finder.add(5);
    assert(finder.find_median() == 5.0);
}

void test_falling() {
    MedianFinder finder;
    finder.add(9);
    finder.add(7);
    assert(finder.find_median() == 8.0);
    finder.add(4);
    assert(finder.find_median() == 7.0);
    finder.add(2);
    assert(finder.find_median() == 5.5);
}

void test_around_zero() {
    MedianFinder finder;
    finder.add(-2);
    finder.add(1);
    assert(finder.find_median() == -0.5);
    finder.add(0);
    assert(finder.find_median() == 0.0);
}

void test_random_1() {
    MedianFinder finder;
    finder.add(1);
    assert(finder.find_median() == 1.0);
    finder.add(9);
    assert(finder.find_median() == 5.0);
    finder.add(-20);
    assert(finder.find_median() == 1.0);
    finder.add(8);
    assert(finder.find_median() == 4.5);
}

void test_random_2() {
    MedianFinder finder;
    finder.add(22);
    assert(finder.find_median() == 22.0);
    finder.add(4);
    assert(finder.find_median() == 13.0);
    finder.add(25);
    assert(finder.find_median() == 22.0);
    finder.add(18);
    assert(finder.find_median() == 20.0);
    finder.add(-2);
    assert(finder.find_median() == 18.0);
}

void test_random_3() {
    MedianFinder finder;
    finder.add(23);
    assert(finder.find_median() == 23.0);
    finder.add(-9);
    assert(finder.find_median() == 7.0);
    finder.add(7);
    assert(finder.find_median() == 7.0);
    finder.add(8);
    assert(finder.find_median() == 7.5);
    finder.add(-8);
    assert(finder.find_median() == 7.0);
}

void test_random_4() {
    MedianFinder finder;
    finder.add(40);
    assert(finder.find_median() == 40.0);
    finder.add(39);
    assert(finder.find_median() == 39.5);
    finder.add(32);
    assert(finder.find_median() == 39.0);
    finder.add(15);
    assert(finder.find_median() == 35.5);
}

void test_random_5() {
    MedianFinder finder;
    finder.add(-7);
    assert(finder.find_median() == -7.0);
    finder.add(34);
    finder.add(6);
    assert(finder.find_median() == 6.0);
    finder.add(33);
    assert(finder.find_median() == 19.5);
    finder.add(34);
    assert(finder.find_median() == 33.0);
    finder.add(39);
    assert(finder.find_median() == 33.5);
    finder.add(23);
    assert(finder.find_median() == 33.0);
}

void test_random_6() {
    MedianFinder finder;
    finder.add(13);
    assert(finder.find_median() == 13.0);
    finder.add(35);
    assert(finder.find_median() == 24.0);
    finder.add(0);
    assert(finder.find_median() == 13.0);
    finder.add(13);
    assert(finder.find_median() == 13.0);
    finder.add(20);
    assert(finder.find_median() == 13.0);
    finder.add(33);
    finder.add(-13);
    assert(finder.find_median() == 13.0);
}

void test_random_7() {
    MedianFinder finder;
    finder.add(38);
    assert(finder.find_median() == 38.0);
    finder.add(-2);
    assert(finder.find_median() == 18.0);
    finder.add(-7);
    assert(finder.find_median() == -2.0);
    finder.add(40);
    assert(finder.find_median() == 18.0);
    finder.add(18);
    assert(finder.find_median() == 18.0);
    finder.add(-3);
    assert(finder.find_median() == 8.0);
    finder.add(29);
    assert(finder.find_median() == 18.0);
}

void test_random_8() {
    MedianFinder finder;
    finder.add(-16);
    assert(finder.find_median() == -16.0);
    finder.add(28);
    assert(finder.find_median() == 6.0);
    finder.add(-8);
    assert(finder.find_median() == -8.0);
    finder.add(18);
    assert(finder.find_median() == 5.0);
    finder.add(10);
    finder.add(-16);
    assert(finder.find_median() == 1.0);
    finder.add(13);
    assert(finder.find_median() == 10.0);
}

void test_random_9() {
    MedianFinder finder;
    finder.add(28);
    assert(finder.find_median() == 28.0);
    finder.add(30);
    assert(finder.find_median() == 29.0);
    finder.add(1);
    finder.add(-6);
    finder.add(27);
    finder.add(-3);
    finder.add(-8);
    assert(finder.find_median() == 1.0);
}

void test_random_10() {
    MedianFinder finder;
    finder.add(-8);
    assert(finder.find_median() == -8.0);
    finder.add(-8);
    assert(finder.find_median() == -8.0);
    finder.add(10);
    finder.add(-7);
    assert(finder.find_median() == -7.5);
    finder.add(22);
    assert(finder.find_median() == -7.0);
    finder.add(-4);
    assert(finder.find_median() == -5.5);
}

void test_random_11() {
    MedianFinder finder;
    finder.add(12);
    assert(finder.find_median() == 12.0);
    finder.add(26);
    assert(finder.find_median() == 19.0);
    finder.add(8);
    assert(finder.find_median() == 12.0);
    finder.add(39);
    assert(finder.find_median() == 19.0);
    finder.add(-16);
    assert(finder.find_median() == 12.0);
    finder.add(-5);
    finder.add(-6);
    assert(finder.find_median() == 8.0);
}

void test_random_12() {
    MedianFinder finder;
    finder.add(3);
    finder.add(13);
    assert(finder.find_median() == 8.0);
    finder.add(6);
    finder.add(-19);
    assert(finder.find_median() == 4.5);
    finder.add(36);
    assert(finder.find_median() == 6.0);
}

void test_two_of_them_share_nothing() {
    MedianFinder finder;
    finder.add(1);
    assert(finder.find_median() == 1.0);
    finder.add(9);
    MedianFinder other_finder;
    other_finder.add(22);
    assert(other_finder.find_median() == 22.0);
    other_finder.add(4);
    assert(other_finder.find_median() == 13.0);
    other_finder.add(25);
    assert(other_finder.find_median() == 22.0);
    other_finder.add(18);
    assert(other_finder.find_median() == 20.0);
    other_finder.add(-2);
    assert(other_finder.find_median() == 18.0);
    assert(finder.find_median() == 5.0);
    finder.add(-20);
    assert(finder.find_median() == 1.0);
    finder.add(8);
    assert(finder.find_median() == 4.5);
}
