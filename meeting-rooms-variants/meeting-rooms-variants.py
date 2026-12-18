# Meeting Rooms / Interval Scheduling Variants
# https://trueinterview.io/questions/meeting-rooms-variants
# Python 3, 505 ms. Accepted on TrueInterview.

#region Provided setup - imports and helper types, no changes needed
from __future__ import annotations
import sys, math, string, re, random, json, collections, heapq, bisect, functools, itertools, operator
from typing import *
from collections import *
from heapq import *
from bisect import *
from functools import *
from itertools import *
#endregion
class Interval:
    def __init__(self, time, op):
        self.time = time
        self.op = op

class Solution:
    def minMeetingRooms(self, intervals: List[List[int]]) -> int:
        if not intervals:
            return 0
        inter_list = []
        for entry in intervals:
            inter_list.append(Interval(entry[0], 1))
            inter_list.append(Interval(entry[1], -1))
        # case 1,10, 10, 12, need 1, if tight, need -1 firstly
        inter_list.sort(key = lambda x : (x.time, x.op))
        max_count = 0
        count = 0
        for item in inter_list:
            count += item.op
            max_count = max(count, max_count)
        
        return max_count
#region Provided code - reads the input and prints your answer, no changes needed
def _main():
    tok = sys.stdin.read().split()
    if not tok:
        sys.stdout.write("0\n")
        sys.stdout.flush()
        return
    n = max(int(tok[0]), 0)
    vals = list(map(int, tok[1:1 + 2 * n]))
    intervals = [[vals[2 * i], vals[2 * i + 1]] for i in range(len(vals) // 2)]
    sys.stdout.write(str(Solution().minMeetingRooms(intervals)) + "\n")
    sys.stdout.flush()


_main()
#endregion
