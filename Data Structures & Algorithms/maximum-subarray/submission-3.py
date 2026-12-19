class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        sums = nums[0]
        maxm = nums[0]
        for i in range(1, len(nums)):
            sums = max(sums + nums[i], nums[i])
            maxm = max(maxm,sums)
        return maxm