class Solution:
    def rob(self, nums: List[int]) -> int:
        def robbery(nums):
            cache = []
            if len(nums) == 1:
                return nums[0]
            elif len(nums) == 2:
                return max(nums)
            elif len(nums) == 3:
                return max(nums[0] + nums[2], nums[1])
            cache.append(robbery(nums[:1]))
            cache.append(robbery(nums[:2]))
            for i in range(2, len(nums)):
                cache.append(max(nums[i] + cache[-2], cache[-1]))
            return cache[-1]
        if len(nums) == 1:
            return nums[0]
        else:
            return max(robbery(nums[1:]), robbery(nums[:len(nums) -1]))