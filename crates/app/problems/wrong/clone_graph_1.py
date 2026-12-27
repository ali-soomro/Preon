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


def clone(node):
    copies, waiting = {node: Node(node.val)}, [node]
    for n in waiting:
        for o in n.neighbors:
            if o not in copies:
                copies[o] = Node(o.val)
                waiting.append(o)
            copies[n].neighbors.append(copies[o])
    return copies[node]
