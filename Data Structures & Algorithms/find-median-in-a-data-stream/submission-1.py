class MedianFinder:

    def __init__(self):
        self.lower = []
        self.upper = []
        

    def addNum(self, num: int) -> None:
        biggest_lower = -heapq.heappushpop(self.lower, -num)
        smallest_upper = heapq.heappushpop(self.upper, biggest_lower)

        if len(self.upper) == len(self.lower):
            heapq.heappush(self.lower, -smallest_upper)
        else:
            heapq.heappush(self.upper, smallest_upper)

    def findMedian(self) -> float:
        if (len(self.lower) + len(self.upper)) % 2 ==0:
            return (-self.lower[0] + self.upper[0]) / 2 
        return -self.lower[0]
        
        