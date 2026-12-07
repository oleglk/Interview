# lc0217__contains_duplicate.py
# Given an integer array nums, return true if any value appears at least twice in the array, and return false if every element is distinct.

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0217__contains_duplicate import *

# RELOAD:
# import importlib;    import lc0217__contains_duplicate;  importlib.reload(lc0217__contains_duplicate);  from lc0217__contains_duplicate import *

# The idea: traverse the array and store already seen numbers in a set.


def contains_duplicate(nums: list[int]) -> bool:
    seen = set([])
    for val in nums:
        if ( val in seen ):
            return True
        seen.add(val)
    return False
##


def test__contains_duplicate():
    tasks = [
        [1,2,3,1],             # True
        [1,2,3,4],             # False
        [1,1,1,3,3,4,3,2,4,2], # True
    ]
    for nums in tasks:
        print("============================================")
        print(f"Input: {nums}")
        res = contains_duplicate(nums)
        print(f"Result: {res}")
##

            
