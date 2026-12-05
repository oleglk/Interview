# lc0215__kth_largest_element_in_an_array.py
# Given an integer array nums and an integer k, return the kth largest element in the array.
# Note that it is the kth largest element in the sorted order, not the kth distinct element.

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0215__kth_largest_element_in_an_array import *

# RELOAD:
# import importlib;    import lc0215__kth_largest_element_in_an_array;  importlib.reload(lc0215__kth_largest_element_in_an_array);  from lc0215__kth_largest_element_in_an_array import *

# The idea: scan the array, maintain min-heap with already seen values. After each addition to min-heap, if size > k, extract the min element. In the end kth largest element is on the top of the min-heap.
# See: https://www.geeksforgeeks.org/dsa/kth-largest-element-in-an-array/


import heapq

def kth_largest_element_in_an_array(nums:list[int], k:int) -> int:
    heap = []
    if ( len(nums) < k ):
        return None
    for val in nums:
        heapq.heappush(heap, val)
        if ( len(heap) > k ):
            heapq.heappop(heap)  # extract the smallest element seen so far
    # now 'heap' contains k largest elements
    return heap[0]
##


def test__kth_largest_element_in_an_array():
    tasks = [
        [[3,2,1,5,6,4], 2],        # 5
        [[3,2,3,1,2,4,5,5,6], 4],  # 4
    ]
    for  nums, k  in tasks:
        print("==============================")
        print(f"Input: {nums}, {k}")
        res = kth_largest_element_in_an_array(nums, k)
        print(f"Result: {res}")
##
