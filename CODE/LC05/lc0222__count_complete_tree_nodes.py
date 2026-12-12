# lc0222__count_complete_tree_nodes.py
# Given the root of a complete binary tree, return the number of the nodes in the tree.
# According to Wikipedia, every level, except possibly the last, is completely filled in a complete binary tree, and all nodes in the last level are as far left as possible. It can have between 1 and 2h nodes inclusive at the last level h.
# Design an algorithm that runs in less than O(n) time complexity.

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0222__count_complete_tree_nodes import *

# RELOAD:
# import importlib;    import lc0222__count_complete_tree_nodes;  importlib.reload(lc0222__count_complete_tree_nodes);  from lc0222__count_complete_tree_nodes import *

# The idea: save on perfect subtrees. Perfect subtree has 2^h-1 nodes.
# See: https://algo.monster/liteproblems/222


from UTILS.lib__binary_tree_level_order_traversal import *  # for "visualization"

# class Node defined in lib__binary_tree_level_order_traversal.py
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.left = None  # Reference to the left child node
#         self.right = None # Reference to the right child node
##

        
def count_complete_tree_nodes(root: Node|None) -> int:
    def _left_height(node: Node|None):
        h = 0
        while ( node is not None ):
            h += 1
            node = node.left
        return h
    def _right_height(node: Node|None):
        h = 0
        while ( node is not None ):
            h += 1
            node = node.right
        return h

    if ( root is None ):
        return 0  # base case
    # the tree is perfect if left-height equals right-hight
    lh = _left_height(root)
    rh = _right_height(root)
    if ( lh == rh ):
        return (1 << lh) - 1  # subtree is perfect; n == 2^h - 1
    # subtree is not perfect
    return  1 + count_complete_tree_nodes(root.left) + \
        count_complete_tree_nodes(root.right)
##


def test__count_complete_tree_nodes():
    #       1
    #     /   \
    #    2     3
    #   / \   /
    #  4   5 6
    # Result: 6
    t1n1 = Node(1)
    t1n2 = Node(2);  t1n3 = Node(3)
    t1n1.left = t1n2;  t1n1.right = t1n3
    t1n4 = Node(4);  t1n5 = Node(5);  t1n6 = Node(6)
    t1n2.left = t1n4;  t1n2.right = t1n5;  t1n3.left = t1n6
    #
    t2n1 = None
    # Result: 0
    #       1
    t3n1 = Node(1)
    # Result: 1

    tasks = [t1n1, t2n1, t3n1]
    for root in tasks:
        print("=======================================")
        byLevels = binary_tree_level_order(root, includeNone=True)
        print(f"Input by levels: {byLevels}")
        res = count_complete_tree_nodes(root)
        print(f"Result: {res}")
##

    
    
