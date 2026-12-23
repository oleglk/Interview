# lc0232__implement_queue_using_stacks.py
# Implement a first in first out (FIFO) queue using only two stacks. The implemented queue should support all the functions of a normal queue (push, peek, pop, and empty).
# Implement the MyQueue class:
#   void push(int x) Pushes element x to the back of the queue.
#   int pop() Removes the element from the front of the queue and returns it.
#   int peek() Returns the element at the front of the queue.
#   boolean empty() Returns true if the queue is empty, false otherwise.

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0232__implement_queue_using_stacks import *

# RELOAD:
# import importlib;    import lc0232__implement_queue_using_stacks;  importlib.reload(lc0232__implement_queue_using_stacks);  from lc0232__implement_queue_using_stacks import *

# The idea: maintain 2 stacks, s1 and s2. Push into s1. Pop from s2 if not empty. If s2 is empty, move items from s1 to s2 upon pop or peek; this reverses item order.
# See: https://www.geeksforgeeks.org/dsa/queue-using-stacks/


class MyQueue:
    def __init__(self):
        self.s1 = []
        self.s2 = []
    ##

    def push(self, x: int) -> None:
        self.s1.append(x)
    ##

    def pop(self) -> int|None:
        if ( self.empty() ):
            return None
        if ( self.s2 ):
            return self.s2.pop()
        # move content of s1 into s2; order will be reversed
        # s2 was empty, s1 is known to be non-empty
        while ( self.s1 ):
            self.s2.append(self.s1.pop())
        return self.s2.pop()
    ##

    def peek(self) -> int|None:
        if ( self.empty() ):
            return None
        if ( self.s2 ):
            return self.s2[-1]
        # move content of s1 into s2; order will be reversed
        # s2 was empty, s1 is known to be non-empty
        while ( self.s1 ):
            self.s2.append(self.s1.pop())
        return self.s2[-1]
    ##

    def empty(self) -> bool:
        return (not self.s1) and (not self.s2)
    ##
####


def test__MyQueue():
    q = MyQueue()
    for x in [1,2,3,4]:
        q.push(x)
    print(f"Initially is_empty: {q.empty()}")
    print(f"Initial top: {q.peek()}")
    while ( not q.empty() ):
        x = q.pop()
        print(f"->{x}", end="")
    print(f"\nFinal top: {q.peek()}")
    print(f"Finaly is_empty: {q.empty()}")
##

