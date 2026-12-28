# The C++ side and the random tests of source_5.py. See M in build.py for the format.
from build import M, ints, different, word, table

def make(r):
    n = r.randint(1, 9)
    return n, r.randint(1, n)
M("combinations", """
void choose(int n, int k, int from, vector<int>& chosen, vector<vector<int>>& found) {
    if (chosen.size() == k) {
        found.push_back(chosen);
        return;
    }
    for (int i = from; i <= n; i++) {
        chosen.push_back(i);
        choose(n, k, i + 1, chosen, found);
        chosen.pop_back();
    }
}

vector<vector<int>> combinations(int n, int k) {
    vector<vector<int>> found;
    vector<int> chosen;
    choose(n, k, 1, chosen, found);
    return found;
}
""", make, count=20, ask="groups({})", tests="""
two_and_one: groups(combinations(2, 1)) == [[1], [2]]
all_but_one: groups(combinations(4, 3)) == [[1, 2, 3], [1, 2, 4], [1, 3, 4], [2, 3, 4]]
twelve_and_two:
  found = groups(combinations(12, 2))
  assert len(found) == 66
  assert len({tuple(group) for group in found}) == 66, "some choices are there twice"
  assert all(1 <= a < b <= 12 for a, b in found)
""", cpp_tests="""
ten_and_five:
  auto found = groups(combinations(10, 5));
  assert(found.size() == 252);
  assert(unique(found.begin(), found.end()) == found.end() && "some choices are there twice");
twelve_and_two:
  auto found = groups(combinations(12, 2));
  assert(found.size() == 66);
  assert(unique(found.begin(), found.end()) == found.end() && "some choices are there twice");
  for (auto& pair : found) assert(pair.size() == 2 && 1 <= pair[0] && pair[0] < pair[1] && pair[1] <= 12);
""")

M("n-queens-ii", """
int place(int n, int row, vector<bool>& columns, vector<bool>& down, vector<bool>& up) {
    if (row == n) return 1;
    int count = 0;
    for (int c = 0; c < n; c++) {
        if (columns[c] || down[row - c + n] || up[row + c]) continue;
        columns[c] = down[row - c + n] = up[row + c] = true;
        count += place(n, row + 1, columns, down, up);
        columns[c] = down[row - c + n] = up[row + c] = false;
    }
    return count;
}

int count_queens(int n) {
    vector<bool> columns(n), down(2 * n), up(2 * n);
    return place(n, 0, columns, down, up);
}
""", tests="""
two: count_queens(2) == 0
seven: count_queens(7) == 40
nine: count_queens(9) == 352
one_after_the_other: [count_queens(n) for n in [4, 1, 5, 2, 4]] == [2, 1, 10, 0, 2]
""")

M("generate-parentheses", """
void grow(int n, string text, int opened, int closed, vector<string>& found) {
    if (closed == n) found.push_back(text);
    if (opened < n) grow(n, text + "(", opened + 1, closed, found);
    if (closed < opened) grow(n, text + ")", opened, closed + 1, found);
}

vector<string> brackets(int n) {
    vector<string> found;
    grow(n, "", 0, 0, found);
    return found;
}
""", python="""
def check(n, how_many):
    found = brackets(n)
    assert len(found) == how_many
    assert len(set(found)) == how_many, "some texts are there twice"
    for text in found:
        assert len(text) == 2 * n
        depth = 0
        for c in text:
            depth += 1 if c == "(" else -1
            assert depth >= 0, f"{text} closes a bracket that isn't open"
        assert depth == 0, f"{text} leaves a bracket open"
""", helpers="""
void check(int n, int how_many) {
    auto found = sorted(brackets(n));
    assert(found.size() == how_many);
    assert(unique(found.begin(), found.end()) == found.end() && "some texts are there twice");
    for (auto& text : found) {
        assert(text.size() == 2 * n);
        int depth = 0;
        for (char c : text) {
            depth += c == '(' ? 1 : -1;
            assert(depth >= 0 && "a bracket is closed that isn't open");
        }
        assert(depth == 0 && "a bracket is left open");
    }
}
""", tests="""
all_four: sorted(brackets(4)) == ["(((())))", "((()()))", "((())())", "((()))()", "(()(()))", "(()()())", "(()())()", "(())(())", "(())()()", "()((()))", "()(()())", "()(())()", "()()(())", "()()()()"]
five: check(5, 42)
six: check(6, 132)
seven: check(7, 429)
nine: check(9, 4_862)
""", cpp_tests="""
four:
  auto found = brackets(4);
  assert(found.size() == 14);
  assert(count(found.begin(), found.end(), "(())(())") == 1);
eight:
  auto found = sorted(brackets(8));
  assert(found.size() == 1'430);
  assert(unique(found.begin(), found.end()) == found.end());
""")

M("convert-sorted-array-to-binary-search-tree", """
TreeNode* build_part(vector<int>& numbers, int start, int end) {
    if (start == end) return nullptr;
    int middle = start + (end - start) / 2;
    return new TreeNode(numbers[middle], build_part(numbers, start, middle), build_part(numbers, middle + 1, end));
}

TreeNode* build_tree(vector<int>& numbers) {
    return build_part(numbers, 0, numbers.size());
}
""", lambda r: (sorted(different(r, -40, 40, 1, 15)),), ask="check({args})", helpers="""
int height(TreeNode* node, vector<int>& found) {
    if (!node) return 0;
    int left = height(node->left, found);
    found.push_back(node->val);
    int right = height(node->right, found);
    assert(abs(left - right) <= 1 && "the two sides of a node differ too much in height");
    return max(left, right) + 1;
}

void check(const vector<int>& numbers) {
    vector<int> given = numbers, found;
    height(build_tree(given), found);
    assert(found == numbers && "going through the tree from left to right doesn't give the numbers");
}
""", tests="""
three_numbers: check([1, 2, 3])
four_numbers: check([1, 2, 3, 4])
six_numbers: check([-3, -2, -1, 1, 2, 3])
eight_numbers: check([1, 2, 3, 4, 5, 6, 7, 8])
biggest_and_smallest_numbers: check([-2_147_483_648, 0, 2_147_483_647])
""")

M("sort-list", """
ListNode* sort_list(ListNode* head) {
    if (!head || !head->next) return head;
    ListNode *slow = head, *fast = head->next;
    while (fast && fast->next) {
        slow = slow->next;
        fast = fast->next->next;
    }
    ListNode* second = slow->next;
    slow->next = nullptr;
    ListNode *a = sort_list(head), *b = sort_list(second);
    ListNode start;
    ListNode* end = &start;
    while (a && b) {
        ListNode*& smaller = a->val <= b->val ? a : b;
        end = end->next = smaller;
        smaller = smaller->next;
    }
    end->next = a ? a : b;
    return start.next;
}
""", lambda r: (ints(r, -20, 20, 2, 11),), slow="""
ListNode* sort_list(ListNode* head) {
    ListNode start;
    while (head) {
        ListNode* node = head;
        head = head->next;
        ListNode* before = &start;
        while (before->next && before->next->val < node->val) before = before->next;
        node->next = before->next;
        before->next = node;
    }
    return start.next;
}
""", tests="""
two_nodes: values(sort_list(linked(2, 1))) == [1, 2]
falling: values(sort_list(linked(5, 4, 3, 2, 1))) == [1, 2, 3, 4, 5]
smallest_comes_last: values(sort_list(linked(2, 3, 4, 1))) == [1, 2, 3, 4]
all_equal: values(sort_list(linked(7, 7, 7))) == [7, 7, 7]
biggest_and_smallest_numbers: values(sort_list(linked(2_147_483_647, 0, -2_147_483_648))) == [-2_147_483_648, 0, 2_147_483_647]
""", cpp_tests="""
long_list:
  for (long long step = 7'919; step < 7'949; step++) {
      vector<int> numbers;
      for (int i = 0; i < 39'989; i++) numbers.push_back(i * step % 39'989);
      assert(values(sort_list(linked(numbers))) == range(0, 39'989));
  }
""")

def make(r):
    def fill(size):
        if size == 1 or r.random() < 0.45: return [[r.randint(0, 1)] * size for _ in range(size)]
        a, b, c, d = (fill(size // 2) for _ in range(4))
        return [x + y for x, y in zip(a, b)] + [x + y for x, y in zip(c, d)]
    return fill(r.choice([2, 4, 4, 8])),
M("construct-quad-tree", """
Node* build_part(vector<vector<int>>& grid, int row, int column, int size) {
    bool same = true;
    for (int r = row; r < row + size; r++)
        for (int c = column; c < column + size; c++) same &= grid[r][c] == grid[row][column];
    if (same) return new Node(grid[row][column], true);
    int half = size / 2;
    return new Node(1, false, build_part(grid, row, column, half), build_part(grid, row, column + half, half),
                    build_part(grid, row + half, column, half), build_part(grid, row + half, column + half, half));
}

Node* build(vector<vector<int>>& grid) {
    return build_part(grid, 0, 0, grid.size());
}
""", make, ask="described({})", before="""
struct Node {
    int val;
    bool is_leaf;
    Node *top_left, *top_right, *bottom_left, *bottom_right;
    Node(int val, bool is_leaf, Node* top_left = nullptr, Node* top_right = nullptr, Node* bottom_left = nullptr, Node* bottom_right = nullptr)
        : val(val), is_leaf(is_leaf), top_left(top_left), top_right(top_right), bottom_left(bottom_left), bottom_right(bottom_right) {}
};
""", python="""
def described(node):
    # The same as text: "[1, 0, 0, [1, 0, 0, 1]]".
    return str(shape(node))
""", helpers="""
// A leaf is just its number, and anything else is a list of its four quarters: "[1, 0, 0, [1, 0, 0, 1]]".
string described(Node* node) {
    assert(node && "a part of the tree is missing");
    if (node->is_leaf) return to_string(node->val);
    return "[" + described(node->top_left) + ", " + described(node->top_right) + ", " + described(node->bottom_left) + ", " + described(node->bottom_right) + "]";
}
""", tests="""
one_cell_with_a_one: described(build([[1]])) == "1"
all_zeros: described(build([[0] * 4] * 4)) == "0"
top_and_bottom: described(build([[1, 1], [0, 0]])) == "[1, 1, 0, 0]"
left_and_right: described(build([[1, 0], [1, 0]])) == "[1, 0, 1, 0]"
every_quarter_is_mixed: described(build([[0, 1, 0, 1], [1, 0, 1, 0], [0, 1, 0, 1], [1, 0, 1, 0]])) == "[[0, 1, 1, 0], [0, 1, 1, 0], [0, 1, 1, 0], [0, 1, 1, 0]]"
one_different_cell_in_a_big_grid: described(build([[0] * 8] * 7 + [[0] * 7 + [1]])) == "[0, 0, 0, [0, 0, 0, [0, 0, 0, 1]]]"
""", cpp_tests="""
example:
  vector<vector<int>> grid = {{0, 1}, {1, 0}};
  assert(described(build(grid)) == "[0, 1, 1, 0]");
all_the_same:
  vector<vector<int>> grid = {{1, 1}, {1, 1}};
  assert(described(build(grid)) == "1");
one_cell:
  vector<vector<int>> grid = {{0}};
  assert(described(build(grid)) == "0");
one_quarter_is_mixed:
  vector<vector<int>> grid = {{1, 1, 0, 0}, {1, 1, 0, 0}, {0, 0, 1, 0}, {0, 0, 0, 1}};
  assert(described(build(grid)) == "[1, 0, 0, [1, 0, 0, 1]]");
eight_by_eight:
  vector<int> half = {1, 1, 1, 1, 0, 0, 0, 0}, full(8, 1);
  vector<vector<int>> grid = {half, half, full, full, half, half, half, half};
  assert(described(build(grid)) == "[1, [0, 0, 1, 1], 1, 0]");
only_one_corner_is_mixed:
  vector<vector<int>> grid = {{1, 1, 1, 1}, {1, 1, 1, 1}, {1, 1, 1, 0}, {1, 1, 0, 1}};
  assert(described(build(grid)) == "[1, 1, 1, [1, 0, 0, 1]]");
""")

M("maximum-sum-circular-subarray", """
int best_circle(vector<int>& numbers) {
    int high = 0, low = 0, total = 0, best = numbers[0], worst = numbers[0];
    for (int n : numbers) {
        high = max(high, 0) + n;
        best = max(best, high);
        low = min(low, 0) + n;
        worst = min(worst, low);
        total += n;
    }
    // Leaving out the worst run isn't allowed if that's everything.
    return best > 0 ? max(best, total - worst) : best;
}
""", lambda r: (ints(r, -10, 9, 2, 10),), slow="""
int best_circle(vector<int>& numbers) {
    int best = numbers[0], n = numbers.size();
    for (int i = 0; i < n; i++) {
        int total = 0;
        for (int j = 0; j < n; j++) {
            total += numbers[(i + j) % n];
            best = max(best, total);
        }
    }
    return best;
}
""", tests="""
two_numbers: best_circle([3, -1]) == 3
only_zeros: best_circle([0, 0, 0]) == 0
zero_and_negative: best_circle([-2, 0, -3]) == 0
nothing_twice: best_circle([4, -1, 4]) == 8
only_the_ends: best_circle([6, -20, -20, 7]) == 13
negative_ends: best_circle([-1, 5, 5, -1]) == 10
""", cpp_tests="""
long_circle:
  vector<int> numbers = repeated(vector<int>{1, -1}, 150'000);
  assert(best_circle(numbers) == 1);
""")

def make(r):
    numbers = sorted(different(r, -40, 40, 1, 10))
    return numbers, r.choice(numbers) if r.random() < 0.3 else r.randint(-45, 45)
M("search-insert-position", """
int insert_position(vector<int>& numbers, int target) {
    int low = 0, high = numbers.size();
    while (low < high) {
        int middle = low + (high - low) / 2;
        if (numbers[middle] < target) low = middle + 1;
        else high = middle;
    }
    return low;
}
""", make, slow="""
int insert_position(vector<int>& numbers, int target) {
    for (int i = 0; i < numbers.size(); i++)
        if (numbers[i] >= target) return i;
    return numbers.size();
}
""", tests="""
after_the_only_one: insert_position([4], 9) == 1
before_the_only_one: insert_position([4], 1) == 0
just_before_the_last: insert_position([1, 3, 5], 4) == 2
biggest_number: insert_position([1, 3, 2_147_483_647], 2_147_483_647) == 2
every_place:
  assert [insert_position([2, 4, 6, 8], n) for n in [1, 2, 3, 4, 5, 6, 7, 8, 9]] == [0, 0, 1, 1, 2, 2, 3, 3, 4]
""", cpp_tests="""
few_looks:
  vector<int> numbers = range(0, 2'000'000, 2);
  for (int i = 0; i < 100'000; i++) assert(insert_position(numbers, i * 20 - 1) == i * 10);
every_place:
  vector<int> numbers = {2, 4, 6, 8};
  for (int n = 1; n < 10; n++) assert(insert_position(numbers, n) == (n - 1) / 2);
""")

def make(r):
    rows, columns = r.randint(1, 4), r.randint(1, 4)
    numbers = sorted(r.sample(range(-20, 60), rows * columns))
    grid = [numbers[i:i + columns] for i in range(0, len(numbers), columns)]
    return grid, r.choice(numbers) if r.random() < 0.5 else r.randint(-22, 62)
M("search-a-2d-matrix", """
bool contains(vector<vector<int>>& grid, int target) {
    int width = grid[0].size(), low = 0, high = grid.size() * width - 1;
    while (low <= high) {
        int middle = low + (high - low) / 2, n = grid[middle / width][middle % width];
        if (n == target) return true;
        if (n < target) low = middle + 1;
        else high = middle - 1;
    }
    return false;
}
""", make, slow="""
bool contains(vector<vector<int>>& grid, int target) {
    for (auto& row : grid)
        for (int n : row)
            if (n == target) return true;
    return false;
}
""", tests="""
one_row: contains([[1, 3, 5]], 5) == True
one_column: contains([[1], [3], [5]], 3) == True
one_column_not_there: contains([[1], [3], [5]], 4) == False
too_small: contains([[1, 3], [10, 11]], 0) == False
last_in_its_row: contains([[1, 3, 5], [10, 11, 16], [23, 30, 34]], 16) == True
first_in_its_row: contains([[1, 3, 5], [10, 11, 16], [23, 30, 34]], 23) == True
""", cpp_tests="""
few_looks:
  vector<vector<int>> grid;
  for (int row = 0; row < 1'000; row++) grid.push_back(range(row * 1'000, row * 1'000 + 1'000));
  for (int i = 0; i < 100'000; i++) assert(contains(grid, i * 10) == true);
""")

def make(r):
    numbers = ints(r, -9, 20, 2, 10)
    return (numbers,) if all(a != b for a, b in zip(numbers, numbers[1:])) else None
M("find-peak-element", """
int find_peak(vector<int>& numbers) {
    int low = 0, high = numbers.size() - 1;
    while (low < high) {
        int middle = low + (high - low) / 2;
        // There's always a peak on the side that goes up.
        if (numbers[middle] < numbers[middle + 1]) low = middle + 1;
        else high = middle;
    }
    return low;
}
""", make, ask="check({args})", slow="""
int find_peak(vector<int>& numbers) {
    int best = 0;
    for (int i = 0; i < numbers.size(); i++)
        if (numbers[i] > numbers[best]) best = i;
    return best;
}
""", helpers="""
void check(const vector<int>& numbers) {
    vector<int> given = numbers;
    int i = find_peak(given), size = numbers.size();
    assert(0 <= i && i < size && "that isn't a position in the list");
    assert((i == 0 || numbers[i - 1] < numbers[i]) && "that isn't a peak");
    assert((i == size - 1 || numbers[i + 1] < numbers[i]) && "that isn't a peak");
}
""", tests="""
two_falling_numbers: check([2, 1])
valley: check([5, 1, 6])
only_the_last: check([4, 5, 6, 7, 9])
smallest_possible_number: check([-2_147_483_648])
smallest_numbers: check([-2_147_483_648, -2_147_483_647, -2_147_483_648])
biggest_at_the_end: check([1, 0, 2_147_483_647])
""", cpp_tests="""
few_looks:
  vector<int> numbers = joined(range(0, 700'000), range(0, 300'000));
  for (int i = 0; i < 100'000; i++) {
      numbers[699'999] = 1'000'000 + i;
      int found = find_peak(numbers);
      assert(found == 699'999 || found == 999'999);
  }
""")

def make(r):
    numbers = sorted(ints(r, 0, 6, 1, 12))
    return numbers, r.choice(numbers) if r.random() < 0.8 else r.randint(-1, 8)
M("find-first-and-last-position-of-element-in-sorted-array", """
vector<int> positions(vector<int>& numbers, int target) {
    auto first = lower_bound(numbers.begin(), numbers.end(), target);
    auto after = upper_bound(first, numbers.end(), target);
    if (first == after) return {-1, -1};
    return {int(first - numbers.begin()), int(after - numbers.begin()) - 1};
}
""", make, slow="""
vector<int> positions(vector<int>& numbers, int target) {
    int first = -1, last = -1;
    for (int i = 0; i < numbers.size(); i++)
        if (numbers[i] == target) {
            if (first < 0) first = i;
            last = i;
        }
    return {first, last};
}
""", tests="""
at_the_start: positions([3, 3, 4], 3) == [0, 1]
too_small: positions([1, 2], 0) == [-1, -1]
one_number: positions([5], 5) == [0, 0]
one_other_number: positions([5], 4) == [-1, -1]
negative_numbers: positions([-3, -3, -3, 0], -3) == [0, 2]
biggest_number: positions([1, 2_147_483_647, 2_147_483_647], 2_147_483_647) == [1, 2]
""", cpp_tests="""
few_looks:
  vector<int> numbers = joined(joined({1}, repeated(vector<int>{7}, 999'998)), {9});
  for (int i = 0; i < 100'000; i++) {
      // The sevens start one place later every time.
      numbers[i] = 1;
      assert((positions(numbers, 7) == vector<int>{i + 1, 999'998}));
  }
few_looks_near_the_end:
  vector<int> numbers = range(0, 1'000'000);
  for (int i = 999'999; i >= 900'000; i--) assert((positions(numbers, i) == vector<int>{i, i}));
  for (int i = 0; i < 100'000; i++) assert((positions(numbers, 1'000'000 + i) == vector<int>{-1, -1}));
""", right=["""
// The name of this mustn't clash with anything in the tests.
bool test(vector<int>& numbers, int i, int target) { return numbers[i] >= target; }

int first(vector<int>& numbers, long long target) {
    int low = 0, high = numbers.size();
    while (low < high) {
        int middle = low + (high - low) / 2;
        if (target > INT_MAX || !test(numbers, middle, target)) low = middle + 1;
        else high = middle;
    }
    return low;
}

vector<int> positions(vector<int>& numbers, int target) {
    int start = first(numbers, target), end = first(numbers, target + 1LL);
    if (start == end) return {-1, -1};
    return {start, end - 1};
}
"""])

def make(r):
    numbers = sorted(different(r, -20, 40, 2, 11))
    turn = r.randrange(len(numbers))
    return numbers[turn:] + numbers[:turn],
M("find-minimum-in-rotated-sorted-array", """
int smallest(vector<int>& numbers) {
    int low = 0, high = numbers.size() - 1;
    while (low < high) {
        int middle = low + (high - low) / 2;
        if (numbers[middle] > numbers[high]) low = middle + 1;
        else high = middle;
    }
    return numbers[low];
}
""", make, slow="""
int smallest(vector<int>& numbers) {
    int best = numbers[0];
    for (int n : numbers) best = min(best, n);
    return best;
}
""", tests="""
two_in_order: smallest([1, 2]) == 1
three_numbers: smallest([3, 1, 2]) == 1
smallest_in_the_middle: smallest([5, 6, 1, 2, 3]) == 1
negative_numbers: smallest([-1, 4, -9, -5]) == -9
biggest_and_smallest_numbers: smallest([0, 2_147_483_647, -2_147_483_648]) == -2_147_483_648
""", cpp_tests="""
few_looks:
  vector<int> numbers = joined(range(600'000, 1'000'000), range(0, 600'000));
  for (int i = 0; i < 100'000; i++) {
      numbers[400'000] = -i;
      assert(smallest(numbers) == -i);
  }
""")

def make(r):
    first, second = sorted(ints(r, -20, 30, 0, 7)), sorted(ints(r, -20, 30, 0, 7))
    return (first, second) if first or second else None
M("median-of-two-sorted-arrays", """
double median(vector<int>& first, vector<int>& second) {
    if (first.size() > second.size()) return median(second, first);
    int count = first.size() + second.size(), half = (count + 1) / 2, low = 0, high = first.size();
    while (true) {
        // The smaller half has i numbers from the first list and j from the second.
        int i = low + (high - low) / 2, j = half - i;
        int a = i ? first[i - 1] : INT_MIN, b = i < first.size() ? first[i] : INT_MAX;
        int c = j ? second[j - 1] : INT_MIN, d = j < second.size() ? second[j] : INT_MAX;
        if (a > d) high = i - 1;
        else if (c > b) low = i + 1;
        else if (count % 2) return max(a, c);
        else return (double(max(a, c)) + min(b, d)) / 2;
    }
}
""", make, slow="""
double median(vector<int>& first, vector<int>& second) {
    vector<int> both = first;
    both.insert(both.end(), second.begin(), second.end());
    sort(both.begin(), both.end());
    int half = both.size() / 2;
    return both.size() % 2 ? both[half] : (double(both[half - 1]) + both[half]) / 2;
}
""", tests="""
one_each: median([1], [2]) == 1.5
all_of_the_second_is_smaller: median([5, 6, 7], [1, 2]) == 5
inside_the_other: median([1, 9], [4, 5]) == 4.5
negative_average: median([-3], [-2]) == -2.5
around_zero: median([-1], [2]) == 0.5
very_big_numbers: median([2_147_483_647], [2_147_483_645]) == 2_147_483_646
""", cpp_tests="""
few_looks:
  vector<int> first = range(0, 1'000'000, 2), second = range(1, 1'000'000, 2);
  for (int i = 0; i < 100'000; i++) {
      first[0] = -i;
      assert(median(first, second) == 499'999.5);
  }
""")

def make(r):
    numbers = ints(r, -9, 20, 2, 11)
    return numbers, r.randint(1, len(numbers))
M("kth-largest-element-in-an-array", """
int kth_largest(vector<int>& numbers, int k) {
    // The k biggest so far, with the smallest of them on top.
    priority_queue<int, vector<int>, greater<int>> biggest;
    for (int n : numbers) {
        biggest.push(n);
        if (biggest.size() > k) biggest.pop();
    }
    return biggest.top();
}
""", make, tests="""
the_biggest: kth_largest([7, 3, 9], 1) == 9
biggest_is_there_twice: kth_largest([5, 9, 9, 1], 2) == 9
after_two_equal_ones: kth_largest([5, 9, 9, 1], 3) == 5
already_in_order: kth_largest([1, 2, 3, 4, 5], 2) == 4
biggest_and_smallest_numbers: kth_largest([-2_147_483_648, 2_147_483_647], 2) == -2_147_483_648
""", cpp_tests="""
many_numbers:
  vector<int> numbers;
  for (long long i = 0; i < 100'003; i++) numbers.push_back(i * 7'919 % 100'003);
  assert(kth_largest(numbers, 1'000) == 99'003);
""")

def make(r):
    count = r.randint(1, 6)
    return r.randint(1, 5), r.randint(0, 4), [r.randint(1, 9) for _ in range(count)], [r.randint(0, 14) for _ in range(count)]
M("ipo", """
int best_capital(int k, int capital, vector<int>& profits, vector<int>& needs) {
    vector<pair<int, int>> waiting;
    for (int i = 0; i < needs.size(); i++) waiting.push_back({needs[i], profits[i]});
    sort(waiting.begin(), waiting.end());
    priority_queue<int> ready;
    int next = 0;
    while (k--) {
        for (; next < waiting.size() && waiting[next].first <= capital; next++) ready.push(waiting[next].second);
        if (ready.empty()) break;
        capital += ready.top();
        ready.pop();
    }
    return capital;
}
""", make, slow="""
int best_capital(int k, int capital, vector<int>& profits, vector<int>& needs) {
    vector<bool> done(needs.size());
    while (k--) {
        int best = -1;
        for (int i = 0; i < needs.size(); i++)
            if (!done[i] && needs[i] <= capital && (best < 0 || profits[i] > profits[best])) best = i;
        if (best < 0) break;
        done[best] = true;
        capital += profits[best];
    }
    return capital;
}
""", tests="""
each_only_once: best_capital(3, 0, [5, 1], [0, 0]) == 6
exactly_enough: best_capital(1, 3, [4], [3]) == 7
one_too_little: best_capital(1, 2, [4], [3]) == 2
the_capital_isnt_used_up: best_capital(2, 5, [1, 1], [5, 5]) == 7
stuck_halfway: best_capital(3, 0, [1, 1, 9], [0, 1, 5]) == 2
needs_arent_in_order: best_capital(2, 0, [9, 1, 4], [4, 0, 0]) == 13
""", cpp_tests="""
many_projects:
  vector<int> profits(400'000, 1), needs = range(0, 400'000);
  assert(best_capital(400'000, 0, profits, needs) == 400'000);
""", wrong=["""
priority_queue<int> ready;

int best_capital(int k, int capital, vector<int>& profits, vector<int>& needs) {
    vector<pair<int, int>> waiting;
    for (int i = 0; i < needs.size(); i++) waiting.push_back({needs[i], profits[i]});
    sort(waiting.begin(), waiting.end());
    int next = 0;
    while (k--) {
        for (; next < waiting.size() && waiting[next].first <= capital; next++) ready.push(waiting[next].second);
        if (ready.empty()) break;
        capital += ready.top();
        ready.pop();
    }
    return capital;
}
"""])

def make(r):
    first, second = sorted(ints(r, -9, 12, 1, 5)), sorted(ints(r, -9, 12, 1, 5))
    k = r.randint(1, 8)
    return f"check({first}, {second}, {k}, {sorted(a + b for a in first for b in second)[:k]})"
M("find-k-pairs-with-smallest-sums", """
vector<vector<int>> smallest_pairs(vector<int>& first, vector<int>& second, int k) {
    // Each one is a sum, a position in the first list and one in the second.
    priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>> waiting;
    for (int i = 0; i < first.size(); i++) waiting.push({first[i] + second[0], i, 0});
    vector<vector<int>> answer;
    while (!waiting.empty() && answer.size() < k) {
        int i = waiting.top()[1], j = waiting.top()[2];
        waiting.pop();
        answer.push_back({first[i], second[j]});
        if (j + 1 < second.size()) waiting.push({first[i] + second[j + 1], i, j + 1});
    }
    return answer;
}
""", make, helpers="""
void check(const vector<int>& first, const vector<int>& second, int k, const vector<int>& sums) {
    vector<int> one = first, two = second, found;
    auto pairs = smallest_pairs(one, two, k);
    for (auto& pair : pairs) {
        assert(pair.size() == 2);
        int a = pair[0], b = pair[1];
        assert(count(pairs.begin(), pairs.end(), pair) <= count(first.begin(), first.end(), a) * count(second.begin(), second.end(), b) && "a pair is there too often");
        found.push_back(a + b);
    }
    sort(found.begin(), found.end());
    assert(found == sums);
}
""", tests="""
one_long_list: check([1], [1, 2, 3, 4], 3, [2, 3, 4])
the_other_long_list: check([1, 2, 3, 4], [1], 3, [2, 3, 4])
exactly_all: check([1, 2], [10, 20], 4, [11, 12, 21, 22])
second_list_changes_slowly: check([1, 100], [1, 2, 3], 4, [2, 3, 4, 101])
first_list_changes_slowly: check([1, 2, 3], [1, 100], 4, [2, 3, 4, 101])
only_negative_numbers: check([-3, -2], [-5, -1], 2, [-8, -7])
""")

M("reverse-bits", """
uint32_t reverse_bits(uint32_t number) {
    uint32_t answer = 0;
    for (int i = 0; i < 32; i++) {
        answer = answer << 1 | (number & 1);
        number >>= 1;
    }
    return answer;
}
""", lambda r: (r.getrandbits(r.choice([4, 8, 16, 31, 32, 32])),), tests="""
two: reverse_bits(2) == 1_073_741_824
first_half: reverse_bits(4_294_901_760) == 65_535
every_other_one: reverse_bits(2_863_311_530) == 1_431_655_765
same_in_both_directions: reverse_bits(2_147_483_649) == 2_147_483_649
one_byte: reverse_bits(255) == 4_278_190_080
""")

M("number-of-1-bits", """
int count_ones(long long number) {
    int count = 0;
    while (number) {
        // This takes away the last one.
        number &= number - 1;
        count++;
    }
    return count;
}
""", lambda r: (r.getrandbits(r.choice([4, 8, 16, 31, 40, 60])),), tests="""
one: count_ones(1) == 1
three: count_ones(3) == 2
every_other_one: count_ones(1_431_655_765) == 16
just_after_a_power_of_two: count_ones(1_025) == 2
far_up: count_ones(2 ** 50) == 1
""")

def make(r):
    numbers = different(r, -30, 30, 2, 6)
    text = numbers[:1] + numbers[1:] * 2
    r.shuffle(text)
    return text,
M("single-number", """
int find_single(vector<int>& numbers) {
    int answer = 0;
    for (int n : numbers) answer ^= n;
    return answer;
}
""", make, slow="""
int find_single(vector<int>& numbers) {
    for (int n : numbers)
        if (count(numbers.begin(), numbers.end(), n) == 1) return n;
    return 0;
}
""", tests="""
at_the_start: find_single([8, 3, 3]) == 8
in_the_middle: find_single([3, 8, 3]) == 8
only_the_sign_differs: find_single([4, -4, 4]) == -4
smallest_possible_number: find_single([1, -2_147_483_648, 1]) == -2_147_483_648
smaller_than_the_others: find_single([9, 7, 9, 2, 7]) == 2
""", cpp_tests="""
long_list:
  vector<int> numbers = joined(joined(range(0, 400'000), {999'999}), range(0, 400'000));
  assert(find_single(numbers) == 999'999);
""")

def make(r):
    numbers = different(r, -30, 30, 2, 5)
    text = numbers[:1] + numbers[1:] * 3
    r.shuffle(text)
    return text,
M("single-number-ii", """
int find_single(vector<int>& numbers) {
    // The binary digits that were there once so far, and those that were there twice.
    int ones = 0, twos = 0;
    for (int n : numbers) {
        ones = (ones ^ n) & ~twos;
        twos = (twos ^ n) & ~ones;
    }
    return ones;
}
""", make, slow="""
int find_single(vector<int>& numbers) {
    for (int n : numbers)
        if (count(numbers.begin(), numbers.end(), n) == 1) return n;
    return 0;
}
""", tests="""
at_the_start: find_single([8, 3, 3, 3]) == 8
only_the_sign_differs: find_single([4, 4, -4, 4]) == -4
smallest_possible_number: find_single([1, 1, -2_147_483_648, 1]) == -2_147_483_648
biggest_possible_number: find_single([-1, 2_147_483_647, -1, -1]) == 2_147_483_647
one_after_the_other: find_single([5, 6, 5, 6, 9, 5, 6]) == 9
""", cpp_tests="""
long_list:
  vector<int> numbers = joined(repeated(range(1, 200'001), 3), {777'777});
  assert(find_single(numbers) == 777'777);
""")

def make(r):
    left = r.getrandbits(r.choice([3, 5, 8, 16, 30]))
    return left, left + r.randint(0, r.choice([1, 3, 10, 100]))
M("bitwise-and-of-numbers-range", """
int and_range(int left, int right) {
    // Taking away the last one of the bigger number gives the next one that matters.
    while (right > left) right &= right - 1;
    return right;
}
""", make, slow="""
int and_range(int left, int right) {
    int answer = left;
    for (long long n = left; n <= right && answer; n++) answer &= n;
    return answer;
}
""", tests="""
from_zero: and_range(0, 9) == 0
biggest_number: and_range(2_147_483_647, 2_147_483_647) == 2_147_483_647
two_biggest_numbers: and_range(2_147_483_646, 2_147_483_647) == 2_147_483_646
ends_look_alike: and_range(9, 13) == 8
only_the_ends_share_a_one: and_range(5, 9) == 0
""", cpp_tests="""
billions:
  for (int i = 0; i < 100; i++) assert(and_range(1'073'741'824 + i, 2'147'483'647) == 1'073'741'824);
""")

def make(r):
    half = str(r.randint(1, 9999))
    text = half + half[::-1][r.randint(0, 1):]
    if r.random() < 0.5:
        i = r.randrange(len(text))
        text = text[:i] + r.choice("0123456789") + text[i + 1:]
    return int(text) * r.choice([1, 1, 1, -1]),
M("palindrome-number", """
bool is_palindrome(int number) {
    long long back = 0;
    for (int left = number; left > 0; left /= 10) back = back * 10 + left % 10;
    return back == number;
}
""", make, tests="""
one_digit: is_palindrome(7) == True
two_equal_digits: is_palindrome(33) == True
negative_digit: is_palindrome(-7) == False
only_zeros_after_the_first: is_palindrome(1000) == False
biggest_possible_number: is_palindrome(2_147_483_647) == False
backwards_its_too_big: is_palindrome(1_999_999_999) == False
ten_digits: is_palindrome(1_234_554_321) == True
""")

def make(r):
    digits = [r.randint(1, 9)] + ints(r, 0, 9, 0, 4) + [9] * r.randint(0, 3)
    return digits,
M("plus-one", """
vector<int> add_one(vector<int>& digits) {
    for (int i = digits.size() - 1; i >= 0; i--) {
        if (digits[i] < 9) {
            digits[i]++;
            return digits;
        }
        digits[i] = 0;
    }
    digits.insert(digits.begin(), 1);
    return digits;
}
""", make, tests="""
zeros_stay: add_one([1, 0, 0]) == [1, 0, 1]
nine_in_the_middle: add_one([1, 9, 1]) == [1, 9, 2]
nine_at_the_start: add_one([9, 8]) == [9, 9]
nine_before_a_carry: add_one([9, 0, 9]) == [9, 1, 0]
too_long_for_an_ordinary_number: add_one([9] * 25) == [1] + [0] * 25
""")

M("factorial-trailing-zeroes", """
int trailing_zeros(int n) {
    int count = 0;
    while (n) count += n /= 5;
    return count;
}
""", lambda r: (r.randint(4, r.choice([20, 60, 150, 700, 3000])),), slow="""
int trailing_zeros(int n) {
    int count = 0;
    for (long long i = 1; i <= n; i++)
        for (long long left = i; left % 5 == 0; left /= 5) count++;
    return count;
}
""", tests="""
just_before_the_first: trailing_zeros(4) == 0
one: trailing_zeros(1) == 0
ten: trailing_zeros(10) == 2
just_before_twenty_five: trailing_zeros(24) == 4
three_fives_at_once: trailing_zeros(125) == 31
four_fives_at_once: trailing_zeros(625) == 156
""", cpp_tests="""
very_big:
  for (int i = 0; i < 40; i++) assert(trailing_zeros(2'000'000'000 + i % 5) == 499'999'997);
""")

def make(r):
    root = r.randint(1, 10 ** r.choice([1, 1, 2, 3, 5, 9]))
    return root * root + r.choice([-1, 0, 0, 1, r.randint(0, 2 * root)]),
M("sqrtx", """
long long whole_root(long long number) {
    // The biggest root of a long long is a little over three billion.
    long long low = 0, high = 3'037'000'500;
    while (high - low > 1) {
        long long middle = low + (high - low) / 2;
        if (middle * middle <= number) low = middle;
        else high = middle;
    }
    return low;
}
""", make, note="The number can be as big as a long long allows.", slow="""
long long whole_root(long long number) {
    long long root = 0;
    while ((root + 1) * (root + 1) <= number) root++;
    return root;
}
""", tests="""
two: whole_root(2) == 1
three: whole_root(3) == 1
nine: whole_root(9) == 3
just_below_sixteen: whole_root(15) == 3
just_above_nine: whole_root(10) == 3
root_is_just_too_big_for_an_int: whole_root(4_611_686_018_427_387_904) == 2_147_483_648
just_below_that: whole_root(4_611_686_018_427_387_903) == 2_147_483_647
biggest_int: whole_root(2_147_483_647) == 46_340
""", cpp_tests="""
very_big:
  for (int i = 0; i < 50; i++) assert(whole_root(999'999'999'999'999'999 - i) == 999'999'999);
""")

def make(r):
    if r.random() < 0.35: return r.choice([1, -1, 2, -2, 4, 0.5, -0.5]), -r.randint(1, 8)
    return r.choice([2, 3, -3, 5, 7, 10, -10, 1.5, 0.5, -2.5]), r.randint(1, 9)
M("powx-n", """
double power(double x, int n) {
    // The smallest int has no positive counterpart.
    long long left = abs((long long)n);
    double answer = 1;
    for (; left; left /= 2) {
        if (left % 2) answer *= x;
        x *= x;
    }
    return n < 0 ? 1 / answer : answer;
}
""", make, slow="""
double power(double x, int n) {
    double answer = 1;
    for (long long i = abs((long long)n); i > 0; i--) answer *= x;
    return n < 0 ? 1 / answer : answer;
}
""", tests="""
zero: power(0, 5) == 0
to_the_power_of_one: power(-7, 1) == -7
to_the_power_of_minus_one: power(4, -1) == 0.25
negative_number_even_power: power(-3, 4) == 81
half: power(0.5, 3) == 0.125
minus_one_to_nothing: power(-1, 0) == 1
smallest_possible_power:
  assert power(1, -2_147_483_648) == 1
  assert power(-1, -2_147_483_648) == 1
""", cpp_tests="""
fraction:
  double found = power(2.1, 3);
  assert(9.26099 < found && found < 9.26101);
billions:
  for (int i = 0; i < 20; i++) {
      assert(power(1, 2'000'000'001 + i) == 1);
      assert(power(-1, 2'000'000'001 + i) == (i % 2 ? 1 : -1));
  }
""")

def make(r):
    size = r.randint(3, 6)
    return [list(point) for point in r.sample([(x, y) for x in range(size) for y in range(size)], r.randint(3, 9))],
M("max-points-on-a-line", """
int most_on_a_line(vector<vector<int>>& points) {
    int count = points.size(), best = min(count, 2);
    for (int i = 0; i < count; i++)
        for (int j = i + 1; j < count; j++) {
            long long right = points[j][0] - points[i][0], up = points[j][1] - points[i][1];
            int here = 0;
            for (auto& p : points) here += right * (p[1] - points[i][1]) == up * (p[0] - points[i][0]);
            best = max(best, here);
        }
    return best;
}
""", make, note="The numbers go up to 100 million, so multiplying two of them takes more than an int.", tests="""
three_points_no_line: most_on_a_line([[0, 0], [1, 0], [0, 1]]) == 2
downhill: most_on_a_line([[0, 3], [1, 2], [2, 1], [5, 5], [3, 0]]) == 4
different_steps_on_one_line: most_on_a_line([[0, 0], [1, 2], [3, 6], [10, 20], [1, 1]]) == 4
negative_places: most_on_a_line([[-2, -4], [-1, -2], [1, 2], [0, 1]]) == 3
without_the_first_point: most_on_a_line([[9, 0], [0, 0], [1, 1], [2, 2], [3, 3]]) == 4
same_direction_backwards: most_on_a_line([[2, 2], [0, 0], [4, 4], [3, 9]]) == 3
""")

M("house-robber", """
int best_loot(vector<int>& houses) {
    // The most without the house before, and the most so far.
    int before = 0, best = 0;
    for (int n : houses) {
        int next = max(best, before + n);
        before = best;
        best = next;
    }
    return best;
}
""", lambda r: (ints(r, 0, 20, 2, 9),), slow="""
int best_from(vector<int>& houses, int i) {
    if (i >= houses.size()) return 0;
    return max(best_from(houses, i + 1), houses[i] + best_from(houses, i + 2));
}

int best_loot(vector<int>& houses) {
    return best_from(houses, 0);
}
""", tests="""
three_houses: best_loot([1, 9, 1]) == 9
first_and_last: best_loot([9, 1, 1, 9]) == 18
three_in_between: best_loot([8, 1, 1, 1, 8]) == 17
equal_houses: best_loot([5, 5, 5]) == 10
different_gaps: best_loot([6, 1, 1, 6, 1, 6]) == 18
""")

M("longest-increasing-subsequence", """
int longest_rise(vector<int>& numbers) {
    // ends[i] is the smallest number that a rise of i + 1 numbers can end with.
    vector<int> ends;
    for (int n : numbers) {
        auto at = lower_bound(ends.begin(), ends.end(), n);
        if (at == ends.end()) ends.push_back(n);
        else *at = n;
    }
    return ends.size();
}
""", lambda r: (ints(r, -9, 20, 3, 12),), slow="""
int longest_from(vector<int>& numbers, int i, long long last) {
    if (i == numbers.size()) return 0;
    int skip = longest_from(numbers, i + 1, last);
    return numbers[i] > last ? max(skip, 1 + longest_from(numbers, i + 1, numbers[i])) : skip;
}

int longest_rise(vector<int>& numbers) {
    return longest_from(numbers, 0, LLONG_MIN);
}
""", tests="""
two_numbers: longest_rise([1, 2]) == 2
negative_numbers: longest_rise([-3, -5, -2, -4, -1]) == 3
best_one_starts_late: longest_rise([9, 8, 1, 2, 3]) == 3
two_rises_mixed: longest_rise([10, 1, 11, 2, 12, 3, 4]) == 4
a_repeat_in_the_middle: longest_rise([1, 2, 2, 3]) == 3
smallest_possible_number: longest_rise([-2_147_483_648, 0, 2_147_483_647]) == 3
""")

M("triangle", """
int smallest_path(vector<vector<int>>& triangle) {
    vector<int> below = triangle.back();
    for (int row = triangle.size() - 2; row >= 0; row--)
        for (int i = 0; i <= row; i++) below[i] = triangle[row][i] + min(below[i], below[i + 1]);
    return below[0];
}
""", lambda r: ([[r.randint(-5, 9) for _ in range(row + 1)] for row in range(r.randint(2, 5))],), slow="""
int smallest_from(vector<vector<int>>& triangle, int row, int i) {
    if (row == triangle.size()) return 0;
    return triangle[row][i] + min(smallest_from(triangle, row + 1, i), smallest_from(triangle, row + 1, i + 1));
}

int smallest_path(vector<vector<int>>& triangle) {
    return smallest_from(triangle, 0, 0);
}
""", tests="""
always_left: smallest_path([[1], [1, 9], [1, 9, 9]]) == 3
always_right: smallest_path([[1], [9, 1], [9, 9, 1]]) == 3
no_jumps: smallest_path([[1], [1, 9], [9, 9, 1]]) == 11
only_negative_numbers: smallest_path([[-1], [-2, -3], [-9, -4, -5]]) == -12
a_big_number_first: smallest_path([[5], [9, 1], [-20, 7, 7]]) == -6
""", cpp_tests="""
tall:
  vector<vector<int>> triangle;
  for (int row = 0; row < 60; row++) triangle.push_back(vector<int>(row + 1, 1));
  assert(smallest_path(triangle) == 60);
""")

M("minimum-path-sum", """
int cheapest_path(vector<vector<int>>& grid) {
    for (int r = 0; r < grid.size(); r++)
        for (int c = 0; c < grid[0].size(); c++) {
            if (r && c) grid[r][c] += min(grid[r - 1][c], grid[r][c - 1]);
            else if (r) grid[r][c] += grid[r - 1][c];
            else if (c) grid[r][c] += grid[r][c - 1];
        }
    return grid.back().back();
}
""", lambda r: (table(r, range(10), 5, 5),), slow="""
int cheapest_from(vector<vector<int>>& grid, int r, int c) {
    if (r == grid.size() || c == grid[0].size()) return INT_MAX;
    if (r == grid.size() - 1 && c == grid[0].size() - 1) return grid[r][c];
    return grid[r][c] + min(cheapest_from(grid, r + 1, c), cheapest_from(grid, r, c + 1));
}

int cheapest_path(vector<vector<int>>& grid) {
    return cheapest_from(grid, 0, 0);
}
""", tests="""
only_zeros: cheapest_path([[0, 0], [0, 0]]) == 0
down_first: cheapest_path([[1, 9], [1, 1]]) == 3
right_first: cheapest_path([[1, 1], [9, 1]]) == 3
along_the_edge: cheapest_path([[1, 1, 1], [9, 9, 1], [9, 9, 1]]) == 5
the_ends_count: cheapest_path([[7, 0], [0, 8]]) == 15
no_diagonal_steps: cheapest_path([[1, 5, 9], [5, 1, 5], [9, 5, 1]]) == 13
""")

def make(r):
    grid = table(r, [0, 0, 0, 0, 1], 6, 6)
    return (grid,) if len(grid) * len(grid[0]) > 2 else None
M("unique-paths-ii", """
long long count_paths(vector<vector<int>>& grid) {
    vector<long long> ways(grid[0].size());
    ways[0] = 1;
    for (auto& row : grid)
        for (int c = 0; c < row.size(); c++) {
            if (row[c]) ways[c] = 0;
            else if (c) ways[c] += ways[c - 1];
        }
    return ways.back();
}
""", make, note="The number always fits in a long long.", slow="""
long long count_from(vector<vector<int>>& grid, int r, int c) {
    if (r == grid.size() || c == grid[0].size() || grid[r][c]) return 0;
    if (r == grid.size() - 1 && c == grid[0].size() - 1) return 1;
    return count_from(grid, r + 1, c) + count_from(grid, r, c + 1);
}

long long count_paths(vector<vector<int>>& grid) {
    return count_from(grid, 0, 0);
}
""", tests="""
one_blocked_cell: count_paths([[1]]) == 0
one_free_row: count_paths([[0, 0, 0, 0]]) == 1
one_free_column: count_paths([[0], [0], [0]]) == 1
wall_across: count_paths([[0, 0, 0], [1, 1, 1], [0, 0, 0]]) == 0
one_gap_in_the_wall: count_paths([[0, 0, 0], [1, 0, 1], [0, 0, 0]]) == 1
only_the_edge: count_paths([[0, 0, 0], [0, 1, 1], [0, 0, 0]]) == 1
huge_grid: count_paths([[0] * 30 for _ in range(30)]) == 30_067_266_499_541_040
""", wrong=["""
unordered_map<int, long long> known;

long long count_from(vector<vector<int>>& grid, int r, int c) {
    if (r == grid.size() || c == grid[0].size() || grid[r][c]) return 0;
    if (r == grid.size() - 1 && c == grid[0].size() - 1) return 1;
    int place = r * 1000 + c;
    if (known.count(place)) return known[place];
    return known[place] = count_from(grid, r + 1, c) + count_from(grid, r, c + 1);
}

long long count_paths(vector<vector<int>>& grid) {
    return count_from(grid, 0, 0);
}
"""])

def make(r):
    letters = r.choice(["ab", "abc"])
    first, second = word(r, letters, 1, 5), word(r, letters, 1, 5)
    a, b, text = list(first), list(second), []
    while a or b: text.append((a if not b or a and r.random() < 0.5 else b).pop(0))
    if r.random() < 0.5:
        i, j = r.randrange(len(text)), r.randrange(len(text))
        text[i], text[j] = text[j], text[i]
    return first, second, "".join(text)
M("interleaving-string", """
bool is_woven(string first, string second, string text) {
    int a = first.size(), b = second.size();
    if (a + b != text.size()) return false;
    // ok[j] is whether i letters of the first and j of the second can make the start of the text.
    vector<bool> ok(b + 1);
    for (int i = 0; i <= a; i++)
        for (int j = 0; j <= b; j++) {
            if (i == 0 && j == 0) ok[j] = true;
            else ok[j] = (i && ok[j] && first[i - 1] == text[i + j - 1]) || (j && ok[j - 1] && second[j - 1] == text[i + j - 1]);
        }
    return ok[b];
}
""", make, slow="""
bool woven_from(const string& first, const string& second, const string& text, int i, int j) {
    if (i + j == text.size()) return true;
    return (i < first.size() && first[i] == text[i + j] && woven_from(first, second, text, i + 1, j))
        || (j < second.size() && second[j] == text[i + j] && woven_from(first, second, text, i, j + 1));
}

bool is_woven(string first, string second, string text) {
    return first.size() + second.size() == text.size() && woven_from(first, second, text, 0, 0);
}
""", tests="""
text_is_too_long: is_woven("a", "b", "abc") == False
one_after_the_other: is_woven("ab", "cd", "cdab") == True
taking_turns: is_woven("ace", "bdf", "abcdef") == True
second_is_empty: is_woven("abc", "", "acb") == False
other_letters: is_woven("ab", "cd", "abce") == False
nothing_from_something: is_woven("a", "", "") == False
""")

def make(r):
    first = word(r, "abcd", 1, 7)
    text = list(first)
    for _ in range(r.randint(1, 5)):
        i, move = r.randint(0, len(text)), r.choice("arx")
        if move == "a": text.insert(i, r.choice("abcd"))
        elif text and i < len(text):
            if move == "r": text.pop(i)
            else: text[i] = r.choice("abcd")
    return first, "".join(text)
M("edit-distance", """
int fewest_edits(string first, string second) {
    int a = first.size(), b = second.size();
    // fewest[i][j] is for the first i letters of one and the first j of the other.
    vector<vector<int>> fewest(a + 1, vector<int>(b + 1));
    for (int i = 0; i <= a; i++)
        for (int j = 0; j <= b; j++) {
            if (i == 0 || j == 0) fewest[i][j] = i + j;
            else fewest[i][j] = min({fewest[i - 1][j - 1] + (first[i - 1] != second[j - 1]), fewest[i - 1][j] + 1, fewest[i][j - 1] + 1});
        }
    return fewest[a][b];
}
""", make, slow="""
int fewest_from(const string& first, const string& second, int i, int j) {
    if (i == first.size()) return second.size() - j;
    if (j == second.size()) return first.size() - i;
    if (first[i] == second[j]) return fewest_from(first, second, i + 1, j + 1);
    return 1 + min({fewest_from(first, second, i + 1, j + 1), fewest_from(first, second, i + 1, j), fewest_from(first, second, i, j + 1)});
}

int fewest_edits(string first, string second) {
    return fewest_from(first, second, 0, 0);
}
""", tests="""
both_empty: fewest_edits("", "") == 0
one_missing_at_the_end: fewest_edits("abcdef", "abcde") == 1
one_missing_in_the_middle: fewest_edits("abcdef", "abdef") == 1
nothing_in_common: fewest_edits("abc", "xyzw") == 4
moved_by_one: fewest_edits("abcde", "eabcd") == 2
capitals_differ: fewest_edits("a", "A") == 1
""")

M("best-time-to-buy-and-sell-stock-iii", """
int max_profit(vector<int>& prices) {
    // What you have after buying or selling the first and the second share.
    int buy1 = INT_MIN, sell1 = 0, buy2 = INT_MIN, sell2 = 0;
    for (int price : prices) {
        buy1 = max(buy1, -price);
        sell1 = max(sell1, buy1 + price);
        buy2 = max(buy2, sell1 - price);
        sell2 = max(sell2, buy2 + price);
    }
    return sell2;
}
""", lambda r: (ints(r, 0, 20, 3, 11),), tests="""
two_days: max_profit([2, 9]) == 7
two_falling_days: max_profit([9, 2]) == 0
never_changes: max_profit([4, 4, 4]) == 0
three_equal_rises: max_profit([1, 3, 1, 3, 1, 3]) == 4
one_rise_split_in_two: max_profit([1, 10, 9, 20]) == 20
the_big_one_is_last: max_profit([5, 6, 1, 2, 0, 9]) == 10
""")

M("best-time-to-buy-and-sell-stock-iv", """
int max_profit(int k, vector<int>& prices) {
    // What you have after buying or selling share number i.
    vector<int> buy(k + 1, INT_MIN), sell(k + 1);
    for (int price : prices)
        for (int i = 1; i <= k; i++) {
            buy[i] = max(buy[i], sell[i - 1] - price);
            sell[i] = max(sell[i], buy[i] + price);
        }
    return sell[k];
}
""", lambda r: (r.randint(1, 4), ints(r, 0, 20, 3, 11)), tests="""
only_falling: max_profit(3, [9, 6, 4, 1]) == 0
exactly_enough: max_profit(3, [1, 2, 1, 2, 1, 2]) == 3
one_too_few: max_profit(2, [1, 2, 1, 4, 1, 3]) == 5
once_through_everything: max_profit(1, [1, 5, 4, 9, 2, 8]) == 8
never_changes: max_profit(2, [4, 4, 4]) == 0
joining_two_rises: max_profit(2, [1, 5, 4, 9, 0, 3]) == 11
""")

M("maximal-square", """
int biggest_square(vector<vector<char>>& grid) {
    // sizes[c + 1] is the size of the biggest square whose last cell is in this row and column c.
    int best = 0;
    vector<int> above(grid[0].size() + 1);
    for (auto& line : grid) {
        vector<int> sizes(above.size());
        for (int c = 0; c < line.size(); c++)
            if (line[c] == '1') {
                sizes[c + 1] = min({above[c], above[c + 1], sizes[c]}) + 1;
                best = max(best, sizes[c + 1]);
            }
        above = sizes;
    }
    return best * best;
}
""", lambda r: (["".join(row) for row in table(r, "0111111", 7, 7)],), slow="""
bool all_ones(vector<vector<char>>& grid, int row, int column, int size) {
    if (row + size > grid.size() || column + size > grid[0].size()) return false;
    for (int r = row; r < row + size; r++)
        for (int c = column; c < column + size; c++)
            if (grid[r][c] != '1') return false;
    return true;
}

int biggest_square(vector<vector<char>>& grid) {
    int best = 0;
    for (int r = 0; r < grid.size(); r++)
        for (int c = 0; c < grid[0].size(); c++) {
            int size = 0;
            while (all_ones(grid, r, c, size + 1)) size++;
            best = max(best, size);
        }
    return best * best;
}
""", tests="""
one_row: biggest_square(["1111"]) == 1
one_column: biggest_square(["1", "1", "1"]) == 1
bottom_right_corner: biggest_square(["000", "011", "011"]) == 4
top_left_corner: biggest_square(["110", "110", "000"]) == 4
a_step_missing: biggest_square(["0111", "1111", "1110"]) == 4
all_but_the_first: biggest_square(["011", "111", "111"]) == 4
""", cpp_tests="""
big_grid:
  vector<vector<char>> grid(600, vector<char>(600, '1'));
  assert(biggest_square(grid) == 360'000);
""")
