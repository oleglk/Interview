# lc0214__shortest_palindrome.py
# You are given a string s. You can convert s to a palindrome by adding characters in front of it.
# Return the shortest palindrome you can find by performing this transformation.

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0214__shortest_palindrome import *

# RELOAD:
# import importlib;    import lc0214__shortest_palindrome;  importlib.reload(lc0214__shortest_palindrome);  from lc0214__shortest_palindrome import *

# The idea: check prefixes for being palindromes by comparing rolling forward-hash and backward-hash. When prefix stops being palindrome, prepend the remaining chars (non-palindrome suffix) in reversed order. Use modular arithmetics to prevent overflow.
# See: https://algo.monster/liteproblems/214


def shortest_palindrome(s: str) -> str:
    n = len(s)
    if ( n == 0 ):
        return ""
    if ( n == 1 ):
        return s
    BASE = 131       # Prime base for polynomial rolling hash
    MOD = 10**9 + 7  # Large prime modulus to prevent overflow

    hashFwd = 0  # for rolling forward hash value
    hashBwd = 0  # for rolling backward hash value
    basePwr = 1  # multiplier for backward hashing
    longestPalindromeEnd = 0  # for where non-palindrome suffix begins

    for i, ch in enumerate(s):
        chVal = ord(ch) - ord('a')
        hashFwd = (BASE * hashFwd + chVal) % MOD  # append char to fwd hash
        hashBwd = (basePwr * chVal + hashBwd) % MOD  # prepend char to bwd hash
        basePwr = (basePwr * BASE) % MOD

        if ( hashFwd == hashBwd ):  # palindrome prefix lasts till #i inclusive
            longestPalindromeEnd = i + 1  # speculatively
        # TODO: may be else break 

    if ( longestPalindromeEnd == n ):
        # print("The whole string is palindrome")
        return s  # entire string is palindrome

    # prepend non-palindrome suffix in reversed order
    suffix = s[longestPalindromeEnd:]
    return suffix[::-1] + s
##


def test__shortest_palindrome():
    tasks = [
        "aacecaaa",   # "aaacecaaa"
        "abcd",       # "dcbabcd"
    ]
    for s in tasks:
        print("===================================================")
        print(f"Input: {s}")
        res = shortest_palindrome(s)
        print(f"Result: {res}")
##
