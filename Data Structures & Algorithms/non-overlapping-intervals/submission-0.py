class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        ans = 0
        prevend = intervals[0][1]
        for i in range(1, len(intervals)):
            if intervals[i][0] >= prevend:
                prevend = intervals[i][1]
            elif intervals[i][0] < prevend:
                prevend = min(intervals[i][1], prevend)
                ans += 1
        return ans