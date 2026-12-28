# Clone Graph
#
# Every node has a value and a list of neighbours, and you can get from any node to
# all the others. Copy the whole graph. The copy must consist of new nodes only.
# Return the copy of the node you're given, or None if there isn't one. The values are
# all different.
#
# https://leetcode.com/problems/clone-graph
# Press Cmd+B to run the tests, which are in tests/test_clone_graph.py.


class Node:
    def __init__(self, val, neighbors=None):
        self.val = val
        self.neighbors = neighbors or []


def clone(node, copies={}):
    if not node: return None
    if node not in copies:
        copies[node] = Node(node.val)
        copies[node].neighbors = [clone(other) for other in node.neighbors]
    return copies[node]
