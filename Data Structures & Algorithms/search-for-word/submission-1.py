class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        DIRECTIONS = ((1, 0), (-1, 0), (0, 1), (0, -1))

        m, n = len(board), len(board[0])
        def dfs(r, c, index):
            if word[index] == board[r][c]:
                if index == len(word) - 1:
                    return True
                
                board[r][c] = '.'
                for dr, dc in DIRECTIONS:
                    new_r, new_c = r + dr, c + dc
                    if 0 <= new_r < m and 0 <= new_c < n and dfs(new_r, new_c, index + 1):
                        return True
                board[r][c] = word[index]
            return False

        for r in range(m):
            for c in range(n):
                if dfs(r, c, 0):
                    return True
        return False

        