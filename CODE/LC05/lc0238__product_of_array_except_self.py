# lc0238__product_of_array_except_self.py
# Given an integer array nums, return an array answer such that answer[i] is equal to the product of all the elements of nums except nums[i].

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0238__product_of_array_except_self import *

# RELOAD:
# import importlib;    import lc0238__product_of_array_except_self;  importlib.reload(lc0238__product_of_array_except_self);  from lc0238__product_of_array_except_self import *

# The idea: precompute prefix-product- and suffix-product arrays - products of all elements before/after #i.
# See: https://www.geeksforgeeks.org/dsa/a-product-array-puzzle/


def product_of_array_except_self(nums: list[int]) -> list[int]:
    n = len(nums)
    prefixProduct = [1] * n
    suffixProduct = [1] * n
    for i in range(1, n, 1):
        prefixProduct[i] = prefixProduct[i-1] * nums[i-1]
    for j in range(n-2, -1, -1):
        suffixProduct[j] = suffixProduct[j+1] * nums[j+1]

    productX = [1] * n
    for k in range(0, n):
        productX[k] = prefixProduct[k] * suffixProduct[k]
    return productX
##


def test__product_of_array_except_self():
    tasks = [
        [1,2,3,4],     # [24,12,8,6]
        [-1,1,0,-3,3], # [0,0,9,0,0]
    ]
    for nums in tasks:
        print("========================================")
        print(f"Input: {nums}")
        res = product_of_array_except_self(nums)
        print(f"Result: {res}")
##
