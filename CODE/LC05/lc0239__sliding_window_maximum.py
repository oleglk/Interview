# lc0239__sliding_window_maximum.py
# You are given an array of integers nums, there is a sliding window of size k which is moving from the very left of the array to the very right. You can only see the k numbers in the window. Each time the sliding window moves right by one position.
# Return the array of max values for all sliding windows.

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0239__sliding_window_maximum import *

# RELOAD:
# import importlib;    import lc0239__sliding_window_maximum;  importlib.reload(lc0239__sliding_window_maximum);  from lc0239__sliding_window_maximum import *

# The idea: maintain max-heap of (element, index) - add to it element entering window, remove all elements that left window, take the window-maximum from it.
# See: https://algo.monster/liteproblems/239


import heapq

def sliding_window_maximum(nums: list[int], k: int) -> list[int]:
    if ( len(nums) <= k ):
        return max(nums)
    # init the heap with k-1 elements (invert signs to simulate max-heap)
    heap = [(-x, i) for i, x in enumerate(nums[0 : k-1])]
    heapq.heapify(heap)

    result = []
    for i in range(k-1, len(nums)):
        # add right element to the window and to the heap
        heapq.heappush(heap, (-nums[i], i))
        # if retired-from-window elements appear at heap-top, remove them
        while ( heap[0][1] <= i-k ):
            heapq.heappop(heap)
        # take the in-window max element without removing it
        result.append(-heap[0][0])
    return result
##

                       
def test__sliding_window_maximum():
    tasks = [
        [[1,3,-1,-3,5,3,6,7], 3],  # [3,3,5,5,6,7]
        [[1], 1],                  # [1]
    ]
    for  nums, k  in tasks:
        print("=================================")
        print(f"Input: {nums}, k={k}");
        res = sliding_window_maximum(nums, k)
        print(f"Result: {res}")
##
