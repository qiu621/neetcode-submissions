class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        DIRECTIONS = ((1, 0), (-1, 0), (0, 1), (0, -1))
        m, n = len(grid), len(grid[0])


        queue = deque([])
        fresh = 0
        to_visit = set()

        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    fresh += 1
                elif grid[r][c] == 2:
                    queue.append((r,c))

        res = 0
        while queue:
            if not fresh:
                return res
            res += 1
            for _ in range(len(queue)):
                r, c = queue.popleft()
                for dr, dc in DIRECTIONS:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        queue.append((nr, nc))
                        fresh -= 1

        return -1 if fresh else res
            