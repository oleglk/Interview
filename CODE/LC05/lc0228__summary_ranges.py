# lc0228__summary_ranges.py
# You are given a sorted unique integer array nums.
# A range [a,b] is the set of all integers from a to b (inclusive).
# Return the smallest sorted list of ranges that cover all the numbers in the array exactly. That is, each element of nums is covered by exactly one of the ranges, and there is no integer x such that x is in one of the ranges but not in nums.
# Each range [a,b] in the list should be output as:
#    "a->b" if a != b
#    "a" if a == b

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0228__summary_ranges import *

# RELOAD:
# import importlib;    import lc0228__summary_ranges;  importlib.reload(lc0228__summary_ranges);  from lc0228__summary_ranges import *

# The idea: traverse the array and start new range whenever nums[i+1] != nums[i] + 1.
# See: https://algomap.io/problems/summary-ranges


def summary_ranges(nums: list[int]) -> list[str]:
    res = []
    rangeStart = 0
    i = 0
    n = len(nums)
    while ( i < n ):
        rangeStart = nums[i]
        # collect one range
        while ( (i < n-1) and (nums[i+1] == nums[i] + 1) ):
            i += 1
        # range ends at #i
        if ( nums[i] > rangeStart ):
            res.append(f"{rangeStart}->{nums[i]}")
        else:
            res.append(f"{rangeStart}")

        i += 1  # go to the next range

    return res
##


def test__summary_ranges():
    tasks = [
        [0,1,2,4,5,7],    # ["0->2","4->5","7"]
        [0,2,3,4,6,8,9],  # ["0","2->4","6","8->9"]
    ]
    for nums in tasks:
        print("=====================================")
        print(f"Input: {nums}")
        res = summary_ranges(nums)
        print(f"Result: {res}")
##

