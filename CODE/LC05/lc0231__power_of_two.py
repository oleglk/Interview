# lc0231__power_of_two.py
# Given an integer n, return true if it is a power of two. Otherwise, return false.
# An integer n is a power of two, if there exists an integer x such that n == 2^x.

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0231__power_of_two import *

# RELOAD:
# import importlib;    import lc0231__power_of_two;  importlib.reload(lc0231__power_of_two);  from lc0231__power_of_two import *


# The idea: positive powers of 2 have only single bit set. (n-1) reverses bits to the right of this '1' into '1's and the previously set bit to '0'. n & (n-1) == 0.
# See: https://algo.monster/liteproblems/231


def power_of_two(n: int) -> bool:
    return (n > 0) and (n & (n-1) == 0)
##


def test__power_of_two():
    tasks = [
        0,  # False
        1,  # True
        2,  # True
        3,  # False
        4,  # True
        5,  # False
        6,  # False
    ]
    for n in tasks:
        print("====================================")
        print(f"Input: {n}")
        res = power_of_two(n)
        print(f"Result: {res}")
##

