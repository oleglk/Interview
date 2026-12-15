# lc0224__basic_calculator.py
# Given a string s representing a valid expression, implement a basic calculator to evaluate it, and return the result of the evaluation.
# Constraints:
#   1 <= s.length <= 3 * 105
#   s consists of digits, '+', '-', '(', ')', and ' '.
#   s represents a valid expression.
#   '+' is not used as a unary operation (i.e., "+1" and "+(2 + 3)" is invalid).
#   '-' could be used as a unary operation (i.e., "-1" and "-(2 + 3)" is valid).
#   There will be no two consecutive operators in the input.
#   Every number and running calculation will fit in a signed 32-bit integer.

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0224__basic_calculator import *

# RELOAD:
# import importlib;    import lc0224__basic_calculator;  importlib.reload(lc0224__basic_calculator);  from lc0224__basic_calculator import *

# The idea: read character by character and react on each.
# Maintain current result, current sign, and stack for parenthisis
# - If digit, collect the whole number, then perform calc.
# - If + or -, store the current sign.
# - If (, push current result and current sign, then reset them to 0, +.
# - If ), pop current result and current sign, then perform calc.
# See: https://algo.monster/liteproblems/224


def basic_calculator(s: str) -> int:
    stack = []
    idx = 0
    currResult = 0
    currSign = 1
    n = len(s)
    if ( n == 0 ):
        return 0

    while ( idx < n ):
        ch = s[idx]
        if ( ch.isdigit() ):
            # collect the whole number, then perform calc
            currDigitIdx = idx
            number = 0
            while ( (currDigitIdx < n) and s[currDigitIdx].isdigit() ):
                number = number*10 + int(s[currDigitIdx])
                currDigitIdx += 1
            #print(f"@@ At {number}: currResult={currResult}, currSign={currSign}, number={number}")
            currResult += currSign * number
            idx = currDigitIdx - 1  # prepare for one-increment of idx

        elif ( ch == '+' ):
            # store the current sign
            currSign = 1

        elif ( ch == '-' ):
            # store the current sign
            currSign *= -1  # try to support unary '-' too

        elif ( ch == '(' ):
            # push current result and current sign, then reset them to 0, +
            stack.append(currResult)
            stack.append(currSign)
            currResult = 0  # for result inside ()
            currSign = 1    # for sign inside ()
            
        elif ( ch == ')' ):
            # pop current result and current sign, then perform calc
            prevSign = stack.pop()
            prevResult = stack.pop()
            currResult = prevResult + prevSign * currResult
            #print(f"@@ At ):  prevResult={prevResult}, prevSign={prevSign}, currResult={currResult}")

        # space is ignored

        idx += 1

    return currResult
##


def test__basic_calculator():
    tasks = [
        "1 + 1",               # 2
        " 2-1 + 2 ",           # 3
        "(1+(4+5+2)-3)+(6+8)", # 23
        "1 + 5 - -1",          # 7
    ]
    for s in tasks:
        print("=========================================")
        print(f"Input: {s}")
        res = basic_calculator(s)
        print(f"Result: {res}")
##
