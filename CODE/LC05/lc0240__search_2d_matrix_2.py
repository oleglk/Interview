# lc0240__search_2d_matrix_2.py
# Write an efficient algorithm that searches for a value target in an m x n integer matrix matrix. This matrix has the following properties:
#    Integers in each row are sorted in ascending from left to right.
#    Integers in each column are sorted in ascending from top to bottom.

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0240__search_2d_matrix_2 import *

# RELOAD:
# import importlib;    import lc0240__search_2d_matrix_2;  importlib.reload(CODE/LC05/lc0240__search_2d_matrix_2);  from lc0240__search_2d_matrix_2 import *

# The idea: start from top-right corner, and:
# - if element == target, return True
# - otherwise if element < target,  move one row down
# - otherwise   (element > target), move one column left
# - if reached out of bounds, return False
# See: https://www.jointaro.com/interviews/questions/search-a-2d-matrix-ii/


def search_2d_matrix_2(matrix: list[list[int]], target: int) -> bool:
    if ( (matrix is None) or (matrix[0] is None) ):
        return False
    m = len(matrix)
    n = len(matrix[0])
    row = 0
    col = n - 1
    while ( (row < m) and (col > -1) ):
        el = matrix[row][col]
        if ( el == target ):
            return True  # target found
        elif ( el < target ):
            row += 1
        else:  # el > target
            col -= 1
    return False  # out of bounds and target not found
##


def test__search_2d_matrix_2():
    matrix = [[1,4,7,11,15],[2,5,8,12,19],[3,6,9,16,22],[10,13,14,17,24],[18,21,23,26,30]]
    tasks = [
        5,  # True
        20, # False
    ]
    for target in tasks:
        print("===============================================")
        print(f"Target: {target}")
        res = search_2d_matrix_2(matrix, target)
        print(f"Result: {res}")
##
