class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        DIRECTIONS = ((1,0), (0, 1), (-1,0), (0,-1))
        def dfs(r, c):
            if not (0 <= r < m) or not (0 <= c < n) or not grid[r][c] == "1":
                return
            grid[r][c] = 0
            for dr, dc in DIRECTIONS:
                dfs(r + dr, c + dc)

        
        m, n = len(grid), len(grid[0])

        islands = 0
        for r in range(m):
            for c in range(n):
                if grid[r][c] == "1":
                    dfs(r, c)
                    islands += 1
        return islands