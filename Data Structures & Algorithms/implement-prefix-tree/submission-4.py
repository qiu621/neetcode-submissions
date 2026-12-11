class Node:
    def __init__(self):
        self.exists = False
        self.letter_to_node = defaultdict(Node)

class PrefixTree:

    def __init__(self):
        self.root = Node()
        

    def insert(self, word: str) -> None:
        curr = self.root
        for c in word:
            curr = curr.letter_to_node[c]
        curr.exists = True


    def search(self, word: str) -> bool:
        curr = self.root
        for c in word:
            if c not in curr.letter_to_node:
                return False
            curr = curr.letter_to_node[c]
        return curr.exists

    def startsWith(self, prefix: str) -> bool:
        curr = self.root
        for c in prefix:
            if c not in curr.letter_to_node:
                return False
            curr = curr.letter_to_node[c]
        return True
        