# lc0224__implement_stack_using_queues.py
# Implement a last-in-first-out (LIFO) stack using only two queues. The implemented stack should support all the functions of a normal stack (push, top, pop, and empty).
# Implement the MyStack class:
#    void push(int x) Pushes element x to the top of the stack.
#    int pop() Removes the element on the top of the stack and returns it.
#    int top() Returns the element on the top of the stack.
#    boolean empty() Returns true if the stack is empty, false otherwise.

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0224__implement_stack_using_queues import *

# RELOAD:
# import importlib;    import lc0224__implement_stack_using_queues;  importlib.reload(lc0224__implement_stack_using_queues);  from lc0224__implement_stack_using_queues import *

# The idea: maintain 2 queues - q1 and q2.
# At push:
# - put new element into (empty) q2
# - move contents of q1 into q2; new element stays on top
# - swap names q1 and q2
# At pop/top:
# - take the 1st element in q1
# See: https://www.geeksforgeeks.org/dsa/implement-stack-using-queue/


from collections import deque

class MyStack:
    def __init__(self):
        self.q1 = deque([])
        self.q2 = deque([])
    ##

    def push(self, x: int) -> None:
        self.q2.append(x)  # put new element into (empty) q2
        n = len(self.q1)
        for _ in range(n):  # move contents of q1 into q2
            y = self.q1.popleft()
            self.q2.append(y)
        # swap names q1 and q2
        tmp = self.q1
        self.q1 = self.q2
        self.q2 = tmp
    ##

    def pop(self) -> int|None:
        if ( len(self.q1) > 0 ):
            return self.q1.popleft()
        else:
            return None
    ##

    def top(self) -> int|None:
        if ( len(self.q1) > 0 ):
            return self.q1[0]
        else:
            return None
    ##

    def empty(self) -> bool:
        return (len(self.q1) == 0)
    ##
####


def test__MyStack():
    st = MyStack()
    for i in [1,2,3,4]:
        st.push(i)
    print(f"After fill: empty={st.empty()}, top={st.top()}")
    while ( not st.empty() ):
        print(f"->{st.pop()}", end=None)
    print("")
    print(f"After flush: empty={st.empty()}, top={st.top()}")
##

