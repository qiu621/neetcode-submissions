class Solution:
    def solve(self, board: List[List[str]]) -> None:

        DIRECTIONS = ((1,0), (-1,0), (0,1), (0,-1))
        queue = deque([])

        m, n = len(board), len(board[0])

        visited = set()

        for r in range(m):
            for c in range(n):
                if (r == m - 1 or r == 0 or c == n-1 or c==0) and board[r][c] == 'O':
                    queue.append((r,c))
                    visited.add((r,c))

        while queue:
            r, c = queue.popleft()
            for dr, dc in DIRECTIONS:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and (nr, nc) not in visited and board[nr][nc] == 'O':
                    visited.add((nr, nc))
                    queue.append((nr, nc))
        for r in range(m):
            for c in range(n):
                if board[r][c] == 'O' and (r,c) not in visited:
                    board[r][c] = 'X'

        