// Tests for implement_queue_using_stacks.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../implement_queue_using_stacks.cpp"
#include <cassert>

void test_example() {
    MyQueue queue;
    queue.push(1);
    queue.push(2);
    assert(queue.peek() == 1);
    assert(queue.pop() == 1);
    assert(queue.empty() == false);
}

void test_in_order() {
    MyQueue queue;
    for (int i = 0; i < 5; i++) {
        queue.push(i);
    }
    assert(queue.pop() == 0);
    assert(queue.pop() == 1);
    assert(queue.pop() == 2);
    assert(queue.pop() == 3);
    assert(queue.pop() == 4);
}

void test_mixed() {
    MyQueue queue;
    queue.push(1);
    queue.push(2);
    assert(queue.pop() == 1);
    queue.push(3);
    assert(queue.pop() == 2);
    assert(queue.pop() == 3);
    assert(queue.empty() == true);
}

void test_starts_empty() {
    assert(MyQueue().empty() == true);
}

void test_not_empty_after_adding() {
    MyQueue queue;
    queue.push(1);
    assert(queue.empty() == false);
}

void test_looking_in_between() {
    MyQueue queue;
    queue.push(1);
    queue.push(2);
    assert(queue.pop() == 1);
    queue.push(3);
    assert(queue.peek() == 2);
    assert(queue.pop() == 2);
    assert(queue.pop() == 3);
}

void test_empty_next_to_a_full_one() {
    MyQueue queue;
    MyQueue other;
    other.push(1);
    assert(queue.empty() == true);
    assert(other.empty() == false);
}

void test_random_1() {
    MyQueue queue;
    queue.push(11);
    assert(queue.pop() == 11);
    assert(queue.empty() == true);
    assert(queue.empty() == true);
    queue.push(62);
    queue.push(43);
    assert(queue.peek() == 62);
    assert(queue.pop() == 62);
    queue.push(78);
    assert(queue.empty() == false);
    assert(queue.empty() == false);
    assert(queue.empty() == false);
    queue.push(60);
    assert(queue.pop() == 43);
}

void test_random_2() {
    MyQueue queue;
    queue.push(66);
    assert(queue.peek() == 66);
    assert(queue.pop() == 66);
    queue.push(40);
    queue.push(55);
    assert(queue.peek() == 40);
    assert(queue.empty() == false);
    assert(queue.peek() == 40);
    queue.push(67);
}

void test_random_3() {
    MyQueue queue;
    queue.push(1);
    queue.push(16);
    assert(queue.peek() == 1);
    queue.push(57);
    queue.push(67);
    assert(queue.peek() == 1);
    assert(queue.pop() == 1);
    queue.push(57);
    assert(queue.empty() == false);
    queue.push(62);
    queue.push(98);
    queue.push(96);
    assert(queue.peek() == 16);
}

void test_random_4() {
    MyQueue queue;
    queue.push(92);
    queue.push(43);
    queue.push(53);
    assert(queue.peek() == 92);
    assert(queue.empty() == false);
    assert(queue.peek() == 92);
    assert(queue.pop() == 92);
    queue.push(99);
    assert(queue.empty() == false);
    assert(queue.peek() == 43);
    assert(queue.peek() == 43);
}

void test_random_5() {
    MyQueue queue;
    queue.push(58);
    queue.push(99);
    assert(queue.empty() == false);
    assert(queue.peek() == 58);
    assert(queue.peek() == 58);
    assert(queue.empty() == false);
    assert(queue.empty() == false);
    assert(queue.peek() == 58);
    queue.push(30);
    queue.push(81);
    assert(queue.peek() == 58);
    queue.push(93);
    assert(queue.empty() == false);
    queue.push(74);
}

void test_random_6() {
    MyQueue queue;
    assert(queue.empty() == true);
    queue.push(48);
    assert(queue.peek() == 48);
    assert(queue.pop() == 48);
    queue.push(27);
    queue.push(54);
    queue.push(89);
    queue.push(35);
    assert(queue.empty() == false);
    queue.push(33);
    queue.push(39);
}

void test_random_7() {
    MyQueue queue;
    queue.push(18);
    assert(queue.empty() == false);
    assert(queue.peek() == 18);
    queue.push(30);
    assert(queue.empty() == false);
    queue.push(10);
    assert(queue.pop() == 18);
    queue.push(63);
    queue.push(24);
    assert(queue.empty() == false);
}

void test_random_8() {
    MyQueue queue;
    assert(queue.empty() == true);
    queue.push(97);
    queue.push(75);
    queue.push(69);
    queue.push(31);
    assert(queue.empty() == false);
    assert(queue.empty() == false);
    queue.push(75);
    assert(queue.peek() == 97);
    queue.push(5);
    queue.push(46);
    assert(queue.pop() == 97);
}

void test_random_9() {
    MyQueue queue;
    queue.push(74);
    assert(queue.peek() == 74);
    assert(queue.empty() == false);
    assert(queue.pop() == 74);
    queue.push(12);
    queue.push(41);
    queue.push(9);
    assert(queue.pop() == 12);
    queue.push(50);
    queue.push(95);
}

void test_random_10() {
    MyQueue queue;
    assert(queue.empty() == true);
    assert(queue.empty() == true);
    queue.push(84);
    queue.push(92);
    assert(queue.peek() == 84);
    queue.push(16);
    queue.push(74);
    assert(queue.peek() == 84);
    assert(queue.peek() == 84);
    assert(queue.peek() == 84);
    queue.push(84);
}

void test_random_11() {
    MyQueue queue;
    queue.push(9);
    queue.push(95);
    assert(queue.pop() == 9);
    assert(queue.empty() == false);
    queue.push(55);
    assert(queue.empty() == false);
    assert(queue.pop() == 95);
    assert(queue.peek() == 55);
    assert(queue.empty() == false);
    queue.push(86);
    queue.push(8);
    assert(queue.empty() == false);
}

void test_random_12() {
    MyQueue queue;
    queue.push(82);
    assert(queue.pop() == 82);
    queue.push(22);
    queue.push(32);
    queue.push(3);
    queue.push(3);
    queue.push(8);
    queue.push(19);
}

void test_two_of_them_share_nothing() {
    MyQueue queue;
    queue.push(11);
    assert(queue.pop() == 11);
    assert(queue.empty() == true);
    assert(queue.empty() == true);
    queue.push(62);
    queue.push(43);
    MyQueue other_queue;
    other_queue.push(66);
    assert(other_queue.peek() == 66);
    assert(other_queue.pop() == 66);
    other_queue.push(40);
    other_queue.push(55);
    assert(other_queue.peek() == 40);
    assert(other_queue.empty() == false);
    assert(other_queue.peek() == 40);
    other_queue.push(67);
    assert(queue.peek() == 62);
    assert(queue.pop() == 62);
    queue.push(78);
    assert(queue.empty() == false);
    assert(queue.empty() == false);
    assert(queue.empty() == false);
    queue.push(60);
    assert(queue.pop() == 43);
}
