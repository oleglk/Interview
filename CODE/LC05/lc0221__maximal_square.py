# CODE/LC05/lc0221__maximal_square.py
# Given an m x n binary matrix filled with 0's and 1's, find the largest square containing only 1's and return its area.

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0221__maximal_square import *

# RELOAD:
# import importlib;    import lc0221__maximal_square;  importlib.reload(lc0221__maximal_square);  from lc0221__maximal_square import *

# The idea: use DP on the largest rectangle achievable with given bottom-right corner. DP array wil have extra row and column - #0 - for padding, thus matrix[i][j] corresponds to DP[i+1][j+1]. If matrix[i][j] == 1, DP[i+1][j+1] = 1 + min(DP[i][j+1], DP[i+1][j], DP[i][j]). If matrix[i][j] == 0, DP[i+1][j+1] = 0. The answer is the max value in DP array.
# See: https://www.hellointerview.com/learn/code/dynamic-programming/maximal-square
# and: https://algo.monster/liteproblems/221


def maximal_square(matrix: list[list[int]]) -> int:
    nRows = len(matrix)
    if ( nRows == 0 ): return 0
    nCols = len(matrix[0])
    if ( nCols == 0 ): return 0
    DP = [[0] * (nCols+1) for _ in range(nRows+1)]

    maxSide = 0
    for i in range(0, nRows):
        for j in range(0, nCols):
            if ( matrix[i][j] == '1' ):
                DP[i+1][j+1] = 1 + min(DP[i][j+1], DP[i+1][j], DP[i][j])
                maxSide = max(maxSide, DP[i+1][j+1])

    return maxSide*maxSide
##


def test__maximal_square():
    tasks = [
        [["1","0","1","0","0"],["1","0","1","1","1"],["1","1","1","1","1"],["1","0","0","1","0"]],                       # 4
        [["0","1"],["1","0"]],  # 1
        [["0"]],                # 0
    ]
    for matrix in tasks:
        print("========================================")
        print(f"Input: {matrix}")
        res = maximal_square(matrix)
        print(f"Result: {res}")
##

                
