class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        DIRECTIONS = ((1, 0), (-1, 0), (0, 1), (0, -1))

        m, n = len(board), len(board[0])
        def dfs(r, c, index):
            if word[index] != board[r][c]:
                return False
            elif index == len(word) - 1:
                return True
            
            board[r][c] = '.'
            found = any(
                0 <= r + dr < m and 0 <= c + dc < n and dfs(r + dr, c + dc, index + 1)
                for dr, dc in DIRECTIONS
            )
            board[r][c] = word[index]
            return found

        for r in range(m):
            for c in range(n):
                if dfs(r, c, 0):
                    return True
        return False

        