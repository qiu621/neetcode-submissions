
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        adj = defaultdict(list)
        words = [beginWord] + wordList

        for i in range(len(words)):
            for j in range(i+1, len(words)):
                word_i, word_j = words[i], words[j]
                if sum(word_i[k] != word_j[k] for k in range(len(word_i))) == 1:
                    adj[words[i]].append(words[j])
                    adj[words[j]].append(words[i])

        queue = deque([words[0]])
        visited = set([words[0]])

        length = 1
        while queue:
            length += 1
            for _ in range(len(queue)):
                u = queue.popleft()
                
                for v in adj[u]:
                    if v == endWord:
                        return length
                    if v not in visited:
                        visited.add(u)
                        queue.append(v)
        return 0
        