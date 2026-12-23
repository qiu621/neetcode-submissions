class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        # heap = [(0, 0, 0)]
        # DIRECTIONS = ((0,1), (0,-1), (1,0), (-1,0))

        # n = len(grid)

        # best = grid[0][0]
        # grid[0][0] = -1

        # while True:
        #     level, r, c = heapq.heappop(heap)
        #     best = max(level, best)
        #     queue = deque([(r, c)])
            
        #     while queue:
        #         r, c = queue.popleft()
        #         if (r, c) == (n-1, n-1):
        #             return level

        #         for dr, dc in DIRECTIONS:
        #             nr, nc = r + dr, c + dc
        #             if not (0 <= nr < n and 0 <= nc < n) or grid[nr][nc] == -1:
        #                 continue
        #             if grid[nr][nc] <= level:
        #                 queue.append((nr, nc))
        #             else:
        #                 heapq.heappush(heap, (grid[nr][nc], nr, nc))
        #             grid[nr][nc] = -1
        heap = [(grid[0][0], 0, 0)]
        DIRECTIONS = ((0,1), (0,-1), (1,0), (-1,0))

        n = len(grid)
        best = -1
        grid[0][0] = -1

        while True:
            level, r, c = heapq.heappop(heap)
            best = max(level, best)

            if (r, c) == (n-1, n-1):
                return best

            for dr, dc in DIRECTIONS:
                nr, nc = r + dr, c + dc
                if not (0 <= nr < n and 0 <= nc < n) or grid[nr][nc] == -1:
                    continue
                heapq.heappush(heap, (grid[nr][nc], nr, nc))
                grid[nr][nc] = -1



        