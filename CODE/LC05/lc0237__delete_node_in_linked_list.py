# lc0237__delete_node_in_linked_list.py
# There is a singly-linked list head and we want to delete a node node in it.
# You are given the node to be deleted node. You will not be given access to the first node of head.
# All the values of the linked list are unique, and it is guaranteed that the given node node is not the last node in the linked list.
# Delete the given node. Note that by deleting the node, we do not mean removing it from memory. We mean:
#    The value of the given node should not exist in the linked list.
#    The number of nodes in the linked list should decrease by one.
#    All the values before node should be in the same order.
#    All the values after node should be in the same order.

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0237__delete_node_in_linked_list import *

# RELOAD:
# import importlib;    import lc0237__delete_node_in_linked_list;  importlib.reload(lc0237__delete_node_in_linked_list);  from lc0237__delete_node_in_linked_list import *

# The idea:
# Overwrite the value in the node to-be-deleted by the value from the next node; bypass the next node thus deleting it.
# See: https://www.jointaro.com/interviews/questions/delete-node-in-a-linked-list/

from UTILS.lib__linked_list import *

# Class Node imported from lib__linked_list.py :
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None  # Pointer to the next node

def delete_node_in_linked_list(node: Node|None) -> None:
    if ( node is None ):
        return None
    # Overwrite the value in the node to-be-deleted by the value from the next node
    # the next node is guaranteed to exist
    node.data = node.next.data
    # bypass the next node thus deleting it
    node.next = node.next.next
    return None
##


def test__delete_node_in_linked_list():
    pyList = [1,2,3,4,5]
    lst = LinkedList.from_python_list(pyList)
    print("Input:")
    lst.display()
    head = lst.head
    l2 = head.next
    delete_node_in_linked_list(l2)
    print("After deleting 2nd node:")
    lst.display()
##

    
