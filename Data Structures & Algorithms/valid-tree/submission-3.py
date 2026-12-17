class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        visited = set([0])
        queue = deque([0])

        adj_list = defaultdict(list)
        for u, v in edges:
            adj_list[u].append(v)
            adj_list[v].append(u)

        while queue:
            u = queue.popleft()
            for v in adj_list[u]:
                if v not in visited:
                    visited.add(v)
                    queue.append(v)

        return len(visited) == n and len(edges) == n - 1
        