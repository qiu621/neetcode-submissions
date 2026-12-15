class Node:
    def __init__(self):
        self.is_word = False
        self.children = {}

class Trie:
    def __init__(self):
        self.root = Node()
    
    def add(self, word):
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = Node()
            curr = curr.children[c]
        curr.is_word = True
    


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        trie = Trie()
        for word in words:
            trie.add(word)
        
        DIRECTIONS = ((1,0), (-1, 0), (0, 1), (0, -1))
        m, n = len(board), len(board[0])

        curr, res = [], []
        def dfs(r, c, node):
            if not (0 <= r < m) or not (0 <= c < n) or board[r][c] not in node.children or board[r][c] == '.':
                return
            
            val = board[r][c]
            board[r][c] = '.'
            curr.append(val)
            nxt = node.children[val]

            if nxt.is_word:
                nxt.is_word = False
                res.append("".join(curr))

            for dr, dc in DIRECTIONS:
                dfs(r+dr, c+dc, nxt)
            
            curr.pop()
            board[r][c] = val

        for r in range(m):
            for c in range(n):
                dfs(r, c, trie.root)
        return res





        