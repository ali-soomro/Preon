# The C++ side and the random tests of source_4.py. See M in build.py for the format.
from build import M, ints, different, word, table, shape, search_tree, flat

def digits(number):
    return [int(digit) for digit in reversed(str(number))]

M("add-two-numbers", """
ListNode* add(ListNode* first, ListNode* second) {
    ListNode start;
    ListNode* end = &start;
    int carry = 0;
    while (first || second || carry) {
        if (first) {
            carry += first->val;
            first = first->next;
        }
        if (second) {
            carry += second->val;
            second = second->next;
        }
        end = end->next = new ListNode(carry % 10);
        carry /= 10;
    }
    return start.next;
}
""", lambda r: (digits(r.randrange(10 ** r.randint(1, 6))), digits(r.randrange(10 ** r.randint(1, 6)))), tests="""
carry_runs_through_the_longer_one: values(add(linked(1), linked(9, 9, 9))) == [0, 0, 0, 1]
zeros_inside: values(add(linked(0, 0, 1), linked(0, 0, 9))) == [0, 0, 0, 1]
nine_from_a_carry: values(add(linked(5, 8), linked(5))) == [0, 9]
carry_stops_halfway: values(add(linked(9, 9, 1), linked(1))) == [0, 0, 2]
too_long_for_any_int: values(add(linked(*[9] * 30), linked(1))) == [0] * 30 + [1]
""")

def make(r):
    items = ints(r, 1, 9, 1, 7)
    links = [r.choice([None, *range(len(items))]) for _ in items]
    return f"check_copy({items}, {links})"
M("copy-list-with-random-pointer", """
Node* copy_list(Node* head) {
    unordered_map<Node*, Node*> copies = {{nullptr, nullptr}};
    for (Node* node = head; node; node = node->next) copies[node] = new Node(node->val);
    for (Node* node = head; node; node = node->next) {
        copies[node]->next = copies[node->next];
        copies[node]->random = copies[node->random];
    }
    return copies[head];
}
""", make, before="""
struct Node {
    int val;
    Node *next, *random;
    Node(int val, Node* next = nullptr, Node* random = nullptr) : val(val), next(next), random(random) {}
};
""", helpers="""
void check_copy(const vector<int>& items, const vector<optional<int>>& links) {
    // links has the position that each node's random leads to.
    vector<Node*> nodes, copies;
    for (int item : items) nodes.push_back(new Node(item));
    auto after = [&](int i) { return i + 1 < nodes.size() ? nodes[i + 1] : nullptr; };
    auto linked_to = [&](int i, const vector<Node*>& list) { return links[i] ? list[*links[i]] : nullptr; };
    for (int i = 0; i < nodes.size(); i++) {
        nodes[i]->next = after(i);
        nodes[i]->random = linked_to(i, nodes);
    }
    for (Node* copy = copy_list(nodes[0]); copy; copy = copy->next) {
        assert(count(nodes.begin(), nodes.end(), copy) == 0 && "part of the answer is an original node, not a copy");
        copies.push_back(copy);
        assert(copies.size() <= nodes.size() && "the copy is too long");
    }
    assert(copies.size() == nodes.size());
    for (int i = 0; i < nodes.size(); i++) {
        assert(copies[i]->val == items[i]);
        assert(copies[i]->random == linked_to(i, copies) && "random is wrong in the copy");
        assert(nodes[i]->val == items[i] && nodes[i]->next == after(i) && nodes[i]->random == linked_to(i, nodes) && "the original was changed");
    }
    Node* again = copy_list(nodes[0]);
    for (int i = 0; i < nodes.size(); i++, again = again->next)
        for (Node* node : copies)
            assert(again != node && again->random != node && "a second copy of the same list has nodes of the first one");
}
""", tests="""
one_node_without_a_link: check_copy([4], [None])
everyone_to_the_first: check_copy([1, 2, 3, 4], [0, 0, 0, 0])
everyone_to_the_last: check_copy([1, 2, 3, 4], [3, 3, 3, 3])
everyone_to_itself: check_copy([1, 2, 3], [0, 1, 2])
equal_values_crosswise: check_copy([5, 5, 5, 5], [2, 3, 0, 1])
""")

def make(r):
    items = ints(r, -20, 20, 2, 9)
    left = r.randint(1, len(items))
    return items, left, r.randint(left, len(items))
M("reverse-linked-list-ii", """
ListNode* reverse_part(ListNode* head, int left, int right) {
    ListNode start(0, head);
    ListNode* before = &start;
    for (int i = 1; i < left; i++) before = before->next;
    ListNode* node = before->next;
    for (int i = left; i < right; i++) {
        ListNode* moved = node->next;
        node->next = moved->next;
        moved->next = before->next;
        before->next = moved;
    }
    return start.next;
}
""", make, tests="""
two_nodes: values(reverse_part(linked(3, 5), 1, 2)) == [5, 3]
only_the_last: values(reverse_part(linked(1, 2, 3), 3, 3)) == [1, 2, 3]
neighbours_in_the_middle: values(reverse_part(linked(1, 2, 3, 4), 2, 3)) == [1, 3, 2, 4]
equal_values: values(reverse_part(linked(1, 1, 2, 2), 2, 3)) == [1, 2, 1, 2]
""")

def make(r):
    items = ints(r, -20, 20, 2, 10)
    return items, r.randint(1, min(5, len(items)))
M("reverse-nodes-in-k-group", """
ListNode* reverse_groups(ListNode* head, int k) {
    ListNode start(0, head);
    ListNode* before = &start;
    while (true) {
        ListNode* end = before;
        for (int i = 0; i < k; i++) {
            end = end->next;
            if (!end) return start.next;
        }
        ListNode* node = before->next;
        for (int i = 1; i < k; i++) {
            ListNode* moved = node->next;
            node->next = moved->next;
            moved->next = before->next;
            before->next = moved;
        }
        before = node;
    }
}
""", make, tests="""
one_node: values(reverse_groups(linked(8), 1)) == [8]
one_left_over: values(reverse_groups(linked(1, 2, 3, 4), 3)) == [3, 2, 1, 4]
almost_two_groups: values(reverse_groups(linked(1, 2, 3, 4, 5, 6, 7), 4)) == [4, 3, 2, 1, 5, 6, 7]
equal_values: values(reverse_groups(linked(1, 1, 2, 1, 1, 2), 3)) == [2, 1, 1, 2, 1, 1]
many_groups: values(reverse_groups(linked(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12), 4)) == [4, 3, 2, 1, 8, 7, 6, 5, 12, 11, 10, 9]
""")

def make(r):
    items = ints(r, -20, 20, 2, 9)
    return items, r.randint(1, len(items))
M("remove-nth-node-from-end-of-list", """
ListNode* remove_from_end(ListNode* head, int n) {
    ListNode start(0, head);
    ListNode *slow = &start, *fast = &start;
    while (n--) fast = fast->next;
    while (fast->next) {
        slow = slow->next;
        fast = fast->next;
    }
    slow->next = slow->next->next;
    return start.next;
}
""", make, tests="""
the_first_of_many: values(remove_from_end(linked(1, 2, 3, 4, 5), 5)) == [2, 3, 4, 5]
the_last_of_many: values(remove_from_end(linked(1, 2, 3, 4, 5), 1)) == [1, 2, 3, 4]
second_of_many: values(remove_from_end(linked(1, 2, 3, 4, 5), 4)) == [1, 3, 4, 5]
equal_values: values(remove_from_end(linked(7, 7, 8, 7), 2)) == [7, 7, 7]
""")

M("remove-duplicates-from-sorted-list-ii", """
ListNode* drop_repeated(ListNode* head) {
    ListNode start(0, head);
    ListNode* before = &start;
    while (ListNode* node = before->next) {
        if (!node->next || node->next->val != node->val) {
            before = node;
            continue;
        }
        int repeated = node->val;
        while (node && node->val == repeated) node = node->next;
        before->next = node;
    }
    return start.next;
}
""", lambda r: (sorted(ints(r, -3, 5, 3, 10)),), tests="""
two_groups_side_by_side: values(drop_repeated(linked(1, 2, 2, 3, 3, 4))) == [1, 4]
three_groups_and_then_one: values(drop_repeated(linked(1, 1, 2, 2, 3, 3, 4))) == [4]
only_the_first_is_left: values(drop_repeated(linked(1, 2, 2, 3, 3))) == [1]
three_of_a_kind: values(drop_repeated(linked(1, 2, 2, 2, 3))) == [1, 3]
zeros_at_the_start: values(drop_repeated(linked(0, 0, 1))) == [1]
""")

M("rotate-list", """
ListNode* rotate_list(ListNode* head, int k) {
    if (!head) return nullptr;
    int count = 1;
    ListNode* end = head;
    for (; end->next; end = end->next) count++;
    end->next = head;
    for (int i = count - k % count; i > 0; i--) end = end->next;
    head = end->next;
    end->next = nullptr;
    return head;
}
""", lambda r: (ints(r, -20, 20, 2, 8), r.randint(0, 25)), tests="""
all_but_one: values(rotate_list(linked(1, 2, 3, 4), 3)) == [2, 3, 4, 1]
several_full_circles: values(rotate_list(linked(1, 2, 3), 9)) == [1, 2, 3]
one_more_than_the_length: values(rotate_list(linked(1, 2, 3), 4)) == [3, 1, 2]
biggest_possible_number: values(rotate_list(linked(1, 2), 2_147_483_647)) == [2, 1]
equal_values: values(rotate_list(linked(1, 1, 2), 1)) == [2, 1, 1]
""")

M("partition-list", """
ListNode* partition(ListNode* head, int x) {
    ListNode small, big;
    ListNode *a = &small, *b = &big;
    for (; head; head = head->next) {
        ListNode*& end = head->val < x ? a : b;
        end = end->next = head;
    }
    b->next = nullptr;
    a->next = big.next;
    return small.next;
}
""", lambda r: (ints(r, -9, 9, 2, 9), r.randint(-6, 7)), tests="""
one_node: values(partition(linked(1), 0)) == [1]
already_in_place: values(partition(linked(1, 2, 5, 4), 3)) == [1, 2, 5, 4]
last_one_is_smaller: values(partition(linked(5, 6, 7, 1), 3)) == [1, 5, 6, 7]
all_equal_to_x: values(partition(linked(3, 3), 3)) == [3, 3]
negative_x: values(partition(linked(0, -5, -2, -3), -2)) == [-5, -3, 0, -2]
""")

def make(r):
    items = shape(r, ints(r, 0, 9, 2, 7))
    other = list(items)
    if r.random() < 0.6:
        if r.random() < 0.5: other = shape(r, [item for item in items if item is not None])
        else:
            i = r.choice([i for i, item in enumerate(items) if item is not None])
            other[i] = (other[i] + 1) % 10
    return items, other
M("same-tree", """
bool same_tree(TreeNode* first, TreeNode* second) {
    if (!first || !second) return first == second;
    return first->val == second->val && same_tree(first->left, second->left) && same_tree(first->right, second->right);
}
""", make, tests="""
first_is_empty: same_tree(None, tree(1)) == False
one_node: same_tree(tree(4), tree(4)) == True
other_root: same_tree(tree(1, 2, 3), tree(4, 2, 3)) == False
first_has_one_node_more: same_tree(tree(1, 2, 3, 4), tree(1, 2, 3)) == False
gaps_in_the_same_places: same_tree(tree(1, None, 2, 3), tree(1, None, 2, 3)) == True
same_order_other_shape: same_tree(tree(1, 2, None, 3), tree(1, 2, 3)) == False
""")

def make(r):
    def half(depth):
        return {"v": r.randint(1, 4), **{side: half(depth - 1) for side in "lr" if depth and r.random() < 0.6}}
    def mirrored(node):
        return {"v": node["v"], **{side: mirrored(node[other]) for side, other in ("lr", "rl") if other in node}}
    left = half(2)
    right = mirrored(left)
    items = flat({"v": r.randint(1, 4), "l": left, "r": right})
    if r.random() < 0.5:
        i = r.randrange(1, len(items))
        items[i] = r.randint(1, 4) if items[i] is None or i < len(items) // 2 else items[i] % 4 + 1
    return items,
M("symmetric-tree", """
bool mirrored(TreeNode* a, TreeNode* b) {
    if (!a || !b) return a == b;
    return a->val == b->val && mirrored(a->left, b->right) && mirrored(a->right, b->left);
}

bool is_symmetric(TreeNode* root) {
    return mirrored(root->left, root->right);
}
""", make, tests="""
three_equal_nodes: is_symmetric(tree(1, 1, 1)) == True
right_side_only: is_symmetric(tree(1, None, 1)) == False
gaps_on_the_outside: is_symmetric(tree(1, 2, 2, None, 3, 3)) == True
same_values_other_shape: is_symmetric(tree(1, 2, 2, 3, None, 3)) == False
differs_far_down: is_symmetric(tree(1, 2, 2, 3, 4, 4, 3, 5, None, None, None, None, None, None, 6)) == False
matches_far_down: is_symmetric(tree(1, 2, 2, 3, 4, 4, 3, 5, None, None, None, None, None, None, 5)) == True
""")

def make(r):
    def orders(node):
        if not node: return [], []
        (a, b), (c, d) = orders(node.get("l")), orders(node.get("r"))
        return a + [node["v"]] + c, b + d + [node["v"]]
    values = different(r, -20, 40, 2, 9)
    root, places = {"v": values[0]}, []
    places = [(root, "l"), (root, "r")]
    for value in values[1:]:
        node, side = places.pop(r.randrange(len(places)))
        node[side] = {"v": value}
        places += [(node[side], "l"), (node[side], "r")]
    return orders(root)
M("construct-binary-tree-from-inorder-and-postorder-traversal", """
// Builds the part between low and high. The next root is always at the end of postorder, if the right side is built first.
TreeNode* build_part(int low, int high, vector<int>& postorder, unordered_map<int, int>& place) {
    if (low > high) return nullptr;
    TreeNode* root = new TreeNode(postorder.back());
    postorder.pop_back();
    int middle = place[root->val];
    root->right = build_part(middle + 1, high, postorder, place);
    root->left = build_part(low, middle - 1, postorder, place);
    return root;
}

TreeNode* build_tree(vector<int>& inorder, vector<int>& postorder) {
    unordered_map<int, int> place;
    for (int i = 0; i < inorder.size(); i++) place[inorder[i]] = i;
    return build_part(0, inorder.size() - 1, postorder, place);
}
""", make, tests="""
two_nodes_left: level_order(build_tree([2, 1], [2, 1])) == [1, 2]
two_nodes_right: level_order(build_tree([1, 2], [2, 1])) == [1, None, 2]
completely_full: level_order(build_tree([4, 2, 5, 1, 6, 3, 7], [4, 5, 2, 6, 7, 3, 1])) == [1, 2, 3, 4, 5, 6, 7]
left_and_then_right: level_order(build_tree([2, 3, 1], [3, 2, 1])) == [1, 2, None, None, 3]
right_and_then_left: level_order(build_tree([1, 3, 2], [3, 2, 1])) == [1, None, 2, 3]
""")

def make(r):
    items = shape(r, list(range(1, r.randint(3, 11))))
    return f"levels(connect(build({', '.join(map(str, items))})))"
M("populating-next-right-pointers-in-each-node-ii", """
Node* connect(Node* root) {
    // Goes along one level by following next, while connecting the level below.
    for (Node* first = root; first;) {
        Node below(0);
        Node* end = &below;
        for (Node* node = first; node; node = node->next)
            for (Node* child : {node->left, node->right})
                if (child) end = end->next = child;
        first = below.next;
    }
    return root;
}
""", make, before="""
struct Node {
    int val;
    Node *left, *right, *next;
    Node(int val, Node* left = nullptr, Node* right = nullptr, Node* next = nullptr) : val(val), left(left), right(right), next(next) {}
};
""", helpers="""
// Builds a tree level by level, from left to right. null leaves a gap.
Node* build(const vector<optional<int>>& items) {
    vector<Node*> nodes;
    for (auto item : items) nodes.push_back(item ? new Node(*item) : nullptr);
    size_t child = 1;
    for (auto node : nodes) {
        if (node && child < nodes.size()) node->left = nodes[child++];
        if (node && child < nodes.size()) node->right = nodes[child++];
    }
    return nodes[0];
}

// What you find on every level by following next from its first node.
vector<vector<int>> levels(Node* root) {
    vector<vector<int>> found;
    vector<Node*> row = {root};
    while (!row.empty()) {
        vector<int> line;
        for (Node* node = row[0]; node; node = node->next) {
            line.push_back(node->val);
            assert(line.size() <= row.size() && "next leads to too many nodes");
        }
        found.push_back(line);
        vector<Node*> below;
        for (Node* node : row)
            for (Node* child : {node->left, node->right})
                if (child) below.push_back(child);
        row = below;
    }
    return found;
}
""", tests="""
completely_full: levels(connect(build(1, 2, 3, 4, 5, 6, 7))) == [[1], [2, 3], [4, 5, 6, 7]]
only_left: levels(connect(build(1, 2, None, 3))) == [[1], [2], [3]]
children_of_the_right_one_only: levels(connect(build(1, 2, 3, None, None, 4, 5))) == [[1], [2, 3], [4, 5]]
over_two_gaps: levels(connect(build(1, 2, 3, 4, 5, 6, 7, 8, None, None, None, None, None, 9))) == [[1], [2, 3], [4, 5, 6, 7], [8, 9]]
equal_values: levels(connect(build(1, 1, 1, 1, None, None, 1))) == [[1], [1, 1], [1, 1]]
""")

M("flatten-binary-tree-to-linked-list", """
void flatten(TreeNode* root) {
    for (TreeNode* node = root; node; node = node->right) {
        if (!node->left) continue;
        TreeNode* end = node->left;
        while (end->right) end = end->right;
        end->right = node->right;
        node->right = node->left;
        node->left = nullptr;
    }
}
""", lambda r: (shape(r, ints(r, 0, 20, 2, 10)),), ask="after({args})", helpers="""
vector<int> after(TreeNode* root) {
    vector<TreeNode*> nodes, waiting = {root};
    vector<int> before;
    while (!waiting.empty()) {
        TreeNode* node = waiting.back();
        waiting.pop_back();
        if (!node) continue;
        nodes.push_back(node);
        before.push_back(node->val);
        waiting.insert(waiting.end(), {node->right, node->left});
    }
    flatten(root);
    vector<int> found;
    for (TreeNode* node = root; node; node = node->right) {
        assert(std::count(nodes.begin(), nodes.end(), node) && "part of the chain is a new node, not one of the tree's");
        assert(node->left == nullptr && "a node still has something on its left");
        found.push_back(node->val);
        assert(found.size() <= 100 && "the chain goes round in a loop");
    }
    TreeNode* node = root;
    for (int i = 0; found == before && i < nodes.size(); i++, node = node->right) {
        assert(node == nodes[i] && "the values are right, but they've moved to other nodes");
    }
    return found;
}
""", tests="""
two_nodes: after(tree(1, 2)) == [1, 2]
completely_full: after(tree(1, 2, 5, 3, 4, 6, 7)) == [1, 2, 3, 4, 5, 6, 7]
left_only_further_down: after(tree(1, None, 2, 3)) == [1, 2, 3]
left_of_the_right_side: after(tree(1, 2, 3, None, None, 4, 5)) == [1, 2, 3, 4, 5]
equal_values: after(tree(1, 1, 2, 1)) == [1, 1, 1, 2]
""", wrong=["""
void collect(TreeNode* node, vector<int>& found) {
    if (!node) return;
    found.push_back(node->val);
    collect(node->left, found);
    collect(node->right, found);
}

void flatten(TreeNode* root) {
    vector<int> found;
    collect(root, found);
    if (root) root->left = root->right = nullptr;
    for (int i = 1; i < found.size(); i++) root = root->right = new TreeNode(found[i]);
}
"""])

def ways(items):
    """The sums from the root down to every node, and whether it's a leaf."""
    sums, children, found = [], iter(range(1, len(items))), []
    total, below = {0: items[0]}, {}
    for i, item in enumerate(items):
        if item is None: continue
        for child in (next(children, None), next(children, None)):
            if child is not None and items[child] is not None: total[child] = total[i] + items[child]; below[i] = True
    return [(total[i], i not in below) for i in total]

def make(r):
    items = shape(r, ints(r, -5, 9, 2, 9))
    found = ways(items)
    leaves = [total for total, leaf in found if leaf]
    return items, r.choice(leaves) if r.random() < 0.5 else r.choice([total for total, _ in found] + [max(leaves) + 1, 0])
M("path-sum", """
bool has_path(TreeNode* root, int target) {
    if (!root) return false;
    int left = target - root->val;
    if (!root->left && !root->right) return left == 0;
    return has_path(root->left, left) || has_path(root->right, left);
}
""", make, tests="""
one_node_with_another_value: has_path(tree(1), 2) == False
root_is_zero_but_no_leaf: has_path(tree(0, 1), 0) == False
last_leaf: has_path(tree(1, 2, 3, 4, 5, 6, 7), 11) == True
starting_below_the_root: has_path(tree(1, 2, 3, 4), 6) == False
adds_up_to_zero: has_path(tree(1, -2, None, 1), 0) == True
negative_target_not_there: has_path(tree(-2, -3, 1), -2) == False
""")

M("sum-root-to-leaf-numbers", """
int total(TreeNode* node, int number) {
    if (!node) return 0;
    number = number * 10 + node->val;
    if (!node->left && !node->right) return number;
    return total(node->left, number) + total(node->right, number);
}

int sum_numbers(TreeNode* root) {
    return total(root, 0);
}
""", lambda r: (shape(r, ints(r, 0, 9, 2, 8)),), tests="""
full: sum_numbers(tree(1, 2, 3, 4, 5, 6, 7)) == 522
leaves_on_different_levels: sum_numbers(tree(1, 2, 3, None, 4)) == 137
zero_in_the_middle: sum_numbers(tree(1, 0, None, 5)) == 105
zeros_at_the_start: sum_numbers(tree(0, 0, None, 0, 7)) == 7
nine_digits: sum_numbers(tree(1, 2, None, 3, None, 4, None, 5, None, 6, None, 7, None, 8, None, 9)) == 123456789
""")

M("binary-tree-maximum-path-sum", """
// The best sum of a path that starts here and goes down.
int down(TreeNode* node, int& best) {
    if (!node) return 0;
    int left = max(0, down(node->left, best)), right = max(0, down(node->right, best));
    best = max(best, left + node->val + right);
    return node->val + max(left, right);
}

int best_path(TreeNode* root) {
    int best = INT_MIN;
    down(root, best);
    return best;
}
""", lambda r: (shape(r, ints(r, -12, 12, 2, 9)),), tests="""
zero_beats_negative: best_path(tree(-1, 0, -2)) == 0
only_down_one_side: best_path(tree(1, 2, None, 3)) == 6
below_the_root: best_path(tree(-20, 4, None, 5, 6)) == 15
best_is_one_leaf: best_path(tree(-5, -6, 9, -7, -8, -9, -10)) == 9
cant_use_three_branches: best_path(tree(10, 5, None, 4, 3)) == 19
big_dip_isnt_worth_it: best_path(tree(-100, 30, 40)) == 40
""", wrong=["""
int best = INT_MIN;

int down(TreeNode* node) {
    if (!node) return 0;
    int left = max(0, down(node->left)), right = max(0, down(node->right));
    best = max(best, left + node->val + right);
    return node->val + max(left, right);
}

int best_path(TreeNode* root) {
    down(root);
    return best;
}
"""])

class Grown:
    """A search tree for InOrder(...) that looks like tree(...) in the test."""
    def __init__(self, items):
        self.items = items
        nodes = [None if item is None else Branch(item) for item in items]
        children = iter(nodes[1:])
        for node in nodes:
            if node: node.left, node.right = next(children, None), next(children, None)
        self.val, self.left, self.right = nodes[0].val, nodes[0].left, nodes[0].right
    def __repr__(self): return f"tree({', '.join(map(str, self.items))})"

class Branch:
    def __init__(self, val): self.val, self.left, self.right = val, None, None

def make(r):
    values = different(r, -20, 40, 1, 8)
    calls, left = [("", Grown(search_tree(r, values)))], len(values)
    while left:
        if r.random() < 0.35: calls.append(("has_next",))
        calls.append(("next",))
        left -= 1
    return calls + [("has_next",)]
M("binary-search-tree-iterator", """
class InOrder {
public:
    InOrder(TreeNode* root) { push(root); }
    int next() {
        TreeNode* node = stack.back();
        stack.pop_back();
        push(node->right);
        return node->val;
    }
    bool has_next() { return !stack.empty(); }
private:
    // The nodes that are still to come, but not what's on their right.
    vector<TreeNode*> stack;
    void push(TreeNode* node) {
        for (; node; node = node->left) stack.push_back(node);
    }
};
""", make, name="numbers", helpers="""
vector<int> everything(InOrder numbers) {
    vector<int> found;
    while (numbers.has_next()) {
        found.push_back(numbers.next());
        assert(found.size() <= 100 && "it never ends");
    }
    return found;
}
""", starter="""
class InOrder {
public:
    InOrder(TreeNode* root) {
        
    }

    // Return the next value.
    int next() {
        
    }

    // Return true if there is a next value.
    bool has_next() {
        
    }
};
""", tests="""
completely_full: everything(InOrder(tree(4, 2, 6, 1, 3, 5, 7))) == [1, 2, 3, 4, 5, 6, 7]
right_and_then_left: everything(InOrder(tree(1, None, 5, 3, None, 2, 4))) == [1, 2, 3, 4, 5]
negative_numbers: everything(InOrder(tree(-5, -9, -1))) == [-9, -5, -1]
two_at_the_same_time:
  one = InOrder(tree(2, 1, 3))
  other = InOrder(tree(5, 4, 6))
  assert one.next() == 1
  assert other.next() == 4
  assert one.next() == 2
  assert other.next() == 5
without_asking_first:
  numbers = InOrder(tree(3, 1, 4, None, 2))
  assert [numbers.next(), numbers.next(), numbers.next(), numbers.next()] == [1, 2, 3, 4]
  assert numbers.has_next() == False
""")

M("count-complete-tree-nodes", """
int count_nodes(TreeNode* root) {
    int left = 0, right = 0;
    for (TreeNode* node = root; node; node = node->left) left++;
    for (TreeNode* node = root; node; node = node->right) right++;
    // A full tree needs no counting.
    if (left == right) return (1 << left) - 1;
    return 1 + count_nodes(root->left) + count_nodes(root->right);
}
""", lambda r: (list(range(1, r.randint(3, 45))),), tests="""
three_nodes: count_nodes(tree(1, 2, 3)) == 3
one_missing: count_nodes(tree(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14)) == 14
last_level_half_full: count_nodes(tree(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11)) == 11
just_over_half: count_nodes(tree(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12)) == 12
equal_values: count_nodes(tree(0, 0, 0, 0, 0)) == 5
""", cpp_tests="""
completely_full:
  assert(count_nodes(tree({0, 1, 2, 3, 4, 5, 6})) == 7);
one_on_the_last_level:
  assert(count_nodes(tree({0, 1, 2, 3, 4, 5, 6, 7})) == 8);
many_nodes:
  assert(count_nodes(tree(vector<optional<int>>(50'000, 1))) == 50'000);
""")

def make(r):
    items = shape(r, ints(r, -9, 20, 2, 10))
    now, children, rows = [0], iter(range(1, len(items))), []
    while now:
        rows.append([items[i] for i in now])
        now = [child for i in now for child in (next(children, None), next(children, None)) if child is not None and items[child] is not None]
    # Only averages that are short to write.
    return (items,) if all(sum(row) * 4 % len(row) == 0 for row in rows) else None
M("average-of-levels-in-binary-tree", """
vector<double> averages(TreeNode* root) {
    vector<double> answer;
    vector<TreeNode*> now = {root};
    while (!now.empty()) {
        double sum = 0;
        vector<TreeNode*> next;
        for (TreeNode* node : now) {
            sum += node->val;
            for (TreeNode* child : {node->left, node->right})
                if (child) next.push_back(child);
        }
        answer.push_back(sum / now.size());
        now = next;
    }
    return answer;
}
""", make, ask="rounded({})", helpers="""
vector<double> rounded(vector<double> answer) {
    // Tiny differences from rounding are fine.
    for (double& number : answer) number = (long long)(number * 100'000 + (number < 0 ? -0.5 : 0.5)) / 100'000.0;
    return answer;
}
""", tests="""
two_nodes: rounded(averages(tree(4, 8))) == [4, 8]
adds_up_to_zero: rounded(averages(tree(1, -5, 5))) == [1, 0]
sum_is_too_big_for_an_int: rounded(averages(tree(1, 2_147_483_647, 2_147_483_647))) == [1, 2_147_483_647]
between_two_negative_numbers: rounded(averages(tree(-3, -4, -7))) == [-3, -5.5]
gap_doesnt_count: rounded(averages(tree(1, 2, 3, 4, None, None, 6))) == [1, 2.5, 5]
""")

M("binary-tree-zigzag-level-order-traversal", """
vector<vector<int>> zigzag_levels(TreeNode* root) {
    vector<vector<int>> answer;
    vector<TreeNode*> now;
    if (root) now.push_back(root);
    while (!now.empty()) {
        vector<int> line;
        vector<TreeNode*> next;
        for (TreeNode* node : now) {
            line.push_back(node->val);
            for (TreeNode* child : {node->left, node->right})
                if (child) next.push_back(child);
        }
        if (answer.size() % 2) reverse(line.begin(), line.end());
        answer.push_back(line);
        now = next;
    }
    return answer;
}
""", lambda r: (shape(r, ints(r, -9, 20, 3, 11)),), tests="""
two_levels: zigzag_levels(tree(1, 2, 3)) == [[1], [3, 2]]
only_right: zigzag_levels(tree(1, None, 2, None, 3)) == [[1], [2], [3]]
gap_on_the_level_that_goes_left: zigzag_levels(tree(1, 2, 3, 4, None, 5, 6, 7, None, None, 8)) == [[1], [3, 2], [4, 5, 6], [8, 7]]
negative_numbers: zigzag_levels(tree(0, -1, -2, -3, -4)) == [[0], [-2, -1], [-3, -4]]
equal_values: zigzag_levels(tree(1, 1, 2, 1, 2)) == [[1], [2, 1], [1, 2]]
""", cpp_tests="""
four_levels:
  TreeNode* root = tree({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15});
  assert(zigzag_levels(root) == vector<vector<int>>{{1}, {3, 2}, {4, 5, 6, 7}, {15, 14, 13, 12, 11, 10, 9, 8}});
""")

M("minimum-absolute-difference-in-bst", """
// Goes through the values in order. last is the node before this one.
void compare(TreeNode* node, TreeNode*& last, int& best) {
    if (!node) return;
    compare(node->left, last, best);
    if (last) best = min(best, node->val - last->val);
    last = node;
    compare(node->right, last, best);
}

int smallest_gap(TreeNode* root) {
    TreeNode* last = nullptr;
    int best = INT_MAX;
    compare(root, last, best);
    return best;
}
""", lambda r: (search_tree(r, different(r, 0, r.choice([30, 90, 300]), 2, 8)),), tests="""
two_nodes_right: smallest_gap(tree(3, None, 10)) == 7
all_the_same_gap: smallest_gap(tree(20, 10, 30)) == 10
last_two: smallest_gap(tree(50, 20, 90, None, None, None, 91)) == 1
root_and_the_biggest_on_its_left: smallest_gap(tree(50, 10, 80, None, 49)) == 1
root_and_the_smallest_on_its_right: smallest_gap(tree(50, 10, 80, None, None, 53)) == 3
very_far_apart: smallest_gap(tree(0, None, 1_000_000_000)) == 1_000_000_000
""")

def make(r):
    height, width = r.randint(3, 6), r.randint(3, 6)
    lines = ["".join(r.choice("XXO") if row in (0, height - 1) or column in (0, width - 1) else r.choice("XOO") for column in range(width)) for row in range(height)]
    return f"after({', '.join(f'{chr(34)}{line}{chr(34)}' for line in lines)})"
M("surrounded-regions", """
void capture(vector<vector<char>>& board) {
    int rows = board.size(), columns = board[0].size();
    vector<pair<int, int>> waiting;
    for (int r = 0; r < rows; r++)
        for (int c = 0; c < columns; c++)
            if (r == 0 || c == 0 || r == rows - 1 || c == columns - 1) waiting.push_back({r, c});
    // First mark every O that's connected to the edge.
    while (!waiting.empty()) {
        auto [r, c] = waiting.back();
        waiting.pop_back();
        if (r < 0 || c < 0 || r >= rows || c >= columns || board[r][c] != 'O') continue;
        board[r][c] = 'S';
        for (auto [a, b] : {pair{r + 1, c}, {r - 1, c}, {r, c + 1}, {r, c - 1}}) waiting.push_back({a, b});
    }
    for (auto& row : board)
        for (char& cell : row) cell = cell == 'S' ? 'O' : 'X';
}
""", make, helpers="""
vector<string> after(const vector<string>& lines) {
    vector<vector<char>> board;
    for (auto& line : lines) board.emplace_back(line.begin(), line.end());
    capture(board);
    vector<string> found;
    for (auto& row : board) found.emplace_back(row.begin(), row.end());
    return found;
}
""", tests="""
two_in_a_row: after("XXXX", "XOOX", "XXXX") == ["XXXX", "XXXX", "XXXX"]
around_an_x: after("XXXXX", "XOOOX", "XOXOX", "XOOOX", "XXXXX") == ["XXXXX"] * 5
diagonal_to_the_edge: after("XXXO", "XXOX", "XXXX") == ["XXXO", "XXXX", "XXXX"]
one_caught_and_one_free: after("XXXX", "XOXO", "XXXX") == ["XXXX", "XXXO", "XXXX"]
upwards_to_the_edge: after("XXXXX", "XOXOX", "XOXOX", "XOXXX") == ["XXXXX", "XOXXX", "XOXXX", "XOXXX"]
small_or_not:
  assert after("O") == ["O"]
  assert after("OO", "OO") == ["OO", "OO"]
  assert after("OOO", "OOO", "OOO") == ["OOO", "OOO", "OOO"]
  assert after("XXX", "XOX", "XXX") == ["XXX", "XXX", "XXX"]
""")

def make(r):
    names = r.sample(["a", "b", "c", "d", "e", "f", "xy", "yz"], r.randint(3, 6))
    size, group, equations, results = {names[0]: 1.0}, {names[0]: 0}, [], []
    for i, name in enumerate(names[1:], 1):
        if r.random() < 0.2: size[name], group[name] = 1.0, i; continue
        other, value = r.choice(names[:i]), r.choice([0.5, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0])
        group[name] = group[other]
        if r.random() < 0.5: equations.append([name, other]); size[name] = size[other] * value
        else: equations.append([other, name]); size[name] = size[other] / value
        results.append(value)
    known = {name for equation in equations for name in equation}
    if not known: return None
    order = r.sample(range(len(results)), len(results))
    questions = [[r.choice(names + ["q"]), r.choice(names)] for _ in range(r.randint(2, 4))]
    for a, b in questions:
        # Nothing that could be rounded either way.
        if a in known and b in known and group[a] == group[b] and abs(size[a] / size[b] * 100_000 % 1 - 0.5) < 0.01: return None
    return [equations[i] for i in order], [results[i] for i in order], questions
M("evaluate-division", """
vector<double> divide(vector<vector<string>>& equations, vector<double>& results, vector<vector<string>>& questions) {
    unordered_map<string, vector<pair<string, double>>> near;
    for (int i = 0; i < equations.size(); i++) {
        string a = equations[i][0], b = equations[i][1];
        near[a].push_back({b, results[i]});
        near[b].push_back({a, 1 / results[i]});
    }
    vector<double> answers;
    for (auto& question : questions) {
        string from = question[0], to = question[1];
        // How many times bigger than each letter `from` is.
        unordered_map<string, double> found;
        vector<string> waiting;
        if (near.count(from)) {
            found[from] = 1;
            waiting.push_back(from);
        }
        for (int i = 0; i < waiting.size(); i++) {
            string now = waiting[i];
            for (auto& [next, value] : near[now])
                if (!found.count(next)) {
                    found[next] = found[now] * value;
                    waiting.push_back(next);
                }
        }
        answers.push_back(found.count(to) ? found[to] : -1);
    }
    return answers;
}
""", make, ask="rounded({})", helpers="""
vector<double> rounded(vector<double> answer) {
    // Tiny differences from rounding are fine.
    for (double& number : answer) number = (long long)(number * 100'000 + (number < 0 ? -0.5 : 0.5)) / 100'000.0;
    return answer;
}
""", tests="""
itself: rounded(divide([["a", "b"]], [3.0], [["a", "a"], ["b", "b"]])) == [1, 1]
only_one_is_known: rounded(divide([["a", "b"]], [3.0], [["a", "z"], ["z", "a"], ["z", "z"]])) == [-1, -1, -1]
through_a_shared_first: rounded(divide([["a", "b"], ["a", "c"]], [2.0, 6.0], [["b", "c"], ["c", "b"]])) == [3, 0.33333]
equations_out_of_order: rounded(divide([["c", "d"], ["a", "b"], ["b", "c"]], [5.0, 2.0, 3.0], [["a", "d"]])) == [30]
same_question_twice: rounded(divide([["a", "b"], ["b", "c"]], [0.5, 0.5], [["a", "c"], ["a", "c"]])) == [0.25, 0.25]
""")

def make(r):
    count = r.randint(3, 7)
    needs = []
    rank = r.sample(range(count), count)
    circle = r.random() < 0.3
    for _ in range(r.randint(2, 9)):
        a, b = r.sample(range(count), 2)
        if not circle and rank[a] < rank[b]: a, b = b, a
        if [a, b] not in needs: needs.append([a, b])
    left, done = set(range(count)), True
    while done:
        done = {a for a in left if not any(a == x and y in left for x, y in needs)}
        left -= done
    return f"course_order({count}, {needs})" if left else f"check({count}, {needs})"
M("course-schedule-ii", """
vector<int> course_order(int count, vector<vector<int>>& needs) {
    vector<int> waiting_for(count), order;
    vector<vector<int>> opens(count);
    for (auto& need : needs) {
        waiting_for[need[0]]++;
        opens[need[1]].push_back(need[0]);
    }
    for (int i = 0; i < count; i++)
        if (!waiting_for[i]) order.push_back(i);
    for (int i = 0; i < order.size(); i++)
        for (int next : opens[order[i]])
            if (--waiting_for[next] == 0) order.push_back(next);
    if (order.size() < count) return {};
    return order;
}
""", make, helpers="""
void check(int count, const vector<vector<int>>& needs) {
    // A copy, because the answer may change it.
    vector<vector<int>> given = needs;
    vector<int> order = course_order(count, given), place(count, -1);
    assert(order.size() == count);
    for (int i = 0; i < count; i++) {
        assert(order[i] >= 0 && order[i] < count && "there's no such course");
        assert(place[order[i]] < 0 && "a course is there twice");
        place[order[i]] = i;
    }
    for (auto& need : needs) assert(place[need[1]] < place[need[0]] && "a course comes too early");
}
""", tests="""
one_course: check(1, [])
in_a_row_forwards: check(4, [[1, 0], [2, 1], [3, 2]])
one_needs_all_the_others: check(5, [[0, 1], [0, 2], [0, 3], [0, 4]])
the_long_way_decides: check(4, [[3, 0], [1, 0], [2, 1], [3, 2]])
two_separate_groups: check(5, [[0, 1], [3, 4], [4, 2]])
circle_at_the_end_of_a_chain: course_order(5, [[1, 0], [2, 1], [3, 2], [4, 3], [2, 4]]) == []
""")

def make(r):
    size = r.randint(3, 5)
    goal = size * size
    board = [[-1] * size for _ in range(size)]
    for square in r.sample(range(2, goal), r.randint(1, size + 3)):
        row, column = divmod(square - 1, size)
        if row % 2: column = size - 1 - column
        to = r.choice([n for n in range(1, goal + 1) if n != square])
        board[size - 1 - row][column] = to
    return board,
M("snakes-and-ladders", """
int fewest_rolls(vector<vector<int>>& board) {
    int size = board.size(), goal = size * size;
    auto leads_to = [&](int square) {
        int row = (square - 1) / size, column = (square - 1) % size;
        if (row % 2) column = size - 1 - column;
        int there = board[size - 1 - row][column];
        return there == -1 ? square : there;
    };
    vector<int> rolls(goal + 1, -1), waiting = {1};
    rolls[1] = 0;
    for (int i = 0; i < waiting.size(); i++) {
        int square = waiting[i];
        for (int next = square + 1; next <= min(square + 6, goal); next++) {
            int there = leads_to(next);
            if (rolls[there] >= 0) continue;
            rolls[there] = rolls[square] + 1;
            waiting.push_back(there);
        }
    }
    return rolls[goal];
}
""", make, tests="""
two_by_two: fewest_rolls([[-1, -1], [-1, -1]]) == 1
three_by_three: fewest_rolls([[-1] * 3 for _ in range(3)]) == 2
ladder_just_too_far: fewest_rolls([[-1, -1, -1, -1], [-1, -1, -1, -1], [16, -1, -1, -1], [-1, -1, -1, -1]]) == 2
over_a_wall_of_snakes: fewest_rolls([[-1, -1, -1, -1], [-1, -1, -1, -1], [1, 1, 1, 1], [-1, -1, -1, -1]]) == 3
six_snakes_in_a_row: fewest_rolls([[-1, -1, -1, -1], [1, 1, -1, -1], [1, 1, 1, 1], [-1, -1, -1, -1]]) == -1
""")

def make(r):
    start = word(r, "ACGT", 8, 8)
    def changed(gene):
        i = r.randrange(8)
        return gene[:i] + r.choice([c for c in "ACGT" if c != gene[i]]) + gene[i + 1:]
    way = [start]
    for _ in range(r.randint(1, 5)): way.append(changed(way[-1]))
    end, bank = way[-1], way[1:]
    if start == end: return None
    for _ in range(r.randint(0, 2)): bank.append(changed(r.choice(way)))
    if r.random() < 0.2: bank.remove(r.choice(bank))
    bank = list(dict.fromkeys(bank))
    r.shuffle(bank)
    return start, end, bank
M("minimum-genetic-mutation", """
int fewest_changes(string start, string end, vector<string>& bank) {
    unordered_map<string, int> steps = {{start, 0}};
    vector<string> waiting = {start};
    for (int i = 0; i < waiting.size(); i++) {
        string gene = waiting[i];
        if (gene == end) return steps[gene];
        for (string& other : bank) {
            int different = 0;
            for (int j = 0; j < gene.size(); j++) different += gene[j] != other[j];
            if (different != 1 || steps.count(other)) continue;
            steps[other] = steps[gene] + 1;
            waiting.push_back(other);
        }
    }
    return -1;
}
""", make, tests="""
close_but_not_in_the_bank: fewest_changes("AAAAAAAA", "AAAAAAAC", ["AAAAAAAG", "AAAAAAAT"]) == -1
same_place_twice: fewest_changes("AAAAAAAA", "CAAAAAAC", ["GAAAAAAA", "GAAAAAAC", "CAAAAAAC"]) == 3
start_is_in_the_bank: fewest_changes("AAAAAAAA", "AAAAAACC", ["AAAAAAAA", "AAAAAAAC", "AAAAAACC"]) == 2
dead_end_first: fewest_changes("AAAAAAAA", "AAAAAATT", ["CAAAAAAA", "CCAAAAAA", "AAAAAAAT", "AAAAAATT"]) == 2
every_letter: fewest_changes("AAAAAAAA", "CCCCCCCC", ["C" * i + "A" * (8 - i) for i in range(1, 9)]) == 8
""")

def make(r):
    calls, words = [], []
    for _ in range(r.randint(8, 13)):
        if not words or r.random() < 0.4:
            words.append(word(r, "abc", 1, 4))
            calls.append(("add", words[-1]))
            continue
        pattern = r.choice(words) if r.random() < 0.7 else word(r, "abc", 1, 4)
        calls.append(("search", "".join("." if r.random() < 0.4 else c for c in pattern)))
    while calls[-1][0] == "add": calls.pop()
    return calls
M("design-add-and-search-words-data-structure", """
class WordBook {
public:
    void add(string word) {
        Node* node = &root;
        for (char c : word) node = &node->next[c];
        node->is_word = true;
    }
    bool search(string pattern) { return fits(root, pattern, 0); }
private:
    struct Node {
        unordered_map<char, Node> next;
        bool is_word = false;
    } root;
    bool fits(Node& node, const string& pattern, int from) {
        if (from == pattern.size()) return node.is_word;
        if (pattern[from] != '.') {
            auto found = node.next.find(pattern[from]);
            return found != node.next.end() && fits(found->second, pattern, from + 1);
        }
        for (auto& [letter, next] : node.next)
            if (fits(next, pattern, from + 1)) return true;
        return false;
    }
};
""", make, name="book", slow="""
class WordBook {
public:
    void add(string word) { words.push_back(word); }
    bool search(string pattern) {
        for (string& word : words) {
            if (word.size() != pattern.size()) continue;
            int i = 0;
            while (i < word.size() && (pattern[i] == '.' || pattern[i] == word[i])) i++;
            if (i == word.size()) return true;
        }
        return false;
    }
private:
    vector<string> words;
};
""", starter="""
class WordBook {
public:
    WordBook() {
        
    }

    void add(string word) {
        
    }

    bool search(string pattern) {
        
    }
};
""", tests="""
same_word_twice:
  book = WordBook()
  book.add("to")
  book.add("to")
  assert book.search("to") == True
  assert book.search("t") == False
dots_at_both_ends:
  book = WordBook()
  book.add("stone")
  assert book.search(".ton.") == True
  assert book.search(".tan.") == False
only_the_last_way_fits:
  book = WordBook()
  book.add("aax")
  book.add("bbx")
  book.add("ccy")
  assert book.search("..y") == True
  assert book.search("..z") == False
  assert book.search(".by") == False
added_later:
  book = WordBook()
  book.add("one")
  assert book.search("t..") == False
  book.add("two")
  assert book.search("t..") == True
  assert book.search("o..") == True
""", cpp_tests="""
many_words:
  WordBook book;
  // 100'000 words such as "abcdea", which stands for 012340.
  auto word = [](int number) {
      string letters = to_string(1'000'000 + number).substr(1);
      for (char& c : letters) c += 'a' - '0';
      return letters;
  };
  for (int i = 0; i < 100'000; i++) book.add(word(i));
  for (int i = 100'000; i < 200'000; i++) {
      assert(book.search(word(i)) == false);
      assert(book.search(word(i).substr(0, 5) + ".") == false);
  }
""")

def make(r):
    board = ["".join(row) for row in table(r, "abcd"[:r.randint(2, 4)], 4, 4)]
    if len(board) * len(board[0]) < 3: return None
    words = []
    for _ in range(r.randint(2, 5)):
        if r.random() < 0.4: words.append(word(r, "abcd", 2, 4)); continue
        # Walk around, sometimes over a cell that was used before.
        a, b, spelled = r.randrange(len(board)), r.randrange(len(board[0])), ""
        for _ in range(r.randint(2, 6)):
            spelled += board[a][b]
            a, b = r.choice([(x, y) for x, y in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)) if 0 <= x < len(board) and 0 <= y < len(board[0])])
        words.append(spelled)
    return board, list(dict.fromkeys(words))
M("word-search-ii", """
struct Letter {
    unordered_map<char, Letter> next;
    string word;
};

void walk(vector<vector<char>>& board, int r, int c, Letter& before, vector<string>& found) {
    if (r < 0 || c < 0 || r >= board.size() || c >= board[0].size()) return;
    char letter = board[r][c];
    auto next = before.next.find(letter);
    if (next == before.next.end()) return;
    Letter& now = next->second;
    if (!now.word.empty()) {
        found.push_back(now.word);
        now.word.clear();
    }
    board[r][c] = '#';
    walk(board, r + 1, c, now, found);
    walk(board, r - 1, c, now, found);
    walk(board, r, c + 1, now, found);
    walk(board, r, c - 1, now, found);
    board[r][c] = letter;
}

vector<string> find_words(vector<vector<char>>& board, vector<string>& words) {
    Letter root;
    for (string& word : words) {
        Letter* node = &root;
        for (char c : word) node = &node->next[c];
        node->word = word;
    }
    vector<string> found;
    for (int r = 0; r < board.size(); r++)
        for (int c = 0; c < board[0].size(); c++) walk(board, r, c, root, found);
    return found;
}
""", make, ask="sorted({})", tests="""
one_column: sorted(find_words(["a", "b", "c"], ["abc", "cb", "ac"])) == ["abc", "cb"]
all_the_way_round: sorted(find_words(["ab", "dc"], ["abcd", "dcba", "abcda"])) == ["abcd", "dcba"]
two_words_share_a_cell: sorted(find_words(["cat", "xox"], ["cat", "tac", "ao"])) == ["ao", "cat", "tac"]
same_start_other_ends: sorted(find_words(["car", "xtx"], ["car", "cat", "can"])) == ["car", "cat"]
not_enough_of_a_letter: sorted(find_words(["aa", "aa"], ["aaaa", "aaaaa"])) == ["aaaa"]
not_over_the_edge: sorted(find_words(["abc", "def"], ["cd", "fa", "cf"])) == ["cf"]
""")
