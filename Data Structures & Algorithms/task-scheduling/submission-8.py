class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # optimal to take the most common non idle task left, do that first
        # then the next most non idle

        # counts = Counter(tasks)
        # if n == 0:
        #     return sum(counts.values())
        # heap = []
        # i = 0
        # for c, count in counts.most_common(len(counts)):
        #     heapq.heappush(heap, (i, -count))
        #     i += 1
        # cycles = i
        # while heap:
        #     print(heap)
        #     i, count = heapq.heappop(heap)
        #     if count == -1:
        #         if i != float("inf"):
        #             cycles = max(i+1, cycles)
        #     else:
        #         if i + n + 1 >= cycles:
        #             cycles = i + n + 2
        #         else:
        #             cycles += 1
        #         heapq.heappush(heap, (cycles-1, count+1))
        # return cycles
        heap = [-count for count in Counter(tasks).values()]
        heapq.heapify(heap)

        queue = deque([])
        cycles = 0
        while heap or queue:
            if not heap:
                count, time = queue.popleft()
                cycles = time
                heapq.heappush(heap, count)
            
            count = heapq.heappop(heap)
            if count != -1:
                queue.append((count+1, cycles + n + 1))

            cycles += 1
            while queue and queue[0][1] <= cycles:
                count, time = queue.popleft()
                heapq.heappush(heap, count)
        return cycles
            

        