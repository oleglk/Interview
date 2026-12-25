# lc0234__palindrome_linked_list.py
# Given the head of a singly linked list, return true if it is a palindrome or false otherwise.

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0234__palindrome_linked_list import *

# RELOAD:
# import importlib;    import lc0234__palindrome_linked_list;  importlib.reload(lc0234__palindrome_linked_list);  from lc0234__palindrome_linked_list import *

# The idea:
# - find middle of the list using fast and slow pointers
# - reverse second half of the list
# - compare the two halves
# See: https://www.hellointerview.com/learn/code/linked-list/palindrome-linked-list

from UTILS.lib__linked_list import *

# Class Node imported from lib__linked_list.py :
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None  # Pointer to the next node


# 1 2 3 4 5 -> at the end slow ->3
# 1 2 3 4   -> at the end slow ->3
def find_middle_of_list(head: Node|None) -> Node|None:
    slow, fast = head, head
    while ( fast and fast.next ):
        slow = slow.next
        fast = fast.next.next
    return slow
##


def reverse_list(head: Node|None) -> Node|None:
    prevNode = None
    currNode = head
    while ( currNode ):
        nextNode = currNode.next
        currNode.next = prevNode
        prevNode = currNode
        currNode = nextNode
    return prevNode
##


def compare_lists(n1: Node|None, n2: Node|None) -> bool:
    while ( n1 and n2 ):
        if ( n1.data != n2.data ):
            return False
        n1 = n1.next
        n2 = n2.next
    return True
##


def palindrome_linked_list(head: Node|None) -> bool:
    if ( (head is None) or (head.next is None) ):
        return True
    middle = find_middle_of_list(head)
    part2 = reverse_list(middle)
    
    # 1 > 2 > 3 > 2 > 1  -->  1 > 2 > 3. < 2 < 1  - cmp stops when both lists reach None
    # 1 > 2 > 2 > 1      -->  1 > 2 > 2. < 1      - cmp stops when 2nd list reaches None
    return compare_lists(head, part2)
##


def test__palindrome_linked_list():
    tasks = [
        [1,2,2,1],    # True
        [1,2,3,2,1],  # True
        [1,2],        # False
    ]
    for pyList in tasks:
        print("===========================================")
        print(f"Input: {pyList}")
        lst = LinkedList.from_python_list(pyList)
        res = palindrome_linked_list(lst.head)
        print(f"Result: {res}")
##


        
