 # lc0226__invert_binary_tree.py
 # Given the root of a binary tree, invert the tree, and return its root.

 # LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0226__invert_binary_tree import *

# RELOAD:
# import importlib;    import lc0226__invert_binary_tree;  importlib.reload(lc0226__invert_binary_tree);  from lc0226__invert_binary_tree import *

# The idea: recursion; first swap left- and right nodes, then process their subtrees recursively.
# See: https://medium.com/tech-pulse/solving-the-infamous-inverting-a-binary-tree-problem-d7c4e29142ba


from UTILS.lib__binary_tree_level_order_traversal import *  # for "visualization"

# class Node defined in lib__binary_tree_level_order_traversal.py
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.left = None  # Reference to the left child node
#         self.right = None # Reference to the right child node
##


def invert_binary_tree(root: Node|None) -> Node|None:
    if ( root is None ):
        return None  # base case
    
    root.left, root.right = root.right, root.left  # swap left- and right nodes
    invert_binary_tree(root.left)
    invert_binary_tree(root.right)

    return root
##

def test__invert_binary_tree():
    #              4
    #            /   \
    #           2     7
    #          / \   / \
    #         1   3 6   9
    t1n1 = Node(4)
    t1n2 = Node(2);  t1n3 = Node(7)
    t1n1.left = t1n2;  t1n1.right = t1n3
    t1n4 = Node(1);  t1n5 = Node(3);  t1n6 = Node(6);  t1n7 = Node(9)
    t1n2.left = t1n4;  t1n2.right = t1n5
    t1n3.left = t1n6;  t1n3.right = t1n7
    #               2
    #             /   \
    #            1     3
    t2n1 = Node(2);  t2n2 = Node(1);  t2n3 = Node(3)
    t2n1.left = t2n2;  t2n1.right = t2n3
    #
    t3n1 = None

    tasks = [t1n1, t2n1, t3n1]
    for root in tasks:
        print("=======================================")
        byLevels1 = binary_tree_level_order(root, includeNone=True)
        print(f"Input by levels: {byLevels1}")
        newRoot = invert_binary_tree(root)
        byLevels2 = binary_tree_level_order(newRoot, includeNone=True)
        print(f"Output by levels: {byLevels2}")
##


