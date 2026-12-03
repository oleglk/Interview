# lc0213__house_robber_2.py
# You are a professional robber planning to rob houses along a street. Each house has a certain amount of money stashed. All houses at this place are arranged in a circle. That means the first house is the neighbor of the last one. Meanwhile, adjacent houses have a security system connected, and it will automatically contact the police if two adjacent houses were broken into on the same night.
# Given an integer array nums representing the amount of money of each house, return the maximum amount of money you can rob tonight without alerting the police.

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0213__house_robber_2 import *

# RELOAD:
# import importlib;    import lc0213__house_robber_2;  importlib.reload(lc0213__house_robber_2);  from lc0213__house_robber_2 import *


# The idea: solve for 2 lines - [0..n-1] and [1..n] then choose the max. In each linear solution use equation DP[i] = max(nums[i] + DP[i-2], DP[i-1]).
# See: https://www.jointaro.com/interviews/questions/house-robber-ii/


def house_robber_2(nums: list[int]) -> int:
    n = len(nums)
    if ( n == 0 ):
        return 0
    if ( n == 1 ):
        return nums[0]
    
    def rob_line(subNums: list[int]) -> int:
        sn = len(subNums)
        if ( sn == 0 ):
            return 0
        maxTillHouse = [0] * sn  # max to rob in [0..i] - DP array
        maxTillHouse[0] = subNums[0]
        if ( sn > 1 ):
            maxTillHouse[1] = max(subNums[0], subNums[1])
        for i in range(2, sn):
            maxTillHouse[i] = max(subNums[i] + maxTillHouse[i-2], \
                                  maxTillHouse[i-1])
        return maxTillHouse[sn - 1]
    ##

    max1 = rob_line(nums[0 : n-1])  # max excluding last house
    max2 = rob_line(nums[1 : n])    # max excluding first house
    return max(max1, max2)
##


def test__house_robber_2():
    tasks = [
        [2,3,2],         # 3
        [1,2,3,1],       # 4
        [1,2,3],         # 3
    ]
    for nums in tasks:
        print("==========================================")
        print(f"Input: {nums}")
        res = house_robber_2(nums)
        print(f"Result: {res}")
##
