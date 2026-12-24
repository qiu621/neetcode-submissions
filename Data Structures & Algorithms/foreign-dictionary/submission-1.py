class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        edges = set()
        indegrees = defaultdict(int)
        
        for i in range(1, len(words)):
            word_1, word_2 = words[i-1], words[i]

            added = False
            for j in range(min(len(word_1), len(word_2))):
                if word_1[j] != word_2[j]:
                    edges.add((word_1[j], word_2[j]))
                    added = True
                    break
            if not added and len(word_2) < len(word_1):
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
             
            
        