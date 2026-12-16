class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = list(set(nums))
        s = set(nums)
        x = 1
        maxm = 0
        for i in nums:
            if i-1 not in s:
                while i + 1 in s:
                    x += 1
                    i += 1
                if x > maxm:
                    maxm = x
                x = 1
        return maxm