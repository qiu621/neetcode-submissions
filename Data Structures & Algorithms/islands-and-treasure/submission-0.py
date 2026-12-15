class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        DIRECTIONS = ((1, 0), (-1, 0), (0, 1), (0, -1))
        m, n = len(grid), len(grid[0])


        def bfs(r, c):
            queue = deque([(r, c)])
            while queue:
                row, col = queue.popleft()
                for dr, dc in DIRECTIONS:
                    nr, nc = row + dr, col + dc
                    if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] != -1 and grid[nr][nc] > grid[row][col] + 1:
                        grid[nr][nc] = grid[row][col] + 1
                        queue.append((nr, nc))

        for r in range(m):
            for c in range(n):
                if grid[r][c] == 0:
                    bfs(r, c)


                    

        