class Solution:
    def rob(self, nums: List[int]) -> int:
        cache = []
        if len(nums) == 1:
            return nums[0]
        elif len(nums) == 2:
            return max(nums)
        elif len(nums) == 3:
            return(max(nums[0] + nums[2], nums[1]))
        cache.append(self.rob([nums[0]]))
        cache.append(self.rob(nums[:1]))
        cache.append(self.rob(nums[:2]))
        for i in range(2, len(nums)):
            cache.append(max(nums[i] + cache[-2], cache[-1]))
        return cache[-1]