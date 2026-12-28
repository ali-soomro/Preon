// Tests for time_based_key_value_store.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../time_based_key_value_store.cpp"
#include <cassert>

void test_example() {
    TimeMap store;
    store.set("colour", "red", 1);
    assert(store.get("colour", 1) == "red");
    assert(store.get("colour", 3) == "red");
    store.set("colour", "blue", 4);
    assert(store.get("colour", 4) == "blue");
    assert(store.get("colour", 3) == "red");
}

void test_too_early() {
    TimeMap store;
    store.set("a", "x", 10);
    assert(store.get("a", 9) == "");
}

void test_unknown_key() {
    assert(TimeMap().get("a", 1) == "");
}

void test_separate_keys() {
    TimeMap store;
    store.set("a", "x", 1);
    store.set("b", "y", 2);
    assert(store.get("a", 5) == "x");
    assert(store.get("b", 1) == "");
    assert(store.get("b", 5) == "y");
}

void test_quick() {
    TimeMap store;
    for (int time = 1; time <= 200'000; time++) store.set("a", to_string(time), time * 2);
    for (int time = 1; time <= 200'000; time++) assert(store.get("a", time * 2 + 1) == to_string(time));
}

void test_time_zero() {
    TimeMap store;
    store.set("a", "x", 0);
    assert(store.get("a", 0) == "x");
}

void test_any_letters() {
    TimeMap store;
    store.set("a", "é", 1);
    assert(store.get("a", 1) == "é");
}

void test_between_many() {
    TimeMap store;
    store.set("a", "one", 10);
    store.set("a", "two", 20);
    store.set("a", "three", 30);
    store.set("a", "four", 40);
    assert(store.get("a", 9) == "");
    assert(store.get("a", 10) == "one");
    assert(store.get("a", 19) == "one");
    assert(store.get("a", 29) == "two");
    assert(store.get("a", 30) == "three");
    assert(store.get("a", 1000000) == "four");
}

void test_back_to_an_old_value() {
    TimeMap store;
    store.set("a", "on", 1);
    store.set("a", "off", 2);
    store.set("a", "on", 3);
    assert(store.get("a", 2) == "off");
    assert(store.get("a", 3) == "on");
    assert(store.get("a", 1) == "on");
}

void test_same_time_for_two_keys() {
    TimeMap store;
    store.set("a", "x", 5);
    store.set("b", "y", 5);
    assert(store.get("a", 5) == "x");
    assert(store.get("b", 5) == "y");
}

void test_longer_keys() {
    TimeMap store;
    store.set("ab", "x", 1);
    assert(store.get("a", 1) == "");
    assert(store.get("ab", 1) == "x");
}

void test_random_1() {
    TimeMap store;
    store.set("a", "blue", 3);
    store.set("b", "grey", 4);
    store.set("b", "red", 7);
    assert(store.get("b", 9) == "red");
    assert(store.get("a", 3) == "blue");
    store.set("a", "pink", 9);
    assert(store.get("a", 2) == "");
    store.set("a", "red", 13);
    assert(store.get("a", 0) == "");
    assert(store.get("a", 5) == "blue");
    store.set("a", "grey", 14);
    store.set("b", "blue", 16);
    assert(store.get("b", 3) == "");
}

void test_random_2() {
    TimeMap store;
    store.set("b", "pink", 1);
    store.set("a", "red", 3);
    store.set("a", "grey", 5);
    store.set("b", "red", 8);
    assert(store.get("a", 8) == "grey");
    store.set("a", "green", 11);
    assert(store.get("a", 11) == "green");
    assert(store.get("a", 6) == "grey");
}

void test_random_3() {
    TimeMap store;
    store.set("a", "red", 4);
    assert(store.get("b", 1) == "");
    assert(store.get("b", 4) == "");
    assert(store.get("a", 0) == "");
    assert(store.get("b", 6) == "");
    assert(store.get("a", 0) == "");
    store.set("a", "grey", 6);
    assert(store.get("a", 1) == "");
    store.set("a", "pink", 7);
    assert(store.get("a", 2) == "");
    store.set("a", "pink", 8);
    assert(store.get("a", 6) == "grey");
    store.set("a", "green", 12);
}

void test_random_4() {
    TimeMap store;
    store.set("a", "green", 2);
    assert(store.get("b", 4) == "");
    assert(store.get("a", 2) == "green");
    assert(store.get("a", 0) == "");
    assert(store.get("a", 0) == "");
    store.set("b", "grey", 4);
    store.set("b", "pink", 8);
    store.set("b", "pink", 11);
    store.set("a", "green", 15);
    assert(store.get("a", 7) == "green");
    store.set("b", "grey", 19);
    assert(store.get("a", 15) == "green");
    store.set("a", "green", 23);
}

void test_random_5() {
    TimeMap store;
    store.set("b", "pink", 3);
    store.set("b", "green", 6);
    assert(store.get("a", 3) == "");
    assert(store.get("a", 3) == "");
    assert(store.get("a", 1) == "");
    store.set("b", "red", 10);
    assert(store.get("a", 7) == "");
    assert(store.get("b", 3) == "pink");
    assert(store.get("b", 8) == "green");
}

void test_random_6() {
    TimeMap store;
    store.set("b", "grey", 1);
    store.set("b", "green", 4);
    assert(store.get("a", 6) == "");
    assert(store.get("a", 2) == "");
    assert(store.get("a", 5) == "");
    store.set("b", "pink", 5);
    assert(store.get("a", 5) == "");
    assert(store.get("a", 3) == "");
    assert(store.get("a", 2) == "");
}

void test_random_7() {
    TimeMap store;
    store.set("b", "pink", 1);
    store.set("a", "red", 2);
    assert(store.get("a", 3) == "red");
    assert(store.get("a", 0) == "");
    store.set("a", "grey", 3);
    store.set("a", "pink", 4);
    assert(store.get("a", 5) == "pink");
    store.set("b", "blue", 7);
    assert(store.get("a", 4) == "pink");
}

void test_random_8() {
    TimeMap store;
    store.set("a", "grey", 4);
    assert(store.get("b", 5) == "");
    store.set("a", "green", 5);
    assert(store.get("b", 1) == "");
    store.set("a", "grey", 8);
    store.set("a", "red", 9);
    store.set("a", "grey", 11);
    assert(store.get("b", 3) == "");
    store.set("b", "green", 15);
    assert(store.get("b", 10) == "");
    store.set("a", "green", 16);
    assert(store.get("a", 17) == "green");
    assert(store.get("b", 16) == "green");
}

void test_random_9() {
    TimeMap store;
    store.set("b", "grey", 2);
    assert(store.get("a", 0) == "");
    store.set("a", "grey", 5);
    assert(store.get("a", 4) == "");
    assert(store.get("b", 0) == "");
    store.set("b", "pink", 8);
    assert(store.get("a", 10) == "grey");
    store.set("b", "grey", 12);
    assert(store.get("a", 5) == "grey");
    assert(store.get("b", 11) == "pink");
    assert(store.get("a", 8) == "grey");
    store.set("a", "red", 15);
}

void test_random_10() {
    TimeMap store;
    store.set("a", "pink", 1);
    assert(store.get("b", 3) == "");
    assert(store.get("a", 3) == "pink");
    assert(store.get("a", 0) == "");
    assert(store.get("a", 3) == "pink");
    assert(store.get("b", 3) == "");
    store.set("a", "grey", 5);
    store.set("b", "blue", 7);
    assert(store.get("a", 5) == "grey");
    assert(store.get("a", 1) == "pink");
    store.set("a", "green", 11);
}

void test_random_11() {
    TimeMap store;
    store.set("b", "pink", 4);
    store.set("b", "blue", 6);
    assert(store.get("a", 0) == "");
    assert(store.get("a", 8) == "");
    store.set("b", "grey", 10);
    store.set("a", "red", 14);
    store.set("a", "green", 16);
    assert(store.get("a", 0) == "");
    assert(store.get("a", 18) == "green");
}

void test_random_12() {
    TimeMap store;
    store.set("b", "red", 4);
    assert(store.get("a", 2) == "");
    store.set("a", "blue", 8);
    assert(store.get("a", 8) == "blue");
    assert(store.get("b", 7) == "red");
    store.set("b", "green", 9);
    store.set("b", "green", 12);
    store.set("a", "blue", 16);
    assert(store.get("a", 7) == "");
    assert(store.get("b", 3) == "");
}

void test_two_of_them_share_nothing() {
    TimeMap store;
    store.set("a", "blue", 3);
    store.set("b", "grey", 4);
    store.set("b", "red", 7);
    assert(store.get("b", 9) == "red");
    assert(store.get("a", 3) == "blue");
    store.set("a", "pink", 9);
    TimeMap other_store;
    other_store.set("b", "pink", 1);
    other_store.set("a", "red", 3);
    other_store.set("a", "grey", 5);
    other_store.set("b", "red", 8);
    assert(other_store.get("a", 8) == "grey");
    other_store.set("a", "green", 11);
    assert(other_store.get("a", 11) == "green");
    assert(other_store.get("a", 6) == "grey");
    assert(store.get("a", 2) == "");
    store.set("a", "red", 13);
    assert(store.get("a", 0) == "");
    assert(store.get("a", 5) == "blue");
    store.set("a", "grey", 14);
    store.set("b", "blue", 16);
    assert(store.get("b", 3) == "");
}
