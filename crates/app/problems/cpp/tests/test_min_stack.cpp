// Tests for min_stack.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../min_stack.cpp"
#include <cassert>

void test_example() {
    MinStack stack;
    for (int x : vector<int>{-2, 0, -3}) {
        stack.push(x);
    }
    assert(stack.get_min() == -3);
    stack.pop();
    assert(stack.top() == 0);
    assert(stack.get_min() == -2);
}

void test_smallest_twice() {
    MinStack stack;
    for (int x : vector<int>{1, 0, 0}) {
        stack.push(x);
    }
    stack.pop();
    assert(stack.get_min() == 0);
}

void test_growing() {
    MinStack stack;
    for (int x : vector<int>{1, 2, 3}) {
        stack.push(x);
    }
    assert(stack.top() == 3);
    assert(stack.get_min() == 1);
}

void test_quick() {
    MinStack stack;
    for (int x = 0; x < 200'000; x++) {
        stack.push(x);
        assert(stack.get_min() == 0);
    }
}

void test_smallest_stays() {
    MinStack stack;
    stack.push(1);
    stack.push(2);
    stack.pop();
    assert(stack.get_min() == 1);
}

void test_each_has_its_own_smallest() {
    MinStack stack;
    MinStack second;
    stack.push(3);
    second.push(1);
    assert(stack.get_min() == 3);
    assert(stack.top() == 3);
    second.push(7);
    stack.push(5);
    assert(second.get_min() == 1);
    assert(second.top() == 7);
    assert(stack.get_min() == 3);
    assert(stack.top() == 5);
}

void test_emptied_and_used_again() {
    MinStack stack;
    stack.push(1);
    stack.pop();
    stack.push(5);
    assert(stack.get_min() == 5);
}

void test_quick_when_removing() {
    MinStack stack;
    for (int x = 200'000; x > 0; x--) stack.push(x);
    for (int x = 1; x < 200'000; x++) {
        assert(stack.get_min() == x);
        stack.pop();
    }
}

void test_biggest_and_smallest_numbers() {
    MinStack stack;
    stack.push(2147483647);
    stack.push(INT_MIN);
    assert(stack.get_min() == INT_MIN);
    stack.pop();
    assert(stack.get_min() == 2147483647);
}

void test_random_1() {
    MinStack stack;
    stack.push(-6);
    assert(stack.top() == -6);
    stack.push(3);
    assert(stack.get_min() == -6);
    stack.push(-5);
    assert(stack.top() == -5);
    stack.pop();
    stack.pop();
    assert(stack.get_min() == -6);
    stack.push(-8);
    assert(stack.top() == -8);
    stack.push(1);
    stack.pop();
    assert(stack.get_min() == -8);
}

void test_random_2() {
    MinStack stack;
    stack.push(-7);
    assert(stack.get_min() == -7);
    stack.push(-2);
    assert(stack.top() == -2);
    assert(stack.get_min() == -7);
    stack.push(-4);
    stack.push(1);
    assert(stack.get_min() == -7);
    stack.push(6);
    stack.push(4);
    stack.push(3);
    assert(stack.get_min() == -7);
    assert(stack.top() == 3);
    assert(stack.get_min() == -7);
}

void test_random_3() {
    MinStack stack;
    stack.push(1);
    stack.pop();
    stack.push(7);
    stack.push(6);
    assert(stack.top() == 6);
    stack.pop();
    assert(stack.top() == 7);
    assert(stack.get_min() == 7);
    assert(stack.top() == 7);
}

void test_random_4() {
    MinStack stack;
    stack.push(1);
    assert(stack.get_min() == 1);
    stack.pop();
    stack.push(9);
    stack.push(3);
    assert(stack.top() == 3);
    assert(stack.get_min() == 3);
    stack.pop();
    stack.push(5);
    stack.push(9);
    assert(stack.top() == 9);
    stack.pop();
    stack.push(6);
    stack.pop();
    stack.push(3);
}

void test_random_5() {
    MinStack stack;
    stack.push(9);
    assert(stack.top() == 9);
    assert(stack.get_min() == 9);
    stack.pop();
    stack.push(3);
    stack.push(3);
    stack.pop();
    assert(stack.get_min() == 3);
    stack.push(0);
    assert(stack.get_min() == 0);
    stack.pop();
}

void test_random_6() {
    MinStack stack;
    stack.push(-5);
    assert(stack.get_min() == -5);
    stack.push(-9);
    stack.pop();
    assert(stack.get_min() == -5);
    assert(stack.top() == -5);
    assert(stack.top() == -5);
    assert(stack.get_min() == -5);
    assert(stack.get_min() == -5);
}

void test_random_7() {
    MinStack stack;
    stack.push(-2);
    assert(stack.get_min() == -2);
    stack.push(6);
    assert(stack.get_min() == -2);
    stack.push(-1);
    assert(stack.top() == -1);
    stack.push(-4);
    assert(stack.get_min() == -4);
    assert(stack.top() == -4);
    assert(stack.get_min() == -4);
    assert(stack.get_min() == -4);
    stack.push(-4);
    stack.pop();
    stack.pop();
    stack.push(-8);
}

void test_random_8() {
    MinStack stack;
    stack.push(-9);
    stack.pop();
    stack.push(0);
    stack.push(-3);
    stack.push(-6);
    assert(stack.get_min() == -6);
    stack.push(5);
    stack.pop();
    stack.push(3);
}

void test_random_9() {
    MinStack stack;
    stack.push(2);
    assert(stack.get_min() == 2);
    assert(stack.get_min() == 2);
    assert(stack.top() == 2);
    assert(stack.get_min() == 2);
    stack.pop();
    stack.push(-2);
    stack.pop();
    stack.push(-7);
    stack.push(-2);
}

void test_random_10() {
    MinStack stack;
    stack.push(3);
    stack.pop();
    stack.push(6);
    stack.push(0);
    stack.pop();
    assert(stack.get_min() == 6);
    assert(stack.top() == 6);
    stack.pop();
    stack.push(-2);
    assert(stack.get_min() == -2);
    stack.push(6);
    assert(stack.get_min() == -2);
    assert(stack.get_min() == -2);
    stack.push(9);
}

void test_random_11() {
    MinStack stack;
    stack.push(5);
    assert(stack.top() == 5);
    assert(stack.top() == 5);
    assert(stack.top() == 5);
    assert(stack.top() == 5);
    assert(stack.top() == 5);
    stack.push(-5);
    assert(stack.get_min() == -5);
    assert(stack.top() == -5);
    stack.pop();
}

void test_random_12() {
    MinStack stack;
    stack.push(2);
    assert(stack.get_min() == 2);
    assert(stack.top() == 2);
    assert(stack.get_min() == 2);
    assert(stack.get_min() == 2);
    assert(stack.top() == 2);
    assert(stack.top() == 2);
    stack.push(-2);
    stack.push(0);
}

void test_two_of_them_share_nothing() {
    MinStack stack;
    stack.push(-6);
    assert(stack.top() == -6);
    stack.push(3);
    assert(stack.get_min() == -6);
    stack.push(-5);
    assert(stack.top() == -5);
    stack.pop();
    stack.pop();
    MinStack other_stack;
    other_stack.push(-7);
    assert(other_stack.get_min() == -7);
    other_stack.push(-2);
    assert(other_stack.top() == -2);
    assert(other_stack.get_min() == -7);
    other_stack.push(-4);
    other_stack.push(1);
    assert(other_stack.get_min() == -7);
    other_stack.push(6);
    other_stack.push(4);
    other_stack.push(3);
    assert(other_stack.get_min() == -7);
    assert(other_stack.top() == 3);
    assert(other_stack.get_min() == -7);
    assert(stack.get_min() == -6);
    stack.push(-8);
    assert(stack.top() == -8);
    stack.push(1);
    stack.pop();
    assert(stack.get_min() == -8);
}
