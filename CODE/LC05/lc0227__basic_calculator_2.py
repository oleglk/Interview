# lc0227__basic_calculator_2.py
# Given a string s which represents an expression, evaluate this expression and return its value. 
# The integer division should truncate toward zero.
# You may assume that the given expression is always valid. All intermediate results will be in the range of [-2^31, 2^31 - 1].
# Constraints:
#    1 <= s.length <= 3 * 10^5
#    s consists of integers and operators ('+', '-', '*', '/') separated by some number of spaces.
#    s represents a valid expression.
#    All the integers in the expression are non-negative integers in the range [0, 2^31 - 1].
#    The answer is guaranteed to fit in a 32-bit integer.

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0227__basic_calculator_2 import *

# RELOAD:
# import importlib;    import lc0227__basic_calculator_2;  importlib.reload(lc0227__basic_calculator_2);  from lc0227__basic_calculator_2 import *

# The idea: maintain a stack of operands. Push into the stack numbers appearing after '+' or '-' with proper sign. Imediately perform multiplication and division of the stack-top number with the number appearing after '*' or '/' and push result to the stack. In the end sum contents of the stack.
# See: https://algo.monster/liteproblems/227

def basic_calculator_2(s: str) -> int:
    if (not s):
        return 0
    prevOperator = '+'
    stack = []
    number = 0  # for collecting a number from multiple digits

    for idx, ch  in enumerate(s):
        if ( ch.isdigit() ):  # accumulate a number
            number += 10*number + int(ch)
        if ( (ch in '+=*/') or (idx == len(s)-1) ):  # a number is terminated
            # the action is determined by the operator that appeared before
            if ( prevOperator == '+' ):
                stack.append(number)
                #print(f"@@ append {number} at {prevOperator}")
            elif ( prevOperator == '-' ):
                stack.append(-number)
                #print(f"@@ append {-number} at {prevOperator}")
            elif ( prevOperator == '*' ):
                stack.append(stack.pop() * number)
                #print(f"@@ append {stack[-1]*number} at {prevOperator}")
            elif ( prevOperator == '/' ):
                stack.append(stack.pop() // number)
                #print(f"@@ append {stack[-1]//number} at {prevOperator}")

            # prepare for the next operand
            prevOperator = ch
            number = 0
        # for ' ' do nothing effectively ignoring it

    #print(f"@@ Stack: {stack}")
    return sum(stack)
##


def test__basic_calculator_2():
    tasks = [
        "3+2*2",      # 7
        " 3/2 ",      # 1
        " 3+5 / 2 ",  # 5
    ]
    for s in tasks:
        print("=============================================")
        print(f"Input: {s}")
        res = basic_calculator_2(s)
        print(f"Result: {res}")
##
