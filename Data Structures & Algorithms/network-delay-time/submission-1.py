class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = defaultdict(list)
        for u, v, t in times:
            adj[u].append((t, v))
        
        heap = [(0, k)]
        visited = set()

        total_time = 0
        while heap:
            time, u = heapq.heappop(heap)
            if u in visited:
                continue 
            visited.add(u)

            if len(visited) == n:
                return time

            for t, v in adj[u]:
                if v not in visited:
                    heapq.heappush(heap, (time + t, v))
        return -1
        