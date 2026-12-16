class Solution:
    def climbStairs(self, n: int) -> int:
        cache = [0,1,2]
        if n == 0:
            return 0
        if n == 1:
            return 1
        if n == 2:
            return 2
        else:
            for i in range(2, n):
                cache.append(cache[-1] + cache[-2])
            return cache[-1]