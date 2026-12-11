class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        board = [["."] * n for _ in range(n)]
        res = []
        cols = [True] * n
        diags = [True] * (2 * n - 1)
        antidiags = [True] * ( 2 * n - 1)
                

        def dfs(r):
            if r == n:
                res.append(["".join(row) for row in board])
                return 
            for c in range(n):
                diag = r+c
                antidiag = c - r + n - 1
                if cols[c] and diags[diag] and antidiags[antidiag]:
                    cols[c] = diags[diag] = antidiags[antidiag] = False
                    board[r][c] = 'Q'
                    dfs(r+1)
                    cols[c] = diags[diag] = antidiags[antidiag] = True
                    board[r][c] = '.'
        dfs(0)
        return res
        