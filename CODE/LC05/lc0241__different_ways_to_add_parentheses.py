# lc0241__different_ways_to_add_parentheses.py
# Given a string expression of numbers and operators, return all possible results from computing all the different possible ways to group numbers and operators. You may return the answer in any order.
# 1 <= expression.length <= 20
# expression consists of digits and the operator '+', '-', and '*'.
# All the integer values in the input expression are in the range [0, 99].
# The integer values in the input expression do not have a leading '-' or '+' denoting the sign.

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0241__different_ways_to_add_parentheses import *

# RELOAD:
# import importlib;    import lc0241__different_ways_to_add_parentheses;  importlib.reload(lc0241__different_ways_to_add_parentheses);  from lc0241__different_ways_to_add_parentheses import *


# The idea: break expression into two on the last operator to evaluate; recurse into left- and right parts.
# See: https://algo.monster/liteproblems/241

from functools import cache

@cache
def compute_ways(expr: str) -> list[int]:
    res = []
    if ( expr.isdigit() ):  # base case; works for multi-digit numbers too
        return [int(expr)]
    
    for  i, ch  in enumerate(expr):
        if ( ch in "+-*" ):  # try this operator as the last to evaluate
            # recurse into left- and right parts
            leftRes = compute_ways(expr[:i])
            rightRes = compute_ways(expr[i+1:])
            
            # combine left- and right results
            for a in leftRes:
                for b in rightRes:
                    if ( ch == '+' ):
                        res.append(a + b)
                    elif ( ch == '-' ):
                        res.append(a - b)
                    elif ( ch == '*' ):
                        res.append(a * b)

    return res
##


def test__compute_ways():
    tasks = [
        "2-1-1",    # [0,2]
        "2*3-4*5",  # [-34,-14,-10,-10,10]
    ]

    for expr in tasks:
        print("=======================================")
        print(f"Input: {expr}")
        res = compute_ways(expr)
        print(f"Result: {res}")
##
