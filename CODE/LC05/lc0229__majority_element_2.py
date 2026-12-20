# lc0229__majority_element_2.py
# Given an integer array of size n, find all elements that appear more than floor(n / 3) times.

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0229__majority_element_2 import *

# RELOAD:
# import importlib;    import lc0229__majority_element_2;  importlib.reload(lc0229__majority_element_2);  from lc0229__majority_element_2 import *

# The idea. There could be <=2 such majority elements. Majority vote principle: when votes for majority element are paired up with other votes and eliminate each other, some count must remain to the majority element. Find candidate(s) using majority vote, then verify that count > floor(n/3).
# Majority vote algorithm: pick 2 candidates; traverse arr; if current vote matches a candidate, increment its count, otherwise if candidate with count==0 exists, replace candidate with the vote and set count=1; otherwise decrement counts of both candidates (elimination).
# See: https://algo.monster/liteproblems/229


def majority_element_2(arr: list[int]) -> list[int]:
    candidate1 = 0;  count1 = 0
    candidate2 = 1;  count2 = 0
    # perform majority voting to find candidates
    for num in arr:
        if ( num == candidate1 ):
            count1 += 1
        elif ( num == candidate2 ):
            count2 += 1
        elif ( count1 == 0 ):
            candidate1 = num
            count1 = 1
        elif ( count2 == 0 ):
            candidate2 = num
            count2 = 1
        else:
            count1 -= 1
            count2 -= 1

    # check the count(s)
    res = []
    targetCnt = len(arr) // 3
    if ( arr.count(candidate1) > targetCnt ):
        res.append(candidate1)
    if ( arr.count(candidate2) > targetCnt ):
        res.append(candidate2)
    return res
##

    
def test__majority_element_2():
    tasks = [
        [3,2,3],  # 3
        [1],      # 1
        [1,2],    # 1,2
    ]
    for arr in tasks:
        print("========================================")
        print(f"Input: {arr}")
        res = majority_element_2(arr)
        print(f"Result: {res}")
##
