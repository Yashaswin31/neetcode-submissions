class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        ans = []
        intervals.sort()
        ans.append(intervals[0])
        i = 1
        j = 0
        while i < len(intervals):
            if intervals[i][0] > ans[j][1]:
                ans.append(intervals[i])
                i += 1
                j += 1
            elif intervals[i][0] >= ans[j][0] and intervals[i][0] <= ans[j][1]:
                ans[j][1] = max(intervals[i][1], ans[j][1])
                i += 1
        return ans