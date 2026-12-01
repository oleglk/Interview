# lc0210__course_schedule_2.py
# There are a total of numCourses courses you have to take, labeled from 0 to numCourses - 1. You are given an array prerequisites where prerequisites[i] = [ai, bi] indicates that you must take course bi first if you want to take course ai.
#     For example, the pair [0, 1], indicates that to take course 0 you have to first take course 1.
# Return the ordering of courses you should take to finish all courses. If there are many valid answers, return any of them. If it is impossible to/ finish all courses, return an empty array.

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0210__course_schedule_2 import *

# RELOAD:
# import importlib;    import lc0210__course_schedule_2;  importlib.reload(lc0210__course_schedule_2);  from lc0210__course_schedule_2 import *

# The idea: topological sort. Represent schedule as a graph (adjacency lists). Put nodes with in-degree=0 into a queue; upon extraction from queue decrement in-degree of node's neighbors and add the extracted node to the schedule. In the end return the schedule if its size equals number of courses, otherwise return empty list.
# See: https://www.hellointerview.com/learn/code/graphs/course-schedule and modify for building and returning the schedule.

from collections import deque, defaultdict

def course_schedule_2(numCourses: int, prerequisites: list[int]) -> bool:
    if ( numCourses == 0 ):
        return []
    if ( numCourses == 1 ):
        return [0]

    # build adjacency graph and inDegree array
    graph = defaultdict(list)
    inDegree = [0] * numCourses
    for  dst, src  in prerequisites:
        graph[src].append(dst)
        inDegree[dst] += 1

    # init the queue of resolved courses and the schedule
    queue = deque([c for c in range(0, numCourses) if (inDegree[c] == 0)])
    schedule = []  # will hold the answer

    # process resolved courses
    while queue:
        course = queue.popleft()
        schedule.append(course)
        # update and check in-degrees of dependent courses
        for dst in graph[course]:
            inDegree[dst] -= 1
            if ( inDegree[dst] == 0 ):  # 'dst' course became resolved
                queue.append(dst)

    # check if all resolved
    if ( len(schedule) == numCourses ):
        return schedule
    else:
        return []
##


def test__course_schedule_2():
    tasks = [
        [2, [[1,0]]],                    # 0,1
        [4, [[1,0],[2,0],[3,1],[3,2]]],  # 0,2,1,3 or 0,1,2,3
        [1, []],                         # [0]
    ]
    for  numCourses, prerequisites  in tasks:
        print("====================================================")
        print(f"Input: {numCourses}, {prerequisites}")
        res = course_schedule_2(numCourses, prerequisites)
        print(f"Result: {res}")
##
