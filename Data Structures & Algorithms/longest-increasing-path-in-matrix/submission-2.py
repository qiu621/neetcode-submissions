from functools import cache
class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        DIRECTIONS = ((1,0), (-1,0), (0,1), (0,-1))
        m, n = len(matrix), len(matrix[0])
        @cache
        def dfs(r, c):
            if not (0 <= r < m) or not (0 <= c < n):
                return 0

            best = 0
            for dr, dc in DIRECTIONS:
                nr, nc = r + dr, c + dc
                if (0 <= nr < m) and (0 <= nc < n) and matrix[r][c] > matrix[nr][nc]:
                    best = max(best, dfs(nr, nc))
            return 1 + best
        return max(dfs(r, c) for r in range(m) for c in range(n))
