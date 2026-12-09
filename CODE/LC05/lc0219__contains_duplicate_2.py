# lc0219__contains_duplicate_2.py
# Given an integer array nums and an integer k, return true if there are two distinct indices i and j in the array such that nums[i] == nums[j] and abs(i - j) <= k.

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0219__contains_duplicate_2 import *

# RELOAD:
# import importlib;    import lc0219__contains_duplicate_2;  importlib.reload(lc0219__contains_duplicate_2);  from lc0219__contains_duplicate_2 import *

# The idea: maintain dict of {val : pos} to quickly lookup whether val appeared and where. It's OK to override earlier appearances, since we are interested in the rightmost one.
# See: https://www.jointaro.com/interviews/questions/contains-duplicate-ii/


def contains_duplicate_2(nums: list[int], k: int) -> bool:
    seen = {}
    for  pos, val  in enumerate(nums):
        if ( (val in seen) and ((pos - seen[val]) <= k) ):
            return True
        seen[val] = pos
    return False
##


def test__contains_duplicate_2():
    tasks = [
        [[1,2,3,1], 3],      # True
        [[1,0,1,1], 1],      # True
        [[1,2,3,1,2,3], 2],  # False
    ]
    for  nums, k  in tasks:
        print("=======================================")
        print(f"Input: {nums}, {k}")
        res = contains_duplicate_2(nums, k)
        print(f"Result: {res}")
##
