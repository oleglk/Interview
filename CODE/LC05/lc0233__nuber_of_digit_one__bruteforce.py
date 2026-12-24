# lc0233__nuber_of_digit_one__bruteforce.py
# Given an integer n, count the total number of digit 1 appearing in all non-negative integers less than or equal to n.

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0233__nuber_of_digit_one__bruteforce import *

# RELOAD:
# import importlib;    import lc0233__nuber_of_digit_one__bruteforce;  importlib.reload(lc0233__nuber_of_digit_one__bruteforce);  from lc0233__nuber_of_digit_one__bruteforce import *

# The idea: brute-force - pick all numbers <= n and count digits '1' in them.
# See: https://algomaster.io/learn/dsa/number-of-digit-one


def nuber_of_digit_one__bruteforce(n: int) -> int:
    cnt = 0
    for i in range(1, n+1):
        # count 1-s in 'i'
        v = i
        while ( v > 0 ):
            if ( v % 10 ) == 1:
                cnt += 1
            v //= 10
    return cnt
##


def test__nuber_of_digit_one__bruteforce():
    tasks = [
        13,  # 6
        0,   # 0
        1,   # 1
    ]
    for n in tasks:
        print("================================")
        print(f"Input: {n}")
        res = nuber_of_digit_one__bruteforce(n)
        print(f"Result: {res}")
##

