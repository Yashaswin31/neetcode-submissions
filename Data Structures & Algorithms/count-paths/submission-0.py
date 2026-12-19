class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        a = 1
        b = 1
        c = 1
        for i in range(1,m):
            a *= i
        for j in range(1,n):
            b *= j
        for k in range(1, m+n-1):
            c *= k
        return int(c/(a*b))