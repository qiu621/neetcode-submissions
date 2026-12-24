class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        edges = set()
        
        for i in range(1, len(words)):
            word_1, word_2 = words[i-1], words[i]

            for x,y in zip(word_1, word_2):
                if x != y:
                    edges.add((x, y))
                    break
            else:
                if len(word_2) < len(word_1):
                    return ""
            
        indegrees = {c:0 for c in set(c for word in words for c in word)}

        adj = defaultdict(list)
        for u, v in edges:
            adj[u].append(v)
            indegrees[v] += 1
        ordering = []
        queue = deque([i for i in indegrees if indegrees[i] == 0])

        while queue:
            u = queue.popleft()
            ordering.append(u)
            for v in adj[u]:
                indegrees[v] -= 1
                if indegrees[v] == 0:
                    queue.append(v)

        if len(ordering) != len(indegrees):
            return ""
        return "".join(ordering)
             
            
        