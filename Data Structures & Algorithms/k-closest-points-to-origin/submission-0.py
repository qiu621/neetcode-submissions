import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []

        for p in points:
            heapq.heappush(heap, (- (p[0]**2 + p[1]**2), p[0], p[1]))
            if len(heap) > k:
                heapq.heappop(heap)

        return [[x, y] for d, x, y in heap]

        