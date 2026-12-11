class MedianFinder:

    def __init__(self):
        self.data = []
        self.median = None
        self.len = 0

    def addNum(self, num: int) -> None:
        self.data.append(num)
        self.data.sort()
        self.len += 1
        if self.len == 1:
            self.median = self.data[0]
        elif self.len/2 == self.len//2:
            mid = int(self.len//2)
            self.median = (self.data[mid] + self.data[mid-1])/2
        elif self.len/1 != self.len//2:
            self.median = self.data[int(self.len//2)]

    def findMedian(self) -> float:
        return self.median
        