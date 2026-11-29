# lc0209__minimum_size_subarray_sum.py
# Given an array of positive integers nums and a positive integer target, return the minimal length of a subarray whose sum is greater than or equal to target. If there is no such subarray, return 0 instead.

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0209__minimum_size_subarray_sum import *

# RELOAD:
# import importlib;    import lc0209__minimum_size_subarray_sum;  importlib.reload(lc0209__minimum_size_subarray_sum);  from lc0209__minimum_size_subarray_sum import *

# The idea: sliding window: expand rightwards, contract from left until sum becomes < target; update min-size while sum >= target.
# See: https://www.geeksforgeeks.org/dsa/minimum-length-subarray-sum-greater-given-value/#expected-approach-using-two-pointers-on-time-and-o1-space


def minimum_size_subarray_sum(nums: list[int], target: int) -> int:
    sum = 0
    minSize = float('inf')
    left = right = 0
    n = len(nums)
    for right in range(0, n):  # expand window to the right
        sum += nums[right]
        while ( (sum >= target) and (left < n) ):
            minSize = min(minSize, right - left + 1)
            sum -= nums[left]
            left += 1          # contract window from the left
    if ( minSize == float('inf') ):
        return 0
    else:
        return minSize
##


def test__minimum_size_subarray_sum():
    tasks = [
        [[2,3,1,2,4,3], 7],      # 2
        [[1,4,4], 4],            # 1
        [[1,1,1,1,1,1,1,1], 11], # 0
    ]
    for  nums, target  in tasks:
        print("=============================================")
        print(f"Input: {nums}, {target}")
        res = minimum_size_subarray_sum(nums, target)
        print(f"Result: {res}")
##
