# lc0220__contains_duplicate_3.py
# You are given an integer array nums and two integers indexDiff and valueDiff.
# Find a pair of indices (i, j) such that:
#    i != j,
#    abs(i - j) <= indexDiff.
#    abs(nums[i] - nums[j]) <= valueDiff, and
# Return true if such pair exists or false otherwise.

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0220__contains_duplicate_3 import *

# RELOAD:
# import importlib;    import lc0220__contains_duplicate_3;  importlib.reload(lc0220__contains_duplicate_3);  from lc0220__contains_duplicate_3 import *

# The idea: maintain sliding window of size indexDiff+1 in the form of SortedSet. Use .bisect_left() to find position of/for (val - valueDiff) in the set. If value in this position <= (val + valueDiff), return True.
# See: https://algo.monster/liteproblems/220

from sortedcontainers import SortedSet

def contains_duplicate_3(nums: list[int], indexDiff: int, valueDiff: int) -> bool:
    sortedWindow = SortedSet()  # for the sliding window

    for currIdx, currVal in enumerate(nums):
        # find position of/for (currVal - valueDiff) in the window set
        # the value in the found position is >= (currVal - valueDiff)
        lowerBoundIdx = sortedWindow.bisect_left(currVal - valueDiff)
        #print(f"@@ lowerBoundIdx={lowerBoundIdx} for {currVal} at #{currIdx}")
        if ( (lowerBoundIdx < len(sortedWindow)) and \
             (sortedWindow[lowerBoundIdx] <= (currVal + valueDiff)) ):
            return True

        # slide the window rightwards
        sortedWindow.add(currVal)
        if ( currIdx >= indexDiff ):  # window is full, delete leftmost element
            sortedWindow.remove(nums[currIdx - indexDiff])
            # check index math: if currIdx == indexDiff, removing [0]
            # BUT: window size appears to be indexDiff instead of indexDiff+1 !!!

    return False
##


def test__contains_duplicate_3():
    tasks = [ # nums, indexDiff, valueDiff
        [[1,2,3,1], 3, 0],        # True
        [[1,5,9,1,5,9], 2, 3],    # False
    ]
    for  nums, indexDiff, valueDiff  in tasks:
        print("=========================================")
        print(f"Input: {nums}, indexDiff={indexDiff}, valueDiff={valueDiff}")
        res = contains_duplicate_3(nums, indexDiff, valueDiff)
        print(f"Result: {res}")
##
