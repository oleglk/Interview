# lc0230__kth_smallest_element_in_bst.py
# Given the root of a binary search tree, and an integer k, return the kth smallest value (1-indexed) of all the values of the nodes in the tree.

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0230__kth_smallest_element_in_bst import *

# RELOAD:
# import importlib;    import lc0230__kth_smallest_element_in_bst;  importlib.reload(lc0230__kth_smallest_element_in_bst);  from lc0230__kth_smallest_element_in_bst import *

# The idea: the kth smallest value has the kth element visited in inorder traversal.
# See: https://www.jointaro.com/interviews/questions/kth-smallest-element-in-a-bst/

from UTILS.lib__binary_tree_level_order_traversal import *  # for "visualization"

# class Node defined in lib__binary_tree_level_order_traversal.py
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.left = None  # Reference to the left child node
#         self.right = None # Reference to the right child node
##


def kth_smallest_element(root: Node, k: int) -> int|None:
    stack = []
    visitedNodesCount = 0
    currNode = root

    while ( currNode or (len(stack) > 0) ):
        # go leftwards while possible
        while ( currNode ):
            stack.append(currNode)
            currNode = currNode.left
            
        currNode = stack.pop()  # this is the current leftmost node - count it
        visitedNodesCount += 1
        if ( visitedNodesCount == k ):
            return currNode.data

        # currNode has no left child; step right
        currNode = currNode.right

    # kth node not reached
    return None
##


def test__kth_smallest_element():
    #        3
    #      /   \
    #     1     4
    #      \
    #       2
    t1n1 = Node(3);  t1n2 = Node(1);  t1n3 = Node(4)
    t1n1.left = t1n2;  t1n1.right = t1n3
    t1n4 = Node(2)
    t1n2.right = t1n4
    #            5
    #           / \
    #          3   6
    #         / \
    #        2   4
    #       /
    #      1
    t2n1 = Node(5)
    t2n2 = Node(3);  t2n3 = Node(6)
    t2n1.left = t2n2;  t2n1.right = t2n3
    t2n4 = Node(2);  t2n5 = Node(4)
    t2n2.left = t2n4;  t2n2.right = t2n5
    t2n6 = Node(1)
    t2n4.left = t2n6

    tasks = [
        [t1n1, 1],  # 1
        [t2n1, 3],  # 3
    ]
    for  root, k  in tasks:
        byLevels = binary_tree_level_order(root, includeNone=True)
        print(f"Input by levels: {byLevels},  k = {k}")
        res = kth_smallest_element(root, k)
        print(f"Output: {res}")
##



    
