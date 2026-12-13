# lc0223__rectangle_area.py
# Given the coordinates of two rectilinear rectangles in a 2D plane, return the total area covered by the two rectangles.
# The first rectangle is defined by its bottom-left corner (ax1, ay1) and its top-right corner (ax2, ay2).
# The second rectangle is defined by its bottom-left corner (bx1, by1) and its top-right corner (bx2, by2).

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0223__rectangle_area import *

# RELOAD:
# import importlib;    import lc0223__rectangle_area;  importlib.reload(lc0223__rectangle_area);  from lc0223__rectangle_area import *

# The idea: the common area == sum of each rectangle areas - overlap area.
# See: https://www.jointaro.com/interviews/questions/rectangle-area/


def rectangle_area(xBottomLeft1: int, yBottomLeft1: int, \
                   xTopRight1: int, yTopRight1: int,     \
                   xBottomLeft2: int, yBottomLeft2: int, \
                   xTopRight2: int, yTopRight2: int) -> int:
    area1 = (xTopRight1 - xBottomLeft1) * (yTopRight1 - yBottomLeft1)
    area2 = (xTopRight2 - xBottomLeft2) * (yTopRight2 - yBottomLeft2)
    
    xOverlapLeft   = max(xBottomLeft1, xBottomLeft2)
    xOverlapRight  = min(xTopRight1, xTopRight2)
    yOverlapBottom = max(yBottomLeft1, yBottomLeft2)
    yOverlapTop    = min(yTopRight1, yTopRight2)

    # check for overlap
    overlapArea = 0
    if ( (xOverlapRight > xOverlapLeft) and (yOverlapTop > yOverlapBottom) ):
        overlapArea = (xOverlapRight - xOverlapLeft) * \
            (yOverlapTop - yOverlapBottom)

    return area1 + area2 - overlapArea
##


def test__rectangle_area():
    tasks = [
        [-3,0, 3,4,  0,-1,  9,2],  # 45
        [2,-2, 2,2,  -2,-2, 2,2],  # 16
    ]
    for xBottomLeft1, yBottomLeft1, xTopRight1, yTopRight1,  \
        xBottomLeft2, yBottomLeft2, xTopRight2, yTopRight2   in tasks:
        print("=================================================")
        print(f"Input: {xBottomLeft1},{yBottomLeft1}, {xTopRight1},{yTopRight1},  {xBottomLeft2},{yBottomLeft2}, {xTopRight2},{yTopRight2}")
        res = rectangle_area(                                                \
                        xBottomLeft1, yBottomLeft1, xTopRight1, yTopRight1,  \
                        xBottomLeft2, yBottomLeft2, xTopRight2, yTopRight2)
        print(f"Result: {res}")
##
