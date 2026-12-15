class Node:
    def __init__(self):
        self.is_root = False
        self.children = {}

class WordDictionary:

    def __init__(self):
        self.root = Node()
        

    def addWord(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = Node()
            curr = curr.children[c]
        
        curr.is_root = True
        

    def search(self, word: str) -> bool:
        def _search(node, i):
            if i == len(word):
                return node.is_root
            

            if word[i] == '.':
                return any(
                    _search(nxt, i+1) for nxt in node.children.values())

            if word[i] not in node.children:
                return False
            
            return _search(node.children[word[i]], i+1)
        return _search(self.root, 0)
        
