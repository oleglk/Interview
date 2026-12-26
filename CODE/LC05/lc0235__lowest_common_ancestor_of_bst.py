# lc0235__lowest_common_ancestor_of_bst.py
# Given a binary search tree (BST), find the lowest common ancestor (LCA) node of two given nodes in the BST.
# The lowest common ancestor is defined between two nodes p and q as the lowest node in T that has both p and q as descendants (where we allow a node to be a descendant of itself).

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0235__lowest_common_ancestor_of_bst import *

# RELOAD:
# import importlib;    import lc0235__lowest_common_ancestor_of_bst;  importlib.reload(lc0235__lowest_common_ancestor_of_bst);  from lc0235__lowest_common_ancestor_of_bst import *

# The idea: starting from root move downwards while comparing current node with p and q. If current node > both p and q, move left. If current node < both p and q, move right. Otherwise the LCA is found - either p or q, or node where paths to p and q diverge.
# See: https://www.geeksforgeeks.org/dsa/lowest-common-ancestor-in-a-binary-search-tree/#iterative-method-using-bst-properties-oh-time-and-o1-space

from UTILS.lib__binary_tree_level_order_traversal import *  # for "visualization"

# class Node defined in lib__binary_tree_level_order_traversal.py
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.left = None  # Reference to the left child node
#         self.right = None # Reference to the right child node
##


def lowest_common_ancestor_of_bst(root: Node|None, p: Node|None, q: Node|None) -> Node|None:
    if ( (not root) or (not p) or (not q) ):
        return None
    while ( root ):
        if ( (root.data < p.data) and (root.data < q.data) ):
            root = root.right
        elif ( (root.data > p.data) and (root.data > q.data) ):
            root = root.left
        else:  # paths to p and q diverge at root, or root is one of p or q
            break
    return root
##


def test__lowest_common_ancestor_of_bst():
#                 6
#               /   \
#              2     8
#             / \   / \
#            0   4 7   9
#               / \
#              3   5
    t1n1 = Node(6);  t1n2 = Node(2);  t1n3 = Node(8)
    t1n1.left = t1n2;  t1n1.right = t1n3
    t1n4 = Node(0);  t1n5 = Node(4);  t1n6 = Node(7);  t1n7 = Node(9)
    t1n2.left = t1n4;  t1n2.right = t1n5;  t1n3.left = t1n6;  t1n3.right = t1n7
    t1n8 = Node(3);  t1n9 = Node(5)
    t1n5.left = t1n8;  t1n5.right = t1n9

    tasks = [
        [t1n2, t1n3],   # t1n1 (6)
        [t1n2, t1n5],   # t1n2 (2)
        [t1n4, t1n6],   # t1n1 (6)
        [t1n4, t1n8],   # t1n2 (2)
        [t1n4, t1n7],   # t1n1 (6)
    ]
    for  p, q  in tasks:
        print("===================================")
        print(f"Input: p={p.data}, q={q.data}")
        res = lowest_common_ancestor_of_bst(t1n1, p, q)
        print(f"Result: {res.data}")
##

    
