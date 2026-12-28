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


known = {}

def clone(node):
    if not node: return None
    def copy(old):
        if old not in known:
            known[old] = Node(old.val)
            known[old].neighbors = [copy(other) for other in old.neighbors]
        return known[old]
    known[node] = Node(node.val)
    known[node].neighbors = [copy(other) for other in node.neighbors]
    return known[node]
