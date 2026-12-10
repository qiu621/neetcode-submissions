class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        DIRECTIONS = ((1, 0), (-1, 0), (0, 1), (0, -1))

        m, n = len(board), len(board[0])

        def dfs(r, c, i):
            if not (0 <= r < m and 0 <= c < n) or board[r][c] != word[i]:
                return False
            if i == len(word) - 1:
                return True
            board[r][c] = '.'
            found = any(dfs(r + dr, c + dc, i + 1) for dr, dc in DIRECTIONS)
            board[r][c] = word[i]
            return found

        return any(dfs(r, c, 0) for r in range(m) for c in range(n))

        