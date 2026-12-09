class MedianFinder:

    def __init__(self):
        self.lower = []
        self.upper = []
        

    def addNum(self, num: int) -> None:
        smallest_upper = heapq.heappushpop(self.upper, num)
        largest_lower = -heapq.heappushpop(self.lower, -smallest_upper)
        if len(self.upper) == len(self.lower):
            heapq.heappush(self.lower, -largest_lower)
        else:
            heapq.heappush(self.upper, largest_lower)


            
            


        

    def findMedian(self) -> float:
        if (len(self.lower) + len(self.upper)) % 2 ==0:
            return (-self.lower[0] + self.upper[0]) / 2 
        return -self.lower[0]
        
        