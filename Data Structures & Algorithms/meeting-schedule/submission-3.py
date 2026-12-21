"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals_lst = []
        for i in intervals:
            intervals_lst.append([i.start, i.end])
        intervals_lst.sort()
        if len(intervals_lst) == 0:
            return True
        first = intervals_lst[0]
        ans = 1
        for i in range(1, len(intervals_lst)):
            if intervals_lst[i][0] < first[1]:
                ans = 0
            first = intervals_lst[i]
        return bool(ans)