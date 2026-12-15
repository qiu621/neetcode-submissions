class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        # assume allows modification
        DIRECTIONS = ((1, 0), (-1, 0), (0, 1), (0, -1))
        max_area = 0

        def bfs(r, c):
            queue = deque([(r, c)])
            grid[r][c] = 0
            size = 0

            while queue:
                r, c = queue.popleft()
                size += 1 

                for dr, dc in DIRECTIONS:
                    nr, nc = r + dr, c + dc
                    if (0 <= nr < m) and (0 <= nc < n) and grid[nr][nc] == 1:
                        grid[nr][nc] = 0
                        queue.append((nr, nc))
            return size


                


            

            


        m, n = len(grid), len(grid[0])

        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    max_area = max(max_area, bfs(r, c))
        return max_area


        
        