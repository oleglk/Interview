# lc0218__skyline_problem.py
# A city's skyline is the outer contour of the silhouette formed by all the buildings in that city when viewed from a distance. Given the locations and heights of all the buildings, return the skyline formed by these buildings collectively.
# The geometric information of each building is given in the array buildings where buildings[i] = [left[i], right[i], height[i]]:
#    left[i] is the x coordinate of the left edge of the ith building.
#    right[i] is the x coordinate of the right edge of the ith building.
#    height[i] is the height of the ith building.
# You may assume all buildings are perfect rectangles grounded on an absolutely flat surface at height 0.
# The skyline should be represented as a list of "key points" sorted by their x-coordinate in the form [[x1,y1],[x2,y2],...]. Each key point is the left endpoint of some horizontal segment in the skyline except the last point in the list, which always has a y-coordinate 0 and is used to mark the skyline's termination where the rightmost building ends. Any ground between the leftmost and rightmost buildings should be part of the skyline's contour.
# Note: There must be no consecutive horizontal lines of equal height in the output skyline.

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0218__skyline_problem import *

# RELOAD:
# import importlib;    import lc0218__skyline_problem;  importlib.reload(lc0218__skyline_problem);  from lc0218__skyline_problem import *

# The idea - naive solution: retrieve height-change points - start- and end coordinates of the buildings. At each height-change point find the tallest building. If height of such tallest building differs from previous max-height, add new record to the result.
# See: https://www.geeksforgeeks.org/dsa/the-skyline-problem-using-divide-and-conquer-algorithm/


def skyline_problem(buildings: list[list[int]]) -> list[list[int]]:
    # collect height-change points
    changePoints = []
    for b in buildings:
        changePoints.append(b[0])  # add building start
        changePoints.append(b[1])  # add building end
    changePoints.sort()
        
    # at each height-change point find the max height; update result if needed
    skyline: list[list[int]] = []  # for the resulting list of [x, h]
    prevH = 0
    for pointX in changePoints:
        maxH = 0
        for  x1, x2, h  in buildings:
            if ( x1 <= pointX < x2 ):  # the building crosses the current point
                maxH = max(maxH, h)
        if ( (maxH != prevH) or (len(skyline) == 0) ):
            skyline.append([pointX, maxH])
            prevH = maxH
    # no need to mark the end, since no building crosses last point => maxH = 0
    
    return skyline
##


def test__skyline_problem():
    tasks = [
        [[2,9,10],[3,7,15],[5,12,12],[15,20,10],[19,24,8]],  \
        # [[2,10],[3,15],[7,12],[12,0],[15,10],[20,8],[24,0]]
        [[0,2,3],[2,5,3]],  \
        # [[0,3],[5,0]]
    ]
    for buildings in tasks:
        print("=====================================")
        print(f"Input: {buildings}")
        res = skyline_problem(buildings)
        print(f"Result: {res}")
##
