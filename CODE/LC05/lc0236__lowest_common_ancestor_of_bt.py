1# lc0236__lowest_common_ancestor_of_bt.py
# Given a binary tree, find the lowest common ancestor (LCA) of two given nodes in the tree.
# The lowest common ancestor is defined between two nodes p and q as the lowest node in T that has both p and q as descendants (where we allow a node to be a descendant of itself).
# All Node.val are unique.
# p != q
# p and q will exist in the tree.

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0236__lowest_common_ancestor_of_bt import *

# RELOAD:
# import importlib;    import lc0236__lowest_common_ancestor_of_bt;  importlib.reload(lc0236__lowest_common_ancestor_of_bt);  from lc0236__lowest_common_ancestor_of_bt import *

# The idea: recurse into left- and right subtrees; if both results not None, current root is LCA; otherwise the side that returned not None has both nodes, and its returned node is the LCA.
# See: https://www.hellointerview.com/community/questions/leetcode-236-lca/cm5eh7nrh04tk838or2i4i1uf

from UTILS.lib__binary_tree_level_order_traversal import *  # for "visualization"

# class Node defined in lib__binary_tree_level_order_traversal.py
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.left = None  # Reference to the left child node
#         self.right = None # Reference to the right child node
##


def lowest_common_ancestor_of_bt(root: Node|None, p: int, q: int) -> Node|None:
    # base cases
    if ( root is None ):
        return None
    # when either p or q is the LCA, it "hides" the other node
    if ( (root.data == p) or (root.data == q) ):
        return root

    leftRes = lowest_common_ancestor_of_bt(root.left, p, q)
    rightRes = lowest_common_ancestor_of_bt(root.right, p, q)

    # if both left- and right DFS returned not None,
    # paths to p and q diverge at 'root', thus 'root' is the LCA
    if ( (leftRes is not None) and (rightRes is not None) ):
        return root

    # if only one side returned not None, it has both p and q
    if ( leftRes is not None ):
        return leftRes
    else:
        return rightRes
    # both results can't be None, since p and q are guaranteed to appear
##


def test__lowest_common_ancestor_of_bt():
#                 3
#               /   \
#              5     1
#             / \   / \
#            6   2 0   8
#               / \
#              7   4
    t1n1 = Node(3);  t1n2 = Node(5);  t1n3 = Node(1)
    t1n1.left = t1n2;  t1n1.right = t1n3
    t1n4 = Node(6);  t1n5 = Node(2);  t1n6 = Node(0);  t1n7 = Node(8)
    t1n2.left = t1n4;  t1n2.right = t1n5;  t1n3.left = t1n6;  t1n3.right = t1n7
    t1n8 = Node(7);  t1n9 = Node(4)
    t1n5.left = t1n8;  t1n5.right = t1n9

    tasks = [
        [t1n1, 5, 1],  # 3
        [t1n1, 5, 4],  # 5
        [t1n1, 1, 0],  # 1
        [t1n1, 6, 7],  # 5
    ]
    for  root, p, q  in tasks:
        print("===================================")
        print(f"Input: p={p}, q={q}")
        res = lowest_common_ancestor_of_bt(root, p, q)
        print(f"Result: {res.data}")
##
