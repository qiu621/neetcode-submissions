class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        DIRECTIONS = ((1,0),(-1,0),(0,1),(0,-1))
        def bfs(starting):
            queue = deque(starting)
            explored = set((r,c) for (r, c) in starting)
            while queue:
                r, c = queue.popleft()
                for dr, dc in DIRECTIONS:
                    nr, nc = r + dr, c + dc
                    if (0 <= nr < m) and (0 <= nc < n) and (nr, nc) not in explored and heights[nr][nc] >= heights[r][c]:
                        explored.add((nr, nc))
                        queue.append((nr, nc))
            return explored


        m, n = len(heights), len(heights[0])

        pacific = bfs([(i, 0) for i in range(m)] + [(0, j) for j in range(n)])
        atlantic = bfs([(i, n-1) for i in range(m)] + [(m-1, j) for j in range(n)])


        return [[r, c] for r, c in pacific & atlantic]

        