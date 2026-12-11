class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_level = 0
        left=0
        right=len(heights)-1
        while left<right:
            level = min(heights[left], heights[right])*(right - left)
            if level > max_level:
                max_level = level
            if heights[left] > heights[right]:
                right -= 1
            elif heights[left] <= heights[right]:
                left += 1
        return max_level