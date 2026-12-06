# lc0216__combination_sum_3.py
# Find all valid combinations of k numbers that sum up to n such that the following conditions are true:
#    Only numbers 1 through 9 are used.
#    Each number is used at most once.
# Return a list of all possible valid combinations. The list must not contain the same combination twice, and the combinations may be returned in any order.

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0216__combination_sum_3 import *

# RELOAD:
# import importlib;    import lc0216__combination_sum_3;  importlib.reload(lc0216__combination_sum_3);  from lc0216__combination_sum_3 import *

# The idea: for each number [1..9] in ascending order recursively try combinations with- and without this number.
# See: https://algo.monster/liteproblems/216


def combination_sum_3(k: int, n: int) -> list[list[int]]:
    def combination_sum_recurse(startNum: int, remainingSum: int) -> None:
        nonlocal currentCombo  # currently built combination as list of numbers
        nonlocal result
        # check base cases
        if ( remainingSum == 0 ):
            if ( len(currentCombo) == k ):  # valid combination found
                result.append(currentCombo[:])  # add copy of currentCombo
            return
        if ( (len(currentCombo) > k) or (startNum > 9) or \
             (startNum > remainingSum) or (remainingSum < 0) ):
            return
        
        # try combinations with 'startNum' included
        currentCombo.append(startNum)
        combination_sum_recurse(startNum+1, remainingSum-startNum)
        # try combinations with 'startNum' excluded
        currentCombo.pop()  # remove 'startNum' from 'currentCombo'
        combination_sum_recurse(startNum+1, remainingSum)
        return
    ##
    
    currentCombo = []
    result = []
    combination_sum_recurse(1, n)
    return result
##


def test__combination_sum_3():
    tasks = [
        [3, 7],    # [[1,2,4]]
        [3, 9],    # [[1,2,6],[1,3,5],[2,3,4]]
        [4, 1],    # []
    ]
    for  k, n  in tasks:
        print("=========================================")
        print(f"Input: k={k}, n={n}")
        res = combination_sum_3(k, n)
        print(f"Result: {res}")
##

        
