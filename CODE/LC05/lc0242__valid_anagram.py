# lc0242__valid_anagram.py
# Given two strings s and t, return true if t is an anagram of s, and false otherwise.

# # LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0242__valid_anagram import *

# RELOAD:
# import importlib;    import lc0242__valid_anagram;  importlib.reload(lc0242__valid_anagram);  from lc0242__valid_anagram import *

# The idea: count occurences of chars in s in a dict, then decrement counts by 1 upon occurences of chars in t. In the end all counts are 0 for anagram.
# See: https://www.geeksforgeeks.org/dsa/check-whether-two-strings-are-anagram-of-each-other/


def valid_anagram(s: str, t: str) -> bool:
    # count occurences of chars in s
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    # decrement counts by 1 upon occurences of chars in t
    for ch in t:
        freq[ch] = freq.get(ch, 0) - 1
    # check if all counts ==0
    for cnt in freq.values():
        if ( cnt != 0 ):
            return False
    return True
##


def test__valid_anagram():
    tasks = [
        ["anagram", "nagaram"],   # True
        ["rat", "car"],           # False
    ]
    for  s, t  in tasks:
        print("=======================================")
        print(f"Input: {s},{t}")
        res = valid_anagram(s, t)
        print(f"Result: {res}")
##
